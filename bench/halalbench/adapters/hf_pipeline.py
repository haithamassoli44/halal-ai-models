"""Hugging Face `transformers.pipeline` for image-classification, zero-shot-image-classification and
audio-classification.

Config:
    task: image-classification   # | zero-shot-image-classification | audio-classification
    model: Falconsai/nsfw_image_detection
    revision: null               # pin a commit hash for reproducible results
    device: auto                 # auto | cpu | cuda | mps | cuda:0
    candidate_labels: null       # zero-shot only, e.g. ["a photo of a woman", "a photo of a man"]
    hypothesis_template: null    # zero-shot only, e.g. "{}"
    # audio-classification only, to turn a clip classifier into a segmenter (for the audio_segmentation task):
    window_s: null               # e.g. 1.0; null = classify the whole clip once
    hop_s: null                  # default = window_s
    window_threshold: 0.3        # a window gets a segment for each label scoring at least this
    window_labels: null          # only emit these raw labels (e.g. [Music, Speech]); default: all

Outputs: {"scores": {raw_label: score}} (whole clip / image), or {"segments": [...]} in window mode.
Map raw labels to plan labels with `label_map` in the model config (read by the task, not here).
Weights download to the Hugging Face cache on first `load`.
"""
from __future__ import annotations

from typing import Any

import numpy as np

from .base import Adapter, pick_torch_device

TASKS = ("image-classification", "zero-shot-image-classification", "audio-classification")


class HfPipelineAdapter(Adapter):
    name = "hf_pipeline"

    def load(self, config: dict[str, Any]) -> None:
        from transformers import pipeline

        self.config = {"device": "auto", "window_threshold": 0.3, **config}
        task, model = self.config.get("task"), self.config.get("model")
        if task not in TASKS:
            raise ValueError(f"{self.id}: hf_pipeline task must be one of {TASKS}, got {task!r}")
        if not model:
            raise ValueError(f"{self.id}: hf_pipeline needs `model`")
        if task.startswith("zero-shot") and not self.config.get("candidate_labels"):
            raise ValueError(f"{self.id}: zero-shot needs `candidate_labels`")
        self.pipe = pipeline(task, model=model, revision=self.config.get("revision"),
                             device=pick_torch_device(self.config["device"]))

    def _classify(self, x: Any) -> dict[str, float]:
        kwargs: dict[str, Any] = {}
        if self.config["task"].startswith("zero-shot"):
            kwargs["candidate_labels"] = list(self.config["candidate_labels"])
            if self.config.get("hypothesis_template"):
                kwargs["hypothesis_template"] = self.config["hypothesis_template"]
        else:
            kwargs["top_k"] = int(self.pipe.model.config.num_labels)  # all labels; None would mean the default 5
        result = self.pipe(x, **kwargs)
        return {r["label"]: float(r["score"]) for r in result}

    def predict(self, inputs: dict[str, Any]) -> dict[str, Any]:
        if "image" in inputs:
            from PIL import Image

            return {"scores": self._classify(Image.fromarray(inputs["image"]))}
        mono = np.asarray(inputs["audio"], dtype=np.float32).mean(axis=0)
        rate = int(inputs["sample_rate"])
        window = self.config.get("window_s")
        if not window:
            return {"scores": self._classify({"raw": mono, "sampling_rate": rate})}
        hop = float(self.config.get("hop_s") or window)
        size, step = int(float(window) * rate), int(hop * rate)
        wanted = set(self.config.get("window_labels") or [])
        segments = []
        for start in range(0, len(mono), step):
            chunk = mono[start:start + size]
            if start > 0 and len(chunk) < size // 4:  # skip a tiny tail; the previous window covers most of it
                break
            scores = self._classify({"raw": chunk, "sampling_rate": rate})
            for label, score in scores.items():
                if score >= float(self.config["window_threshold"]) and (not wanted or label in wanted):
                    segments.append({"start": start / rate, "end": min(len(mono), start + size) / rate,
                                     "label": label, "score": score})
        return {"segments": segments}

    def close(self) -> None:
        self.pipe = None
