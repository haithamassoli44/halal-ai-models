"""Music removal: keep speech (dialogue or vocals), drop music.

Manifest (JSONL, paths relative to the manifest file):

    {"id": "dnr-0001", "mixture": "dnr/0001/mix.wav", "speech": "dnr/0001/speech.wav",
     "music": "dnr/0001/music.wav", "tags": ["film", "loud-music"]}

- `speech` is the reference to keep: DnR "speech", MUSDB18 "vocals".
- `music` is the reference to drop: DnR "music", MUSDB18 sum of drums+bass+other. Needed for `music_leakage`.
- Sound effects (DnR "sfx") are neither kept nor scored as music; they lower SDR for every model equally.
- All files of one item must share the sample rate; the plan's `options.sample_rate` is checked if set.

Adapter contract: inputs {"audio": (C, S) float32, "sample_rate", "path", "item_id"};
outputs {"speech": (C, S) float32} and optionally {"music": ...}. Output sample rate must equal the input rate.

Metrics: `sdr`, `si_sdr`, `sdr_improvement` (SDR of the estimate minus SDR of the unprocessed mixture),
`music_leakage` (dB, lower is better). Aggregates are mean and median over items.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

from ..metrics import audio as am
from .base import Task, load_audio, mean_median, resolve


class SeparationTask(Task):
    name = "separation"
    supported_metrics = frozenset({"sdr", "si_sdr", "sdr_improvement", "music_leakage"})

    def load_inputs(self, item: dict[str, Any], base: Path) -> dict[str, Any]:
        path = resolve(base, item["mixture"])
        audio, rate = load_audio(path, self.options.get("sample_rate"))
        return {"audio": audio, "sample_rate": rate, "path": str(path), "item_id": item["id"]}

    def media_seconds(self, inputs: dict[str, Any]) -> float:
        return inputs["audio"].shape[-1] / inputs["sample_rate"]

    def score(self, item: dict[str, Any], inputs: dict[str, Any], outputs: dict[str, Any], base: Path) -> dict[str, Any]:
        if "speech" not in outputs:
            raise ValueError("adapter output has no `speech` array")
        rate = inputs["sample_rate"]
        if outputs.get("sample_rate", rate) != rate:
            raise ValueError(f"adapter returned {outputs['sample_rate']} Hz, input was {rate} Hz")
        est = outputs["speech"]
        speech_ref, _ = load_audio(resolve(base, item["speech"]), rate)
        row: dict[str, Any] = {"id": item["id"], "tags": item.get("tags", [])}
        if self.wants("sdr") or self.wants("sdr_improvement"):
            row["sdr"] = am.sdr(est, speech_ref)
        if self.wants("sdr_improvement"):
            row["sdr_improvement"] = row["sdr"] - am.sdr(inputs["audio"], speech_ref)
        if self.wants("si_sdr"):
            row["si_sdr"] = am.si_sdr(est, speech_ref)
        if self.wants("music_leakage"):
            if "music" not in item:
                raise ValueError(f"item {item['id']}: `music` reference needed for music_leakage")
            music_ref, _ = load_audio(resolve(base, item["music"]), rate)
            row["music_leakage"] = am.music_leakage(est, speech_ref, music_ref)
        return row

    def aggregate(self, rows: list[dict[str, Any]]) -> dict[str, Any]:
        out: dict[str, Any] = {}
        for metric in ("sdr", "si_sdr", "sdr_improvement", "music_leakage"):
            if not self.wants(metric):
                continue
            mm = mean_median([r.get(metric) for r in rows])
            out[f"{metric}_mean"] = mm["mean"]
            out[f"{metric}_median"] = mm["median"]
        return out
