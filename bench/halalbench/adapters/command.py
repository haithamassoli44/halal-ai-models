"""Run an external program once per item and read what it writes. For tools with their own CLI
(audio-separator / UVR models, spleeter, Open-Unmix, demucs.cpp, ina-speech-segmenter) and for phone or browser
harnesses that process a file and write results to a folder.

Config:
    command: ["audio-separator", "{input}", "--output_dir", "{output_dir}"]   # list (preferred) or string
    shell: false            # true runs a string through the shell; only for commands you wrote yourself
    work_dir: null          # default bench/work/command/<model id>; each item gets <work_dir>/<item id>/
    timeout_s: 3600
    env: {}                 # extra environment variables
    outputs:                # how to read the results, one of the types below
      type: stems
      ...

Placeholders in `command`: {input} (absolute input file), {output_dir}, {item_id}, {sample_rate}, {bench}
(the bench/ folder), {model_id}.

Output types:
- `stems` (separation): `speech: "*(Vocals)*.wav"` and optionally `music: ["*drums*.wav", "*bass*.wav"]`.
  Globs are searched recursively in the item folder; a list is summed. Each glob must match exactly one file.
- `segments_csv` (audio_segmentation, voice classification): `file: "*.csv"`, `delimiter: "\\t"`,
  `columns: {label: labels, start: start, end: stop}`. The file needs a header row.
- `json`: `file: "*.json"`; the file must hold the task's output dict as-is, e.g. {"scores": {...}},
  {"label": "woman"}, {"boxes": [...]}, {"segments": [...]}. An optional "elapsed_s" in it is used as the
  item's time instead of the wall time of the process (for on-device timing from a phone or browser harness).
- `mask_png`: `file: "*.png"`; non-zero pixels = person (segmentation).

Timing note: wall time includes process start-up and model loading on every item. For fair speed numbers have
the tool report `elapsed_s` (json output), or treat these timings as an upper bound.

If `command` is missing or null the model is skipped with NotImplementedError: a wrapper script still has to be
written (see bench/README.md, "Adding a model").
"""
from __future__ import annotations

import csv
import os
import shlex
import shutil
import subprocess
from pathlib import Path
from typing import Any

import numpy as np

from .. import BENCH_ROOT
from .base import Adapter


class CommandAdapter(Adapter):
    name = "command"

    def load(self, config: dict[str, Any]) -> None:
        self.config = {"shell": False, "timeout_s": 3600, "env": {}, **config}
        if not self.config.get("command"):
            raise NotImplementedError(f"{self.id}: no `command` configured yet. {self.config.get('todo', '')}".strip())
        if not (self.config.get("outputs") or {}).get("type"):
            raise ValueError(f"{self.id}: command adapter needs `outputs.type`")
        default_dir = BENCH_ROOT / "work" / "command" / self.id
        self.work_dir = Path(self.config.get("work_dir") or default_dir).resolve()
        self.work_dir.mkdir(parents=True, exist_ok=True)

    def _item_dir(self, item_id: str) -> Path:
        safe = "".join(c if c.isalnum() or c in "-_." else "_" for c in str(item_id))
        d = self.work_dir / safe
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True)
        return d

    def predict(self, inputs: dict[str, Any]) -> dict[str, Any]:
        out_dir = self._item_dir(inputs["item_id"])
        values = {"input": inputs["path"], "output_dir": str(out_dir), "item_id": inputs["item_id"],
                  "sample_rate": inputs.get("sample_rate", ""), "bench": str(BENCH_ROOT), "model_id": self.id}
        cmd = self.config["command"]
        if isinstance(cmd, str):
            cmd = cmd.format(**values) if self.config["shell"] else [a.format(**values) for a in shlex.split(cmd)]
        else:
            cmd = [str(a).format(**values) for a in cmd]
        env = {**os.environ, **{k: str(v) for k, v in self.config["env"].items()}}
        proc = subprocess.run(cmd, shell=bool(self.config["shell"]), capture_output=True, text=True, env=env,
                              timeout=float(self.config["timeout_s"]))
        if proc.returncode != 0:
            raise RuntimeError(f"{self.id}: command exited {proc.returncode}: {proc.stderr.strip()[-2000:]}")
        return self._read(out_dir, inputs)

    # ---------------------------------------------------------------- readers

    @staticmethod
    def _one(out_dir: Path, pattern: str) -> Path:
        found = sorted(out_dir.rglob(pattern))
        if len(found) != 1:
            raise FileNotFoundError(f"expected one file matching {pattern!r} in {out_dir}, found {len(found)}")
        return found[0]

    def _read(self, out_dir: Path, inputs: dict[str, Any]) -> dict[str, Any]:
        spec = self.config["outputs"]
        kind = spec["type"]
        if kind == "stems":
            out: dict[str, Any] = {}
            for key in ("speech", "music"):
                if key in spec:
                    out[key], out["sample_rate"] = self._read_stems(out_dir, spec[key])
            return out
        if kind == "segments_csv":
            return {"segments": self._read_segments(self._one(out_dir, spec.get("file", "*.csv")), spec)}
        if kind == "json":
            import json

            return json.loads(self._one(out_dir, spec.get("file", "*.json")).read_text(encoding="utf-8"))
        if kind == "mask_png":
            from PIL import Image

            with Image.open(self._one(out_dir, spec.get("file", "*.png"))) as im:
                return {"mask": np.asarray(im.convert("L")) > 0}
        raise ValueError(f"{self.id}: unknown outputs.type {kind!r}")

    def _read_stems(self, out_dir: Path, patterns: str | list[str]) -> tuple[np.ndarray, int]:
        import soundfile as sf

        total, rate = None, None
        for pattern in [patterns] if isinstance(patterns, str) else patterns:
            data, sr = sf.read(str(self._one(out_dir, pattern)), always_2d=True, dtype="float32")
            if rate is not None and sr != rate:
                raise ValueError(f"{self.id}: stems have different sample rates")
            rate = sr
            data = data.T
            if total is None:
                total = data
            else:
                n = min(total.shape[-1], data.shape[-1])
                total = total[:, :n] + data[:, :n]
        assert total is not None and rate is not None
        return total, int(rate)

    @staticmethod
    def _read_segments(path: Path, spec: dict[str, Any]) -> list[dict[str, Any]]:
        cols = {"label": "label", "start": "start", "end": "end", **(spec.get("columns") or {})}
        delimiter = spec.get("delimiter", ",")
        with path.open(encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f, delimiter=delimiter))
        return [{"start": float(r[cols["start"]]), "end": float(r[cols["end"]]), "label": r[cols["label"]]}
                for r in rows]
