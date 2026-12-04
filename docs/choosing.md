<p align="center"><b>English</b> · <a href="choosing.ar.md">العربية</a></p>

# How to choose

Four questions decide almost everything. Answer them in order, then use one of the recipes below as a starting point.

## 1. Live or offline?

- **Live** (a screen, a video call, a video that is playing now): every frame or audio window has a deadline. Only
  small models fit. Add a tracker so the detector can skip frames.
- **Offline** (clean a file, then watch it): a model can be several times slower than real time and still be useful.
  Bigger, better models fit even on a phone.

## 2. Which device?

Find your column in [device tiers](device-tiers.md). If you ship to several devices, choose for the weakest one, or
plan a different model per platform (Naqi does: ML Kit on Android, Apple Vision on Apple, YuNet on Windows and the web).

Start with what the platform already ships, if anything fits: it costs no download. See
[built-in models by platform](built-in.md).

## 3. How strict?

For covering people, a **missed person is worse than an extra cover**. That changes the choice:

- Cover **bodies**, not just faces, when strictness matters. Face detectors miss niqab, back views and far-away people.
- Judge gender **once per tracked person** (a vote over several frames), not per frame.
- Treat **unknown as covered** in strict mode.
- Look at the directional error (women shown as men), not overall accuracy.

For audio: every vocal separator **keeps singing**. If singing must go too, you need a dialogue separator or a
singing detector, and both are still immature. See [music removal](../categories/01-music-removal/README.md).

## 4. Can you accept the licence?

- Shipping an app, even a free one? Avoid **AGPL** (Ultralytics YOLO, NudeNet v3) unless your app is AGPL too, and read
  **non-commercial** weights (InsightFace, MiVOLO, the htdemucs weights) carefully.
- Personal use or research? Most of the catalogue is open to you.

Details: [licences](licenses.md).

## Recipes

These are starting points assembled from the current picks. Each links to its category for alternatives.

### A. A phone app that cleans video files (offline)

| Job | Start with | Why |
|---|---|---|
| Music gate | [YAMNet](../categories/02-music-detection/README.md#yamnet) | 4 MB, about 3.6 ms per window on a Galaxy S23, shipped in Naqi. It scores Qur'an recitation as music: tune the classes. |
| Music removal | [HT-Demucs](../categories/01-music-removal/README.md#htdemucs) for quality, [Spleeter 2-stem](../categories/01-music-removal/README.md#spleeter-2stems) for speed | Both shipped in Naqi. HT-Demucs runs at close to real time on a Galaxy S23, so use it on files, not live; its weights are research-only. |
| Faces | [ML Kit](../categories/04-face-detection/README.md#mlkit-face) on Android, [Apple Vision](../categories/04-face-detection/README.md#apple-vision-face) on iOS | Built in, free, fast. |
| Bodies | [YOLOX-Nano](../categories/05-person-segmentation/README.md#yolox-nano) (Apache) or [YOLO11n-seg](../categories/05-person-segmentation/README.md#yolo11n-seg) (AGPL, outlines) | |
| Tracking | [ByteTrack](../categories/06-tracking/README.md#bytetrack) | Cheap, permissive. |
| Gender | [InsightFace genderage](../categories/03-gender-recognition/README.md#insightface-genderage) (faces, non-commercial weights) or [PULC person attribute](../categories/03-gender-recognition/README.md#pulc-person-attribute) (bodies, untested) | |
| Scene gate | [GantMan MobileNetV2](../categories/07-nsfw/README.md#gantman-mobilenetv2) | Shipped in Naqi. Has a "sexy" class for a stricter line; its false-cover rate is unmeasured. |

### B. A browser extension (live, in the page)

| Job | Start with | Why |
|---|---|---|
| Music removal | [Spleeter 2-stem](../categories/01-music-removal/README.md#spleeter-2stems) in WASM | Shipped in Musicless, runs in Android browsers too. Weak on quiet music under speech. |
| Faces | [YuNet](../categories/04-face-detection/README.md#yunet) | 0.2 MB, MIT, shipped in Sitr's extension. |
| Bodies | [YOLOX-Nano](../categories/05-person-segmentation/README.md#yolox-nano) | 24–27 ms per frame on the CPU in Sitr's extension. |
| Gender | [Sitr MobileNetV3-Large 128](../categories/03-gender-recognition/README.md#sitr-mnv3l-128) | 18 ms per face on one browser thread. |
| Scene gate | [NSFWJS](../categories/07-nsfw/README.md#nsfwjs) or [GantMan](../categories/07-nsfw/README.md#gantman-mobilenetv2) | NSFWJS is a ready JavaScript wrapper for GantMan's models, including the "sexy" class. |

### C. A desktop app that filters the screen (live)

| Job | Start with | Why |
|---|---|---|
| Bodies | [YOLOX-S](../categories/05-person-segmentation/README.md#yolox-s) | Apache, 85 % recall on Sitr's COCO set, about 15 ms on an M3's Neural Engine. |
| Gender | [FairFace ViT (dima806)](../categories/03-gender-recognition/README.md#fairface-vit-dima806) on Apple silicon, [Sitr MobileNetV3](../categories/03-gender-recognition/README.md#sitr-mnv3l-128) on a plain CPU | |
| Tracking | [ByteTrack](../categories/06-tracking/README.md#bytetrack) | |

### D. Best quality, offline, on a GPU or server

| Job | Start with | Why |
|---|---|---|
| Music removal | [Mel-Band RoFormer (Kim)](../categories/01-music-removal/README.md#mel-band-roformer-kim) | Among the best downloadable vocal models on MVSEP; too big for phones. |
| Music detection | [CED-Base](../categories/02-music-detection/README.md#ced-base) | |
| Bodies | [D-FINE-S](../categories/05-person-segmentation/README.md#d-fine-s), or [SAM 3](../categories/05-person-segmentation/README.md#sam3) to find and track every person with one text prompt | |
| Gender | [MiVOLO v2](../categories/03-gender-recognition/README.md#mivolo-v2) (face + body, works without a face) | Non-commercial weights. |
| Scene gate | [Freepik EVA02](../categories/07-nsfw/README.md#freepik-nsfw-eva02) | Has graded levels, so you can choose a stricter line. |

### E. Muting or flagging women's voices

Start with [ECAPA voice gender](../categories/08-voice-gender/README.md#ecapa-voice-gender) on phones and in the browser,
and [inaSpeechSegmenter](../categories/08-voice-gender/README.md#ina-speech-segmenter-gender) on a computer to find who
speaks when. Children's voices are often classified as female. Test on your own language first.

## When nothing fits

- Look at the <img src="../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> entries for your device: many work offline even when they are too slow for live use.
- Check the [test queue](test-queue.md): the model you need may be listed and untested.
- [Open an issue](https://github.com/haithamassoli44/halal-ai-models/issues/new/choose) to suggest a model.
