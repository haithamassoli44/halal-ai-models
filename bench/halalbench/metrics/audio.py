"""Audio metrics. Signals are numpy arrays shaped (channels, samples) or (samples,).

- `sdr`: global SDR in dB, 10*log10(|ref|^2 / |ref - est|^2) over the whole item (the "uSDR" of MDX/SDX challenges,
  not museval's chunk-median BSS SDR, so numbers are not directly comparable with MUSDB18 papers; see docs/glossary.md).
- `si_sdr`: scale-invariant SDR (Le Roux et al., 2019).
- `music_leakage`: how much of the speech estimate is music, in dB (lower is better).
- `segment_prf`: frame-level precision / recall / F1 for one label, from interval lists.
"""
from __future__ import annotations

from typing import Any, Iterable, Mapping, Sequence

import numpy as np

EPS = 1e-10


def _as_2d(x: np.ndarray) -> np.ndarray:
    x = np.asarray(x, dtype=np.float64)
    return x[None, :] if x.ndim == 1 else x


def align(*signals: np.ndarray) -> list[np.ndarray]:
    """Trim to the shortest length. If channel counts differ, every signal is averaged to mono."""
    sig = [_as_2d(s) for s in signals]
    n = min(s.shape[-1] for s in sig)
    sig = [s[:, :n] for s in sig]
    if len({s.shape[0] for s in sig}) > 1:
        sig = [s.mean(axis=0, keepdims=True) for s in sig]
    return sig


def sdr(estimate: np.ndarray, reference: np.ndarray) -> float:
    est, ref = align(estimate, reference)
    num = np.sum(ref**2)
    den = np.sum((ref - est) ** 2)
    return float(10 * np.log10((num + EPS) / (den + EPS)))


def si_sdr(estimate: np.ndarray, reference: np.ndarray) -> float:
    est, ref = align(estimate, reference)
    est = (est - est.mean(axis=-1, keepdims=True)).ravel()
    ref = (ref - ref.mean(axis=-1, keepdims=True)).ravel()
    alpha = np.dot(est, ref) / (np.dot(ref, ref) + EPS)
    target = alpha * ref
    noise = est - target
    return float(10 * np.log10((np.dot(target, target) + EPS) / (np.dot(noise, noise) + EPS)))


def music_leakage(estimate: np.ndarray, speech_ref: np.ndarray, music_ref: np.ndarray) -> float:
    """Project the speech estimate onto the span of the true speech and true music (least squares),
    then return 10*log10(energy of the music part / energy of the speech part).

    -30 dB means the music left in the estimate is 30 dB below the speech; 0 dB means equal energy.
    Lower is better. If the estimate contains no speech at all the value is large and positive."""
    est, sp, mu = align(estimate, speech_ref, music_ref)
    e, s, m = est.ravel(), sp.ravel(), mu.ravel()
    gram = np.array([[s @ s, s @ m], [m @ s, m @ m]]) + EPS * np.eye(2)
    a, b = np.linalg.solve(gram, np.array([s @ e, m @ e]))
    speech_part = a * s
    music_part = b * m
    return float(10 * np.log10((music_part @ music_part + EPS) / (speech_part @ speech_part + EPS)))


# ---------------------------------------------------------------- segments

Interval = tuple[float, float, str]


def normalize_intervals(segments: Iterable[Any]) -> list[Interval]:
    """Accept dicts {start, end, label} or tuples (start, end, label)."""
    out: list[Interval] = []
    for s in segments:
        if isinstance(s, Mapping):
            out.append((float(s["start"]), float(s["end"]), str(s["label"])))
        else:
            start, end, label = s
            out.append((float(start), float(end), str(label)))
    return out


def intervals_to_frames(intervals: Sequence[Interval], label: str, duration: float, hop: float = 0.01) -> np.ndarray:
    """Boolean frame vector: True where any interval with `label` covers the frame centre."""
    n = int(np.ceil(duration / hop))
    centres = (np.arange(n) + 0.5) * hop
    frames = np.zeros(n, dtype=bool)
    for start, end, lab in intervals:
        if lab == label:
            frames |= (centres >= start) & (centres < end)
    return frames


def segment_counts(ref: Sequence[Interval], est: Sequence[Interval], label: str, duration: float,
                   hop: float = 0.01) -> dict[str, int]:
    """Frame counts (tp, fp, fn) for one label. Sum them over items, then call `prf`."""
    r = intervals_to_frames(ref, label, duration, hop)
    e = intervals_to_frames(est, label, duration, hop)
    return {"tp": int(np.sum(r & e)), "fp": int(np.sum(~r & e)), "fn": int(np.sum(r & ~e))}


def prf(tp: int, fp: int, fn: int) -> dict[str, float | None]:
    p = tp / (tp + fp) if tp + fp else None
    r = tp / (tp + fn) if tp + fn else None
    f1 = 2 * p * r / (p + r) if p is not None and r is not None and (p + r) > 0 else None
    return {"precision": p, "recall": r, "f1": f1}


def segment_prf(ref: Sequence[Interval], est: Sequence[Interval], label: str, duration: float,
                hop: float = 0.01) -> dict[str, float | None]:
    c = segment_counts(ref, est, label, duration, hop)
    return prf(c["tp"], c["fp"], c["fn"])
