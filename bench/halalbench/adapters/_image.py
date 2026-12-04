"""Shared image preprocessing and ONNX Runtime session setup for the ONNX adapters."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Sequence

import numpy as np


@dataclass
class Geometry:
    """How the original image maps into the network input, to map boxes back."""
    orig_w: int
    orig_h: int
    scale_x: float  # input pixels per original pixel
    scale_y: float
    pad_x: float
    pad_y: float

    def to_original(self, box: Sequence[float]) -> list[float]:
        x1, y1, x2, y2 = box
        out = [(x1 - self.pad_x) / self.scale_x, (y1 - self.pad_y) / self.scale_y,
               (x2 - self.pad_x) / self.scale_x, (y2 - self.pad_y) / self.scale_y]
        return [float(np.clip(out[0], 0, self.orig_w)), float(np.clip(out[1], 0, self.orig_h)),
                float(np.clip(out[2], 0, self.orig_w)), float(np.clip(out[3], 0, self.orig_h))]


def as_size(value: Any) -> tuple[int, int]:
    """224 -> (224, 224); [w, h] -> (w, h)."""
    if isinstance(value, int):
        return value, value
    w, h = value
    return int(w), int(h)


def preprocess(image: np.ndarray, cfg: dict[str, Any]) -> tuple[np.ndarray, Geometry]:
    """RGB uint8 (H, W, 3) -> float32 batch of one, following config keys:

    input_size: 224 | [w, h]
    resize: stretch | letterbox | center_crop   (letterbox keeps aspect ratio, pads bottom/right with pad_value)
    pad_value: 114
    channel_order: RGB | BGR
    scale: 255.0      # pixels are divided by this first (1.0 keeps 0-255)
    mean: [0, 0, 0]   # then (x - mean) / std, in the scaled range
    std: [1, 1, 1]
    layout: NCHW | NHWC
    """
    from PIL import Image

    w, h = as_size(cfg["input_size"])
    oh, ow = image.shape[:2]
    mode = cfg.get("resize", "stretch")
    im = Image.fromarray(image)
    if mode == "letterbox":
        r = min(w / ow, h / oh)
        nw, nh = max(1, round(ow * r)), max(1, round(oh * r))
        canvas = np.full((h, w, 3), int(cfg.get("pad_value", 114)), dtype=np.uint8)
        canvas[:nh, :nw] = np.asarray(im.resize((nw, nh), Image.BILINEAR))
        arr, geo = canvas, Geometry(ow, oh, r, r, 0.0, 0.0)
    elif mode == "center_crop":
        r = max(w / ow, h / oh)
        nw, nh = max(w, round(ow * r)), max(h, round(oh * r))
        left, top = (nw - w) // 2, (nh - h) // 2
        arr = np.asarray(im.resize((nw, nh), Image.BILINEAR))[top:top + h, left:left + w]
        geo = Geometry(ow, oh, r, r, -left, -top)
    elif mode == "stretch":
        arr = np.asarray(im.resize((w, h), Image.BILINEAR))
        geo = Geometry(ow, oh, w / ow, h / oh, 0.0, 0.0)
    else:
        raise ValueError(f"unknown resize mode {mode!r}")

    x = arr.astype(np.float32)
    if cfg.get("channel_order", "RGB").upper() == "BGR":
        x = x[..., ::-1]
    x = x / float(cfg.get("scale", 255.0))
    x = (x - np.asarray(cfg.get("mean", [0, 0, 0]), np.float32)) / np.asarray(cfg.get("std", [1, 1, 1]), np.float32)
    if cfg.get("layout", "NCHW").upper() == "NCHW":
        x = x.transpose(2, 0, 1)
    return np.ascontiguousarray(x[None], dtype=np.float32), geo


def make_session(path: str, cfg: dict[str, Any]) -> Any:
    """ONNX Runtime session. Config: providers (default: what this build offers, CPU last), threads (intra-op)."""
    import onnxruntime as ort

    opts = ort.SessionOptions()
    if cfg.get("threads"):
        opts.intra_op_num_threads = int(cfg["threads"])
    providers = cfg.get("providers") or ort.get_available_providers()
    return ort.InferenceSession(path, sess_options=opts, providers=providers)


def softmax(x: np.ndarray) -> np.ndarray:
    e = np.exp(x - np.max(x))
    return e / e.sum()


def sigmoid(x: np.ndarray) -> np.ndarray:
    return 1.0 / (1.0 + np.exp(-x))
