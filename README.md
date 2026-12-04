<h1 align="center">Halal AI Models</h1>

<p align="center">
  A comparison of open AI models for Muslim-friendly media: <b>removing music</b>, telling <b>women from men</b>,
  <b>blurring faces and bodies</b>, and covering <b>immodest scenes</b>.<br>
  Sorted by the device you have: phone, browser, computer or GPU.
</p>

<p align="center">
  <b>English</b> · <a href="README.ar.md">العربية</a> ·
  <a href="https://haithamassoli44.github.io/halal-ai-models/">Interactive table</a>
</p>

---

## Why this exists

Several free apps now filter video for Muslims: they strip the music and cover people. Each one had to search, test and
reject dozens of models to get there, and that knowledge was scattered across issue threads and benchmark notes.
This repo puts it in one place, so the next person can **pick a model in minutes** and see **what it costs on their
device**.

It is non-commercial and does not rule on what is permissible. It is for people who have already decided what they
want to filter and need the right tool.

## Pick in 30 seconds

Our current recommendation per task and device. Click a name for the details. Picks marked *Candidate* on the
category page are educated guesses that we have not benchmarked yet.

<!-- BEGIN GENERATED: picks -->
| Category | <img src="site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> Phone | <img src="site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> Browser | <img src="site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> Desktop CPU | <img src="site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> GPU / Apple silicon | <img src="site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> Server GPU |
|---|---|---|---|---|---|
| <img src="site/icons/music.svg" width="16" height="16" alt="Music removal" title="Music removal"> Music removal | [HT-Demucs v4](categories/01-music-removal/README.md#htdemucs), [Spleeter 2-stem (also 4- and 5-stem)](categories/01-music-removal/README.md#spleeter-2stems) | [Spleeter 2-stem (also 4- and 5-stem)](categories/01-music-removal/README.md#spleeter-2stems) | [HT-Demucs v4](categories/01-music-removal/README.md#htdemucs) | [HT-Demucs v4](categories/01-music-removal/README.md#htdemucs), [Mel-Band RoFormer (Kim vocals)](categories/01-music-removal/README.md#mel-band-roformer-kim) | [Bandit v2 (DnR v3, multilingual)](categories/01-music-removal/README.md#bandit-v2), [Mel-Band RoFormer (Kim vocals)](categories/01-music-removal/README.md#mel-band-roformer-kim) |
| <img src="site/icons/audio-waveform.svg" width="16" height="16" alt="Music detection" title="Music detection"> Music detection | [CED-Tiny](categories/02-music-detection/README.md#ced-tiny), [YAMNet](categories/02-music-detection/README.md#yamnet) | [CED-Tiny](categories/02-music-detection/README.md#ced-tiny), [YAMNet](categories/02-music-detection/README.md#yamnet) | [EfficientAT mn10](categories/02-music-detection/README.md#efficientat-mn10), [PANNs CNN14](categories/02-music-detection/README.md#panns-cnn14) | [CED-Base](categories/02-music-detection/README.md#ced-base) | [CED-Base](categories/02-music-detection/README.md#ced-base), [Whisper-AT](categories/02-music-detection/README.md#whisper-at) |
| <img src="site/icons/users.svg" width="16" height="16" alt="Gender recognition (image)" title="Gender recognition (image)"> Gender recognition (image) | [InsightFace genderage (buffalo_l)](categories/03-gender-recognition/README.md#insightface-genderage), [PaddleClas PULC person_attribute (PP-LCNet)](categories/03-gender-recognition/README.md#pulc-person-attribute) | [Sitr MobileNetV3-Large 128 (distilled face gender)](categories/03-gender-recognition/README.md#sitr-mnv3l-128) | [PaddleClas PULC person_attribute (PP-LCNet)](categories/03-gender-recognition/README.md#pulc-person-attribute), [Sitr MobileNetV3-Large 128 (distilled face gender)](categories/03-gender-recognition/README.md#sitr-mnv3l-128) | [FairFace gender ViT-B/16 (dima806)](categories/03-gender-recognition/README.md#fairface-vit-dima806), [SigLIP2 zero-shot on body crops (base-patch16-256)](categories/03-gender-recognition/README.md#siglip2-zero-shot) | [MiVOLO v2 (face + body)](categories/03-gender-recognition/README.md#mivolo-v2), [SigLIP2 zero-shot on body crops (base-patch16-256)](categories/03-gender-recognition/README.md#siglip2-zero-shot) |
| <img src="site/icons/scan-face.svg" width="16" height="16" alt="Face detection (for face blurring)" title="Face detection (for face blurring)"> Face detection (for face blurring) | [Apple Vision face detection](categories/04-face-detection/README.md#apple-vision-face) <img src="site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)">, [Google ML Kit Face Detection](categories/04-face-detection/README.md#mlkit-face) <img src="site/icons/android.svg" width="16" height="16" alt="Android" title="Android"><img src="site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> | [YuNet 2023mar (OpenCV Zoo)](categories/04-face-detection/README.md#yunet) | [YuNet 2023mar (OpenCV Zoo)](categories/04-face-detection/README.md#yunet) | [Apple Vision face detection](categories/04-face-detection/README.md#apple-vision-face) <img src="site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)">, [SCRFD-10G (InsightFace det_10g)](categories/04-face-detection/README.md#scrfd-10g) | [SCRFD-10G (InsightFace det_10g)](categories/04-face-detection/README.md#scrfd-10g) |
| <img src="site/icons/person-standing.svg" width="16" height="16" alt="Person detection & segmentation (for body blurring)" title="Person detection & segmentation (for body blurring)"> Person detection & segmentation (for body blurring) | [YOLO11n-seg (Ultralytics)](categories/05-person-segmentation/README.md#yolo11n-seg), [YOLOX-Nano](categories/05-person-segmentation/README.md#yolox-nano) | [YOLOX-Nano](categories/05-person-segmentation/README.md#yolox-nano) | [YOLOX-S](categories/05-person-segmentation/README.md#yolox-s) | [D-FINE-S](categories/05-person-segmentation/README.md#d-fine-s), [YOLOX-S](categories/05-person-segmentation/README.md#yolox-s) | [Faster R-CNN ResNet-50 FPN v2 (torchvision)](categories/05-person-segmentation/README.md#faster-rcnn-r50-fpn-v2), [SAM 3 / SAM 3.1](categories/05-person-segmentation/README.md#sam3) |
| <img src="site/icons/crosshair.svg" width="16" height="16" alt="Tracking (keep covers stable in video)" title="Tracking (keep covers stable in video)"> Tracking (keep covers stable in video) | [ByteTrack](categories/06-tracking/README.md#bytetrack) | [ByteTrack](categories/06-tracking/README.md#bytetrack) | [ByteTrack](categories/06-tracking/README.md#bytetrack), [roboflow/trackers (SORT, ByteTrack, OC-SORT, C-BIoU, BoT-SORT, McByte)](categories/06-tracking/README.md#roboflow-trackers) | [roboflow/trackers (SORT, ByteTrack, OC-SORT, C-BIoU, BoT-SORT, McByte)](categories/06-tracking/README.md#roboflow-trackers), [SAM 2.1 video propagation](categories/06-tracking/README.md#sam2-video-predictor) | [roboflow/trackers (SORT, ByteTrack, OC-SORT, C-BIoU, BoT-SORT, McByte)](categories/06-tracking/README.md#roboflow-trackers), [SAM 2.1 video propagation](categories/06-tracking/README.md#sam2-video-predictor) |
| <img src="site/icons/eye-off.svg" width="16" height="16" alt="Immodest / NSFW scene detection" title="Immodest / NSFW scene detection"> Immodest / NSFW scene detection | [GantMan nsfw_model MobileNetV2 1.4-224](categories/07-nsfw/README.md#gantman-mobilenetv2) | [GantMan nsfw_model MobileNetV2 1.4-224](categories/07-nsfw/README.md#gantman-mobilenetv2), [NSFWJS](categories/07-nsfw/README.md#nsfwjs) | [GantMan nsfw_model MobileNetV2 1.4-224](categories/07-nsfw/README.md#gantman-mobilenetv2) | [Freepik nsfw_image_detector (EVA02-B)](categories/07-nsfw/README.md#freepik-nsfw-eva02) | [Freepik nsfw_image_detector (EVA02-B)](categories/07-nsfw/README.md#freepik-nsfw-eva02), [ShieldGemma 2 (4B)](categories/07-nsfw/README.md#shieldgemma-2) |
| <img src="site/icons/mic.svg" width="16" height="16" alt="Voice gender" title="Voice gender"> Voice gender | [ECAPA-TDNN voice gender classifier (JaesungHuh)](categories/08-voice-gender/README.md#ecapa-voice-gender) | [ECAPA-TDNN voice gender classifier (JaesungHuh)](categories/08-voice-gender/README.md#ecapa-voice-gender) | [Speaker Gender (EmpirioLabs, XLS-R 300M)](categories/08-voice-gender/README.md#empiriolabs-speaker-gender), [inaSpeechSegmenter (speech / music / noise + female / male)](categories/08-voice-gender/README.md#ina-speech-segmenter-gender) | [Speaker Gender (EmpirioLabs, XLS-R 300M)](categories/08-voice-gender/README.md#empiriolabs-speaker-gender) | [Speaker Gender (EmpirioLabs, XLS-R 300M)](categories/08-voice-gender/README.md#empiriolabs-speaker-gender) |
<!-- END GENERATED: picks -->

Not sure which column you are in? See [device tiers](docs/device-tiers.md). For a step-by-step guide, read
[how to choose](docs/choosing.md).

Building for one platform? <img src="site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> Apple, <img src="site/icons/android.svg" width="16" height="16" alt="Android" title="Android"> Android, <img src="site/icons/compass.svg" width="16" height="16" alt="Browser built-in" title="Browser built-in"> the browser and <img src="site/icons/windows.svg" width="16" height="16" alt="Windows" title="Windows"> Windows already ship some of these models, so
there is nothing to download: see [built-in models by platform](docs/built-in.md).

## Categories

How many models each category lists, and how many run **well** on each kind of device
(<img src="site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> phone · <img src="site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> browser · <img src="site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> desktop CPU · <img src="site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> GPU / Apple silicon · <img src="site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> server GPU).

<!-- BEGIN GENERATED: overview -->
| Category | Models | <img src="site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> | <img src="site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> | <img src="site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> | <img src="site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> | <img src="site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> |
|---|---|---|---|---|---|---|
| <img src="site/icons/music.svg" width="16" height="16" alt="Music removal" title="Music removal"> [Music removal](categories/01-music-removal/README.md) | 43 | 5 | 5 | 15 | 37 | 39 |
| <img src="site/icons/audio-waveform.svg" width="16" height="16" alt="Music detection" title="Music detection"> [Music detection](categories/02-music-detection/README.md) | 31 | 6 | 6 | 18 | 30 | 29 |
| <img src="site/icons/users.svg" width="16" height="16" alt="Gender recognition (image)" title="Gender recognition (image)"> [Gender recognition (image)](categories/03-gender-recognition/README.md) | 52 | 11 | 11 | 18 | 42 | 45 |
| <img src="site/icons/scan-face.svg" width="16" height="16" alt="Face detection (for face blurring)" title="Face detection (for face blurring)"> [Face detection (for face blurring)](categories/04-face-detection/README.md) | 37 | 21 | 14 | 22 | 30 | 28 |
| <img src="site/icons/person-standing.svg" width="16" height="16" alt="Person detection & segmentation (for body blurring)" title="Person detection & segmentation (for body blurring)"> [Person detection & segmentation (for body blurring)](categories/05-person-segmentation/README.md) | 59 | 24 | 18 | 26 | 50 | 47 |
| <img src="site/icons/crosshair.svg" width="16" height="16" alt="Tracking (keep covers stable in video)" title="Tracking (keep covers stable in video)"> [Tracking (keep covers stable in video)](categories/06-tracking/README.md) | 16 | 7 | 5 | 8 | 14 | 13 |
| <img src="site/icons/eye-off.svg" width="16" height="16" alt="Immodest / NSFW scene detection" title="Immodest / NSFW scene detection"> [Immodest / NSFW scene detection](categories/07-nsfw/README.md) | 40 | 5 | 6 | 18 | 29 | 31 |
| <img src="site/icons/mic.svg" width="16" height="16" alt="Voice gender" title="Voice gender"> [Voice gender](categories/08-voice-gender/README.md) | 14 | 3 | 3 | 11 | 13 | 13 |
| **Total** | **292** | | | | | |
<!-- END GENERATED: overview -->

## How the pieces fit together

A typical "halal video" filter chains several of these models. The links under the diagram go to each category.

```mermaid
flowchart LR
  subgraph Audio
    A[Audio track] --> D{Music detection<br>gate}
    D -- music --> S[Music removal<br>keep vocals / dialogue]
    D -- no music --> K[Keep as is]
    S --> V{Voice gender<br>optional}
    K --> V
  end
  subgraph Video
    F[Frames] --> N{NSFW gate}
    N -- unsafe --> W[Cover whole frame]
    N -- safe --> P[Face / person detection]
    P --> T[Tracking]
    T --> G[Gender recognition<br>vote per track]
    G --> C[Blur / cover<br>face, box or outline]
  end
```

- <img src="site/icons/music.svg" width="16" height="16" alt="Music removal" title="Music removal"> [Music removal](categories/01-music-removal/README.md) · <img src="site/icons/audio-waveform.svg" width="16" height="16" alt="Music detection" title="Music detection"> [Music detection](categories/02-music-detection/README.md) · <img src="site/icons/mic.svg" width="16" height="16" alt="Voice gender" title="Voice gender"> [Voice gender](categories/08-voice-gender/README.md)
- <img src="site/icons/eye-off.svg" width="16" height="16" alt="Immodest / NSFW scene detection" title="Immodest / NSFW scene detection"> [NSFW scenes](categories/07-nsfw/README.md) · <img src="site/icons/scan-face.svg" width="16" height="16" alt="Face detection (for face blurring)" title="Face detection (for face blurring)"> [Face detection](categories/04-face-detection/README.md) · <img src="site/icons/person-standing.svg" width="16" height="16" alt="Person detection & segmentation (for body blurring)" title="Person detection & segmentation (for body blurring)"> [Person detection & segmentation](categories/05-person-segmentation/README.md) · <img src="site/icons/crosshair.svg" width="16" height="16" alt="Tracking (keep covers stable in video)" title="Tracking (keep covers stable in video)"> [Tracking](categories/06-tracking/README.md) · <img src="site/icons/users.svg" width="16" height="16" alt="Gender recognition (image)" title="Gender recognition (image)"> [Gender recognition](categories/03-gender-recognition/README.md)

## How much to trust the numbers

- **<img src="site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped** and **<img src="site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured** models were run by one of the sibling projects listed below, on the device named
  next to each number.
- **<img src="site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate** models have only their authors' numbers, on their own datasets. Those numbers are not comparable
  across models.
- We have **not** run our own like-for-like comparison yet. The plan and the harness are ready:
  [test queue](docs/test-queue.md) · [benchmark harness](bench/README.md) · [evaluation data](bench/datasets.md).

Every number in the tables links to its source.

## What's in the repo

```
categories/   one folder per task: README (English) and README.ar.md (Arabic), with comparison tables
data/models/  one YAML file per model: the single source of truth for every table
docs/         how to choose, device tiers, built-in models per platform, licences, glossary, the test queue
bench/        benchmark harness (ready, not yet run), test plans and evaluation datasets
site/         the interactive table (GitHub Pages)
scripts/      build.py: validates data/ and regenerates all tables
```

## Where the measured numbers come from

These open-source projects shipped or benchmarked models listed here. Their benchmark notes are the source for every
<img src="site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> and <img src="site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> entry.

| Project | What it does | Platforms |
|---|---|---|
| [Naqi](https://github.com/haithamassoli/NaqiHalalVideoFilter) | Removes music and covers faces or bodies in video files | Android, iPhone, iPad, Mac, Windows, web |
| [Sitr](https://github.com/haithamassoli/Sitr) | Covers women, men or everyone on the screen in real time, and removes music in the browser | macOS, browser extension |
| [Mubah](https://github.com/haithamassoli/mubah) | Makes a permissible copy of a video: music removed, women covered full-body | macOS |
| [Musicless](https://github.com/ieasybooks/musicless) | Removes background music from YouTube in the browser. Its earlier version, *nomusic*, used a local macOS backend. | Browser extension (desktop and Android), formerly macOS backend |

## Contributing

Suggest a model, correct a number, or send a measurement from your device: see [CONTRIBUTING.md](CONTRIBUTING.md).
Every table is generated from `data/models/`, so a change is usually one YAML file plus `python scripts/build.py`.

## Licence

Code (scripts, bench, site): [MIT](LICENSE). Documentation and data: [CC BY 4.0](LICENSE-DOCS.md).
The models themselves are not included and keep their own licences: read [docs/licenses.md](docs/licenses.md).
