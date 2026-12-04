"""Tasks, by the name used in a plan's `task:` field. Modules are imported only when a task runs."""
from __future__ import annotations

import importlib

from .base import Task

TASKS: dict[str, tuple[str, str]] = {
    "separation": ("halalbench.tasks.separation", "SeparationTask"),
    "audio_segmentation": ("halalbench.tasks.audio_segmentation", "AudioSegmentationTask"),
    "classification": ("halalbench.tasks.classification", "ClassificationTask"),
    "detection": ("halalbench.tasks.detection", "DetectionTask"),
    "segmentation": ("halalbench.tasks.segmentation", "SegmentationTask"),
}


def get_task_class(name: str) -> type[Task]:
    if name not in TASKS:
        raise KeyError(f"unknown task {name!r}; known: {sorted(TASKS)}")
    module, cls = TASKS[name]
    return getattr(importlib.import_module(module), cls)
