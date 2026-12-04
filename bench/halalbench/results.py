"""Writing and reading result JSON files. The schema is described in bench/results/README.md."""
from __future__ import annotations

import datetime as dt
import json
import re
import subprocess
from pathlib import Path
from typing import Any

import numpy as np

from . import BENCH_ROOT

SCHEMA = "halalbench-result/1"


def slug(text: str) -> str:
    s = re.sub(r"[^a-z0-9.]+", "-", text.lower()).strip("-")
    return s or "unlabelled"


def git_info() -> dict[str, Any]:
    def git(*args: str) -> str | None:
        try:
            return subprocess.run(["git", "-C", str(BENCH_ROOT), *args], capture_output=True, text=True,
                                  timeout=5, check=True).stdout.strip()
        except (OSError, subprocess.SubprocessError):
            return None

    status = git("status", "--porcelain", "--", ".")
    return {"commit": git("rev-parse", "HEAD"), "dirty": bool(status) if status is not None else None}


def result_path(out_dir: Path, plan: str, model_id: str, device_label: str, date: dt.date) -> Path:
    """results/<plan>/<model>__<device-label>__<YYYY-MM-DD>.json; a second run on the same day gets -2, -3, ..."""
    folder = out_dir / plan
    stem = f"{model_id}__{slug(device_label)}__{date.isoformat()}"
    path = folder / f"{stem}.json"
    n = 2
    while path.exists():
        path = folder / f"{stem}-{n}.json"
        n += 1
    return path


def _default(o: Any) -> Any:
    if isinstance(o, np.generic):
        return o.item()
    if isinstance(o, np.ndarray):
        return o.tolist()
    if isinstance(o, Path):
        return str(o)
    raise TypeError(f"not JSON serialisable: {type(o).__name__}")


def write_result(path: Path, payload: dict[str, Any]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False, default=_default) + "\n", encoding="utf-8")
    return path


def read_results(folder: Path) -> list[dict[str, Any]]:
    out = []
    for p in sorted(folder.rglob("*.json")):
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if isinstance(data, dict) and data.get("schema") == SCHEMA:
            data["_path"] = str(p)
            out.append(data)
    return out
