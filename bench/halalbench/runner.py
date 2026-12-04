"""Run every model of a plan over the plan's manifest and write one result file per model."""
from __future__ import annotations

import datetime as dt
import sys
import traceback
from pathlib import Path
from typing import Any

from . import BENCH_ROOT, __version__
from .adapters.registry import get_adapter_class
from .device import collect_device_info
from .plan import ModelEntry, Plan, read_manifest, sha256_file
from .results import SCHEMA, git_info, result_path, write_result
from .tasks import get_task_class
from .timing import measure, summarize, warmup


def log(msg: str) -> None:
    print(msg, file=sys.stderr, flush=True)


def run_model(plan: Plan, entry: ModelEntry, items: list[dict[str, Any]], device_label: str,
              device: dict[str, Any], save_items: bool) -> dict[str, Any]:
    task = get_task_class(plan.task)(plan.options, plan.metrics, entry.config)
    adapter = get_adapter_class(entry.adapter)(entry.id)
    base = plan.manifest.parent
    started = dt.datetime.now(dt.timezone.utc)
    adapter.load(entry.config)
    rows: list[dict[str, Any]] = []
    errors: list[dict[str, str]] = []
    seconds: list[float] = []
    media: list[float] = []
    timing_source = "wall"
    try:
        for n, item in enumerate(items, 1):
            try:
                inputs = task.load_inputs(item, base)
                if n == 1:
                    warmup(lambda: adapter.predict(inputs), plan.timing["warmup"])
                outputs, elapsed = measure(lambda: adapter.predict(inputs), plan.timing["repeats"])
                if isinstance(outputs, dict) and "elapsed_s" in outputs:
                    elapsed, timing_source = float(outputs["elapsed_s"]), "reported"
                row = task.score(item, inputs, outputs, base)
            except NotImplementedError:
                raise
            except Exception as e:  # one bad item should not lose the whole run
                errors.append({"id": str(item.get("id")), "error": f"{type(e).__name__}: {e}"})
                log(f"  ! {item.get('id')}: {type(e).__name__}: {e}")
                continue
            row["time_s"] = elapsed
            rows.append(row)
            seconds.append(elapsed)
            m = task.media_seconds(inputs)
            if m is not None:
                media.append(m)
            if n % 25 == 0 or n == len(items):
                log(f"  {n}/{len(items)}")
    finally:
        adapter.close()

    if not rows:
        raise RuntimeError(f"{entry.id}: no item succeeded ({len(errors)} errors); first: "
                           f"{errors[0]['error'] if errors else 'no items'}")
    timing = summarize(seconds, media if len(media) == len(seconds) else None)
    timing.update({"warmup": plan.timing["warmup"], "repeats": plan.timing["repeats"], "source": timing_source})
    return {
        "schema": SCHEMA,
        "plan": plan.name,
        "category": plan.category,
        "task": plan.task,
        "model": {"id": entry.id, **adapter.describe()},
        "device_label": device_label,
        "device": device,
        "harness": {"name": "halalbench", "version": __version__, "git": git_info()},
        "dataset": {"manifest": str(plan.manifest.relative_to(BENCH_ROOT)) if plan.manifest.is_relative_to(BENCH_ROOT)
                    else str(plan.manifest), "sha256": sha256_file(plan.manifest), "items": len(items),
                    "scored": len(rows), "errors": len(errors)},
        "options": plan.options,
        "started_at": started.isoformat(timespec="seconds"),
        "finished_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "metrics": task.aggregate(rows),
        "timing": timing,
        "errors": errors,
        "items": rows if save_items else None,
    }


def run_plan(plan: Plan, model_ids: list[str] | None, device_label: str, limit: int | None,
             out_dir: Path, save_items: bool = True) -> int:
    """Returns the number of models that failed or were skipped."""
    if not plan.manifest.exists():
        log(f"dataset manifest not found: {plan.manifest}\nBuild it first (bench/datasets.md).")
        return len(plan.models)
    items = read_manifest(plan.manifest)
    if limit:
        items = items[:limit]
    entries = [m for m in plan.models if not model_ids or m.id in model_ids]
    if model_ids and not entries:
        log(f"no model in {plan.path} matches {model_ids}")
        return 1
    device = collect_device_info()
    failed = 0
    for entry in entries:
        log(f"{plan.name} / {entry.id} ({entry.adapter}) on {len(items)} items")
        try:
            payload = run_model(plan, entry, items, device_label, device, save_items)
        except NotImplementedError as e:
            log(f"  skipped: {e}")
            failed += 1
            continue
        except Exception as e:
            log(f"  failed: {type(e).__name__}: {e}")
            log(traceback.format_exc(limit=3))
            failed += 1
            continue
        path = write_result(result_path(out_dir, plan.name, entry.id, device_label, dt.date.today()), payload)
        log(f"  wrote {path}")
    return failed
