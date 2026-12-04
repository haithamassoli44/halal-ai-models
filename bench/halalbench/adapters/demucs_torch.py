"""Demucs (v3/v4) through PyTorch, for the separation task.

Config:
    model: htdemucs          # pretrained name: htdemucs, htdemucs_ft, htdemucs_6s, mdx_extra, ...
    repo: null               # optional local folder with checkpoints (offline use), relative to bench/
    keep: [vocals]           # stems summed into the "speech" output; all other stems are summed into "music"
    device: auto             # auto | cpu | cuda | mps
    shifts: 1                # random-shift averaging; 1 = none (demucs CLI default is 1)
    overlap: 0.25
    segment: null            # seconds; null = model default
    jobs: 0                  # CPU worker threads for split processing

Pretrained weights are downloaded by demucs on first `load` (to the torch hub cache) unless `repo` is set.
Input audio is resampled to the model rate (44.1 kHz) and back; mono input is duplicated to stereo.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np

from ..plan import resolve_model_path
from .base import Adapter, pick_torch_device


class DemucsTorchAdapter(Adapter):
    name = "demucs_torch"

    def load(self, config: dict[str, Any]) -> None:
        import torch
        from demucs.pretrained import get_model

        self.config = {"model": "htdemucs", "keep": ["vocals"], "device": "auto", "shifts": 1, "overlap": 0.25,
                       "segment": None, "jobs": 0, **config}
        repo = resolve_model_path(self.config.get("repo"))
        self.model = get_model(self.config["model"], repo=Path(repo) if repo else None)
        self.model.eval()
        self.device = pick_torch_device(self.config["device"])
        missing = set(self.config["keep"]) - set(self.model.sources)
        if missing:
            raise ValueError(f"{self.id}: stems {sorted(missing)} not in model sources {self.model.sources}")
        torch.set_grad_enabled(False)

    def predict(self, inputs: dict[str, Any]) -> dict[str, Any]:
        import torch
        import torchaudio.functional as AF
        from demucs.apply import apply_model

        audio: np.ndarray = inputs["audio"]
        rate: int = inputs["sample_rate"]
        channels = audio.shape[0]
        wav = torch.from_numpy(audio).float()
        if channels == 1:
            wav = wav.repeat(self.model.audio_channels, 1)
        elif channels > self.model.audio_channels:
            wav = wav[: self.model.audio_channels]
        if rate != self.model.samplerate:
            wav = AF.resample(wav, rate, self.model.samplerate)

        # Same normalisation as demucs.separate.
        ref = wav.mean(0)
        mean, std = ref.mean(), ref.std() + 1e-8
        sources = apply_model(self.model, ((wav - mean) / std)[None], device=self.device,
                              shifts=int(self.config["shifts"]), split=True, overlap=float(self.config["overlap"]),
                              segment=self.config["segment"], num_workers=int(self.config["jobs"]), progress=False)[0]
        sources = sources * std + mean

        keep = [i for i, s in enumerate(self.model.sources) if s in self.config["keep"]]
        drop = [i for i in range(len(self.model.sources)) if i not in keep]
        speech, music = sources[keep].sum(0), sources[drop].sum(0)
        if rate != self.model.samplerate:
            speech = AF.resample(speech, self.model.samplerate, rate)
            music = AF.resample(music, self.model.samplerate, rate)
        if channels == 1:
            speech, music = speech.mean(0, keepdim=True), music.mean(0, keepdim=True)
        return {"speech": speech.cpu().numpy(), "music": music.cpu().numpy()}

    def close(self) -> None:
        self.model = None
        try:
            import torch

            if torch.cuda.is_available():
                torch.cuda.empty_cache()
        except ImportError:
            pass
