# Model file format

Every model is one YAML file at `data/models/<category>/<id>.yaml`. The file name must equal `id`.
`python scripts/build.py` validates every file and regenerates the tables in the READMEs, `docs/test-queue*.md`
and `site/models.json`. Never edit text between `<!-- BEGIN GENERATED ... -->` and `<!-- END GENERATED ... -->` by hand.

Unknown values are left out (or written as `null`). Never guess a number: a missing value is better than a wrong one.

```yaml
id: htdemucs-ft                 # lowercase, digits, dashes; equals the file name
name: HT-Demucs v4 (fine-tuned)  # display name
category: music-removal          # one of data/categories.yaml
subtask: vocal-separation        # one of that category's subtasks
org: Meta AI                     # author or organisation
year: 2022

links:                           # any of: code, weights, paper, demo, onnx, tflite, coreml, web, docs
  code: https://github.com/facebookresearch/demucs
  weights: https://...

license:
  code: MIT                      # SPDX id where possible, or a short phrase
  weights: "research only"     # weights often differ from code: check separately
  class: non-commercial          # permissive | custom | copyleft | non-commercial | unclear | proprietary
  note: ""                       # optional, e.g. "trained on a non-commercial dataset"

size:
  params_m: 41                   # millions of parameters
  file_mb: 168                   # smallest practical download (say which in size.note)
  note: "fp32 checkpoint x4 (bag of 4 models)"

input: "44.1 kHz stereo, 7.8 s chunks"
formats: [pytorch, onnx]         # pytorch | onnx | tflite | coreml | tfjs | transformers-js | mediapipe |
                                 # openvino | ncnn | mnn | ggml | mlx | caffe | tensorflow | paddle | api | cpp

runs_on:                         # good = practical; ok = works with caveats (slow, needs conversion, big download);
  phone: ok                      # no = not practical; "?" = unknown
  browser: ok
  cpu: good
  gpu: good
  server: good

quality:                         # first entry is the headline shown in tables
  - metric: vocals SDR
    value: "8.9 dB"
    dataset: MUSDB18-HQ test
    source: https://...          # URL, or a repo path of a sibling project
speed:
  - device: "Pixel 8, CPU 4 threads"
    value: "0.6x real time"
    source: https://...

used_in:                         # projects that shipped or measured it, with a link
  - project: Naqi (Android)
    role: shipped                # shipped | measured | rejected
    link: https://github.com/haithamassoli/NaqiHalalVideoFilter

status: shipped                  # shipped | measured | candidate | rejected
test_priority: high              # high | medium | low: how soon we should benchmark it ourselves
pick: [cpu]                      # optional: tiers where this is our current recommendation in its category

summary:
  en: One or two sentences: what it is and when to choose it.
  ar: جملة أو جملتان: ما هو ومتى تختاره.
caveats:                         # optional
  en: "Keeps singing: a vocal separator cannot tell singing from speech."
  ar: "يُبقي الغناء: فاصل الأصوات لا يميّز الغناء من الكلام."
```

## Built-in platform APIs

Models that come with the operating system, Google Play services, a vendor SDK or the browser get an extra
`builtin` block right after `subtask`. They are listed per platform in [docs/built-in.md](../docs/built-in.md).

```yaml
builtin:
  platforms: [apple]             # apple | android | web | windows (several allowed)
  delivery: os                   # os = inside the OS (incl. Android AICore) | play-services = Google Play services
                                 # downloads it | sdk = the vendor SDK bundles it in your app | browser = inside the browser
  requires: "iOS 17+, macOS 14+" # minimum OS / hardware, short English string
```

## Device tiers

| Key | Icon | English | العربية |
| --- | --- | --- | --- |
| `phone` | <img src="../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> | Mid-range phone, on device (Android/iOS) | هاتف متوسط، على الجهاز نفسه |
| `browser` | <img src="../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> | Web page or extension (WASM / WebGPU) | صفحة ويب أو إضافة متصفح |
| `cpu` | <img src="../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> | Laptop or desktop CPU, no GPU | معالج حاسوب بلا بطاقة رسوميات |
| `gpu` | <img src="../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> | Consumer GPU or Apple silicon | بطاقة رسوميات منزلية أو Apple silicon |
| `server` | <img src="../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> | Data-centre GPU (more than 16 GB) | خادم بمعالج رسوميات كبير |

`status` describes what *we* know: `shipped` = used in a released app, `measured` = benchmarked in a sibling project
but not shipped, `rejected` = benchmarked and turned down (say why in `caveats`), `candidate` = not tested yet.
