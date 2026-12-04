"""Shared pieces for tasks: the Task interface, media loading, label mapping."""
from __future__ import annotations

import statistics
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any, Mapping

import numpy as np


class Task(ABC):
    """A task turns one manifest item into adapter inputs, scores the adapter outputs, and aggregates the rows.

    `options` are the plan's `options:`; `model_config` is the model entry's `config:` (tasks read `label_map`
    and a few other scoring keys from it, see each task)."""

    name: str = ""
    #: Metric names a plan may list under `metrics:`.
    supported_metrics: frozenset[str] = frozenset()

    def __init__(self, options: Mapping[str, Any], metrics: list[str], model_config: Mapping[str, Any]):
        unknown = set(metrics) - self.supported_metrics
        if unknown:
            raise ValueError(f"task {self.name!r} does not support metrics {sorted(unknown)}; "
                             f"choose from {sorted(self.supported_metrics)}")
        self.options = dict(options)
        self.metrics = list(metrics) or sorted(self.supported_metrics)
        self.model_config = dict(model_config)
        self.label_map: dict[str, str] = {str(k): str(v) for k, v in (model_config.get("label_map") or {}).items()}

    @abstractmethod
    def load_inputs(self, item: dict[str, Any], base: Path) -> dict[str, Any]:
        """Read the item's media. Must include "path" (absolute input file) and "item_id"."""

    def media_seconds(self, inputs: dict[str, Any]) -> float | None:
        """Length of the input in seconds for real-time factor, or None for images."""
        return None

    @abstractmethod
    def score(self, item: dict[str, Any], inputs: dict[str, Any], outputs: dict[str, Any], base: Path) -> dict[str, Any]:
        """Return one row: JSON-serialisable per-item metrics and counts."""

    @abstractmethod
    def aggregate(self, rows: list[dict[str, Any]]) -> dict[str, Any]:
        """Return aggregate metrics. Scalars at the top level (they go into `report` tables), detail nested."""

    def map_label(self, raw: str) -> str:
        return self.label_map.get(str(raw), str(raw))

    def wants(self, metric: str) -> bool:
        return metric in self.metrics


# ---------------------------------------------------------------- media

def load_audio(path: Path, expected_rate: int | None = None) -> tuple[np.ndarray, int]:
    """Return (audio shaped (channels, samples) float32, sample rate). The harness does not resample:
    prepare datasets at the plan's `sample_rate`; adapters resample to their model's rate themselves."""
    import soundfile as sf

    data, rate = sf.read(str(path), always_2d=True, dtype="float32")
    if expected_rate and rate != expected_rate:
        raise ValueError(f"{path}: sample rate {rate} != plan sample_rate {expected_rate}")
    return data.T.copy(), int(rate)


def load_image(path: Path, box: list[float] | None = None) -> np.ndarray:
    """RGB uint8 (H, W, 3) with EXIF orientation applied; optionally cropped to [x1, y1, x2, y2]."""
    from PIL import Image, ImageOps

    with Image.open(path) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        if box is not None:
            im = im.crop(tuple(int(round(v)) for v in box))
        return np.asarray(im).copy()


def load_mask(path: Path, size: tuple[int, int] | None = None) -> np.ndarray:
    """Boolean mask from a PNG (non-zero = foreground). `size` is (width, height), nearest-neighbour resize."""
    from PIL import Image

    with Image.open(path) as im:
        im = im.convert("L")
        if size is not None and im.size != size:
            im = im.resize(size, Image.NEAREST)
        return np.asarray(im) > 0


def resolve(base: Path, rel: str) -> Path:
    p = Path(rel)
    return p if p.is_absolute() else (base / p)


def mean_median(values: list[float | None]) -> dict[str, float | None]:
    v = [x for x in values if x is not None and np.isfinite(x)]
    return {"mean": statistics.fmean(v) if v else None, "median": statistics.median(v) if v else None}
