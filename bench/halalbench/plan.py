"""Plan files (bench/plans/*.yaml) and dataset manifests (JSONL).

A plan names one task, one dataset manifest, the metrics to report, and a list of models:

    name: music-removal             # defaults to the file name
    category: music-removal         # a category id from data/categories.yaml
    task: separation                # see halalbench.tasks.TASKS
    dataset:
      manifest: data/music-removal/dnr-eval.jsonl   # relative to bench/
    metrics: [sdr, si_sdr, music_leakage]
    timing: {warmup: 1, repeats: 1}
    options: {}                     # task options, documented in each task module
    models:
      - id: htdemucs                # must match data/models/<category>/<id>.yaml
        adapter: demucs_torch       # see halalbench.adapters.registry
        config: {model: htdemucs, keep: [vocals]}

A manifest is a JSONL file: one JSON object per line, each with a unique "id". File paths inside an item are
relative to the manifest's own folder. The fields each task expects are documented in its module docstring.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from . import BENCH_ROOT


class PlanError(ValueError):
    pass


@dataclass
class ModelEntry:
    id: str
    adapter: str
    config: dict[str, Any] = field(default_factory=dict)
    note: str | None = None


@dataclass
class Plan:
    name: str
    path: Path
    category: str
    task: str
    manifest: Path
    metrics: list[str]
    timing: dict[str, int]
    options: dict[str, Any]
    models: list[ModelEntry]


def load_plan(path: str | Path) -> Plan:
    path = Path(path)
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise PlanError(f"{path}: not a mapping")
    for key in ("task", "dataset", "models"):
        if key not in raw:
            raise PlanError(f"{path}: missing `{key}`")
    manifest = (raw["dataset"] or {}).get("manifest")
    if not manifest:
        raise PlanError(f"{path}: dataset.manifest is required")
    models = []
    for m in raw["models"] or []:
        if not m.get("id") or not m.get("adapter"):
            raise PlanError(f"{path}: every model needs `id` and `adapter`")
        models.append(ModelEntry(id=m["id"], adapter=m["adapter"], config=m.get("config") or {}, note=m.get("note")))
    timing = {"warmup": 1, "repeats": 1}
    timing.update(raw.get("timing") or {})
    return Plan(
        name=raw.get("name") or path.stem,
        path=path,
        category=raw.get("category") or path.stem,
        task=raw["task"],
        manifest=(BENCH_ROOT / manifest).resolve(),
        metrics=list(raw.get("metrics") or []),
        timing={k: int(v) for k, v in timing.items()},
        options=raw.get("options") or {},
        models=models,
    )


def list_plans(plans_dir: Path | None = None) -> list[Path]:
    return sorted((plans_dir or BENCH_ROOT / "plans").glob("*.yaml"))


def read_manifest(path: Path) -> list[dict[str, Any]]:
    """Read a JSONL manifest. Blank lines are skipped; every item needs a unique `id`."""
    items: list[dict[str, Any]] = []
    seen: set[str] = set()
    with path.open(encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            item = json.loads(line)
            if "id" not in item:
                raise PlanError(f"{path}:{n}: item without `id`")
            if item["id"] in seen:
                raise PlanError(f"{path}:{n}: duplicate id {item['id']!r}")
            seen.add(item["id"])
            items.append(item)
    return items


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def resolve_model_path(value: str | None) -> Path | None:
    """Model files in adapter configs are relative to bench/ (normally bench/work/models/, gitignored)."""
    if not value:
        return None
    p = Path(value).expanduser()
    return p if p.is_absolute() else (BENCH_ROOT / p).resolve()
