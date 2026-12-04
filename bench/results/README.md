# Result files

One JSON file per run of one model on one device:
`results/<plan>/<model-id>__<device-label>__<YYYY-MM-DD>.json` (a second run on the same day gets `-2`, `-3`, ...).
Written by `python -m halalbench run`; read by `python -m halalbench report`. Commit them: they are the `source` of
every number we copy into `data/models/*.yaml`. Use `--no-items` if the per-item rows make a file too large.

```jsonc
{
  "schema": "halalbench-result/1",
  "plan": "music-removal",              // plan file name
  "category": "music-removal",          // data/categories.yaml id
  "task": "separation",
  "model": {
    "id": "htdemucs",                   // data/models/<category>/<id>.yaml
    "adapter": "demucs_torch",
    "config": { "model": "htdemucs", "keep": ["vocals"], "device": "auto", "...": "..." }
  },
  "device_label": "M2 MacBook Air, CPU", // what the person running it typed
  "device": {                           // collected automatically; null when unknown
    "os": "Darwin 24.1.0", "os_version": "...", "machine": "arm64", "cpu": "Apple M2", "cpu_count": 8,
    "ram_gb": 16.0, "python": "3.12.7", "load_avg_1m": 1.2,
    "torch": { "version": "2.5.1", "threads": 8, "mps": true },        // null if torch is not installed
    "onnxruntime": { "version": "1.20.1", "providers": ["CPUExecutionProvider"] }
  },
  "harness": { "name": "halalbench", "version": "0.1.0", "git": { "commit": "abc123...", "dirty": false } },
  "dataset": {
    "manifest": "data/music-removal/dnr-v3-eval.jsonl",  // relative to bench/
    "sha256": "…",                      // of the manifest file: results are comparable only with the same hash
    "items": 120, "scored": 119, "errors": 1
  },
  "options": { "sample_rate": 44100 },  // the plan's task options
  "started_at": "2026-12-10T09:12:03+00:00",
  "finished_at": "2026-12-10T10:01:44+00:00",
  "metrics": {                          // task-specific; scalars first, nested detail after
    "sdr_mean": 7.91, "sdr_median": 8.40, "music_leakage_mean": -21.3, "...": "..."
  },
  "timing": {                           // seconds per item, model load excluded
    "n": 119, "p50_s": 14.2, "p95_s": 31.0, "mean_s": 16.1,
    "rtf_p50": 0.081, "rtf_p95": 0.090, "rtf_total": 0.083,   // audio tasks only
    "warmup": 0, "repeats": 1,
    "source": "wall"                    // "reported" when an external harness supplied elapsed_s
  },
  "errors": [ { "id": "dnr-0077", "error": "ValueError: ..." } ],
  "items": [ { "id": "dnr-0001", "tags": [], "sdr": 8.1, "time_s": 13.9, "...": "..." } ]   // or null
}
```

Metric keys per task are documented at the top of each `halalbench/tasks/*.py`. Lower is better for
`music_leakage_*`, `woman_as_man`, `man_as_woman`, `false_cover_rate`, `over_cover`, `id_switches`, `unknown_rate`
and all timings; higher is better for the rest.
