"""The adapter interface. An adapter wraps one runtime (PyTorch, ONNX Runtime, transformers, an external CLI)
and turns task inputs into task outputs. The input/output dicts for each task are documented in tasks/*.py.

Rules:
- Import heavy libraries (torch, onnxruntime, transformers, cv2) inside `load` / `predict`, never at module top,
  so `python -m halalbench list` works without them.
- `load` does all one-time work (download, session creation). It is not timed.
- `predict` must not cache results between calls: it is timed and may be called several times on one item.
- If a model needs code that is not written yet, raise NotImplementedError with what is missing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class Adapter(ABC):
    #: Registry name, e.g. "onnx_detector".
    name: str = ""

    def __init__(self, model_id: str):
        self.id = model_id
        self.config: dict[str, Any] = {}

    @abstractmethod
    def load(self, config: dict[str, Any]) -> None:
        """Prepare the model. Keep `config` on `self.config` so it lands in the result file."""

    @abstractmethod
    def predict(self, inputs: dict[str, Any]) -> dict[str, Any]:
        """Run the model on one item."""

    def close(self) -> None:
        """Release memory / processes. Optional."""

    def describe(self) -> dict[str, Any]:
        """Written to the result file. Add runtime versions or resolved file hashes here if useful."""
        return {"adapter": self.name, "config": self.config}


def pick_torch_device(requested: str | None = "auto") -> str:
    """"auto" -> cuda, then mps, then cpu."""
    import torch

    if requested and requested != "auto":
        return requested
    if torch.cuda.is_available():
        return "cuda"
    mps = getattr(torch.backends, "mps", None)
    if mps is not None and mps.is_available():
        return "mps"
    return "cpu"
