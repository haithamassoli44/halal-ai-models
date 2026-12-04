<p align="center"><b>English</b> · <a href="test-queue.ar.md">العربية</a></p>

# Test queue

Every model in the catalogue, ordered by how soon we should benchmark it. We have not yet run a like-for-like
comparison of any of them: even 🟢 shipped and 🔵 measured models were only measured inside one project, on one device
and one dataset. This is the list to work through when we start testing.

**Priority** reflects how likely a model is to change a recommendation:

- **High**: a plausible new pick for some device, or a model already shipped that has never been compared like-for-like.
- **Medium**: worth knowing, unlikely to change a pick.
- **Low**: kept for completeness: too big, licence problems, or superseded.

How to test: [bench/README.md](../bench/README.md). What to test on: [bench/datasets.md](../bench/datasets.md).
To change a priority, edit `test_priority` in the model's YAML file and run `python scripts/build.py`.

<!-- BEGIN GENERATED: queue -->
### Priority: High (63)

| Category | Model | Status | 📱 | 🌐 | 💻 | 🎮 | ☁️ | Licence |
|---|---|---|---|---|---|---|---|---|
| 🎵 Music removal | [HT-Demucs v4](../categories/01-music-removal/README.md#htdemucs) | 🟢 Shipped | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT / research only (maintainer statement) ⛔ |
| 🎵 Music removal | [SCNet (small / base)](../categories/01-music-removal/README.md#scnet) | 🔵 Measured | 🟡 | ❔ | ✅ | ✅ | ✅ | MIT / none stated ❓ |
| 🎵 Music removal | [UVR MDX-Net 3_9662 (and 9482, 1_9703, 2_9682)](../categories/01-music-removal/README.md#uvr-mdx-net-3-9662) | 🔵 Measured | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT (UVR GUI) / none stated ❓ |
| 🎵 Music removal | [UVR MDX-Net Voc_FT](../categories/01-music-removal/README.md#uvr-mdx-net-voc-ft) | 🔴 Rejected | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT (UVR GUI) / none stated ❓ |
| 🎵 Music removal | [BS-RoFormer viperx 1297 (and 1296)](../categories/01-music-removal/README.md#bs-roformer-viperx-1297) | 🔵 Measured | ❌ | ❌ | ❌ | ✅ | ✅ | MIT (lucidrains BS-RoFormer, ZFTurbo MSST) / none stated ❓ |
| 🎵 Music removal | [Mel-Band RoFormer (Kim vocals)](../categories/01-music-removal/README.md#mel-band-roformer-kim) | 🔵 Measured | ❌ | ❌ | ❌ | ✅ | ✅ | MIT (lucidrains / ZFTurbo implementations) / MIT (Hugging Face model card) |
| 🎵 Music removal | [Bandit v2 (DnR v3, multilingual)](../categories/01-music-removal/README.md#bandit-v2) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | Apache-2.0 / CC-BY-SA-4.0 ⚠️ |
| 🔎 Music detection | [YAMNet](../categories/02-music-detection/README.md#yamnet) | 🟢 Shipped | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🔎 Music detection | [CED-Tiny](../categories/02-music-detection/README.md#ced-tiny) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | GPL-3.0 / Apache-2.0 |
| 🔎 Music detection | [inaSpeechSegmenter](../categories/02-music-detection/README.md#ina-speech-segmenter) | 🔵 Measured | ❌ | ❌ | ✅ | ✅ | ✅ | MIT |
| 🔎 Music detection | [PANNs CNN14](../categories/02-music-detection/README.md#panns-cnn14) | 🔵 Measured | ❌ | ❌ | ✅ | ✅ | ✅ | MIT / CC-BY-4.0 |
| 🔎 Music detection | [EfficientAT mn04 / mn05](../categories/02-music-detection/README.md#efficientat-mn04) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT |
| 🔎 Music detection | [EfficientAT mn10](../categories/02-music-detection/README.md#efficientat-mn10) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT |
| 🔎 Music detection | [TVSM CRNN (speech and music activity)](../categories/02-music-detection/README.md#tvsm-crnn) | ⚪ Candidate | ❔ | ❔ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🔎 Music detection | [PretrainedSED frame_mn06 / frame_mn10](../categories/02-music-detection/README.md#pretrainedsed-mn06) | 🔴 Rejected | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT |
| 🔎 Music detection | [BEATs](../categories/02-music-detection/README.md#beats) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT / not stated ❓ |
| 🔎 Music detection | [CED-Base](../categories/02-music-detection/README.md#ced-base) | ⚪ Candidate | ❌ | 🟡 | 🟡 | ✅ | ✅ | GPL-3.0 / Apache-2.0 |
| 🔎 Music detection | [LAION CLAP](../categories/02-music-detection/README.md#laion-clap) | ⚪ Candidate | ❌ | 🟡 | 🟡 | ✅ | ✅ | CC0-1.0 / Apache-2.0 |
| 🚻 Gender recognition (image) | [InsightFace genderage (buffalo_l)](../categories/03-gender-recognition/README.md#insightface-genderage) | 🟢 Shipped | ✅ | ✅ | ✅ | ✅ | ✅ | MIT / Non-commercial research only ⛔ |
| 🚻 Gender recognition (image) | [Sitr MobileNetV3-Large 128 (distilled face gender)](../categories/03-gender-recognition/README.md#sitr-mnv3l-128) | 🟢 Shipped | ✅ | ✅ | ✅ | ✅ | ✅ | GPL-3.0 ⚠️ |
| 🚻 Gender recognition (image) | [PaddleClas PULC person_attribute (PP-LCNet)](../categories/03-gender-recognition/README.md#pulc-person-attribute) | ⚪ Candidate | ✅ | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🚻 Gender recognition (image) | [YOLO-Wholebody34 male/female classes (PINTO)](../categories/03-gender-recognition/README.md#yolo-wholebody34-gender) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | MIT |
| 🚻 Gender recognition (image) | [FairFace gender ViT-B/16 (dima806)](../categories/03-gender-recognition/README.md#fairface-vit-dima806) | 🟢 Shipped | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 Gender recognition (image) | [SigLIP2 zero-shot on body crops (base-patch16-256)](../categories/03-gender-recognition/README.md#siglip2-zero-shot) | 🟢 Shipped | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 Gender recognition (image) | [CLIP / OpenCLIP zero-shot (ViT-B/32, ViT-L/14)](../categories/03-gender-recognition/README.md#openclip-zero-shot) | ⚪ Candidate | 🟡 | 🟡 | 🟡 | ✅ | ✅ | MIT |
| 🚻 Gender recognition (image) | [Meta Perception Encoder (PE-Core) + linear probe](../categories/03-gender-recognition/README.md#pe-core-linear-probe) | ⚪ Candidate | ❔ | ❔ | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 Gender recognition (image) | [MiVOLO v2 (face + body)](../categories/03-gender-recognition/README.md#mivolo-v2) | 🔴 Rejected | ❌ | ❌ | 🟡 | 🟡 | ✅ | Apache-2.0 / CC BY-NC 4.0 ⛔ |
| 🙂 Face detection (for face blurring) | [Apple Vision face detection](../categories/04-face-detection/README.md#apple-vision-face) 🍎 | 🟢 Shipped | ✅ | ❌ | 🟡 | ✅ | ❌ | Apple OS API 🔒 |
| 🙂 Face detection (for face blurring) | [Google ML Kit Face Detection](../categories/04-face-detection/README.md#mlkit-face) 🤖🍎 | 🟢 Shipped | ✅ | ❌ | ❌ | ❌ | ❌ | Proprietary (Google APIs ToS) 🔒 |
| 🙂 Face detection (for face blurring) | [YuNet 2023mar (OpenCV Zoo)](../categories/04-face-detection/README.md#yunet) | 🟢 Shipped | ✅ | ✅ | ✅ | ✅ | ✅ | MIT |
| 🙂 Face detection (for face blurring) | [BlazeFace full-range (and sparse)](../categories/04-face-detection/README.md#blazeface-full-range) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🙂 Face detection (for face blurring) | [CenterFace](../categories/04-face-detection/README.md#centerface) | ⚪ Candidate | ✅ | 🟡 | ✅ | ✅ | ✅ | MIT |
| 🙂 Face detection (for face blurring) | [SCRFD-2.5G](../categories/04-face-detection/README.md#scrfd-2.5g) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | MIT / InsightFace non-commercial research only ⛔ |
| 🙂 Face detection (for face blurring) | [SCRFD-10G (InsightFace det_10g)](../categories/04-face-detection/README.md#scrfd-10g) | 🟢 Shipped | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT / InsightFace non-commercial research only ⛔ |
| 🧍 Person detection & segmentation (for body blurring) | [YOLO11n-seg (Ultralytics)](../categories/05-person-segmentation/README.md#yolo11n-seg) | 🟢 Shipped | ✅ | 🟡 | ✅ | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🧍 Person detection & segmentation (for body blurring) | [YOLOX-Nano](../categories/05-person-segmentation/README.md#yolox-nano) | 🟢 Shipped | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [D-FINE-N](../categories/05-person-segmentation/README.md#d-fine-n) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [PP-PicoDet XS / S / M / L](../categories/05-person-segmentation/README.md#pp-picodet) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [YOLO-Wholebody34 N / T / S / C / E (PINTO)](../categories/05-person-segmentation/README.md#yolo-wholebody34) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | MIT |
| 🧍 Person detection & segmentation (for body blurring) | [YOLOX-S](../categories/05-person-segmentation/README.md#yolox-s) | 🟢 Shipped | 🟡 | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [MediaPipe Selfie Multiclass 256](../categories/05-person-segmentation/README.md#mediapipe-selfie-multiclass) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [RTMDet-Ins tiny / s / m](../categories/05-person-segmentation/README.md#rtmdet-ins-s) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [D-FINE-S](../categories/05-person-segmentation/README.md#d-fine-s) | 🟢 Shipped | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [Faster R-CNN ResNet-50 FPN v2 (torchvision)](../categories/05-person-segmentation/README.md#faster-rcnn-r50-fpn-v2) | 🟢 Shipped | ❌ | ❌ | 🟡 | ✅ | ✅ | BSD-3-Clause |
| 🧍 Person detection & segmentation (for body blurring) | [RF-DETR Nano / Small / Medium / Large](../categories/05-person-segmentation/README.md#rf-detr) | ⚪ Candidate | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [RF-DETR-Seg Nano / Small / Medium / Large](../categories/05-person-segmentation/README.md#rf-detr-seg) | ⚪ Candidate | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [SAM 2.1 tiny (also small / base+ / large)](../categories/05-person-segmentation/README.md#sam2.1-tiny) | ⚪ Candidate | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🎯 Tracking (keep covers stable in video) | [ByteTrack](../categories/06-tracking/README.md#bytetrack) | 🟢 Shipped | ✅ | ✅ | ✅ | ✅ | ✅ | MIT |
| 🎯 Tracking (keep covers stable in video) | [roboflow/trackers (SORT, ByteTrack, OC-SORT, C-BIoU, BoT-SORT, McByte)](../categories/06-tracking/README.md#roboflow-trackers) | ⚪ Candidate | ❌ | ❌ | ✅ | ✅ | ✅ | Apache-2.0 / varies (optional Re-ID / SAM / Cutie for McByte) |
| 🎯 Tracking (keep covers stable in video) | [EdgeTAM](../categories/06-tracking/README.md#edgetam) | ⚪ Candidate | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🎯 Tracking (keep covers stable in video) | [SAM 2.1 video propagation](../categories/06-tracking/README.md#sam2-video-predictor) | ⚪ Candidate | ❌ | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚫 Immodest / NSFW scene detection | [GantMan nsfw_model MobileNetV2 1.4-224](../categories/07-nsfw/README.md#gantman-mobilenetv2) | 🟢 Shipped | ✅ | ✅ | ✅ | ✅ | ✅ | MIT |
| 🚫 Immodest / NSFW scene detection | [MobileNetV4-Conv-S NSFW (taufiqdp)](../categories/07-nsfw/README.md#mobilenetv4-s-nsfw) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🚫 Immodest / NSFW scene detection | [OwenElliott image-safety-classifier (SwiftFormer xs/s/m/l)](../categories/07-nsfw/README.md#owenelliott-image-safety-classifier) | 🔵 Measured | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT |
| 🚫 Immodest / NSFW scene detection | [Marqo nsfw-image-detection-384 (ViT-Tiny)](../categories/07-nsfw/README.md#marqo-nsfw-384) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🚫 Immodest / NSFW scene detection | [viddexa nsfw-detection-2 (nano / mini)](../categories/07-nsfw/README.md#viddexa-nsfw-detection-2) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🚫 Immodest / NSFW scene detection | [AdamCodd vit-base-nsfw-detector](../categories/07-nsfw/README.md#adamcodd-vit-nsfw) | ⚪ Candidate | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚫 Immodest / NSFW scene detection | [Freepik nsfw_image_detector (EVA02-B)](../categories/07-nsfw/README.md#freepik-nsfw-eva02) | ⚪ Candidate | ❌ | 🟡 | 🟡 | ✅ | ✅ | MIT |
| 🗣️ Voice gender | [CAM++ gender classifier with confidence gate (AswanthCManoj)](../categories/08-voice-gender/README.md#campplus-gender) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | none stated ❓ |
| 🗣️ Voice gender | [ECAPA-TDNN voice gender classifier (JaesungHuh)](../categories/08-voice-gender/README.md#ecapa-voice-gender) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | MIT |
| 🗣️ Voice gender | [Common-Voice-Gender-Detection (prithivMLmods, wav2vec2-base)](../categories/08-voice-gender/README.md#prithivmlmods-common-voice-gender) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🗣️ Voice gender | [inaSpeechSegmenter (speech / music / noise + female / male)](../categories/08-voice-gender/README.md#ina-speech-segmenter-gender) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT |
| 🗣️ Voice gender | [Speaker Gender (EmpirioLabs, XLS-R 300M)](../categories/08-voice-gender/README.md#empiriolabs-speaker-gender) | ⚪ Candidate | ❌ | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |

### Priority: Medium (96)

| Category | Model | Status | 📱 | 🌐 | 💻 | 🎮 | ☁️ | Licence |
|---|---|---|---|---|---|---|---|---|
| 🎵 Music removal | [Spleeter 2-stem (also 4- and 5-stem)](../categories/01-music-removal/README.md#spleeter-2stems) | 🟢 Shipped | ✅ | ✅ | ✅ | ✅ | ✅ | MIT / MIT (released with the MIT repo) |
| 🎵 Music removal | [Apple AUAudioMix (system audio unit)](../categories/01-music-removal/README.md#apple-auaudiomix) 🍎 | ⚪ Candidate | 🟡 | ❌ | 🟡 | 🟡 | ❌ | proprietary OS API / proprietary, built into the OS 🔒 |
| 🎵 Music removal | [DeepFilterNet 2 / 3](../categories/01-music-removal/README.md#deepfilternet) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | MIT OR Apache-2.0 |
| 🎵 Music removal | [Musicless website model (band-split GRU)](../categories/01-music-removal/README.md#musicless-website-model) | 🟢 Shipped | 🟡 | ✅ | ✅ | ✅ | ✅ | MIT (website) / not stated ❓ |
| 🎵 Music removal | [UVR MDX-Net Kim Vocal 2 (and Kim Vocal 1)](../categories/01-music-removal/README.md#uvr-mdx-net-kim-vocal-2) | 🔴 Rejected | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT (UVR GUI) / none stated ❓ |
| 🎵 Music removal | [DTTNet (vocals)](../categories/01-music-removal/README.md#dttnet) | 🔵 Measured | 🟡 | ❔ | 🟡 | ✅ | ✅ | Apache-2.0 / none stated ❓ |
| 🎵 Music removal | [BandIt Plus (DnR, ZFTurbo MSST)](../categories/01-music-removal/README.md#bandit-plus-dnr) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT / none stated ❓ |
| 🎵 Music removal | [becruily Mel-Band / BS-RoFormer models (vocals, deux, karaoke, 124-band duality)](../categories/01-music-removal/README.md#mel-roformer-becruily) | ⚪ Candidate | ❌ | ❌ | ❌ | ✅ | ✅ | MIT (ZFTurbo MSST) / none stated ❓ |
| 🎵 Music removal | [Kim Mel-Band RoFormer fine-tunes by unwa (FT, Big Beta, InstVoc Duality, BS HyperACE…)](../categories/01-music-removal/README.md#mel-roformer-unwa) | ⚪ Candidate | ❌ | ❌ | ❌ | ✅ | ✅ | MIT (ZFTurbo MSST) / none stated ❓ |
| 🎵 Music removal | [MDX23C-8KFFT-InstVoc HQ](../categories/01-music-removal/README.md#mdx23c) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT / none stated ❓ |
| 🎵 Music removal | [Mini-BS-RoFormer V2 (46.8M)](../categories/01-music-removal/README.md#mini-bs-roformer-v2) | ⚪ Candidate | ❌ | ❔ | 🟡 | ✅ | ✅ | CC-BY-NC-4.0 ⛔ |
| 🎵 Music removal | [MRX (Cocktail Fork)](../categories/01-music-removal/README.md#mrx-cocktail-fork) | ⚪ Candidate | ❔ | ❔ | 🟡 | ✅ | ✅ | MIT |
| 🎵 Music removal | [SCNet large / XL / XL IHF](../categories/01-music-removal/README.md#scnet-xl) | ⚪ Candidate | ❌ | ❔ | 🟡 | ✅ | ✅ | MIT / none stated ❓ |
| 🎵 Music removal | [HT-Demucs v4 fine-tuned (htdemucs_ft)](../categories/01-music-removal/README.md#htdemucs-ft) | 🔴 Rejected | ❌ | 🟡 | 🟡 | ✅ | ✅ | MIT / research only (maintainer statement) ⛔ |
| 🎵 Music removal | [SAM Audio (small / base / large)](../categories/01-music-removal/README.md#sam-audio) | ⚪ Candidate | ❌ | ❌ | ❌ | 🟡 | ✅ | SAM License / SAM License (gated) 📜 |
| 🔎 Music detection | [Apple SoundAnalysis built-in classifier](../categories/02-music-detection/README.md#apple-soundanalysis) 🍎 | ⚪ Candidate | ✅ | ❌ | 🟡 | ✅ | ❌ | Apple SDK terms 🔒 |
| 🔎 Music detection | [Silero VAD](../categories/02-music-detection/README.md#silero-vad) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | MIT |
| 🔎 Music detection | [CED-Mini / CED-Small](../categories/02-music-detection/README.md#ced-mini) | ⚪ Candidate | 🟡 | ✅ | ✅ | ✅ | ✅ | GPL-3.0 / Apache-2.0 |
| 🔎 Music detection | [inaVAMOS](../categories/02-music-detection/README.md#inavamos) | 🔴 Rejected | ❌ | ❌ | ✅ | ✅ | ✅ | Pantagruel Research-only License ⛔ |
| 🔎 Music detection | [AST (Audio Spectrogram Transformer)](../categories/02-music-detection/README.md#ast) | ⚪ Candidate | ❌ | 🟡 | 🟡 | ✅ | ✅ | BSD-3-Clause |
| 🔎 Music detection | [MTUCI MusicDetection (WavLM)](../categories/02-music-detection/README.md#mtuci-music-detection) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | CC-BY-NC-4.0 ⛔ |
| 🔎 Music detection | [Whisper-AT](../categories/02-music-detection/README.md#whisper-at) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | BSD-2-Clause |
| 🚻 Gender recognition (image) | [face-gender-lcnet-050 (kunkunlin1221)](../categories/03-gender-recognition/README.md#face-gender-lcnet-050) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🚻 Gender recognition (image) | [ML Kit GenAI Prompt API (Gemini Nano on AICore)](../categories/03-gender-recognition/README.md#mlkit-genai-prompt) 🤖 | ⚪ Candidate | 🟡 | ❌ | ❌ | ❌ | ❌ | ML Kit GenAI terms / Proprietary (Gemini Nano, not downloadable) 🔒 |
| 🚻 Gender recognition (image) | [MobileCLIP / MobileCLIP2 zero-shot (S0)](../categories/03-gender-recognition/README.md#mobileclip-zero-shot) | 🔴 Rejected | ✅ | ✅ | ✅ | ✅ | ✅ | Apple custom licence (repo LICENSE) / Apple AMLR (research use) ⛔ |
| 🚻 Gender recognition (image) | [Chrome Prompt API with image input (Gemini Nano)](../categories/03-gender-recognition/README.md#chrome-prompt-api) 🧭 | ⚪ Candidate | ❌ | 🟡 | 🟡 | 🟡 | ❌ | Browser API (W3C WebML CG draft) / Proprietary (Gemini Nano, not downloadable) 🔒 |
| 🚻 Gender recognition (image) | [face-api.js age_gender_model](../categories/03-gender-recognition/README.md#face-api-js-age-gender) | ⚪ Candidate | 🟡 | ✅ | ✅ | ✅ | ✅ | MIT / MIT (bundled) |
| 🚻 Gender recognition (image) | [Human (vladmandic) face description models](../categories/03-gender-recognition/README.md#human-js-gender) | 🔴 Rejected | 🟡 | ✅ | ✅ | ✅ | ✅ | MIT / inherited from each original model ❓ |
| 🚻 Gender recognition (image) | [FairFace ResNet-34 (official)](../categories/03-gender-recognition/README.md#fairface-resnet34) | 🔴 Rejected | 🟡 | 🟡 | ✅ | ✅ | ✅ | none stated ❓ |
| 🚻 Gender recognition (image) | [Awiros person-attribute-recognition (ConvNeXt V2 Tiny)](../categories/03-gender-recognition/README.md#awiros-person-attribute) | ⚪ Candidate | 🟡 | 🟡 | 🟡 | ✅ | ✅ | other / other (custom terms) ❓ |
| 🚻 Gender recognition (image) | [Florence-2 (base / large)](../categories/03-gender-recognition/README.md#florence-2) | ⚪ Candidate | 🟡 | 🟡 | 🟡 | ✅ | ✅ | MIT |
| 🚻 Gender recognition (image) | [Gemma 4 E2B / E4B](../categories/03-gender-recognition/README.md#gemma-4-e2b) | ⚪ Candidate | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 Gender recognition (image) | [MiVOLO v1 (mivolo_d1, 224)](../categories/03-gender-recognition/README.md#mivolo-v1) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | Apache-2.0 / none stated (Google Drive release) ❓ |
| 🚻 Gender recognition (image) | [Moondream 2](../categories/03-gender-recognition/README.md#moondream2) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 Gender recognition (image) | [NTQAI pedestrian_gender_recognition (BEiT-base)](../categories/03-gender-recognition/README.md#ntqai-pedestrian-gender) | ⚪ Candidate | ❌ | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 Gender recognition (image) | [Qwen3-VL-2B / 4B](../categories/03-gender-recognition/README.md#qwen3-vl-2b) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 Gender recognition (image) | [Qwen3.5-0.8B (multimodal)](../categories/03-gender-recognition/README.md#qwen3-5-0-8b) | ⚪ Candidate | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🙂 Face detection (for face blurring) | [deepghs anime_face_detection (YOLOv8 n / s)](../categories/04-face-detection/README.md#deepghs-anime-face) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | MIT / MIT on the card; AGPL-3.0 in practice ⚠️ |
| 🙂 Face detection (for face blurring) | [Lightweight-Face-Detection (Qualcomm AI Hub)](../categories/04-face-detection/README.md#qualcomm-lightweight-face) | ⚪ Candidate | ✅ | 🟡 | ✅ | ✅ | ✅ | BSD-3-Clause |
| 🙂 Face detection (for face blurring) | [MediaPipe Face Detector task](../categories/04-face-detection/README.md#mediapipe-face-detector) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | 🟡 | Apache-2.0 |
| 🙂 Face detection (for face blurring) | [RetinaFace MobileNet-0.25](../categories/04-face-detection/README.md#retinaface-mnet025) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | MIT |
| 🙂 Face detection (for face blurring) | [SCRFD-500M](../categories/04-face-detection/README.md#scrfd-500m) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | MIT / InsightFace non-commercial research only ⛔ |
| 🙂 Face detection (for face blurring) | [YOLO-face family (YOLO11 / 12 / 26, akanametov)](../categories/04-face-detection/README.md#yolo26n-face) | ⚪ Candidate | ✅ | 🟡 | ✅ | ✅ | ✅ | GPL-3.0 / AGPL-3.0 ⚠️ |
| 🙂 Face detection (for face blurring) | [YOLOv5-Face (n-0.5 to l)](../categories/04-face-detection/README.md#yolov5-face) | ⚪ Candidate | ✅ | 🟡 | ✅ | ✅ | ✅ | GPL-3.0 ⚠️ |
| 🙂 Face detection (for face blurring) | [YOLOv8n-face](../categories/04-face-detection/README.md#yolov8n-face) | ⚪ Candidate | ✅ | 🟡 | ✅ | ✅ | ✅ | GPL-3.0 / AGPL-3.0 ⚠️ |
| 🙂 Face detection (for face blurring) | [YuNet 2026may (dynamic input)](../categories/04-face-detection/README.md#yunet-2026may) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | MIT |
| 🙂 Face detection (for face blurring) | [DamoFD (0.5G / 2.5G / 10G / 34G)](../categories/04-face-detection/README.md#damofd) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🙂 Face detection (for face blurring) | [RetinaFace ResNet-50](../categories/04-face-detection/README.md#retinaface-r50) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT |
| 🙂 Face detection (for face blurring) | [YOLO Face+Person Detector (YOLOv8x)](../categories/04-face-detection/README.md#yolo-face-person) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🧍 Person detection & segmentation (for body blurring) | [Apple Vision human rectangles (VNDetectHumanRectanglesRequest)](../categories/05-person-segmentation/README.md#apple-vision-human-rectangles) 🍎 | 🔵 Measured | ✅ | ❌ | 🟡 | ✅ | ❌ | Apple SDK 🔒 |
| 🧍 Person detection & segmentation (for body blurring) | [Apple Vision person segmentation (VNGeneratePersonSegmentationRequest)](../categories/05-person-segmentation/README.md#apple-vision-person-segmentation) 🍎 | 🔵 Measured | ✅ | ❌ | 🟡 | ✅ | ❌ | Apple SDK 🔒 |
| 🧍 Person detection & segmentation (for body blurring) | [YOLO11n / s / m detect (Ultralytics)](../categories/05-person-segmentation/README.md#yolo11n) | 🔵 Measured | ✅ | 🟡 | ✅ | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🧍 Person detection & segmentation (for body blurring) | [YOLO26n / s / m detect (Ultralytics)](../categories/05-person-segmentation/README.md#yolo26n) | 🔵 Measured | ✅ | ✅ | ✅ | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🧍 Person detection & segmentation (for body blurring) | [YOLO26n / s / m-seg (Ultralytics)](../categories/05-person-segmentation/README.md#yolo26n-seg) | 🔵 Measured | ✅ | 🟡 | ✅ | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🧍 Person detection & segmentation (for body blurring) | [DEIMv2 Atto / Femto / Pico / N / S](../categories/05-person-segmentation/README.md#deimv2) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | DEIMv2 License / DEIMv2 License (non-commercial) ⛔ |
| 🧍 Person detection & segmentation (for body blurring) | [MediaPipe Object Detector (EfficientDet-Lite0 / SSD-MobileNetV2)](../categories/05-person-segmentation/README.md#mediapipe-efficientdet-lite0) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [MediaPipe Selfie Segmenter (square / landscape)](../categories/05-person-segmentation/README.md#mediapipe-selfie-segmenter) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [RTMDet tiny / s / m (detect)](../categories/05-person-segmentation/README.md#rtmdet) | ⚪ Candidate | ✅ | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [YOLOX-Tiny](../categories/05-person-segmentation/README.md#yolox-tiny) | 🔴 Rejected | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [MobileSAM / MobileSAMv2](../categories/05-person-segmentation/README.md#mobilesam) | ⚪ Candidate | 🟡 | ✅ | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [Robust Video Matting (RVM) MobileNetV3 / ResNet50](../categories/05-person-segmentation/README.md#robust-video-matting) | ⚪ Candidate | 🟡 | ✅ | 🟡 | ✅ | ✅ | GPL-3.0 ⚠️ |
| 🧍 Person detection & segmentation (for body blurring) | [deepghs anime_person_detection](../categories/05-person-segmentation/README.md#deepghs-anime-person) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT / MIT (model card) / AGPL in practice ⚠️ |
| 🧍 Person detection & segmentation (for body blurring) | [DEIM (D-FINE / RT-DETRv2 based) N / S / M](../categories/05-person-segmentation/README.md#deim-d-fine) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [YOLO (MultimediaTechLab, MIT YOLOv9/v7)](../categories/05-person-segmentation/README.md#yolo-multimediatechlab) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT |
| 🧍 Person detection & segmentation (for body blurring) | [RT-DETRv2 R18 (also RT-DETR R18/R34)](../categories/05-person-segmentation/README.md#rt-detrv2-r18) | 🔵 Measured | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [RT-DETRv4 S / M / L / X](../categories/05-person-segmentation/README.md#rt-detrv4) | ⚪ Candidate | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [YOLO-World v2.1 S / M / L / X](../categories/05-person-segmentation/README.md#yolo-world) | ⚪ Candidate | 🟡 | 🟡 | 🟡 | ✅ | ✅ | GPL-3.0 ⚠️ |
| 🧍 Person detection & segmentation (for body blurring) | [SAM 3 / SAM 3.1](../categories/05-person-segmentation/README.md#sam3) | ⚪ Candidate | ❌ | ❌ | ❌ | 🟡 | ✅ | SAM License / SAM License (gated) 📜 |
| 🎯 Tracking (keep covers stable in video) | [ML Kit face tracking IDs (enableTracking)](../categories/06-tracking/README.md#mlkit-face-tracking) 🤖🍎 | 🟢 Shipped | ✅ | ❌ | ❌ | ❌ | ❌ | ML Kit terms 🔒 |
| 🎯 Tracking (keep covers stable in video) | [Naqi IoU tracker with hold and track-level gender vote](../categories/06-tracking/README.md#naqi-iou-tracker) | 🟢 Shipped | ✅ | ✅ | ✅ | ✅ | ✅ | GPL-3.0 (core, Android); Naqi Personal Non-Commercial (Apple app) ⛔ |
| 🎯 Tracking (keep covers stable in video) | [OC-SORT (and Deep OC-SORT)](../categories/06-tracking/README.md#oc-sort) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | MIT |
| 🎯 Tracking (keep covers stable in video) | [BoT-SORT (optional Re-ID)](../categories/06-tracking/README.md#bot-sort) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT / varies (Re-ID model) |
| 🎯 Tracking (keep covers stable in video) | [EfficientTAM](../categories/06-tracking/README.md#efficienttam) | ⚪ Candidate | 🟡 | ❔ | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚫 Immodest / NSFW scene detection | [NudeNet v3 detector (320n)](../categories/07-nsfw/README.md#nudenet-v3) | 🔵 Measured | ✅ | ✅ | ✅ | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🚫 Immodest / NSFW scene detection | [Apple Foundation Models image input (modesty check)](../categories/07-nsfw/README.md#apple-foundation-models-modesty) 🍎 | ⚪ Candidate | 🟡 | ❌ | ❌ | 🟡 | ❌ | Apple SDK 🔒 |
| 🚫 Immodest / NSFW scene detection | [Apple Vision image classifier (ClassifyImageRequest)](../categories/07-nsfw/README.md#apple-vision-classify-image) 🍎 | ⚪ Candidate | ✅ | ❌ | 🟡 | ✅ | ❌ | Apple SDK 🔒 |
| 🚫 Immodest / NSFW scene detection | [ML Kit GenAI Prompt API as a modesty check (Gemini Nano)](../categories/07-nsfw/README.md#mlkit-genai-prompt-nsfw) 🤖 | ⚪ Candidate | 🟡 | ❌ | ❌ | ❌ | ❌ | ML Kit GenAI terms / Proprietary (Gemini Nano, not downloadable) 🔒 |
| 🚫 Immodest / NSFW scene detection | [Chrome Prompt API as a modesty check (Gemini Nano)](../categories/07-nsfw/README.md#chrome-prompt-api-nsfw) 🧭 | ⚪ Candidate | ❌ | 🟡 | 🟡 | 🟡 | ❌ | Browser API (W3C WebML CG draft) / Proprietary (Gemini Nano, not downloadable) 🔒 |
| 🚫 Immodest / NSFW scene detection | [NSFWJS](../categories/07-nsfw/README.md#nsfwjs) | ⚪ Candidate | 🟡 | ✅ | ✅ | ✅ | 🟡 | MIT |
| 🚫 Immodest / NSFW scene detection | [SegFormer-B0 clothes (mattmdjaga)](../categories/07-nsfw/README.md#segformer-b0-clothes) | ⚪ Candidate | 🟡 | ✅ | ✅ | ✅ | ✅ | Apache-2.0 / MIT (card) ❓ |
| 🚫 Immodest / NSFW scene detection | [Falconsai nsfw_image_detection (ViT-B/16)](../categories/07-nsfw/README.md#falconsai-nsfw-vit) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🚫 Immodest / NSFW scene detection | [Windows AI Image Description (ImageDescriptionGenerator)](../categories/07-nsfw/README.md#windows-image-description) 🪟 | ⚪ Candidate | ❌ | ❌ | 🟡 | ❌ | ❌ | Windows App SDK / Windows OS component 🔒 |
| 🚫 Immodest / NSFW scene detection | [YOLO26s NSFW body-region detector (Pakaho-q1)](../categories/07-nsfw/README.md#pakaho-yolo26s-nsfw) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🚫 Immodest / NSFW scene detection | [NudeNet v3 detector (640m)](../categories/07-nsfw/README.md#nudenet-v3-640m) | 🔵 Measured | 🟡 | 🟡 | 🟡 | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🚫 Immodest / NSFW scene detection | [LAION CLIP-based NSFW Detector](../categories/07-nsfw/README.md#laion-clip-nsfw) | ⚪ Candidate | ❌ | 🟡 | 🟡 | ✅ | ✅ | MIT |
| 🚫 Immodest / NSFW scene detection | [LlavaGuard v1.2 0.5B-OV](../categories/07-nsfw/README.md#llavaguard-0-5b) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | unclear ❓ |
| 🚫 Immodest / NSFW scene detection | [SegFormer-B2 clothes (mattmdjaga)](../categories/07-nsfw/README.md#segformer-b2-clothes) | ⚪ Candidate | ❌ | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 / NVIDIA SegFormer licence (non-commercial) ⛔ |
| 🚫 Immodest / NSFW scene detection | [siglip2-x256-explicit-content](../categories/07-nsfw/README.md#siglip2-explicit-content) | ⚪ Candidate | ❌ | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚫 Immodest / NSFW scene detection | [ShieldGemma 2 (4B)](../categories/07-nsfw/README.md#shieldgemma-2) | ⚪ Candidate | ❌ | ❌ | ❌ | 🟡 | ✅ | Gemma Terms of Use 📜 |
| 🚫 Immodest / NSFW scene detection | [VisionGuardrail 4B / 9B](../categories/07-nsfw/README.md#visionguardrail-4b) | ⚪ Candidate | ❌ | ❌ | 🟡 | 🟡 | ✅ | Apache-2.0 |
| 🗣️ Voice gender | [Pitch (F0) threshold heuristic (pYIN / CREPE / autocorrelation)](../categories/08-voice-gender/README.md#pitch-f0-heuristic) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | ISC (librosa), MIT (torchcrepe) / MIT (CREPE); none for pYIN |
| 🗣️ Voice gender | [Essentia singing-voice gender (Discogs-EffNet / MusiCNN / YAMNet heads)](../categories/08-voice-gender/README.md#essentia-singing-voice-gender) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | AGPL-3.0 / CC-BY-NC-SA-4.0 ⛔ |
| 🗣️ Voice gender | [SpeechBrain ECAPA embeddings + SVM gender (griko)](../categories/08-voice-gender/README.md#ecapa-svm-gender-griko) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🗣️ Voice gender | [wav2vec2 XLSR-53 gender recognition (alefiury)](../categories/08-voice-gender/README.md#wav2vec2-gender-alefiury) | ⚪ Candidate | ❌ | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🗣️ Voice gender | [wav2vec2-large-robust age & gender, 6 layers (audEERING)](../categories/08-voice-gender/README.md#audeering-w2v2-age-gender-6) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT / CC-BY-NC-SA-4.0 ⛔ |
| 🗣️ Voice gender | [wav2vec2-large-robust age & gender, 24 layers (audEERING)](../categories/08-voice-gender/README.md#audeering-w2v2-age-gender-24) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT / CC-BY-NC-SA-4.0 ⛔ |

### Priority: Low (133)

| Category | Model | Status | 📱 | 🌐 | 💻 | 🎮 | ☁️ | Licence |
|---|---|---|---|---|---|---|---|---|
| 🎵 Music removal | [RNNoise](../categories/01-music-removal/README.md#rnnoise) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | BSD-3-Clause |
| 🎵 Music removal | [Apple AUSoundIsolation (Voice Isolation)](../categories/01-music-removal/README.md#apple-ausoundisolation) 🍎 | 🔴 Rejected | ✅ | ❌ | ✅ | ✅ | ❌ | proprietary OS API / proprietary, built into the OS 🔒 |
| 🎵 Music removal | [GTCRN](../categories/01-music-removal/README.md#gtcrn) | 🔴 Rejected | ✅ | ✅ | ✅ | ✅ | ✅ | MIT |
| 🎵 Music removal | [HT-Demucs v4 six-stem (htdemucs_6s)](../categories/01-music-removal/README.md#htdemucs-6s) | ⚪ Candidate | ❔ | 🟡 | ✅ | ✅ | ✅ | MIT / research only (maintainer statement) ⛔ |
| 🎵 Music removal | [Open-Unmix umxhq / umx](../categories/01-music-removal/README.md#open-unmix-umxhq) | ⚪ Candidate | ❔ | 🟡 | ✅ | ✅ | ✅ | MIT / none stated ❓ |
| 🎵 Music removal | [Open-Unmix umxl](../categories/01-music-removal/README.md#open-unmix-umxl) | ⚪ Candidate | ❔ | 🟡 | ✅ | ✅ | ✅ | MIT / CC-BY-NC-SA-4.0 ⛔ |
| 🎵 Music removal | [UVR MDX-Net Inst HQ 1-5 (and Inst Main)](../categories/01-music-removal/README.md#uvr-mdx-net-inst-hq) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT (UVR GUI) / none stated ❓ |
| 🎵 Music removal | [Apollo (audio restoration, not a separator)](../categories/01-music-removal/README.md#apollo) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | CC-BY-SA-4.0 ⚠️ |
| 🎵 Music removal | [AudioSep (Separate Anything You Describe)](../categories/01-music-removal/README.md#audiosep) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT / none stated ❓ |
| 🎵 Music removal | [Band-Split RNN (BSRNN)](../categories/01-music-removal/README.md#bsrnn) | ⚪ Candidate | ❌ | ❔ | 🟡 | ✅ | ✅ | AGPL-3.0 (replication) / AGPL-3.0 (replication repo) ⚠️ |
| 🎵 Music removal | [BandIt (DnR v2)](../categories/01-music-removal/README.md#bandit) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | Apache-2.0 / CC-BY-NC-4.0 ⛔ |
| 🎵 Music removal | [Banquet (query-bandit)](../categories/01-music-removal/README.md#banquet) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT / CC-BY-NC-SA-4.0 ⛔ |
| 🎵 Music removal | [BS-RoFormer anvuew (ft1)](../categories/01-music-removal/README.md#bs-roformer-anvuew) | ⚪ Candidate | ❌ | ❔ | 🟡 | ✅ | ✅ | MIT (ZFTurbo MSST) / GPL-3.0 ⚠️ |
| 🎵 Music removal | [Facebook Denoiser (dns48 / dns64 / master64)](../categories/01-music-removal/README.md#facebook-denoiser) | ⚪ Candidate | ❔ | ❔ | 🟡 | ✅ | ✅ | CC-BY-NC-4.0 ⛔ |
| 🎵 Music removal | [Gabox Mel-Band RoFormer models (Vocals FV1-FV7, Inst v1-v10, small_inst)](../categories/01-music-removal/README.md#mel-roformer-gabox) | ⚪ Candidate | ❌ | ❌ | ❔ | ✅ | ✅ | MIT (ZFTurbo MSST) / none stated ❓ |
| 🎵 Music removal | [Demucs MDX models (mdx, mdx_extra, mdx_q, mdx_extra_q)](../categories/01-music-removal/README.md#demucs-mdx-extra) | 🔴 Rejected | ❌ | ❔ | 🟡 | ✅ | ✅ | MIT / research only (maintainer statement) ⛔ |
| 🎵 Music removal | [Hybrid Demucs v3 (hdemucs_mmi)](../categories/01-music-removal/README.md#hdemucs-mmi) | 🔴 Rejected | ❌ | ❔ | 🟡 | ✅ | ✅ | MIT / research only (maintainer statement) ⛔ |
| 🎵 Music removal | [MVSEP DnR v3 models (SCNet Large, Mel-Band, ensemble)](../categories/01-music-removal/README.md#mvsep-dnr-v3) | ⚪ Candidate | ❌ | ❌ | ❌ | ❌ | ✅ | proprietary service / not released 🔒 |
| 🎵 Music removal | [MVSEP hosted separation (ensembles, BS-RoFormer 124-band, SubRoformer…)](../categories/01-music-removal/README.md#mvsep-hosted) | ⚪ Candidate | ❌ | ❌ | ❌ | ❌ | ✅ | proprietary service / mostly not released 🔒 |
| 🎵 Music removal | [Band-SCNet (streaming)](../categories/01-music-removal/README.md#band-scnet) | ⚪ Candidate | ❔ | ❔ | ❔ | ❔ | ❔ | none found ❓ |
| 🎵 Music removal | [HS-TasNet (real-time, low latency)](../categories/01-music-removal/README.md#hs-tasnet) | ⚪ Candidate | ❔ | ❔ | ❔ | ❔ | ❔ | MIT (community implementation) / none released ❓ |
| 🔎 Music detection | [TEN VAD](../categories/02-music-detection/README.md#ten-vad) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 with Agora conditions 📜 |
| 🔎 Music detection | [WebRTC VAD](../categories/02-music-detection/README.md#webrtc-vad) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | BSD-3-Clause |
| 🔎 Music detection | [Chrome Prompt API with audio input (Gemini Nano)](../categories/02-music-detection/README.md#chrome-prompt-api-audio) 🧭 | ⚪ Candidate | ❌ | 🟡 | ❌ | 🟡 | ❌ | Browser API (W3C WebML CG draft) / Proprietary (Gemini Nano, not downloadable) 🔒 |
| 🔎 Music detection | [Essentia models (voice/instrumental and others)](../categories/02-music-detection/README.md#essentia-models) | ⚪ Candidate | ❔ | 🟡 | ✅ | ✅ | ✅ | AGPL-3.0 / CC-BY-NC-SA-4.0 ⛔ |
| 🔎 Music detection | [Opus encoder speech/music classifier](../categories/02-music-detection/README.md#opus-speech-music) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | BSD-3-Clause |
| 🔎 Music detection | [PANNs MobileNetV1 / V2](../categories/02-music-detection/README.md#panns-mobilenet) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT / CC-BY-4.0 |
| 🔎 Music detection | [pyannote segmentation-3.0](../categories/02-music-detection/README.md#pyannote-segmentation-3) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT |
| 🔎 Music detection | [sherpa-onnx Zipformer audio tagging](../categories/02-music-detection/README.md#sherpa-zipformer-audio-tagging) | ⚪ Candidate | 🟡 | ❔ | ✅ | ✅ | ✅ | Apache-2.0 / not stated ❓ |
| 🔎 Music detection | [Dasheng (base)](../categories/02-music-detection/README.md#dasheng-base) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🔎 Music detection | [EfficientAT mn40 (and mn20 / mn30)](../categories/02-music-detection/README.md#efficientat-mn40) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT |
| 🔎 Music detection | [HTS-AT](../categories/02-music-detection/README.md#hts-at) | ⚪ Candidate | ❌ | ❔ | 🟡 | ✅ | ✅ | MIT / not stated ❓ |
| 🔎 Music detection | [MS-CLAP (Microsoft CLAP)](../categories/02-music-detection/README.md#ms-clap) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT / MS-PL ⚠️ |
| 🔎 Music detection | [PaSST](../categories/02-music-detection/README.md#passt) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 Gender recognition (image) | [Apple Foundation Models image input (gender question)](../categories/03-gender-recognition/README.md#apple-foundation-models-gender) 🍎 | ⚪ Candidate | 🟡 | ❌ | ❌ | 🟡 | ❌ | Apple SDK 🔒 |
| 🚻 Gender recognition (image) | [ML Kit GenAI Image Description API](../categories/03-gender-recognition/README.md#mlkit-genai-image-description) 🤖 | ⚪ Candidate | 🟡 | ❌ | ❌ | ❌ | ❌ | ML Kit GenAI terms / Proprietary (Gemini Nano + task LoRA) 🔒 |
| 🚻 Gender recognition (image) | [crangana/trained-gender (ResNet-50, FairFace)](../categories/03-gender-recognition/README.md#crangana-trained-gender) | 🔴 Rejected | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🚻 Gender recognition (image) | [OpenVINO age-gender-recognition-retail-0013](../categories/03-gender-recognition/README.md#openvino-age-gender-retail-0013) | 🔴 Rejected | ✅ | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🚻 Gender recognition (image) | [Sitr EdgeNeXt-XXS 160 (distilled face gender)](../categories/03-gender-recognition/README.md#sitr-edgenext-xxs-160) | 🔴 Rejected | ✅ | ✅ | ✅ | ✅ | ✅ | GPL-3.0 ⚠️ |
| 🚻 Gender recognition (image) | [Sitr MobileNetV3-Small 128 (distilled face gender)](../categories/03-gender-recognition/README.md#sitr-mnv3s-128) | 🔴 Rejected | ✅ | ✅ | ✅ | ✅ | ✅ | GPL-3.0 ⚠️ |
| 🚻 Gender recognition (image) | [SSR-Net gender](../categories/03-gender-recognition/README.md#ssr-net-gender) | 🔴 Rejected | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🚻 Gender recognition (image) | [Levi & Hassner gender_net (Caffe, Adience)](../categories/03-gender-recognition/README.md#levi-hassner-gender-net) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | none stated ❓ |
| 🚻 Gender recognition (image) | [LFM2-VL 450M / 1.6B](../categories/03-gender-recognition/README.md#lfm2-vl-450m) | ⚪ Candidate | 🟡 | ❔ | ✅ | ✅ | ✅ | LFM Open License v1.0 📜 |
| 🚻 Gender recognition (image) | [OpenVINO person-attributes-recognition-crossroad-0238](../categories/03-gender-recognition/README.md#openvino-person-attributes-0238) | ⚪ Candidate | 🟡 | ❔ | ✅ | 🟡 | 🟡 | Apache-2.0 |
| 🚻 Gender recognition (image) | [SmolVLM 256M / 500M](../categories/03-gender-recognition/README.md#smolvlm-256m) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🚻 Gender recognition (image) | [dima806/man_woman_face_image_detection (ViT-B/16)](../categories/03-gender-recognition/README.md#dima806-man-woman-face) | ⚪ Candidate | ❌ | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 Gender recognition (image) | [FastVLM 0.5B / 1.5B (Apple)](../categories/03-gender-recognition/README.md#fastvlm-0-5b) | ⚪ Candidate | 🟡 | ❔ | 🟡 | ✅ | ✅ | Apple AMLR / Apple AMLR (research use) ⛔ |
| 🚻 Gender recognition (image) | [inaFaceAnalyzer (ResNet-50 age + gender)](../categories/03-gender-recognition/README.md#inafaceanalyzer) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT / shipped with the package (licence not stated separately; unverified) ❓ |
| 🚻 Gender recognition (image) | [InternVL3.5-1B](../categories/03-gender-recognition/README.md#internvl3-5-1b) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 Gender recognition (image) | [PaliGemma 2 3B](../categories/03-gender-recognition/README.md#paligemma2-3b) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | Gemma Terms of Use 📜 |
| 🚻 Gender recognition (image) | [Qwen2.5-VL-3B](../categories/03-gender-recognition/README.md#qwen2-5-vl-3b) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | Qwen Research License ⛔ |
| 🚻 Gender recognition (image) | [Rethinking of PAR (strong baselines)](../categories/03-gender-recognition/README.md#rethinking-par) | ⚪ Candidate | ❔ | ❔ | 🟡 | ✅ | ✅ | none stated ❓ |
| 🚻 Gender recognition (image) | [syntheticbot/clip-face-attribute-classifier (CLIP ViT-L/14)](../categories/03-gender-recognition/README.md#syntheticbot-clip-face-attribute) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 Gender recognition (image) | [abhilash88/age-gender-prediction (ViT, UTKFace)](../categories/03-gender-recognition/README.md#abhilash88-age-gender) | 🔴 Rejected | ❌ | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 Gender recognition (image) | [DeepFace gender (VGG-Face)](../categories/03-gender-recognition/README.md#deepface-gender) | 🔴 Rejected | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT / inherited from training data (IMDB-WIKI, academic only) ⛔ |
| 🚻 Gender recognition (image) | [prithivMLmods Gender-Classifier-Mini (SigLIP2 fine-tune)](../categories/03-gender-recognition/README.md#prithivmlmods-gender-classifier-mini) | 🔴 Rejected | ❌ | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 Gender recognition (image) | [rizvandwiki/gender-classification (ViT, HuggingPics)](../categories/03-gender-recognition/README.md#rizvandwiki-gender-classification) | 🔴 Rejected | 🟡 | 🟡 | 🟡 | ✅ | ✅ | none stated ❓ |
| 🚻 Gender recognition (image) | [Sitr Create ML scene print + logistic regression](../categories/03-gender-recognition/README.md#sitr-createml-gender) | 🔴 Rejected | 🟡 | ❌ | 🟡 | ✅ | ❌ | GPL-3.0 ⚠️ |
| 🚻 Gender recognition (image) | [AWS Rekognition DetectFaces (Gender)](../categories/03-gender-recognition/README.md#aws-rekognition-gender) | ⚪ Candidate | ❌ | ❌ | ❌ | ❌ | 🟡 | proprietary 🔒 |
| 🚻 Gender recognition (image) | [FaceScanPaliGemma_Gender (NYU Abu Dhabi)](../categories/03-gender-recognition/README.md#facescan-paligemma-gender) | ⚪ Candidate | ❌ | ❌ | ❌ | 🟡 | ✅ | Gemma Terms of Use 📜 |
| 🚻 Gender recognition (image) | [LLaVA-NeXT-34B (reference VLM)](../categories/03-gender-recognition/README.md#llava-next-34b) | ⚪ Candidate | ❌ | ❌ | ❌ | ❌ | ✅ | Apache-2.0 / depends on the Yi-34B base model licence ❓ |
| 🚻 Gender recognition (image) | [OpenPAR toolkit (PromptPAR, SequencePAR, LLM-PAR…)](../categories/03-gender-recognition/README.md#openpar) | ⚪ Candidate | ❌ | ❌ | ❌ | 🟡 | ✅ | MIT / not stated ❓ |
| 🙂 Face detection (for face blurring) | [BlazeFace short-range (MediaPipe)](../categories/04-face-detection/README.md#blazeface-short) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🙂 Face detection (for face blurring) | [lbpcascade_animeface](../categories/04-face-detection/README.md#lbpcascade-animeface) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | no licence file ❓ |
| 🙂 Face detection (for face blurring) | [libfacedetection (CNN, C++)](../categories/04-face-detection/README.md#libfacedetection) | ⚪ Candidate | ✅ | 🟡 | ✅ | ✅ | ✅ | BSD-3-Clause |
| 🙂 Face detection (for face blurring) | [OpenCV Haar cascade (frontal face)](../categories/04-face-detection/README.md#opencv-haar-face) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 / Intel BSD-style licence |
| 🙂 Face detection (for face blurring) | [Shape Detection API FaceDetector (browser)](../categories/04-face-detection/README.md#shape-detection-face) 🧭 | ⚪ Candidate | 🟡 | 🟡 | ❌ | ❌ | ❌ | Browser API / OS-provided 🔒 |
| 🙂 Face detection (for face blurring) | [Ultra-Light-Fast-Generic-Face-Detector-1MB (slim / RFB)](../categories/04-face-detection/README.md#ulfg-1mb) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | MIT |
| 🙂 Face detection (for face blurring) | [YOLO face detection 320 (wesjos)](../categories/04-face-detection/README.md#yolo-face-320) | ⚪ Candidate | ✅ | 🟡 | ✅ | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🙂 Face detection (for face blurring) | [face-api.js (TinyFaceDetector / SSD MobileNetV1)](../categories/04-face-detection/README.md#face-api-js) | ⚪ Candidate | 🟡 | ✅ | 🟡 | 🟡 | 🟡 | MIT |
| 🙂 Face detection (for face blurring) | [vladmandic/human (BlazeFace-back + FaceMesh)](../categories/04-face-detection/README.md#human-js) | ⚪ Candidate | 🟡 | ✅ | 🟡 | 🟡 | 🟡 | MIT / various (bundled models) |
| 🙂 Face detection (for face blurring) | [Windows.Media.FaceAnalysis FaceDetector](../categories/04-face-detection/README.md#windows-face-analysis) 🪟 | ⚪ Candidate | ❌ | ❌ | ✅ | ✅ | ❌ | Windows OS API 🔒 |
| 🙂 Face detection (for face blurring) | [anime-face-detector (hysts)](../categories/04-face-detection/README.md#hysts-anime-face-detector) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT |
| 🙂 Face detection (for face blurring) | [dlib face detectors (HOG and MMOD CNN)](../categories/04-face-detection/README.md#dlib-face) | ⚪ Candidate | 🟡 | ❌ | 🟡 | ✅ | ✅ | BSL-1.0 / Public domain |
| 🙂 Face detection (for face blurring) | [MTCNN](../categories/04-face-detection/README.md#mtcnn) | ⚪ Candidate | 🟡 | 🟡 | 🟡 | ✅ | ✅ | MIT / none stated ❓ |
| 🙂 Face detection (for face blurring) | [SCRFD-34G](../categories/04-face-detection/README.md#scrfd-34g) | ⚪ Candidate | ❌ | 🟡 | 🟡 | ✅ | ✅ | MIT / InsightFace non-commercial research only ⛔ |
| 🙂 Face detection (for face blurring) | [yolov8_animeface (YOLOv8x6)](../categories/04-face-detection/README.md#yolov8-animeface) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🙂 Face detection (for face blurring) | [DSFD (Dual Shot Face Detector)](../categories/04-face-detection/README.md#dsfd) | ⚪ Candidate | ❌ | ❌ | ❌ | 🟡 | ✅ | Tencent academic-research-only licence ⛔ |
| 🙂 Face detection (for face blurring) | [FDLite](../categories/04-face-detection/README.md#fdlite) | ⚪ Candidate | ❔ | ❔ | ❔ | ❔ | ❔ | not published ❓ |
| 🙂 Face detection (for face blurring) | [Niqab-Face detector and dataset](../categories/04-face-detection/README.md#niqab-face-detector) | ⚪ Candidate | ❔ | ❔ | ❔ | ❔ | ❔ | not published ❓ |
| 🧍 Person detection & segmentation (for body blurring) | [Apple Vision human body pose (DetectHumanBodyPoseRequest)](../categories/05-person-segmentation/README.md#apple-vision-body-pose) 🍎 | 🔵 Measured | ✅ | ❌ | 🟡 | ✅ | ❌ | Apple SDK 🔒 |
| 🧍 Person detection & segmentation (for body blurring) | [YOLOv8n detect / seg (Ultralytics)](../categories/05-person-segmentation/README.md#yolov8n) | 🔵 Measured | ✅ | 🟡 | ✅ | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🧍 Person detection & segmentation (for body blurring) | [Apple Vision subject lifting (GenerateForegroundInstanceMaskRequest)](../categories/05-person-segmentation/README.md#apple-vision-foreground-instance-mask) 🍎 | ⚪ Candidate | 🟡 | ❌ | 🟡 | 🟡 | ❌ | Apple SDK 🔒 |
| 🧍 Person detection & segmentation (for body blurring) | [ML Kit Pose Detection](../categories/05-person-segmentation/README.md#mlkit-pose-detection) 🤖🍎 | ⚪ Candidate | ✅ | ❌ | ❌ | ❌ | ❌ | ML Kit terms 🔒 |
| 🧍 Person detection & segmentation (for body blurring) | [ML Kit Selfie Segmentation](../categories/05-person-segmentation/README.md#mlkit-selfie-segmentation) 🤖🍎 | ⚪ Candidate | ✅ | ❌ | ❌ | ❌ | ❌ | ML Kit terms 🔒 |
| 🧍 Person detection & segmentation (for body blurring) | [ML Kit Subject Segmentation](../categories/05-person-segmentation/README.md#mlkit-subject-segmentation) 🤖 | ⚪ Candidate | 🟡 | ❌ | ❌ | ❌ | ❌ | ML Kit terms 🔒 |
| 🧍 Person detection & segmentation (for body blurring) | [MODNet (portrait matting)](../categories/05-person-segmentation/README.md#modnet) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [NanoDet-Plus](../categories/05-person-segmentation/README.md#nanodet-plus) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [RF-DETR Atto / Femto / Pico](../categories/05-person-segmentation/README.md#rf-detr-atto-pico) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | PML-1.0 ⛔ |
| 🧍 Person detection & segmentation (for body blurring) | [YOLOv10 n / s / m](../categories/05-person-segmentation/README.md#yolov10n) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🧍 Person detection & segmentation (for body blurring) | [Apple Vision person instance masks (VNGeneratePersonInstanceMaskRequest)](../categories/05-person-segmentation/README.md#apple-vision-person-instance-mask) 🍎 | 🔴 Rejected | 🟡 | ❌ | 🟡 | 🟡 | ❌ | Apple SDK 🔒 |
| 🧍 Person detection & segmentation (for body blurring) | [MediaPipe Pose Landmarker (lite / full) as a body detector](../categories/05-person-segmentation/README.md#mediapipe-pose-landmarker) | 🔴 Rejected | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [BodyPix 2.0 (TensorFlow.js)](../categories/05-person-segmentation/README.md#bodypix) | ⚪ Candidate | 🟡 | ✅ | 🟡 | ✅ | 🟡 | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [DeepLabV3 MobileNet (MediaPipe / torchvision)](../categories/05-person-segmentation/README.md#deeplabv3-mobilenet) | ⚪ Candidate | 🟡 | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [Windows AI Image Foreground Extractor (ImageForegroundExtractor)](../categories/05-person-segmentation/README.md#windows-image-foreground-extractor) 🪟 | ⚪ Candidate | ❌ | ❌ | 🟡 | ❌ | ❌ | Windows App SDK / Windows OS component 🔒 |
| 🧍 Person detection & segmentation (for body blurring) | [Windows AI Image Object Extractor (ImageObjectExtractor)](../categories/05-person-segmentation/README.md#windows-image-object-extractor) 🪟 | ⚪ Candidate | ❌ | ❌ | 🟡 | ❌ | ❌ | Windows App SDK / Windows OS component 🔒 |
| 🧍 Person detection & segmentation (for body blurring) | [D-FINE-M](../categories/05-person-segmentation/README.md#d-fine-m) | 🔵 Measured | ❌ | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [RT-DETRv2 R50](../categories/05-person-segmentation/README.md#rt-detrv2-r50) | 🔵 Measured | ❌ | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [BiRefNet (general / lite / portrait / matting)](../categories/05-person-segmentation/README.md#birefnet) | ⚪ Candidate | ❌ | 🟡 | 🟡 | ✅ | ✅ | MIT |
| 🧍 Person detection & segmentation (for body blurring) | [EfficientSAM Ti / S](../categories/05-person-segmentation/README.md#efficientsam) | ⚪ Candidate | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [EfficientSAM3 / SAM3-LiteText](../categories/05-person-segmentation/README.md#efficientsam3) | ⚪ Candidate | ❔ | ❔ | 🟡 | ✅ | ✅ | Apache-2.0 / Apache-2.0 (tag) ❓ |
| 🧍 Person detection & segmentation (for body blurring) | [Grounding DINO T / B](../categories/05-person-segmentation/README.md#grounding-dino) | ⚪ Candidate | ❌ | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [OWLv2 B/16 / L/14](../categories/05-person-segmentation/README.md#owlv2) | ⚪ Candidate | ❌ | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [Segment Anything (SAM) ViT-B / L / H](../categories/05-person-segmentation/README.md#sam-vit) | ⚪ Candidate | ❌ | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [YOLO12 n / s](../categories/05-person-segmentation/README.md#yolo12n) | ⚪ Candidate | 🟡 | 🟡 | 🟡 | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🧍 Person detection & segmentation (for body blurring) | [YOLOX-M](../categories/05-person-segmentation/README.md#yolox-m) | 🔴 Rejected | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 Person detection & segmentation (for body blurring) | [Apple Vision tap-to-segment (GenerateIterativeSegmentationRequest)](../categories/05-person-segmentation/README.md#apple-vision-iterative-segmentation) 🍎 | ⚪ Candidate | ❔ | ❌ | ❔ | ❔ | ❌ | Apple SDK 🔒 |
| 🎯 Tracking (keep covers stable in video) | [Sitr IoU tracker (Tracker.swift + JS port)](../categories/06-tracking/README.md#sitr-iou-tracker) | 🟢 Shipped | ✅ | ✅ | ✅ | ✅ | ✅ | GPL-3.0 ⚠️ |
| 🎯 Tracking (keep covers stable in video) | [Apple Vision object tracking (VNTrackObjectRequest)](../categories/06-tracking/README.md#apple-vision-track-object) 🍎 | ⚪ Candidate | ✅ | ❌ | 🟡 | ✅ | ❌ | Apple SDK 🔒 |
| 🎯 Tracking (keep covers stable in video) | [ML Kit Object Detection & Tracking (STREAM_MODE IDs)](../categories/06-tracking/README.md#mlkit-object-tracking) 🤖🍎 | ⚪ Candidate | 🟡 | ❌ | ❌ | ❌ | ❌ | ML Kit terms 🔒 |
| 🎯 Tracking (keep covers stable in video) | [SORT](../categories/06-tracking/README.md#sort) | ⚪ Candidate | ✅ | ✅ | ✅ | ✅ | ✅ | GPL-3.0 ⚠️ |
| 🎯 Tracking (keep covers stable in video) | [Norfair](../categories/06-tracking/README.md#norfair) | ⚪ Candidate | ❌ | ❌ | ✅ | ✅ | ✅ | BSD-3-Clause |
| 🎯 Tracking (keep covers stable in video) | [BoxMOT (StrongSORT, Deep OC-SORT, BoostTrack, BoT-SORT…)](../categories/06-tracking/README.md#boxmot) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | AGPL-3.0 / varies (Re-ID models) ⚠️ |
| 🎯 Tracking (keep covers stable in video) | [DeepSORT](../categories/06-tracking/README.md#deepsort) | ⚪ Candidate | 🟡 | 🟡 | 🟡 | ✅ | ✅ | GPL-3.0 / GPL-3.0 (repo) ⚠️ |
| 🚫 Immodest / NSFW scene detection | [Android ContentSafetyManager (SafetyCore)](../categories/07-nsfw/README.md#android-content-safety) 🤖 | ⚪ Candidate | 🟡 | ❌ | ❌ | ❌ | ❌ | Android platform API / Proprietary (provider app, e.g. SafetyCore) 🔒 |
| 🚫 Immodest / NSFW scene detection | [Apple SensitiveContentAnalysis](../categories/07-nsfw/README.md#apple-sensitive-content-analysis) 🍎 | ⚪ Candidate | 🟡 | ❌ | 🟡 | 🟡 | ❌ | Apple SDK 🔒 |
| 🚫 Immodest / NSFW scene detection | [ML Kit Image Labeling (base model)](../categories/07-nsfw/README.md#mlkit-image-labeling) 🤖🍎 | ⚪ Candidate | ✅ | ❌ | ❌ | ❌ | ❌ | ML Kit terms 🔒 |
| 🚫 Immodest / NSFW scene detection | [Lucid nsfw-4class](../categories/07-nsfw/README.md#lucid-nsfw-4class) | ⚪ Candidate | 🟡 | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🚫 Immodest / NSFW scene detection | [Bumble Private Detector](../categories/07-nsfw/README.md#bumble-private-detector) | ⚪ Candidate | 🟡 | ❔ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🚫 Immodest / NSFW scene detection | [EraX-NSFW / EraX-Anti-NSFW (YOLO11 n/s/m)](../categories/07-nsfw/README.md#erax-nsfw) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🚫 Immodest / NSFW scene detection | [face-parsing.PyTorch (BiSeNet, CelebAMask-HQ)](../categories/07-nsfw/README.md#face-parsing-bisenet) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT / unclear ❓ |
| 🚫 Immodest / NSFW scene detection | [GantMan nsfw_model InceptionV3](../categories/07-nsfw/README.md#gantman-inceptionv3) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT |
| 🚫 Immodest / NSFW scene detection | [NudeNet v2 classifier and detector (legacy)](../categories/07-nsfw/README.md#nudenet-v2) | ⚪ Candidate | 🟡 | ❔ | ✅ | ✅ | ✅ | AGPL-3.0 / unclear ⚠️ |
| 🚫 Immodest / NSFW scene detection | [OpenNSFW2](../categories/07-nsfw/README.md#opennsfw2) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT / BSD-2-Clause |
| 🚫 Immodest / NSFW scene detection | [Yahoo open_nsfw](../categories/07-nsfw/README.md#yahoo-open-nsfw) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | BSD-2-Clause |
| 🚫 Immodest / NSFW scene detection | [giacomoarienti nsfw-classifier (ViT-B/16)](../categories/07-nsfw/README.md#giacomoarienti-nsfw-classifier) | ⚪ Candidate | ❌ | 🟡 | 🟡 | ✅ | ✅ | CC-BY-NC-ND-4.0 ⛔ |
| 🚫 Immodest / NSFW scene detection | [SCHP (Self-Correction Human Parsing)](../categories/07-nsfw/README.md#schp) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT / unclear ❓ |
| 🚫 Immodest / NSFW scene detection | [TostAI nsfw-image-detection-large (FocalNet)](../categories/07-nsfw/README.md#tostai-nsfw-large) | ⚪ Candidate | ❌ | ❔ | 🟡 | ✅ | ✅ | CC-BY-NC-SA-4.0 ⛔ |
| 🚫 Immodest / NSFW scene detection | [LlavaGuard v1.2 7B-OV](../categories/07-nsfw/README.md#llavaguard-7b) | ⚪ Candidate | ❌ | ❌ | ❌ | 🟡 | ✅ | unclear ❓ |
| 🚫 Immodest / NSFW scene detection | [Sapiens2 body-part segmentation (0.4B–5B)](../categories/07-nsfw/README.md#sapiens2-seg) | ⚪ Candidate | ❌ | ❌ | ❌ | 🟡 | ✅ | Sapiens2 License 📜 |
| 🗣️ Voice gender | [Apple Speech voice analytics (SFVoiceAnalytics pitch)](../categories/08-voice-gender/README.md#apple-speech-voice-analytics) 🍎 | ⚪ Candidate | 🟡 | ❌ | 🟡 | 🟡 | ❌ | Apple SDK 🔒 |
| 🗣️ Voice gender | [wav2vec2-base gender classification (7wolf)](../categories/08-voice-gender/README.md#wav2vec2-base-gender-7wolf) | ⚪ Candidate | 🟡 | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🗣️ Voice gender | [Vox-Profile WavLM-Large age & sex](../categories/08-voice-gender/README.md#vox-profile-wavlm-age-sex) | ⚪ Candidate | ❌ | ❌ | 🟡 | ✅ | ✅ | unstated / OpenRAIL (no commercial use) ⛔ |
<!-- END GENERATED: queue -->
