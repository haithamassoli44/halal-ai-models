"""Music detection: where in the audio does music play (and speech)?

Manifest (JSONL, paths relative to the manifest file):

    {"id": "openbmat-0042", "audio": "openbmat/0042.wav", "duration": 60.0,
     "segments": [{"start": 0.0, "end": 12.5, "label": "music"}, {"start": 3.0, "end": 9.1, "label": "speech"}],
     "tags": ["background-music"]}

- Segments may overlap (music under speech is the common case). Each label is scored on its own.
- `duration` is optional; the audio file length is used when it is missing.

Adapter contract: inputs {"audio": (C, S) float32, "sample_rate", "path", "item_id"};
outputs {"segments": [{"start", "end", "label"}, ...]}. Raw labels go through the model config's `label_map`
(for example AudioSet "Music" -> music, ina "male"/"female" -> speech). Unmapped labels are kept as they are.

Options: `labels` (default [music]) — the labels to score; `hop_s` (default 0.01) — frame size.
Metrics: `precision`, `recall`, `f1`, reported per label as `<label>_<metric>`, micro-averaged over all frames.
For a pre-filter in front of a separator, music recall matters most.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

from ..metrics import audio as am
from .base import Task, load_audio, resolve


class AudioSegmentationTask(Task):
    name = "audio_segmentation"
    supported_metrics = frozenset({"precision", "recall", "f1"})

    @property
    def labels(self) -> list[str]:
        return list(self.options.get("labels") or ["music"])

    def load_inputs(self, item: dict[str, Any], base: Path) -> dict[str, Any]:
        path = resolve(base, item["audio"])
        audio, rate = load_audio(path, self.options.get("sample_rate"))
        return {"audio": audio, "sample_rate": rate, "path": str(path), "item_id": item["id"]}

    def media_seconds(self, inputs: dict[str, Any]) -> float:
        return inputs["audio"].shape[-1] / inputs["sample_rate"]

    def score(self, item: dict[str, Any], inputs: dict[str, Any], outputs: dict[str, Any], base: Path) -> dict[str, Any]:
        if "segments" not in outputs:
            raise ValueError("adapter output has no `segments` list")
        duration = float(item.get("duration") or self.media_seconds(inputs))
        hop = float(self.options.get("hop_s", 0.01))
        ref = am.normalize_intervals(item["segments"])
        est = [(s, e, self.map_label(lab)) for s, e, lab in am.normalize_intervals(outputs["segments"])]
        row: dict[str, Any] = {"id": item["id"], "tags": item.get("tags", []), "duration": duration}
        for label in self.labels:
            row[label] = am.segment_counts(ref, est, label, duration, hop)
        return row

    def aggregate(self, rows: list[dict[str, Any]]) -> dict[str, Any]:
        out: dict[str, Any] = {}
        for label in self.labels:
            tp = sum(r[label]["tp"] for r in rows)
            fp = sum(r[label]["fp"] for r in rows)
            fn = sum(r[label]["fn"] for r in rows)
            for metric, value in am.prf(tp, fp, fn).items():
                if self.wants(metric):
                    out[f"{label}_{metric}"] = value
        return out
