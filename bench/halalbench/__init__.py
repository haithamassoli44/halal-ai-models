"""halalbench: a small benchmark harness for the halal-ai-models catalogue.

Run from the repository root with `PYTHONPATH=bench python3 -m halalbench --help`,
or from inside `bench/` with `python3 -m halalbench --help`.
"""
from __future__ import annotations

from pathlib import Path

__version__ = "0.1.0"

#: The `bench/` directory. Dataset manifests and model files in plans are resolved against it.
BENCH_ROOT = Path(__file__).resolve().parent.parent
