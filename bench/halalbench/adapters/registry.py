"""Adapter name -> class, imported lazily so listing adapters needs no optional packages."""
from __future__ import annotations

import importlib

from .base import Adapter

#: name -> (module, class, optional packages it needs at run time)
ADAPTERS: dict[str, tuple[str, str, str]] = {
    "demucs_torch": ("halalbench.adapters.demucs_torch", "DemucsTorchAdapter", "torch, torchaudio, demucs"),
    "onnx_image_classifier": ("halalbench.adapters.onnx_image_classifier", "OnnxImageClassifier", "onnxruntime"),
    "onnx_detector": ("halalbench.adapters.onnx_detector", "OnnxDetector", "onnxruntime"),
    "hf_pipeline": ("halalbench.adapters.hf_pipeline", "HfPipelineAdapter", "torch, transformers"),
    "command": ("halalbench.adapters.command", "CommandAdapter", "the external tool"),
}


def get_adapter_class(name: str) -> type[Adapter]:
    if name not in ADAPTERS:
        raise KeyError(f"unknown adapter {name!r}; known: {sorted(ADAPTERS)}")
    module, cls, _ = ADAPTERS[name]
    return getattr(importlib.import_module(module), cls)


def list_adapters() -> list[tuple[str, str, str]]:
    """(name, module, needs) for every registered adapter."""
    return [(name, module, needs) for name, (module, _, needs) in sorted(ADAPTERS.items())]
