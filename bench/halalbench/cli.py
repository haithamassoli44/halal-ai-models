"""Command line: list, run, report.

    python3 -m halalbench list
    python3 -m halalbench run plans/music-removal.yaml --model htdemucs --device-label "M2 MacBook Air, CPU" --limit 5
    python3 -m halalbench report results/

`list` and `report` import no optional packages.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path
from typing import Any

from . import BENCH_ROOT, __version__


def cmd_list(args: argparse.Namespace) -> int:
    from .adapters.registry import list_adapters
    from .plan import PlanError, list_plans, load_plan

    print("Plans (bench/plans/):")
    for path in list_plans():
        try:
            plan = load_plan(path)
        except (PlanError, OSError, ValueError) as e:
            print(f"  {path.name:28} INVALID: {e}")
            continue
        state = "ready" if plan.manifest.exists() else "no manifest yet"
        rel = plan.manifest.relative_to(BENCH_ROOT) if plan.manifest.is_relative_to(BENCH_ROOT) else plan.manifest
        print(f"  {plan.name:24} task={plan.task:18} models={len(plan.models):<3} {rel} ({state})")
        if args.verbose:
            for m in plan.models:
                print(f"      - {m.id:28} {m.adapter}")
    print("\nAdapters:")
    for name, module, needs in list_adapters():
        print(f"  {name:24} {module:44} needs: {needs}")
    return 0


def cmd_run(args: argparse.Namespace) -> int:
    from .plan import load_plan
    from .runner import run_plan

    plan = load_plan(args.plan)
    label = args.device_label or "unlabelled"
    failed = run_plan(plan, args.model or None, label, args.limit, Path(args.out).resolve(),
                      save_items=not args.no_items)
    return 1 if failed else 0


def _fmt(v: Any) -> str:
    if v is None:
        return "—"
    if isinstance(v, bool):
        return str(v)
    if isinstance(v, int):
        return str(v)
    if isinstance(v, float):
        return f"{v:.0f}" if abs(v) >= 1000 else f"{v:.4g}"
    return str(v)


def cmd_report(args: argparse.Namespace) -> int:
    from .results import read_results

    results = read_results(Path(args.folder))
    if not results:
        print(f"No result files in {args.folder}.")
        return 0
    by_plan: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in results:
        by_plan[r["plan"]].append(r)
    for plan, rows in sorted(by_plan.items()):
        cols: list[str] = []
        for r in rows:
            for k, v in (r.get("metrics") or {}).items():
                if (v is None or isinstance(v, (int, float))) and k not in cols:
                    cols.append(k)
        audio = any("rtf_total" in (r.get("timing") or {}) for r in rows)
        head = ["Model", "Device", "Items", *cols, "p50 ms", "p95 ms"] + (["RTF"] if audio else []) + ["Dataset"]
        print(f"## {plan} ({rows[0].get('task')})\n")
        print("| " + " | ".join(head) + " |")
        print("|" + "---|" * len(head))
        for r in sorted(rows, key=lambda r: (r["model"]["id"], r.get("device_label", ""))):
            t = r.get("timing") or {}
            ms = lambda k: _fmt(t[k] * 1000) if t.get(k) is not None else "—"  # noqa: E731
            cells = [r["model"]["id"], r.get("device_label", ""), _fmt(r["dataset"].get("scored")),
                     *[_fmt((r.get("metrics") or {}).get(c)) for c in cols], ms("p50_s"), ms("p95_s")]
            if audio:
                cells.append(_fmt(t.get("rtf_total")))
            cells.append(str(r["dataset"].get("sha256", ""))[:8])
            print("| " + " | ".join(c.replace("|", "\\|") for c in cells) + " |")
        print()
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="halalbench", description="Benchmark harness for halal-ai-models.")
    p.add_argument("--version", action="version", version=f"halalbench {__version__}")
    sub = p.add_subparsers(dest="command", required=True)

    pl = sub.add_parser("list", help="list plans and adapters")
    pl.add_argument("-v", "--verbose", action="store_true", help="also list the models in each plan")
    pl.set_defaults(func=cmd_list)

    pr = sub.add_parser("run", help="run a plan (all models, or the ones given with --model)")
    pr.add_argument("plan", help="path to a plan YAML, e.g. bench/plans/face-detection.yaml")
    pr.add_argument("--model", action="append", metavar="ID", help="model id from the plan; repeatable")
    pr.add_argument("--device-label", metavar="TEXT",
                    help='short human description, e.g. "Pixel 8, CPU 4 threads" or "RTX 3060 12 GB"')
    pr.add_argument("--limit", type=int, metavar="N", help="only the first N manifest items (smoke test)")
    pr.add_argument("--out", default=str(BENCH_ROOT / "results"), help="results folder (default bench/results)")
    pr.add_argument("--no-items", action="store_true", help="leave per-item rows out of the result file")
    pr.set_defaults(func=cmd_run)

    pp = sub.add_parser("report", help="print a markdown table per plan from result JSON files")
    pp.add_argument("folder", nargs="?", default=str(BENCH_ROOT / "results"))
    pp.set_defaults(func=cmd_report)
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return int(args.func(args) or 0)
