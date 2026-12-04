"""Any single-output ONNX image classifier (gender from a face or body crop, NSFW scene classifiers).

Config:
    path: work/models/sitr/classifier.onnx   # relative to bench/
    input_size: 128              # or [w, h]
    resize: stretch              # stretch | letterbox | center_crop
    channel_order: RGB
    scale: 255.0                 # divide pixels by this (1.0 = raw 0-255)
    mean: [0.485, 0.456, 0.406]  # in the scaled range
    std: [0.229, 0.224, 0.225]
    layout: NCHW                 # or NHWC (Keras / TF exports)
    output_index: 0              # which model output holds the class scores
    output_slice: null           # [start, end] if the output has extra values (InsightFace genderage: [0, 2])
    activation: softmax          # softmax | sigmoid | none (if the graph already outputs probabilities)
    labels: [woman, man]         # one per score, in output order; map them to plan labels with `label_map`
    providers: null              # ONNX Runtime providers, default: all available
    threads: null

Output: {"scores": {label: probability}}.
"""
from __future__ import annotations

from typing import Any

import numpy as np

from ..plan import resolve_model_path
from ._image import make_session, preprocess, sigmoid, softmax
from .base import Adapter


class OnnxImageClassifier(Adapter):
    name = "onnx_image_classifier"

    def load(self, config: dict[str, Any]) -> None:
        self.config = {"resize": "stretch", "scale": 255.0, "layout": "NCHW", "output_index": 0,
                       "activation": "softmax", **config}
        for key in ("path", "input_size", "labels"):
            if not self.config.get(key):
                raise ValueError(f"{self.id}: onnx_image_classifier needs `{key}` in config")
        path = resolve_model_path(self.config["path"])
        if path is None or not path.exists():
            raise FileNotFoundError(f"{self.id}: model file not found: {path}")
        self.session = make_session(str(path), self.config)
        self.input_name = self.session.get_inputs()[0].name

    def predict(self, inputs: dict[str, Any]) -> dict[str, Any]:
        x, _ = preprocess(inputs["image"], self.config)
        out = self.session.run(None, {self.input_name: x})[int(self.config["output_index"])]
        logits = np.asarray(out, dtype=np.float64).reshape(-1)
        if self.config.get("output_slice"):
            start, end = self.config["output_slice"]
            logits = logits[start:end]
        act = self.config["activation"]
        probs = softmax(logits) if act == "softmax" else sigmoid(logits) if act == "sigmoid" else logits
        labels = list(self.config["labels"])
        if len(labels) != len(probs):
            raise ValueError(f"{self.id}: {len(probs)} scores but {len(labels)} labels")
        return {"scores": {lab: float(p) for lab, p in zip(labels, probs)}}

    def close(self) -> None:
        self.session = None
