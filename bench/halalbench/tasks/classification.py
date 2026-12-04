"""Whole-input classification: image gender, voice gender, NSFW.

Manifest (JSONL, paths relative to the manifest file), one of `image` or `audio` per item:

    {"id": "commons-0017", "image": "faces/commons-0017.jpg", "label": "woman", "tags": ["hijab", "profile"],
     "box": [120, 40, 380, 300], "source": "https://commons.wikimedia.org/...", "license": "CC BY-SA 4.0"}
    {"id": "cv-ar-000123", "audio": "voices/cv-ar-000123.wav", "label": "man", "tags": ["ar"]}
    {"id": "nsfw-0005", "image": "nsfw/0005.jpg", "label": "safe", "tags": ["swimwear"]}

- `box` (optional, [x1, y1, x2, y2]) crops the image before it reaches the adapter, e.g. a face or a person.
- `label` must be one of the plan's `options.labels`.

Adapter contract: inputs {"image": (H, W, 3) uint8 RGB} or {"audio": (C, S) float32, "sample_rate"}, plus
"path" and "item_id". Outputs, any one of:
- {"scores": {raw_label: probability}}: raw labels are mapped with the model config's `label_map` and summed;
  the highest plan label wins.
- {"label": raw_label}.
- {"segments": [{start, end, label}]}: the plan label with the most total duration wins (ina-speech-segmenter).
- {"boxes": [{box, score, label}]}: needs `box_rule` in the model config (NudeNet-style region detectors):
  `box_rule: {labels: [FEMALE_BREAST_EXPOSED, ...], min_score: 0.4}` -> `positive_label` if any listed box has at
  least that score, else the other label.

Options:
- `modality`: image | audio (default image).
- `labels`: the plan labels, e.g. [woman, man] or [unsafe, safe].
- `positive_label`: for binary decisions with a model `threshold` (model config) or a `box_rule`.
- `unknown_threshold`: if the top probability is below it, the prediction is "unknown" (counts as not correct).

Metrics: `accuracy`, `per_tag_accuracy`, `unknown_rate`, `confusion`,
`gender_errors` (woman_as_man, man_as_woman: see metrics.vision.gender_error_rates),
`nsfw_cover` (covered_rate on unsafe, false_cover_rate on safe).
"""
from __future__ import annotations

from collections import defaultdict
from pathlib import Path
from typing import Any

from ..metrics import vision as vm
from .base import Task, load_audio, load_image, resolve


class ClassificationTask(Task):
    name = "classification"
    supported_metrics = frozenset({"accuracy", "per_tag_accuracy", "unknown_rate", "confusion",
                                   "gender_errors", "nsfw_cover"})

    @property
    def labels(self) -> list[str]:
        labels = self.options.get("labels")
        if not labels:
            raise ValueError("classification plans need options.labels")
        return list(labels)

    def _other(self, label: str) -> str:
        others = [lab for lab in self.labels if lab != label]
        if len(others) != 1:
            raise ValueError("binary rules (threshold / box_rule) need exactly two labels")
        return others[0]

    def load_inputs(self, item: dict[str, Any], base: Path) -> dict[str, Any]:
        if self.options.get("modality", "image") == "audio":
            path = resolve(base, item["audio"])
            audio, rate = load_audio(path, self.options.get("sample_rate"))
            return {"audio": audio, "sample_rate": rate, "path": str(path), "item_id": item["id"]}
        path = resolve(base, item["image"])
        return {"image": load_image(path, item.get("box")), "path": str(path), "item_id": item["id"]}

    def media_seconds(self, inputs: dict[str, Any]) -> float | None:
        if "audio" in inputs:
            return inputs["audio"].shape[-1] / inputs["sample_rate"]
        return None

    def predict_label(self, outputs: dict[str, Any]) -> tuple[str, float | None]:
        """Turn adapter outputs into (plan label or "unknown", confidence or None)."""
        positive = self.options.get("positive_label")
        if "scores" in outputs:
            scores: dict[str, float] = defaultdict(float)
            for raw, p in outputs["scores"].items():
                scores[self.map_label(raw)] += float(p)
            threshold = self.model_config.get("threshold")
            if threshold is not None and positive:
                p = scores.get(positive, 0.0)
                return (positive if p >= float(threshold) else self._other(positive)), p
            label, p = max(((lab, scores.get(lab, 0.0)) for lab in self.labels), key=lambda t: t[1])
            unknown = self.options.get("unknown_threshold")
            if unknown is not None and p < float(unknown):
                return "unknown", p
            return label, p
        if "label" in outputs:
            label = self.map_label(outputs["label"])
            return (label if label in self.labels else "unknown"), None
        if "segments" in outputs:
            totals: dict[str, float] = defaultdict(float)
            for s in outputs["segments"]:
                totals[self.map_label(s["label"])] += float(s["end"]) - float(s["start"])
            candidates = [(lab, totals[lab]) for lab in self.labels if totals.get(lab, 0) > 0]
            return (max(candidates, key=lambda t: t[1])[0], None) if candidates else ("unknown", None)
        if "boxes" in outputs:
            rule = self.model_config.get("box_rule")
            if not rule or not positive:
                raise ValueError("box outputs need `box_rule` in the model config and `positive_label` in options")
            wanted = set(rule["labels"])
            hits = [b["score"] for b in outputs["boxes"] if b.get("label") in wanted]
            top = max(hits, default=0.0)
            return (positive if top >= float(rule.get("min_score", 0.5)) else self._other(positive)), top
        raise ValueError(f"adapter output has none of scores/label/segments/boxes: {sorted(outputs)}")

    def score(self, item: dict[str, Any], inputs: dict[str, Any], outputs: dict[str, Any], base: Path) -> dict[str, Any]:
        if item["label"] not in self.labels:
            raise ValueError(f"item {item['id']}: label {item['label']!r} not in {self.labels}")
        pred, conf = self.predict_label(outputs)
        return {"id": item["id"], "tags": item.get("tags", []), "label": item["label"], "pred": pred,
                "confidence": conf}

    def aggregate(self, rows: list[dict[str, Any]]) -> dict[str, Any]:
        tally = vm.ClassificationTally()
        for r in rows:
            tally.add(r["label"], r["pred"], r["tags"])
        out: dict[str, Any] = {}
        if self.wants("accuracy"):
            out["accuracy"] = tally.accuracy()
        if self.wants("unknown_rate"):
            out["unknown_rate"] = tally.unknown_rate()
        if self.wants("gender_errors"):
            out.update(vm.gender_error_rates(tally))
        if self.wants("nsfw_cover"):
            out.update(vm.nsfw_cover_rates(tally))
        if self.wants("per_tag_accuracy"):
            out["per_tag_accuracy"] = tally.per_tag_accuracy()
        if self.wants("confusion"):
            out["confusion"] = tally.confusion_table()
        return out
