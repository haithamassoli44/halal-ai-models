"""Person masks (for covering the whole body), scored at pixel level; box detectors are scored too.

Manifest (JSONL, paths relative to the manifest file):

    {"id": "coco-000000000785", "image": "coco/000000000785.jpg", "mask": "coco/000000000785.person.png",
     "boxes": [{"box": [10, 20, 110, 300], "tags": ["small"]}], "tags": ["crowd"]}

- `mask` is a PNG the size of the image; non-zero pixels are "person" (all people merged into one mask).
- `boxes` is optional and uses the detection format (see tasks/detection.py); with it, box recall/precision is
  reported as well, so detectors (YOLOX, RT-DETR) and segmenters can share one table.

Adapter contract: inputs {"image": (H, W, 3) uint8 RGB, "path", "item_id"}; outputs any of
{"mask": (H, W) bool}, {"masks": [(H, W) bool, ...]} (instances, merged here), {"boxes": [...]}.
If only boxes come back, the prediction mask is the filled boxes; `mask_source` in the row says which was used.
A box cover is what a box-only app would draw, so the comparison is fair for covering, not for outline quality.

Options: as detection (`iou_threshold`, `score_threshold`, `class_filter`, `min_box_px`).
Metrics: `mask_iou`, `coverage` (share of person pixels covered — the one that matters for modesty),
`over_cover` (share of background covered), `per_tag_coverage`, and box `recall` / `precision` when GT boxes exist.
Pixel metrics are averaged per image (mean), so small images count as much as large ones.
"""
from __future__ import annotations

from collections import defaultdict
from pathlib import Path
from typing import Any

import numpy as np

from ..metrics import vision as vm
from .base import load_mask, mean_median, resolve
from .detection import DetectionTask


class SegmentationTask(DetectionTask):
    name = "segmentation"
    supported_metrics = frozenset({"mask_iou", "coverage", "over_cover", "per_tag_coverage", "recall", "precision"})

    def predicted_mask(self, outputs: dict[str, Any], height: int, width: int) -> tuple[np.ndarray, str]:
        if outputs.get("mask") is not None:
            return self._fit(np.asarray(outputs["mask"]).astype(bool), height, width), "mask"
        if outputs.get("masks"):
            merged = np.zeros((height, width), dtype=bool)
            for m in outputs["masks"]:
                merged |= self._fit(np.asarray(m).astype(bool), height, width)
            return merged, "masks"
        if "boxes" in outputs:
            return vm.boxes_to_mask([p["box"] for p in self.predictions(outputs)], height, width), "boxes"
        raise ValueError(f"adapter output has none of mask/masks/boxes: {sorted(outputs)}")

    @staticmethod
    def _fit(mask: np.ndarray, height: int, width: int) -> np.ndarray:
        if mask.shape == (height, width):
            return mask
        from PIL import Image

        return np.asarray(Image.fromarray(mask.astype(np.uint8) * 255).resize((width, height), Image.NEAREST)) > 0

    def score(self, item: dict[str, Any], inputs: dict[str, Any], outputs: dict[str, Any], base: Path) -> dict[str, Any]:
        h, w = inputs["image"].shape[:2]
        gt = load_mask(resolve(base, item["mask"]), (w, h))
        pred, source = self.predicted_mask(outputs, h, w)
        row: dict[str, Any] = {"id": item["id"], "tags": item.get("tags", []), "mask_source": source,
                               "mask_iou": vm.mask_iou(pred, gt), **vm.mask_coverage(pred, gt)}
        if item.get("boxes") and "boxes" in outputs:
            row["box"] = super().score(item, inputs, outputs, base)
        return row

    def aggregate(self, rows: list[dict[str, Any]]) -> dict[str, Any]:
        out: dict[str, Any] = {}
        for metric in ("mask_iou", "coverage", "over_cover"):
            if self.wants(metric):
                out[metric] = mean_median([r.get(metric) for r in rows])["mean"]
        if self.wants("per_tag_coverage"):
            by_tag: dict[str, list[float]] = defaultdict(list)
            for r in rows:
                if r.get("coverage") is not None:
                    for tag in r["tags"] or ["untagged"]:
                        by_tag[tag].append(r["coverage"])
            out["per_tag_coverage"] = {t: {"coverage": float(np.mean(v)), "n": len(v)} for t, v in sorted(by_tag.items())}
        box_rows = [r["box"] for r in rows if "box" in r]
        if box_rows and (self.wants("recall") or self.wants("precision")):
            s = self.tally(box_rows).summary()
            out.update({k: s[k] for k in ("recall", "precision") if self.wants(k)})
        out["mask_source"] = sorted({r["mask_source"] for r in rows})
        return out
