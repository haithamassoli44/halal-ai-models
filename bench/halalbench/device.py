"""Describe the machine a run happened on. Every probe is optional; a missing value is None, never a guess."""
from __future__ import annotations

import importlib.util
import os
import platform
import subprocess
import sys
from typing import Any


def _run(cmd: list[str]) -> str | None:
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=5, check=True).stdout.strip()
        return out or None
    except (OSError, subprocess.SubprocessError):
        return None


def _cpu_name() -> str | None:
    system = platform.system()
    if system == "Darwin":
        return _run(["sysctl", "-n", "machdep.cpu.brand_string"])
    if system == "Linux":
        try:
            with open("/proc/cpuinfo", encoding="utf-8") as f:
                for line in f:
                    if line.lower().startswith(("model name", "hardware", "processor\t: arm")):
                        return line.split(":", 1)[1].strip()
        except OSError:
            pass
    return platform.processor() or None


def _ram_gb() -> float | None:
    system = platform.system()
    if system == "Darwin":
        v = _run(["sysctl", "-n", "hw.memsize"])
        return round(int(v) / 2**30, 1) if v and v.isdigit() else None
    if system == "Linux":
        try:
            with open("/proc/meminfo", encoding="utf-8") as f:
                for line in f:
                    if line.startswith("MemTotal:"):
                        return round(int(line.split()[1]) / 2**20, 1)
        except OSError:
            pass
    try:
        return round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 2**30, 1)
    except (ValueError, OSError, AttributeError):
        return None


def _has(module: str) -> bool:
    return importlib.util.find_spec(module) is not None


def _torch_info() -> dict[str, Any] | None:
    if not _has("torch"):
        return None
    import torch  # optional, heavy: only imported when the device is described

    info: dict[str, Any] = {"version": torch.__version__, "threads": torch.get_num_threads()}
    if torch.cuda.is_available():
        info["cuda"] = [torch.cuda.get_device_name(i) for i in range(torch.cuda.device_count())]
        info["cuda_version"] = torch.version.cuda
    mps = getattr(torch.backends, "mps", None)
    info["mps"] = bool(mps and mps.is_available())
    return info


def _onnxruntime_info() -> dict[str, Any] | None:
    if not _has("onnxruntime"):
        return None
    import onnxruntime as ort

    return {"version": ort.__version__, "providers": ort.get_available_providers()}


def collect_device_info() -> dict[str, Any]:
    return {
        "os": f"{platform.system()} {platform.release()}",
        "os_version": platform.version(),
        "machine": platform.machine(),
        "cpu": _cpu_name(),
        "cpu_count": os.cpu_count(),
        "ram_gb": _ram_gb(),
        "python": sys.version.split()[0],
        "torch": _torch_info(),
        "onnxruntime": _onnxruntime_info(),
        "load_avg_1m": os.getloadavg()[0] if hasattr(os, "getloadavg") else None,
    }
