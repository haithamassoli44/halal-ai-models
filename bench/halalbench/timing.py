"""Wall-clock timing: warmup runs, repeated runs, p50/p95, and real-time factor for audio.

Model load time is not included. Each item is run `repeats` times and its median is kept; the summary is over items.
"""
from __future__ import annotations

import statistics
import time
from typing import Any, Callable


def warmup(fn: Callable[[], Any], n: int) -> None:
    for _ in range(max(0, n)):
        fn()


def measure(fn: Callable[[], Any], repeats: int = 1) -> tuple[Any, float]:
    """Run `fn` `repeats` times. Returns (last result, median seconds)."""
    result: Any = None
    samples: list[float] = []
    for _ in range(max(1, repeats)):
        t0 = time.perf_counter()
        result = fn()
        samples.append(time.perf_counter() - t0)
    return result, statistics.median(samples)


def percentile(values: list[float], q: float) -> float | None:
    """Linear-interpolated percentile, q in [0, 100]."""
    if not values:
        return None
    s = sorted(values)
    k = (len(s) - 1) * q / 100.0
    lo, hi = int(k), min(int(k) + 1, len(s) - 1)
    return s[lo] + (s[hi] - s[lo]) * (k - lo)


def summarize(seconds: list[float], media_seconds: list[float] | None = None) -> dict[str, float | int | None]:
    """p50/p95/mean seconds per item; for audio also the real-time factor (processing time / audio length).

    RTF below 1 is faster than real time. `rtf_total` is sum(time) / sum(audio length)."""
    out: dict[str, float | int | None] = {
        "n": len(seconds),
        "p50_s": percentile(seconds, 50),
        "p95_s": percentile(seconds, 95),
        "mean_s": statistics.fmean(seconds) if seconds else None,
    }
    if media_seconds and len(media_seconds) == len(seconds):
        rtf = [t / d for t, d in zip(seconds, media_seconds) if d > 0]
        out["rtf_p50"] = percentile(rtf, 50)
        out["rtf_p95"] = percentile(rtf, 95)
        total = sum(media_seconds)
        out["rtf_total"] = sum(seconds) / total if total > 0 else None
    return out
