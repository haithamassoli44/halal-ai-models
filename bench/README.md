<p align="center"><b>English</b> · <a href="README.ar.md">العربية</a></p>

# Benchmark harness

`halalbench` runs models from this catalogue on our own evaluation sets and writes one JSON file per model and
device. Those files are the source for the `quality` and `speed` numbers marked as ours in `data/models/*.yaml`.

**Status:** skeleton. No dataset has been built and no model has been run yet. Several plan entries are marked
"not written yet" and are skipped until someone writes the missing piece.

```
bench/
  halalbench/          the package (Python 3.10+)
    cli.py             list / run / report
    tasks/             one module per task: manifest format, scoring
    adapters/          one module per runtime: demucs_torch, onnx_*, hf_pipeline, command
    metrics/           audio.py, vision.py (numpy only)
  plans/<category>.yaml   which models, which dataset, which metrics
  data/                datasets and manifests (gitignored, never committed)
  work/                model files and tool outputs (gitignored)
  results/<plan>/      result JSON files (committed)
  datasets.md          the evaluation sets we plan to build, with licences
```

## What it measures

| Category (plan) | Task | Quality metrics | Speed |
|---|---|---|---|
| Music removal (`music-removal`) | `separation` | SDR and SI-SDR of the kept speech, SDR improvement over the mix, music leakage (dB of music left in the speech output, lower is better) | real-time factor |
| Music detection (`music-detection`) | `audio_segmentation` | frame-level precision / recall / F1 for music and speech (10 ms frames) | real-time factor |
| Gender recognition (`gender-recognition`) | `classification` | accuracy, per-tag accuracy, woman shown as man, man covered as woman, unknown rate | ms per crop |
| Face detection (`face-detection`) | `detection` | recall, precision, F1 at IoU 0.5, recall per tag, ID switches on video | ms per frame |
| Person segmentation (`person-segmentation`) | `segmentation` | coverage (share of person pixels covered), over-cover, mask IoU, per-tag coverage, box recall / precision | ms per frame |
| NSFW (`nsfw`) | `classification` | covered rate (recall on unsafe), false-cover rate (safe images covered), accuracy | ms per image |
| Voice gender (`voice-gender`) | `classification` | accuracy, the two directional errors, per-tag (language) accuracy | real-time factor |

Tags used for per-tag numbers: `small`, `back`, `partial`, `crowd`, `hijab`, `niqab`, `profile`, `child`,
`low-light`, `cartoon` (and language codes for voice). For covering, recall matters more than precision: a missed
person is shown, an extra cover is only an inconvenience.

Tracking has no plan of its own. It is scored inside the face and person plans: give video frames as manifest items
with `sequence`, `frame` and per-box `track_id`, and the `detection` task reports `id_switches` when the adapter
returns track ids.

Notes on comparability: our SDR is a global per-item SDR (the MDX "uSDR"), not museval's chunk median, so it does
not match MUSDB18 papers. Results are comparable only when the dataset `sha256` in the result files is the same.

## Setup

```sh
python3 -m venv bench/.venv && . bench/.venv/bin/activate
pip install -r bench/requirements.txt
pip install onnxruntime            # plus whatever the adapters you run need: see requirements-optional.txt
```

## Running

From the repository root (or drop `PYTHONPATH=bench` and the `bench/` prefixes when inside `bench/`):

```sh
PYTHONPATH=bench python3 -m halalbench list -v
PYTHONPATH=bench python3 -m halalbench run bench/plans/face-detection.yaml \
    --model yolov8n-face --device-label "Ryzen 7 5800U, CPU" --limit 20     # smoke test on 20 items
PYTHONPATH=bench python3 -m halalbench run bench/plans/face-detection.yaml --device-label "Ryzen 7 5800U, CPU"
PYTHONPATH=bench python3 -m halalbench report bench/results/
```

- `--device-label` is free text that names the hardware and runtime, e.g. `Pixel 8, CPU 4 threads` or
  `RTX 3060 12 GB, CUDA`. OS, CPU, RAM, Python, torch / CUDA / MPS and ONNX Runtime providers are recorded too.
- Each item is run `timing.repeats` times and its median kept; the first item is also run `timing.warmup` times
  untimed. Model loading is never timed. Close other heavy programs; the 1-minute load average is recorded.
- A model whose adapter raises `NotImplementedError` (missing wrapper, missing decoder) is skipped with a message.
  Item errors are recorded in the result file and do not stop the run.

## Results

`run` writes `bench/results/<plan>/<model-id>__<device-label>__<date>.json`. The schema is in
[results/README.md](results/README.md). `report` prints one markdown table per plan.

To put a result into the catalogue, edit `data/models/<category>/<id>.yaml`:

```yaml
quality:
  - metric: speech SDR (global, mean)
    value: "8.1 dB"
    dataset: DnR v3 eval, 120 items (halalbench)
    source: bench/results/music-removal/htdemucs__m2-macbook-air-cpu__2026-12-10.json
speed:
  - device: "M2 MacBook Air, CPU (PyTorch 2.5)"
    value: "RTF 0.08"
    source: bench/results/music-removal/htdemucs__m2-macbook-air-cpu__2026-12-10.json
status: measured      # only if it was `candidate`; leave `shipped` and `rejected` as they are
```

Keep published numbers next to ours. Put ours first only when it should be the headline in the tables. Then run
`python3 scripts/build.py`.

## Adding a model

1. Add the model's YAML under `data/models/` first; the plan entry uses the same `id`.
2. Add an entry to the plan: `{id, adapter, config}`. Most models need only config:
   - `onnx_image_classifier`: input size, resize mode, scale / mean / std, layout, labels.
   - `onnx_detector`: the same, plus a `postprocess` (`yolox`, `yolo`, `detr`) and `class_names`.
   - `hf_pipeline`: a Hugging Face model id; pin `revision`.
   - `demucs_torch`: the pretrained name and the stems to keep.
   - `command`: any CLI. Placeholders `{input}`, `{output_dir}`, `{item_id}`, `{bench}`; outputs read as stems,
     a segments CSV, a JSON dict or a mask PNG. Use this for audio-separator, spleeter, demucs.cpp, MediaPipe
     scripts, and for phone or browser harnesses (they can report on-device time as `elapsed_s` in the JSON).
3. `label_map`, `score_threshold`, `threshold` and `box_rule` in a model's config are read by the task, not the
   adapter. `label_map` turns the model's labels into the plan's (`Female: woman`, `porn: unsafe`).
4. Put model files under `bench/work/models/` (gitignored); `path` in configs is relative to `bench/`.
5. A new runtime gets a new adapter: subclass `adapters/base.py:Adapter`, implement `load(config)`,
   `predict(inputs) -> outputs`, `close()`, register it in `adapters/registry.py`. Import heavy libraries inside the
   methods. The input and output dicts for each task are documented at the top of `tasks/<task>.py`. If a piece is
   missing, raise `NotImplementedError` with what is missing; do not return made-up outputs.

## Building a dataset manifest

A manifest is JSONL: one JSON object per line, each with a unique `id`, paths relative to the manifest file. The
exact fields per task are in the docstring of `tasks/<task>.py`. Example (detection):

```json
{"id": "coco-000000000785", "image": "coco/000000000785.jpg", "tags": ["low-light"], "license": "CC BY 2.0", "source": "http://...", "boxes": [{"box": [10, 20, 110, 300], "tags": ["small", "back"]}]}
```

Rules:

- Media files live under `bench/data/<category>/` and are never committed. No copyrighted video or audio clip goes
  into git. Commit only lists of sources (URL, author, licence, labels) and the script that builds the manifest.
- Boxes are `[x1, y1, x2, y2]` in pixels. Audio is prepared at the plan's `sample_rate` (the harness does not
  resample; adapters resample to their model's rate).
- Record `source` and `license` on every item. Labels come from the source (dataset labels, Commons category names),
  not from guessing.
- Freeze a manifest once results exist for it. A changed manifest has a new `sha256`, so old results no longer
  compare.

[datasets.md](datasets.md) lists the sets we plan to build and their licences.
