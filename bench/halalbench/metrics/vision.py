"""Vision metrics: boxes, masks, classification.

Boxes are [x1, y1, x2, y2] in pixels. For covering, recall matters more than precision: a missed person is shown,
an extra cover is only an inconvenience (docs/glossary.md).
"""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass, field
from typing import Any, Mapping, Sequence

import numpy as np

#: Tags we expect in manifests. Other tags are allowed and reported the same way.
KNOWN_TAGS = ("small", "back", "partial", "crowd", "hijab", "niqab", "profile", "child", "low-light", "cartoon")

Box = Sequence[float]


def box_iou(a: Box, b: Box) -> float:
    ix1, iy1 = max(a[0], b[0]), max(a[1], b[1])
    ix2, iy2 = min(a[2], b[2]), min(a[3], b[3])
    inter = max(0.0, ix2 - ix1) * max(0.0, iy2 - iy1)
    area_a = max(0.0, a[2] - a[0]) * max(0.0, a[3] - a[1])
    area_b = max(0.0, b[2] - b[0]) * max(0.0, b[3] - b[1])
    union = area_a + area_b - inter
    return float(inter / union) if union > 0 else 0.0


@dataclass
class Match:
    pairs: dict[int, int]          # gt index -> prediction index
    false_positives: list[int]     # prediction indices
    ignored_predictions: list[int]  # predictions that landed on an `ignore` (e.g. crowd) ground truth


def greedy_match(gt_boxes: Sequence[Box], pred_boxes: Sequence[Box], pred_scores: Sequence[float],
                 iou_threshold: float = 0.5, gt_ignore: Sequence[bool] | None = None) -> Match:
    """One-to-one greedy matching by descending score, as in COCO / Sitr's Recall.swift.

    A prediction takes the unmatched, non-ignored GT with the highest IoU >= threshold. If none, but it overlaps an
    ignored GT (crowd region) at the threshold, it is neither a hit nor a false positive."""
    ignore = list(gt_ignore) if gt_ignore is not None else [False] * len(gt_boxes)
    order = sorted(range(len(pred_boxes)), key=lambda i: -float(pred_scores[i]))
    pairs: dict[int, int] = {}
    fps: list[int] = []
    ignored: list[int] = []
    for pi in order:
        best, best_iou = -1, iou_threshold
        hits_ignored = False
        for gi, g in enumerate(gt_boxes):
            iou = box_iou(g, pred_boxes[pi])
            if ignore[gi]:
                hits_ignored = hits_ignored or iou >= iou_threshold
                continue
            if gi not in pairs and iou >= best_iou:
                best, best_iou = gi, iou
        if best >= 0:
            pairs[best] = pi
        elif hits_ignored:
            ignored.append(pi)
        else:
            fps.append(pi)
    return Match(pairs, fps, ignored)


@dataclass
class DetectionTally:
    """Accumulates matches over images. Per-tag recall counts a GT box under each of its tags."""
    tp: int = 0
    fp: int = 0
    fn: int = 0
    tag_hits: Counter = field(default_factory=Counter)
    tag_total: Counter = field(default_factory=Counter)

    def add(self, gts: Sequence[Mapping[str, Any]], match: Match) -> None:
        for gi, g in enumerate(gts):
            if g.get("ignore"):
                continue
            hit = gi in match.pairs
            self.tp += hit
            self.fn += not hit
            for tag in g.get("tags") or ["untagged"]:
                self.tag_total[tag] += 1
                self.tag_hits[tag] += hit
        self.fp += len(match.false_positives)

    def summary(self) -> dict[str, Any]:
        recall = self.tp / (self.tp + self.fn) if self.tp + self.fn else None
        precision = self.tp / (self.tp + self.fp) if self.tp + self.fp else None
        f1 = (2 * precision * recall / (precision + recall)
              if precision is not None and recall is not None and precision + recall > 0 else None)
        per_tag = {t: {"recall": self.tag_hits[t] / n, "n": n} for t, n in sorted(self.tag_total.items())}
        return {"recall": recall, "precision": precision, "f1": f1,
                "tp": self.tp, "fp": self.fp, "fn": self.fn, "per_tag_recall": per_tag}


def count_id_switches(frames: Sequence[Mapping[Any, Any]]) -> int:
    """`frames` is in time order; each maps a GT track id to the predicted track id matched to it in that frame.
    A switch is counted when a GT track is matched to a different predicted id than the last time it was matched
    (CLEAR-MOT IDSW, without the full MOTA bookkeeping)."""
    last: dict[Any, Any] = {}
    switches = 0
    for frame in frames:
        for gt_id, pred_id in frame.items():
            if gt_id in last and last[gt_id] != pred_id:
                switches += 1
            last[gt_id] = pred_id
    return switches


# ---------------------------------------------------------------- masks

def mask_iou(pred: np.ndarray, gt: np.ndarray) -> float | None:
    p, g = pred.astype(bool), gt.astype(bool)
    union = np.sum(p | g)
    return float(np.sum(p & g) / union) if union else None


def mask_coverage(pred: np.ndarray, gt: np.ndarray) -> dict[str, float | None]:
    """`coverage`: share of person pixels covered (pixel recall). `over_cover`: share of background pixels covered."""
    p, g = pred.astype(bool), gt.astype(bool)
    n_fg, n_bg = int(np.sum(g)), int(np.sum(~g))
    return {"coverage": float(np.sum(p & g) / n_fg) if n_fg else None,
            "over_cover": float(np.sum(p & ~g) / n_bg) if n_bg else None}


def boxes_to_mask(boxes: Sequence[Box], height: int, width: int) -> np.ndarray:
    mask = np.zeros((height, width), dtype=bool)
    for x1, y1, x2, y2 in boxes:
        x1, y1 = max(0, int(np.floor(x1))), max(0, int(np.floor(y1)))
        x2, y2 = min(width, int(np.ceil(x2))), min(height, int(np.ceil(y2)))
        mask[y1:y2, x1:x2] = True
    return mask


# ---------------------------------------------------------------- classification

@dataclass
class ClassificationTally:
    """Confusion counts plus per-tag accuracy. A prediction of "unknown" counts as not correct."""
    confusion: Counter = field(default_factory=Counter)  # (true, pred) -> n
    tag_correct: Counter = field(default_factory=Counter)
    tag_total: Counter = field(default_factory=Counter)

    def add(self, true: str, pred: str, tags: Sequence[str] = ()) -> None:
        self.confusion[(true, pred)] += 1
        for tag in tags or ["untagged"]:
            self.tag_total[tag] += 1
            self.tag_correct[tag] += true == pred

    def total(self, true: str | None = None) -> int:
        return sum(n for (t, _), n in self.confusion.items() if true is None or t == true)

    def rate(self, true: str, pred: str) -> float | None:
        n = self.total(true)
        return self.confusion[(true, pred)] / n if n else None

    def accuracy(self) -> float | None:
        n = self.total()
        return sum(v for (t, p), v in self.confusion.items() if t == p) / n if n else None

    def per_tag_accuracy(self) -> dict[str, dict[str, float | int]]:
        return {t: {"accuracy": self.tag_correct[t] / n, "n": n} for t, n in sorted(self.tag_total.items())}

    def unknown_rate(self) -> float | None:
        n = self.total()
        return sum(v for (_, p), v in self.confusion.items() if p == "unknown") / n if n else None

    def confusion_table(self) -> dict[str, dict[str, int]]:
        table: dict[str, dict[str, int]] = defaultdict(dict)
        for (t, p), n in sorted(self.confusion.items()):
            table[t][p] = n
        return dict(table)


def gender_error_rates(tally: ClassificationTally, woman: str = "woman", man: str = "man") -> dict[str, float | None]:
    """The two directional errors, which have different costs:
    - `woman_as_man`: share of women predicted "man" -> she would be shown when the user wanted her covered.
    - `man_as_woman`: share of men predicted "woman" -> he would be covered without need.
    Denominators include "unknown" predictions, so these are not complements of accuracy."""
    return {"woman_as_man": tally.rate(woman, man), "man_as_woman": tally.rate(man, woman)}


def nsfw_cover_rates(tally: ClassificationTally, unsafe: str = "unsafe", safe: str = "safe") -> dict[str, float | None]:
    """`covered_rate`: recall on unsafe images (they get covered). `false_cover_rate`: safe images covered anyway."""
    return {"covered_rate": tally.rate(unsafe, unsafe), "false_cover_rate": tally.rate(safe, unsafe)}
