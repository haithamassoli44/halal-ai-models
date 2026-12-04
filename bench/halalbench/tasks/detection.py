"""Box detection: faces (for face blurring) and people (for body blurring).

Manifest (JSONL, paths relative to the manifest file), one image or video frame per line:

    {"id": "coco-000000000785", "image": "coco/000000000785.jpg", "tags": ["low-light"],
     "boxes": [{"box": [10, 20, 110, 300], "tags": ["small", "back"]},
               {"box": [200, 0, 640, 420], "ignore": true}],
     "source": "http://images.cocodataset.org/...", "license": "CC BY 2.0"}

- Boxes are [x1, y1, x2, y2] in pixels of the image file. Convert COCO's [x, y, w, h] when building the manifest.
- Box tags (small, back, partial, crowd, hijab, niqab, profile, child, low-light, cartoon, ...) give per-tag recall.
  Image-level `tags` are added to every box in that image.
- `ignore: true` marks a region that is neither a hit nor a miss (COCO `iscrowd`, a group under one box).
  The tag "crowd" is different: it means "a person in a crowded scene" and is scored like any other tag.
- Video tracking (optional): give `sequence` and `frame` on the item and `track_id` on each box. If the adapter
  returns `track_id` on its boxes too, `id_switches` counts how often a person's predicted id changes.

Adapter contract: inputs {"image": (H, W, 3) uint8 RGB, "path", "item_id"};
outputs {"boxes": [{"box": [x1, y1, x2, y2], "score": float, "label": str, "track_id"?: int}]}.

Options: `iou_threshold` (0.5), `score_threshold` (0.3; the model config may override it), `class_filter`
(keep only predictions whose mapped label equals this, e.g. "person" or "face"; null keeps all),
`min_box_px` (GT boxes shorter than this are ignored; default 0).
Metrics: `recall`, `precision`, `f1`, `per_tag_recall`, `id_switches`.
"""
from __future__ import annotations

from collections import defaultdict
from pathlib import Path
from typing import Any

from ..metrics import vision as vm
from .base import Task, load_image, resolve


class DetectionTask(Task):
    name = "detection"
    supported_metrics = frozenset({"recall", "precision", "f1", "per_tag_recall", "id_switches"})

    def load_inputs(self, item: dict[str, Any], base: Path) -> dict[str, Any]:
        path = resolve(base, item["image"])
        return {"image": load_image(path), "path": str(path), "item_id": item["id"]}

    def ground_truth(self, item: dict[str, Any]) -> list[dict[str, Any]]:
        min_px = float(self.options.get("min_box_px", 0))
        image_tags = list(item.get("tags") or [])
        gts = []
        for g in item.get("boxes") or []:
            x1, y1, x2, y2 = g["box"]
            gts.append({**g, "tags": list(g.get("tags") or []) + image_tags,
                        "ignore": bool(g.get("ignore")) or (y2 - y1) < min_px})
        return gts

    def predictions(self, outputs: dict[str, Any]) -> list[dict[str, Any]]:
        if "boxes" not in outputs:
            raise ValueError("adapter output has no `boxes` list")
        threshold = float(self.model_config.get("score_threshold", self.options.get("score_threshold", 0.3)))
        wanted = self.options.get("class_filter")
        preds = []
        for b in outputs["boxes"]:
            label = self.map_label(b.get("label", ""))
            if b.get("score", 1.0) >= threshold and (wanted is None or label == wanted):
                preds.append({**b, "label": label})
        return preds

    def match(self, gts: list[dict[str, Any]], preds: list[dict[str, Any]]) -> vm.Match:
        return vm.greedy_match([g["box"] for g in gts], [p["box"] for p in preds],
                               [p.get("score", 1.0) for p in preds],
                               float(self.options.get("iou_threshold", 0.5)), [g["ignore"] for g in gts])

    def score(self, item: dict[str, Any], inputs: dict[str, Any], outputs: dict[str, Any], base: Path) -> dict[str, Any]:
        gts = self.ground_truth(item)
        preds = self.predictions(outputs)
        m = self.match(gts, preds)
        tracks = {str(gts[gi]["track_id"]): preds[pi]["track_id"] for gi, pi in m.pairs.items()
                  if "track_id" in gts[gi] and "track_id" in preds[pi]}
        return {"id": item["id"], "sequence": item.get("sequence"), "frame": item.get("frame"),
                "gt": [{"tags": g["tags"], "ignore": g["ignore"]} for g in gts],
                "matched": sorted(m.pairs), "fp": len(m.false_positives), "n_pred": len(preds), "tracks": tracks}

    @staticmethod
    def tally(rows: list[dict[str, Any]]) -> vm.DetectionTally:
        t = vm.DetectionTally()
        for r in rows:
            t.add(r["gt"], vm.Match({gi: -1 for gi in r["matched"]}, [-1] * r["fp"], []))
        return t

    @staticmethod
    def id_switches(rows: list[dict[str, Any]]) -> int | None:
        by_seq: dict[Any, list[dict[str, Any]]] = defaultdict(list)
        for r in rows:
            if r.get("sequence") is not None and r["tracks"]:
                by_seq[r["sequence"]].append(r)
        if not by_seq:
            return None
        return sum(vm.count_id_switches([r["tracks"] for r in sorted(seq, key=lambda r: r["frame"])])
                   for seq in by_seq.values())

    def aggregate(self, rows: list[dict[str, Any]]) -> dict[str, Any]:
        s = self.tally(rows).summary()
        out: dict[str, Any] = {k: s[k] for k in ("recall", "precision", "f1") if self.wants(k)}
        if self.wants("id_switches"):
            out["id_switches"] = self.id_switches(rows)
        out["gt_boxes"] = s["tp"] + s["fn"]
        if self.wants("per_tag_recall"):
            out["per_tag_recall"] = s["per_tag_recall"]
        return out
