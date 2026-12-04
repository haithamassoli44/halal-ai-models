"""Generic ONNX box detector with a pluggable postprocess (faces, people, NudeNet regions).

Config:
    path: work/models/yolox_s.onnx   # relative to bench/
    input_size: 640                  # or [w, h]
    resize: letterbox                # letterbox (top-left, padded with pad_value) | stretch
    pad_value: 114
    channel_order: RGB               # YOLOX legacy exports want BGR
    scale: 255.0                     # YOLOX legacy exports want 1.0 (raw 0-255)
    mean: [0, 0, 0]
    std: [1, 1, 1]
    postprocess: yolo                # see POSTPROCESS below
    num_classes: 80                  # yolo / yolox: number of class columns
    class_names: {0: person}         # id -> name (list or dict); unnamed ids become their number as a string
    min_score: 0.05                  # dropped before NMS; the task applies its own score_threshold later
    nms_iou: 0.45                    # per-class NMS; null disables it (DETR-style outputs need none)
    providers: null
    threads: null

Postprocess functions receive the raw outputs and return an (N, 6) array [x1, y1, x2, y2, score, class_id] in
network-input pixels; the adapter maps boxes back to the original image.

Implemented:
- `yolox`:  Megvii YOLOX ONNX, output (1, N, 5 + num_classes) = cx, cy, w, h, objectness, class scores.
            Set `decoded: true` if the export already applied grid/stride decoding (export flag --decode_in_inference);
            otherwise the grid decode runs here with `strides` (default [8, 16, 32]).
- `yolo`:   Ultralytics YOLOv8/v11 style, output (1, 4 + num_classes + extra, N) or its transpose = cx, cy, w, h,
            class scores, then `extra` columns (keypoints, mask coefficients) which are ignored.
            `objectness: true` handles YOLOv5 style (1, N, 5 + num_classes). Used for YOLO11-seg boxes (masks are
            not decoded) and NudeNet v3 (a YOLOv8 export with 18 classes).
- `detr`:   RT-DETR / RT-DETRv2 / D-FINE exports with inputs (images, orig_target_sizes) and outputs
            (labels, boxes, scores); boxes come back as x1y1x2y2 in the size passed as orig_target_sizes.
            Use `resize: stretch`, `nms_iou: null`, and check whether labels are COCO ids (person = 1 with
            remap_mscoco_category) or contiguous (person = 0).

Not implemented (raise NotImplementedError): `scrfd`, `retinaface`, `blazeface`, `yunet`, `rtmdet_ins`.
They need anchor/prior decoding that differs per export; write the function here or run the model through
the `command` adapter with its reference code.
"""
from __future__ import annotations

from typing import Any, Callable

import numpy as np

from ..plan import resolve_model_path
from ._image import Geometry, as_size, make_session, preprocess
from .base import Adapter

Postprocess = Callable[[dict[str, np.ndarray], list[np.ndarray], dict[str, Any]], np.ndarray]


def _cxcywh_to_xyxy(b: np.ndarray) -> np.ndarray:
    return np.stack([b[:, 0] - b[:, 2] / 2, b[:, 1] - b[:, 3] / 2, b[:, 0] + b[:, 2] / 2, b[:, 1] + b[:, 3] / 2], 1)


def _best_class(boxes: np.ndarray, cls_scores: np.ndarray) -> np.ndarray:
    cls = cls_scores.argmax(1)
    score = cls_scores[np.arange(len(cls)), cls]
    return np.concatenate([boxes, score[:, None], cls[:, None].astype(np.float64)], 1)


def post_yolox(named: dict[str, np.ndarray], outputs: list[np.ndarray], cfg: dict[str, Any]) -> np.ndarray:
    pred = np.asarray(outputs[0][0], dtype=np.float64).copy()
    nc = int(cfg.get("num_classes", pred.shape[1] - 5))
    if not cfg.get("decoded", False):
        w, h = as_size(cfg["input_size"])
        grids, strides = [], []
        for s in cfg.get("strides", [8, 16, 32]):
            yv, xv = np.meshgrid(np.arange(h // s), np.arange(w // s), indexing="ij")
            g = np.stack((xv, yv), 2).reshape(-1, 2)
            grids.append(g)
            strides.append(np.full((len(g), 1), s))
        grid, stride = np.concatenate(grids), np.concatenate(strides)
        if len(grid) != len(pred):
            raise ValueError(f"YOLOX grid has {len(grid)} cells but the output has {len(pred)} rows; "
                             "check input_size/strides or set decoded: true")
        pred[:, :2] = (pred[:, :2] + grid) * stride
        pred[:, 2:4] = np.exp(pred[:, 2:4]) * stride
    return _best_class(_cxcywh_to_xyxy(pred[:, :4]), pred[:, 5:5 + nc] * pred[:, 4:5])


def post_yolo(named: dict[str, np.ndarray], outputs: list[np.ndarray], cfg: dict[str, Any]) -> np.ndarray:
    pred = np.asarray(outputs[0][0], dtype=np.float64)
    nc = int(cfg["num_classes"])
    if cfg.get("objectness"):
        return _best_class(_cxcywh_to_xyxy(pred[:, :4]), pred[:, 5:5 + nc] * pred[:, 4:5])
    if pred.shape[0] < pred.shape[1]:  # (4 + nc + extra, N) -> (N, 4 + nc + extra)
        pred = pred.T
    return _best_class(_cxcywh_to_xyxy(pred[:, :4]), pred[:, 4:4 + nc])


def post_detr(named: dict[str, np.ndarray], outputs: list[np.ndarray], cfg: dict[str, Any]) -> np.ndarray:
    try:
        labels, boxes, scores = named["labels"][0], named["boxes"][0], named["scores"][0]
    except KeyError as e:
        raise ValueError(f"detr postprocess expects outputs named labels/boxes/scores, got {sorted(named)}") from e
    return np.concatenate([boxes.astype(np.float64), scores[:, None], labels[:, None].astype(np.float64)], 1)


POSTPROCESS: dict[str, Postprocess] = {"yolox": post_yolox, "yolo": post_yolo, "detr": post_detr}

#: Known output formats without a decoder yet: name -> what is missing.
NOT_IMPLEMENTED: dict[str, str] = {
    "scrfd": "anchor decode per stride (8/16/32, 2 anchors), see insightface "
             "python-package/insightface/model_zoo/scrfd.py",
    "retinaface": "prior-box decode with variances [0.1, 0.2], see biubug6/Pytorch_Retinaface utils/box_utils.py",
    "blazeface": "896 SSD anchors (short-range model); easier through MediaPipe via the command adapter",
    "yunet": "easiest through cv2.FaceDetectorYN via the command adapter, or port "
             "opencv_zoo models/face_detection_yunet/yunet.py",
    "rtmdet_ins": "mmdeploy export with dets/labels/masks outputs; masks need the export's own layout",
}


def nms(dets: np.ndarray, iou: float) -> np.ndarray:
    """Per-class greedy NMS on an (N, 6) array."""
    keep_all = []
    for c in np.unique(dets[:, 5]):
        d = dets[dets[:, 5] == c]
        d = d[np.argsort(-d[:, 4])]
        while len(d):
            keep_all.append(d[0])
            if len(d) == 1:
                break
            xx1 = np.maximum(d[0, 0], d[1:, 0])
            yy1 = np.maximum(d[0, 1], d[1:, 1])
            xx2 = np.minimum(d[0, 2], d[1:, 2])
            yy2 = np.minimum(d[0, 3], d[1:, 3])
            inter = np.clip(xx2 - xx1, 0, None) * np.clip(yy2 - yy1, 0, None)
            area = lambda b: (b[..., 2] - b[..., 0]) * (b[..., 3] - b[..., 1])  # noqa: E731
            ious = inter / (area(d[0]) + area(d[1:]) - inter + 1e-9)
            d = d[1:][ious < iou]
    return np.array(keep_all).reshape(-1, 6)


class OnnxDetector(Adapter):
    name = "onnx_detector"

    def load(self, config: dict[str, Any]) -> None:
        self.config = {"resize": "letterbox", "pad_value": 114, "scale": 255.0, "min_score": 0.05,
                       "nms_iou": 0.45, **config}
        for key in ("path", "input_size", "postprocess"):
            if not self.config.get(key):
                raise ValueError(f"{self.id}: onnx_detector needs `{key}` in config")
        post = self.config["postprocess"]
        if post in NOT_IMPLEMENTED:
            raise NotImplementedError(f"{self.id}: onnx_detector postprocess {post!r} is not written yet: "
                                      f"{NOT_IMPLEMENTED[post]}")
        if post not in POSTPROCESS:
            raise ValueError(f"{self.id}: unknown postprocess {post!r}; known: {sorted(POSTPROCESS)}")
        self.post = POSTPROCESS[post]
        path = resolve_model_path(self.config["path"])
        if path is None or not path.exists():
            raise FileNotFoundError(f"{self.id}: model file not found: {path}")
        self.session = make_session(str(path), self.config)
        self.input_names = [i.name for i in self.session.get_inputs()]
        self.output_names = [o.name for o in self.session.get_outputs()]
        names = self.config.get("class_names") or {}
        self.class_names = {i: str(n) for i, n in enumerate(names)} if isinstance(names, list) else \
            {int(k): str(v) for k, v in names.items()}

    def predict(self, inputs: dict[str, Any]) -> dict[str, Any]:
        x, geo = preprocess(inputs["image"], self.config)
        feed: dict[str, np.ndarray] = {self.input_names[0]: x}
        if "orig_target_sizes" in self.input_names:
            w, h = as_size(self.config["input_size"])
            feed["orig_target_sizes"] = np.array([[w, h]], dtype=np.int64)
        outputs = self.session.run(None, feed)
        dets = self.post(dict(zip(self.output_names, outputs)), outputs, self.config)
        dets = dets[dets[:, 4] >= float(self.config["min_score"])]
        if self.config.get("nms_iou") is not None and len(dets):
            dets = nms(dets, float(self.config["nms_iou"]))
        return {"boxes": [self._box(d, geo) for d in dets]}

    def _box(self, d: np.ndarray, geo: Geometry) -> dict[str, Any]:
        cid = int(d[5])
        return {"box": geo.to_original(d[:4]), "score": float(d[4]), "label": self.class_names.get(cid, str(cid))}

    def close(self) -> None:
        self.session = None
