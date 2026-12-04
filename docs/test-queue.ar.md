<p align="center"><a href="test-queue.md">English</a> · <b>العربية</b></p>

<div dir="rtl">

# قائمة الاختبار (المقترحات)

كل نماذج الفهرس، مرتّبة حسب أولوية قياسها. لم نُجرِ بعدُ مقارنة موحّدة لأي منها: حتى النماذج 🟢 المستخدمة فعليًا
و🔵 المُقاسة لم تُقس إلا داخل مشروع واحد، على جهاز واحد ومجموعة بيانات واحدة. هذه هي القائمة التي سنمضي فيها حين نبدأ الاختبار.

**الأولوية** تعكس مدى احتمال أن يغيّر النموذج توصية قائمة:

- **عالية**: مرشح معقول ليكون الاختيار الجديد لجهاز ما، أو نموذج مستخدم فعليًا لم يُقارن قط مقارنة موحّدة.
- **متوسطة**: تستحق المعرفة، ومن غير المرجح أن تغيّر اختيارًا.
- **منخفضة**: أبقيناه للاكتمال: كبير جدًا، أو في ترخيصه مشكلة، أو تجاوزه غيره.

طريقة الاختبار: [bench/README.ar.md](../bench/README.ar.md). وبيانات الاختبار: [bench/datasets.ar.md](../bench/datasets.ar.md).
ولتغيير الأولوية عدّل `test_priority` في ملف YAML الخاص بالنموذج ثم شغّل `python scripts/build.py`.

<!-- BEGIN GENERATED: queue -->
### الأولوية: عالية (63)

| الفئة | النموذج | الحالة | 📱 | 🌐 | 💻 | 🎮 | ☁️ | الترخيص |
|---|---|---|---|---|---|---|---|---|
| 🎵 إزالة الموسيقى | [HT-Demucs v4](../categories/01-music-removal/README.ar.md#htdemucs) | 🟢 مستخدم فعليًا | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT / research only (maintainer statement) ⛔ |
| 🎵 إزالة الموسيقى | [SCNet (small / base)](../categories/01-music-removal/README.ar.md#scnet) | 🔵 مُقاس | 🟡 | ❔ | ✅ | ✅ | ✅ | MIT / none stated ❓ |
| 🎵 إزالة الموسيقى | [UVR MDX-Net 3_9662 (and 9482, 1_9703, 2_9682)](../categories/01-music-removal/README.ar.md#uvr-mdx-net-3-9662) | 🔵 مُقاس | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT (UVR GUI) / none stated ❓ |
| 🎵 إزالة الموسيقى | [UVR MDX-Net Voc_FT](../categories/01-music-removal/README.ar.md#uvr-mdx-net-voc-ft) | 🔴 مرفوض | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT (UVR GUI) / none stated ❓ |
| 🎵 إزالة الموسيقى | [BS-RoFormer viperx 1297 (and 1296)](../categories/01-music-removal/README.ar.md#bs-roformer-viperx-1297) | 🔵 مُقاس | ❌ | ❌ | ❌ | ✅ | ✅ | MIT (lucidrains BS-RoFormer, ZFTurbo MSST) / none stated ❓ |
| 🎵 إزالة الموسيقى | [Mel-Band RoFormer (Kim vocals)](../categories/01-music-removal/README.ar.md#mel-band-roformer-kim) | 🔵 مُقاس | ❌ | ❌ | ❌ | ✅ | ✅ | MIT (lucidrains / ZFTurbo implementations) / MIT (Hugging Face model card) |
| 🎵 إزالة الموسيقى | [Bandit v2 (DnR v3, multilingual)](../categories/01-music-removal/README.ar.md#bandit-v2) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | Apache-2.0 / CC-BY-SA-4.0 ⚠️ |
| 🔎 كشف الموسيقى | [YAMNet](../categories/02-music-detection/README.ar.md#yamnet) | 🟢 مستخدم فعليًا | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🔎 كشف الموسيقى | [CED-Tiny](../categories/02-music-detection/README.ar.md#ced-tiny) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | GPL-3.0 / Apache-2.0 |
| 🔎 كشف الموسيقى | [inaSpeechSegmenter](../categories/02-music-detection/README.ar.md#ina-speech-segmenter) | 🔵 مُقاس | ❌ | ❌ | ✅ | ✅ | ✅ | MIT |
| 🔎 كشف الموسيقى | [PANNs CNN14](../categories/02-music-detection/README.ar.md#panns-cnn14) | 🔵 مُقاس | ❌ | ❌ | ✅ | ✅ | ✅ | MIT / CC-BY-4.0 |
| 🔎 كشف الموسيقى | [EfficientAT mn04 / mn05](../categories/02-music-detection/README.ar.md#efficientat-mn04) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT |
| 🔎 كشف الموسيقى | [EfficientAT mn10](../categories/02-music-detection/README.ar.md#efficientat-mn10) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT |
| 🔎 كشف الموسيقى | [TVSM CRNN (speech and music activity)](../categories/02-music-detection/README.ar.md#tvsm-crnn) | ⚪ مرشّح | ❔ | ❔ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🔎 كشف الموسيقى | [PretrainedSED frame_mn06 / frame_mn10](../categories/02-music-detection/README.ar.md#pretrainedsed-mn06) | 🔴 مرفوض | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT |
| 🔎 كشف الموسيقى | [BEATs](../categories/02-music-detection/README.ar.md#beats) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT / not stated ❓ |
| 🔎 كشف الموسيقى | [CED-Base](../categories/02-music-detection/README.ar.md#ced-base) | ⚪ مرشّح | ❌ | 🟡 | 🟡 | ✅ | ✅ | GPL-3.0 / Apache-2.0 |
| 🔎 كشف الموسيقى | [LAION CLAP](../categories/02-music-detection/README.ar.md#laion-clap) | ⚪ مرشّح | ❌ | 🟡 | 🟡 | ✅ | ✅ | CC0-1.0 / Apache-2.0 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [InsightFace genderage (buffalo_l)](../categories/03-gender-recognition/README.ar.md#insightface-genderage) | 🟢 مستخدم فعليًا | ✅ | ✅ | ✅ | ✅ | ✅ | MIT / Non-commercial research only ⛔ |
| 🚻 التعرف على الذكر والأنثى (صورة) | [Sitr MobileNetV3-Large 128 (distilled face gender)](../categories/03-gender-recognition/README.ar.md#sitr-mnv3l-128) | 🟢 مستخدم فعليًا | ✅ | ✅ | ✅ | ✅ | ✅ | GPL-3.0 ⚠️ |
| 🚻 التعرف على الذكر والأنثى (صورة) | [PaddleClas PULC person_attribute (PP-LCNet)](../categories/03-gender-recognition/README.ar.md#pulc-person-attribute) | ⚪ مرشّح | ✅ | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [YOLO-Wholebody34 male/female classes (PINTO)](../categories/03-gender-recognition/README.ar.md#yolo-wholebody34-gender) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | MIT |
| 🚻 التعرف على الذكر والأنثى (صورة) | [FairFace gender ViT-B/16 (dima806)](../categories/03-gender-recognition/README.ar.md#fairface-vit-dima806) | 🟢 مستخدم فعليًا | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [SigLIP2 zero-shot on body crops (base-patch16-256)](../categories/03-gender-recognition/README.ar.md#siglip2-zero-shot) | 🟢 مستخدم فعليًا | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [CLIP / OpenCLIP zero-shot (ViT-B/32, ViT-L/14)](../categories/03-gender-recognition/README.ar.md#openclip-zero-shot) | ⚪ مرشّح | 🟡 | 🟡 | 🟡 | ✅ | ✅ | MIT |
| 🚻 التعرف على الذكر والأنثى (صورة) | [Meta Perception Encoder (PE-Core) + linear probe](../categories/03-gender-recognition/README.ar.md#pe-core-linear-probe) | ⚪ مرشّح | ❔ | ❔ | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [MiVOLO v2 (face + body)](../categories/03-gender-recognition/README.ar.md#mivolo-v2) | 🔴 مرفوض | ❌ | ❌ | 🟡 | 🟡 | ✅ | Apache-2.0 / CC BY-NC 4.0 ⛔ |
| 🙂 كشف الوجوه (لحجبها) | [Apple Vision face detection](../categories/04-face-detection/README.ar.md#apple-vision-face) 🍎 | 🟢 مستخدم فعليًا | ✅ | ❌ | 🟡 | ✅ | ❌ | Apple OS API 🔒 |
| 🙂 كشف الوجوه (لحجبها) | [Google ML Kit Face Detection](../categories/04-face-detection/README.ar.md#mlkit-face) 🤖🍎 | 🟢 مستخدم فعليًا | ✅ | ❌ | ❌ | ❌ | ❌ | Proprietary (Google APIs ToS) 🔒 |
| 🙂 كشف الوجوه (لحجبها) | [YuNet 2023mar (OpenCV Zoo)](../categories/04-face-detection/README.ar.md#yunet) | 🟢 مستخدم فعليًا | ✅ | ✅ | ✅ | ✅ | ✅ | MIT |
| 🙂 كشف الوجوه (لحجبها) | [BlazeFace full-range (and sparse)](../categories/04-face-detection/README.ar.md#blazeface-full-range) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🙂 كشف الوجوه (لحجبها) | [CenterFace](../categories/04-face-detection/README.ar.md#centerface) | ⚪ مرشّح | ✅ | 🟡 | ✅ | ✅ | ✅ | MIT |
| 🙂 كشف الوجوه (لحجبها) | [SCRFD-2.5G](../categories/04-face-detection/README.ar.md#scrfd-2.5g) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | MIT / InsightFace non-commercial research only ⛔ |
| 🙂 كشف الوجوه (لحجبها) | [SCRFD-10G (InsightFace det_10g)](../categories/04-face-detection/README.ar.md#scrfd-10g) | 🟢 مستخدم فعليًا | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT / InsightFace non-commercial research only ⛔ |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [YOLO11n-seg (Ultralytics)](../categories/05-person-segmentation/README.ar.md#yolo11n-seg) | 🟢 مستخدم فعليًا | ✅ | 🟡 | ✅ | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [YOLOX-Nano](../categories/05-person-segmentation/README.ar.md#yolox-nano) | 🟢 مستخدم فعليًا | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [D-FINE-N](../categories/05-person-segmentation/README.ar.md#d-fine-n) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [PP-PicoDet XS / S / M / L](../categories/05-person-segmentation/README.ar.md#pp-picodet) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [YOLO-Wholebody34 N / T / S / C / E (PINTO)](../categories/05-person-segmentation/README.ar.md#yolo-wholebody34) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | MIT |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [YOLOX-S](../categories/05-person-segmentation/README.ar.md#yolox-s) | 🟢 مستخدم فعليًا | 🟡 | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [MediaPipe Selfie Multiclass 256](../categories/05-person-segmentation/README.ar.md#mediapipe-selfie-multiclass) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [RTMDet-Ins tiny / s / m](../categories/05-person-segmentation/README.ar.md#rtmdet-ins-s) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [D-FINE-S](../categories/05-person-segmentation/README.ar.md#d-fine-s) | 🟢 مستخدم فعليًا | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [Faster R-CNN ResNet-50 FPN v2 (torchvision)](../categories/05-person-segmentation/README.ar.md#faster-rcnn-r50-fpn-v2) | 🟢 مستخدم فعليًا | ❌ | ❌ | 🟡 | ✅ | ✅ | BSD-3-Clause |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [RF-DETR Nano / Small / Medium / Large](../categories/05-person-segmentation/README.ar.md#rf-detr) | ⚪ مرشّح | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [RF-DETR-Seg Nano / Small / Medium / Large](../categories/05-person-segmentation/README.ar.md#rf-detr-seg) | ⚪ مرشّح | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [SAM 2.1 tiny (also small / base+ / large)](../categories/05-person-segmentation/README.ar.md#sam2.1-tiny) | ⚪ مرشّح | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🎯 التتبع (ثبات التغطية في الفيديو) | [ByteTrack](../categories/06-tracking/README.ar.md#bytetrack) | 🟢 مستخدم فعليًا | ✅ | ✅ | ✅ | ✅ | ✅ | MIT |
| 🎯 التتبع (ثبات التغطية في الفيديو) | [roboflow/trackers (SORT, ByteTrack, OC-SORT, C-BIoU, BoT-SORT, McByte)](../categories/06-tracking/README.ar.md#roboflow-trackers) | ⚪ مرشّح | ❌ | ❌ | ✅ | ✅ | ✅ | Apache-2.0 / varies (optional Re-ID / SAM / Cutie for McByte) |
| 🎯 التتبع (ثبات التغطية في الفيديو) | [EdgeTAM](../categories/06-tracking/README.ar.md#edgetam) | ⚪ مرشّح | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🎯 التتبع (ثبات التغطية في الفيديو) | [SAM 2.1 video propagation](../categories/06-tracking/README.ar.md#sam2-video-predictor) | ⚪ مرشّح | ❌ | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚫 كشف المشاهد غير المحتشمة | [GantMan nsfw_model MobileNetV2 1.4-224](../categories/07-nsfw/README.ar.md#gantman-mobilenetv2) | 🟢 مستخدم فعليًا | ✅ | ✅ | ✅ | ✅ | ✅ | MIT |
| 🚫 كشف المشاهد غير المحتشمة | [MobileNetV4-Conv-S NSFW (taufiqdp)](../categories/07-nsfw/README.ar.md#mobilenetv4-s-nsfw) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🚫 كشف المشاهد غير المحتشمة | [OwenElliott image-safety-classifier (SwiftFormer xs/s/m/l)](../categories/07-nsfw/README.ar.md#owenelliott-image-safety-classifier) | 🔵 مُقاس | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT |
| 🚫 كشف المشاهد غير المحتشمة | [Marqo nsfw-image-detection-384 (ViT-Tiny)](../categories/07-nsfw/README.ar.md#marqo-nsfw-384) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🚫 كشف المشاهد غير المحتشمة | [viddexa nsfw-detection-2 (nano / mini)](../categories/07-nsfw/README.ar.md#viddexa-nsfw-detection-2) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🚫 كشف المشاهد غير المحتشمة | [AdamCodd vit-base-nsfw-detector](../categories/07-nsfw/README.ar.md#adamcodd-vit-nsfw) | ⚪ مرشّح | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚫 كشف المشاهد غير المحتشمة | [Freepik nsfw_image_detector (EVA02-B)](../categories/07-nsfw/README.ar.md#freepik-nsfw-eva02) | ⚪ مرشّح | ❌ | 🟡 | 🟡 | ✅ | ✅ | MIT |
| 🗣️ جنس الصوت | [CAM++ gender classifier with confidence gate (AswanthCManoj)](../categories/08-voice-gender/README.ar.md#campplus-gender) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | none stated ❓ |
| 🗣️ جنس الصوت | [ECAPA-TDNN voice gender classifier (JaesungHuh)](../categories/08-voice-gender/README.ar.md#ecapa-voice-gender) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | MIT |
| 🗣️ جنس الصوت | [Common-Voice-Gender-Detection (prithivMLmods, wav2vec2-base)](../categories/08-voice-gender/README.ar.md#prithivmlmods-common-voice-gender) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🗣️ جنس الصوت | [inaSpeechSegmenter (speech / music / noise + female / male)](../categories/08-voice-gender/README.ar.md#ina-speech-segmenter-gender) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT |
| 🗣️ جنس الصوت | [Speaker Gender (EmpirioLabs, XLS-R 300M)](../categories/08-voice-gender/README.ar.md#empiriolabs-speaker-gender) | ⚪ مرشّح | ❌ | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |

### الأولوية: متوسطة (96)

| الفئة | النموذج | الحالة | 📱 | 🌐 | 💻 | 🎮 | ☁️ | الترخيص |
|---|---|---|---|---|---|---|---|---|
| 🎵 إزالة الموسيقى | [Spleeter 2-stem (also 4- and 5-stem)](../categories/01-music-removal/README.ar.md#spleeter-2stems) | 🟢 مستخدم فعليًا | ✅ | ✅ | ✅ | ✅ | ✅ | MIT / MIT (released with the MIT repo) |
| 🎵 إزالة الموسيقى | [Apple AUAudioMix (system audio unit)](../categories/01-music-removal/README.ar.md#apple-auaudiomix) 🍎 | ⚪ مرشّح | 🟡 | ❌ | 🟡 | 🟡 | ❌ | proprietary OS API / proprietary, built into the OS 🔒 |
| 🎵 إزالة الموسيقى | [DeepFilterNet 2 / 3](../categories/01-music-removal/README.ar.md#deepfilternet) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | MIT OR Apache-2.0 |
| 🎵 إزالة الموسيقى | [Musicless website model (band-split GRU)](../categories/01-music-removal/README.ar.md#musicless-website-model) | 🟢 مستخدم فعليًا | 🟡 | ✅ | ✅ | ✅ | ✅ | MIT (website) / not stated ❓ |
| 🎵 إزالة الموسيقى | [UVR MDX-Net Kim Vocal 2 (and Kim Vocal 1)](../categories/01-music-removal/README.ar.md#uvr-mdx-net-kim-vocal-2) | 🔴 مرفوض | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT (UVR GUI) / none stated ❓ |
| 🎵 إزالة الموسيقى | [DTTNet (vocals)](../categories/01-music-removal/README.ar.md#dttnet) | 🔵 مُقاس | 🟡 | ❔ | 🟡 | ✅ | ✅ | Apache-2.0 / none stated ❓ |
| 🎵 إزالة الموسيقى | [BandIt Plus (DnR, ZFTurbo MSST)](../categories/01-music-removal/README.ar.md#bandit-plus-dnr) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT / none stated ❓ |
| 🎵 إزالة الموسيقى | [becruily Mel-Band / BS-RoFormer models (vocals, deux, karaoke, 124-band duality)](../categories/01-music-removal/README.ar.md#mel-roformer-becruily) | ⚪ مرشّح | ❌ | ❌ | ❌ | ✅ | ✅ | MIT (ZFTurbo MSST) / none stated ❓ |
| 🎵 إزالة الموسيقى | [Kim Mel-Band RoFormer fine-tunes by unwa (FT, Big Beta, InstVoc Duality, BS HyperACE…)](../categories/01-music-removal/README.ar.md#mel-roformer-unwa) | ⚪ مرشّح | ❌ | ❌ | ❌ | ✅ | ✅ | MIT (ZFTurbo MSST) / none stated ❓ |
| 🎵 إزالة الموسيقى | [MDX23C-8KFFT-InstVoc HQ](../categories/01-music-removal/README.ar.md#mdx23c) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT / none stated ❓ |
| 🎵 إزالة الموسيقى | [Mini-BS-RoFormer V2 (46.8M)](../categories/01-music-removal/README.ar.md#mini-bs-roformer-v2) | ⚪ مرشّح | ❌ | ❔ | 🟡 | ✅ | ✅ | CC-BY-NC-4.0 ⛔ |
| 🎵 إزالة الموسيقى | [MRX (Cocktail Fork)](../categories/01-music-removal/README.ar.md#mrx-cocktail-fork) | ⚪ مرشّح | ❔ | ❔ | 🟡 | ✅ | ✅ | MIT |
| 🎵 إزالة الموسيقى | [SCNet large / XL / XL IHF](../categories/01-music-removal/README.ar.md#scnet-xl) | ⚪ مرشّح | ❌ | ❔ | 🟡 | ✅ | ✅ | MIT / none stated ❓ |
| 🎵 إزالة الموسيقى | [HT-Demucs v4 fine-tuned (htdemucs_ft)](../categories/01-music-removal/README.ar.md#htdemucs-ft) | 🔴 مرفوض | ❌ | 🟡 | 🟡 | ✅ | ✅ | MIT / research only (maintainer statement) ⛔ |
| 🎵 إزالة الموسيقى | [SAM Audio (small / base / large)](../categories/01-music-removal/README.ar.md#sam-audio) | ⚪ مرشّح | ❌ | ❌ | ❌ | 🟡 | ✅ | SAM License / SAM License (gated) 📜 |
| 🔎 كشف الموسيقى | [Apple SoundAnalysis built-in classifier](../categories/02-music-detection/README.ar.md#apple-soundanalysis) 🍎 | ⚪ مرشّح | ✅ | ❌ | 🟡 | ✅ | ❌ | Apple SDK terms 🔒 |
| 🔎 كشف الموسيقى | [Silero VAD](../categories/02-music-detection/README.ar.md#silero-vad) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | MIT |
| 🔎 كشف الموسيقى | [CED-Mini / CED-Small](../categories/02-music-detection/README.ar.md#ced-mini) | ⚪ مرشّح | 🟡 | ✅ | ✅ | ✅ | ✅ | GPL-3.0 / Apache-2.0 |
| 🔎 كشف الموسيقى | [inaVAMOS](../categories/02-music-detection/README.ar.md#inavamos) | 🔴 مرفوض | ❌ | ❌ | ✅ | ✅ | ✅ | Pantagruel Research-only License ⛔ |
| 🔎 كشف الموسيقى | [AST (Audio Spectrogram Transformer)](../categories/02-music-detection/README.ar.md#ast) | ⚪ مرشّح | ❌ | 🟡 | 🟡 | ✅ | ✅ | BSD-3-Clause |
| 🔎 كشف الموسيقى | [MTUCI MusicDetection (WavLM)](../categories/02-music-detection/README.ar.md#mtuci-music-detection) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | CC-BY-NC-4.0 ⛔ |
| 🔎 كشف الموسيقى | [Whisper-AT](../categories/02-music-detection/README.ar.md#whisper-at) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | BSD-2-Clause |
| 🚻 التعرف على الذكر والأنثى (صورة) | [face-gender-lcnet-050 (kunkunlin1221)](../categories/03-gender-recognition/README.ar.md#face-gender-lcnet-050) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [ML Kit GenAI Prompt API (Gemini Nano on AICore)](../categories/03-gender-recognition/README.ar.md#mlkit-genai-prompt) 🤖 | ⚪ مرشّح | 🟡 | ❌ | ❌ | ❌ | ❌ | ML Kit GenAI terms / Proprietary (Gemini Nano, not downloadable) 🔒 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [MobileCLIP / MobileCLIP2 zero-shot (S0)](../categories/03-gender-recognition/README.ar.md#mobileclip-zero-shot) | 🔴 مرفوض | ✅ | ✅ | ✅ | ✅ | ✅ | Apple custom licence (repo LICENSE) / Apple AMLR (research use) ⛔ |
| 🚻 التعرف على الذكر والأنثى (صورة) | [Chrome Prompt API with image input (Gemini Nano)](../categories/03-gender-recognition/README.ar.md#chrome-prompt-api) 🧭 | ⚪ مرشّح | ❌ | 🟡 | 🟡 | 🟡 | ❌ | Browser API (W3C WebML CG draft) / Proprietary (Gemini Nano, not downloadable) 🔒 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [face-api.js age_gender_model](../categories/03-gender-recognition/README.ar.md#face-api-js-age-gender) | ⚪ مرشّح | 🟡 | ✅ | ✅ | ✅ | ✅ | MIT / MIT (bundled) |
| 🚻 التعرف على الذكر والأنثى (صورة) | [Human (vladmandic) face description models](../categories/03-gender-recognition/README.ar.md#human-js-gender) | 🔴 مرفوض | 🟡 | ✅ | ✅ | ✅ | ✅ | MIT / inherited from each original model ❓ |
| 🚻 التعرف على الذكر والأنثى (صورة) | [FairFace ResNet-34 (official)](../categories/03-gender-recognition/README.ar.md#fairface-resnet34) | 🔴 مرفوض | 🟡 | 🟡 | ✅ | ✅ | ✅ | none stated ❓ |
| 🚻 التعرف على الذكر والأنثى (صورة) | [Awiros person-attribute-recognition (ConvNeXt V2 Tiny)](../categories/03-gender-recognition/README.ar.md#awiros-person-attribute) | ⚪ مرشّح | 🟡 | 🟡 | 🟡 | ✅ | ✅ | other / other (custom terms) ❓ |
| 🚻 التعرف على الذكر والأنثى (صورة) | [Florence-2 (base / large)](../categories/03-gender-recognition/README.ar.md#florence-2) | ⚪ مرشّح | 🟡 | 🟡 | 🟡 | ✅ | ✅ | MIT |
| 🚻 التعرف على الذكر والأنثى (صورة) | [Gemma 4 E2B / E4B](../categories/03-gender-recognition/README.ar.md#gemma-4-e2b) | ⚪ مرشّح | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [MiVOLO v1 (mivolo_d1, 224)](../categories/03-gender-recognition/README.ar.md#mivolo-v1) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | Apache-2.0 / none stated (Google Drive release) ❓ |
| 🚻 التعرف على الذكر والأنثى (صورة) | [Moondream 2](../categories/03-gender-recognition/README.ar.md#moondream2) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [NTQAI pedestrian_gender_recognition (BEiT-base)](../categories/03-gender-recognition/README.ar.md#ntqai-pedestrian-gender) | ⚪ مرشّح | ❌ | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [Qwen3-VL-2B / 4B](../categories/03-gender-recognition/README.ar.md#qwen3-vl-2b) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [Qwen3.5-0.8B (multimodal)](../categories/03-gender-recognition/README.ar.md#qwen3-5-0-8b) | ⚪ مرشّح | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🙂 كشف الوجوه (لحجبها) | [deepghs anime_face_detection (YOLOv8 n / s)](../categories/04-face-detection/README.ar.md#deepghs-anime-face) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | MIT / MIT on the card; AGPL-3.0 in practice ⚠️ |
| 🙂 كشف الوجوه (لحجبها) | [Lightweight-Face-Detection (Qualcomm AI Hub)](../categories/04-face-detection/README.ar.md#qualcomm-lightweight-face) | ⚪ مرشّح | ✅ | 🟡 | ✅ | ✅ | ✅ | BSD-3-Clause |
| 🙂 كشف الوجوه (لحجبها) | [MediaPipe Face Detector task](../categories/04-face-detection/README.ar.md#mediapipe-face-detector) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | 🟡 | Apache-2.0 |
| 🙂 كشف الوجوه (لحجبها) | [RetinaFace MobileNet-0.25](../categories/04-face-detection/README.ar.md#retinaface-mnet025) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | MIT |
| 🙂 كشف الوجوه (لحجبها) | [SCRFD-500M](../categories/04-face-detection/README.ar.md#scrfd-500m) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | MIT / InsightFace non-commercial research only ⛔ |
| 🙂 كشف الوجوه (لحجبها) | [YOLO-face family (YOLO11 / 12 / 26, akanametov)](../categories/04-face-detection/README.ar.md#yolo26n-face) | ⚪ مرشّح | ✅ | 🟡 | ✅ | ✅ | ✅ | GPL-3.0 / AGPL-3.0 ⚠️ |
| 🙂 كشف الوجوه (لحجبها) | [YOLOv5-Face (n-0.5 to l)](../categories/04-face-detection/README.ar.md#yolov5-face) | ⚪ مرشّح | ✅ | 🟡 | ✅ | ✅ | ✅ | GPL-3.0 ⚠️ |
| 🙂 كشف الوجوه (لحجبها) | [YOLOv8n-face](../categories/04-face-detection/README.ar.md#yolov8n-face) | ⚪ مرشّح | ✅ | 🟡 | ✅ | ✅ | ✅ | GPL-3.0 / AGPL-3.0 ⚠️ |
| 🙂 كشف الوجوه (لحجبها) | [YuNet 2026may (dynamic input)](../categories/04-face-detection/README.ar.md#yunet-2026may) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | MIT |
| 🙂 كشف الوجوه (لحجبها) | [DamoFD (0.5G / 2.5G / 10G / 34G)](../categories/04-face-detection/README.ar.md#damofd) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🙂 كشف الوجوه (لحجبها) | [RetinaFace ResNet-50](../categories/04-face-detection/README.ar.md#retinaface-r50) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT |
| 🙂 كشف الوجوه (لحجبها) | [YOLO Face+Person Detector (YOLOv8x)](../categories/04-face-detection/README.ar.md#yolo-face-person) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [Apple Vision human rectangles (VNDetectHumanRectanglesRequest)](../categories/05-person-segmentation/README.ar.md#apple-vision-human-rectangles) 🍎 | 🔵 مُقاس | ✅ | ❌ | 🟡 | ✅ | ❌ | Apple SDK 🔒 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [Apple Vision person segmentation (VNGeneratePersonSegmentationRequest)](../categories/05-person-segmentation/README.ar.md#apple-vision-person-segmentation) 🍎 | 🔵 مُقاس | ✅ | ❌ | 🟡 | ✅ | ❌ | Apple SDK 🔒 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [YOLO11n / s / m detect (Ultralytics)](../categories/05-person-segmentation/README.ar.md#yolo11n) | 🔵 مُقاس | ✅ | 🟡 | ✅ | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [YOLO26n / s / m detect (Ultralytics)](../categories/05-person-segmentation/README.ar.md#yolo26n) | 🔵 مُقاس | ✅ | ✅ | ✅ | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [YOLO26n / s / m-seg (Ultralytics)](../categories/05-person-segmentation/README.ar.md#yolo26n-seg) | 🔵 مُقاس | ✅ | 🟡 | ✅ | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [DEIMv2 Atto / Femto / Pico / N / S](../categories/05-person-segmentation/README.ar.md#deimv2) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | DEIMv2 License / DEIMv2 License (non-commercial) ⛔ |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [MediaPipe Object Detector (EfficientDet-Lite0 / SSD-MobileNetV2)](../categories/05-person-segmentation/README.ar.md#mediapipe-efficientdet-lite0) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [MediaPipe Selfie Segmenter (square / landscape)](../categories/05-person-segmentation/README.ar.md#mediapipe-selfie-segmenter) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [RTMDet tiny / s / m (detect)](../categories/05-person-segmentation/README.ar.md#rtmdet) | ⚪ مرشّح | ✅ | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [YOLOX-Tiny](../categories/05-person-segmentation/README.ar.md#yolox-tiny) | 🔴 مرفوض | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [MobileSAM / MobileSAMv2](../categories/05-person-segmentation/README.ar.md#mobilesam) | ⚪ مرشّح | 🟡 | ✅ | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [Robust Video Matting (RVM) MobileNetV3 / ResNet50](../categories/05-person-segmentation/README.ar.md#robust-video-matting) | ⚪ مرشّح | 🟡 | ✅ | 🟡 | ✅ | ✅ | GPL-3.0 ⚠️ |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [deepghs anime_person_detection](../categories/05-person-segmentation/README.ar.md#deepghs-anime-person) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT / MIT (model card) / AGPL in practice ⚠️ |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [DEIM (D-FINE / RT-DETRv2 based) N / S / M](../categories/05-person-segmentation/README.ar.md#deim-d-fine) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [YOLO (MultimediaTechLab, MIT YOLOv9/v7)](../categories/05-person-segmentation/README.ar.md#yolo-multimediatechlab) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [RT-DETRv2 R18 (also RT-DETR R18/R34)](../categories/05-person-segmentation/README.ar.md#rt-detrv2-r18) | 🔵 مُقاس | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [RT-DETRv4 S / M / L / X](../categories/05-person-segmentation/README.ar.md#rt-detrv4) | ⚪ مرشّح | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [YOLO-World v2.1 S / M / L / X](../categories/05-person-segmentation/README.ar.md#yolo-world) | ⚪ مرشّح | 🟡 | 🟡 | 🟡 | ✅ | ✅ | GPL-3.0 ⚠️ |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [SAM 3 / SAM 3.1](../categories/05-person-segmentation/README.ar.md#sam3) | ⚪ مرشّح | ❌ | ❌ | ❌ | 🟡 | ✅ | SAM License / SAM License (gated) 📜 |
| 🎯 التتبع (ثبات التغطية في الفيديو) | [ML Kit face tracking IDs (enableTracking)](../categories/06-tracking/README.ar.md#mlkit-face-tracking) 🤖🍎 | 🟢 مستخدم فعليًا | ✅ | ❌ | ❌ | ❌ | ❌ | ML Kit terms 🔒 |
| 🎯 التتبع (ثبات التغطية في الفيديو) | [Naqi IoU tracker with hold and track-level gender vote](../categories/06-tracking/README.ar.md#naqi-iou-tracker) | 🟢 مستخدم فعليًا | ✅ | ✅ | ✅ | ✅ | ✅ | GPL-3.0 (core, Android); Naqi Personal Non-Commercial (Apple app) ⛔ |
| 🎯 التتبع (ثبات التغطية في الفيديو) | [OC-SORT (and Deep OC-SORT)](../categories/06-tracking/README.ar.md#oc-sort) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | MIT |
| 🎯 التتبع (ثبات التغطية في الفيديو) | [BoT-SORT (optional Re-ID)](../categories/06-tracking/README.ar.md#bot-sort) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT / varies (Re-ID model) |
| 🎯 التتبع (ثبات التغطية في الفيديو) | [EfficientTAM](../categories/06-tracking/README.ar.md#efficienttam) | ⚪ مرشّح | 🟡 | ❔ | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚫 كشف المشاهد غير المحتشمة | [NudeNet v3 detector (320n)](../categories/07-nsfw/README.ar.md#nudenet-v3) | 🔵 مُقاس | ✅ | ✅ | ✅ | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🚫 كشف المشاهد غير المحتشمة | [Apple Foundation Models image input (modesty check)](../categories/07-nsfw/README.ar.md#apple-foundation-models-modesty) 🍎 | ⚪ مرشّح | 🟡 | ❌ | ❌ | 🟡 | ❌ | Apple SDK 🔒 |
| 🚫 كشف المشاهد غير المحتشمة | [Apple Vision image classifier (ClassifyImageRequest)](../categories/07-nsfw/README.ar.md#apple-vision-classify-image) 🍎 | ⚪ مرشّح | ✅ | ❌ | 🟡 | ✅ | ❌ | Apple SDK 🔒 |
| 🚫 كشف المشاهد غير المحتشمة | [ML Kit GenAI Prompt API as a modesty check (Gemini Nano)](../categories/07-nsfw/README.ar.md#mlkit-genai-prompt-nsfw) 🤖 | ⚪ مرشّح | 🟡 | ❌ | ❌ | ❌ | ❌ | ML Kit GenAI terms / Proprietary (Gemini Nano, not downloadable) 🔒 |
| 🚫 كشف المشاهد غير المحتشمة | [Chrome Prompt API as a modesty check (Gemini Nano)](../categories/07-nsfw/README.ar.md#chrome-prompt-api-nsfw) 🧭 | ⚪ مرشّح | ❌ | 🟡 | 🟡 | 🟡 | ❌ | Browser API (W3C WebML CG draft) / Proprietary (Gemini Nano, not downloadable) 🔒 |
| 🚫 كشف المشاهد غير المحتشمة | [NSFWJS](../categories/07-nsfw/README.ar.md#nsfwjs) | ⚪ مرشّح | 🟡 | ✅ | ✅ | ✅ | 🟡 | MIT |
| 🚫 كشف المشاهد غير المحتشمة | [SegFormer-B0 clothes (mattmdjaga)](../categories/07-nsfw/README.ar.md#segformer-b0-clothes) | ⚪ مرشّح | 🟡 | ✅ | ✅ | ✅ | ✅ | Apache-2.0 / MIT (card) ❓ |
| 🚫 كشف المشاهد غير المحتشمة | [Falconsai nsfw_image_detection (ViT-B/16)](../categories/07-nsfw/README.ar.md#falconsai-nsfw-vit) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🚫 كشف المشاهد غير المحتشمة | [Windows AI Image Description (ImageDescriptionGenerator)](../categories/07-nsfw/README.ar.md#windows-image-description) 🪟 | ⚪ مرشّح | ❌ | ❌ | 🟡 | ❌ | ❌ | Windows App SDK / Windows OS component 🔒 |
| 🚫 كشف المشاهد غير المحتشمة | [YOLO26s NSFW body-region detector (Pakaho-q1)](../categories/07-nsfw/README.ar.md#pakaho-yolo26s-nsfw) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🚫 كشف المشاهد غير المحتشمة | [NudeNet v3 detector (640m)](../categories/07-nsfw/README.ar.md#nudenet-v3-640m) | 🔵 مُقاس | 🟡 | 🟡 | 🟡 | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🚫 كشف المشاهد غير المحتشمة | [LAION CLIP-based NSFW Detector](../categories/07-nsfw/README.ar.md#laion-clip-nsfw) | ⚪ مرشّح | ❌ | 🟡 | 🟡 | ✅ | ✅ | MIT |
| 🚫 كشف المشاهد غير المحتشمة | [LlavaGuard v1.2 0.5B-OV](../categories/07-nsfw/README.ar.md#llavaguard-0-5b) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | unclear ❓ |
| 🚫 كشف المشاهد غير المحتشمة | [SegFormer-B2 clothes (mattmdjaga)](../categories/07-nsfw/README.ar.md#segformer-b2-clothes) | ⚪ مرشّح | ❌ | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 / NVIDIA SegFormer licence (non-commercial) ⛔ |
| 🚫 كشف المشاهد غير المحتشمة | [siglip2-x256-explicit-content](../categories/07-nsfw/README.ar.md#siglip2-explicit-content) | ⚪ مرشّح | ❌ | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚫 كشف المشاهد غير المحتشمة | [ShieldGemma 2 (4B)](../categories/07-nsfw/README.ar.md#shieldgemma-2) | ⚪ مرشّح | ❌ | ❌ | ❌ | 🟡 | ✅ | Gemma Terms of Use 📜 |
| 🚫 كشف المشاهد غير المحتشمة | [VisionGuardrail 4B / 9B](../categories/07-nsfw/README.ar.md#visionguardrail-4b) | ⚪ مرشّح | ❌ | ❌ | 🟡 | 🟡 | ✅ | Apache-2.0 |
| 🗣️ جنس الصوت | [Pitch (F0) threshold heuristic (pYIN / CREPE / autocorrelation)](../categories/08-voice-gender/README.ar.md#pitch-f0-heuristic) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | ISC (librosa), MIT (torchcrepe) / MIT (CREPE); none for pYIN |
| 🗣️ جنس الصوت | [Essentia singing-voice gender (Discogs-EffNet / MusiCNN / YAMNet heads)](../categories/08-voice-gender/README.ar.md#essentia-singing-voice-gender) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | AGPL-3.0 / CC-BY-NC-SA-4.0 ⛔ |
| 🗣️ جنس الصوت | [SpeechBrain ECAPA embeddings + SVM gender (griko)](../categories/08-voice-gender/README.ar.md#ecapa-svm-gender-griko) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🗣️ جنس الصوت | [wav2vec2 XLSR-53 gender recognition (alefiury)](../categories/08-voice-gender/README.ar.md#wav2vec2-gender-alefiury) | ⚪ مرشّح | ❌ | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🗣️ جنس الصوت | [wav2vec2-large-robust age & gender, 6 layers (audEERING)](../categories/08-voice-gender/README.ar.md#audeering-w2v2-age-gender-6) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT / CC-BY-NC-SA-4.0 ⛔ |
| 🗣️ جنس الصوت | [wav2vec2-large-robust age & gender, 24 layers (audEERING)](../categories/08-voice-gender/README.ar.md#audeering-w2v2-age-gender-24) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT / CC-BY-NC-SA-4.0 ⛔ |

### الأولوية: منخفضة (133)

| الفئة | النموذج | الحالة | 📱 | 🌐 | 💻 | 🎮 | ☁️ | الترخيص |
|---|---|---|---|---|---|---|---|---|
| 🎵 إزالة الموسيقى | [RNNoise](../categories/01-music-removal/README.ar.md#rnnoise) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | BSD-3-Clause |
| 🎵 إزالة الموسيقى | [Apple AUSoundIsolation (Voice Isolation)](../categories/01-music-removal/README.ar.md#apple-ausoundisolation) 🍎 | 🔴 مرفوض | ✅ | ❌ | ✅ | ✅ | ❌ | proprietary OS API / proprietary, built into the OS 🔒 |
| 🎵 إزالة الموسيقى | [GTCRN](../categories/01-music-removal/README.ar.md#gtcrn) | 🔴 مرفوض | ✅ | ✅ | ✅ | ✅ | ✅ | MIT |
| 🎵 إزالة الموسيقى | [HT-Demucs v4 six-stem (htdemucs_6s)](../categories/01-music-removal/README.ar.md#htdemucs-6s) | ⚪ مرشّح | ❔ | 🟡 | ✅ | ✅ | ✅ | MIT / research only (maintainer statement) ⛔ |
| 🎵 إزالة الموسيقى | [Open-Unmix umxhq / umx](../categories/01-music-removal/README.ar.md#open-unmix-umxhq) | ⚪ مرشّح | ❔ | 🟡 | ✅ | ✅ | ✅ | MIT / none stated ❓ |
| 🎵 إزالة الموسيقى | [Open-Unmix umxl](../categories/01-music-removal/README.ar.md#open-unmix-umxl) | ⚪ مرشّح | ❔ | 🟡 | ✅ | ✅ | ✅ | MIT / CC-BY-NC-SA-4.0 ⛔ |
| 🎵 إزالة الموسيقى | [UVR MDX-Net Inst HQ 1-5 (and Inst Main)](../categories/01-music-removal/README.ar.md#uvr-mdx-net-inst-hq) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT (UVR GUI) / none stated ❓ |
| 🎵 إزالة الموسيقى | [Apollo (audio restoration, not a separator)](../categories/01-music-removal/README.ar.md#apollo) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | CC-BY-SA-4.0 ⚠️ |
| 🎵 إزالة الموسيقى | [AudioSep (Separate Anything You Describe)](../categories/01-music-removal/README.ar.md#audiosep) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT / none stated ❓ |
| 🎵 إزالة الموسيقى | [Band-Split RNN (BSRNN)](../categories/01-music-removal/README.ar.md#bsrnn) | ⚪ مرشّح | ❌ | ❔ | 🟡 | ✅ | ✅ | AGPL-3.0 (replication) / AGPL-3.0 (replication repo) ⚠️ |
| 🎵 إزالة الموسيقى | [BandIt (DnR v2)](../categories/01-music-removal/README.ar.md#bandit) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | Apache-2.0 / CC-BY-NC-4.0 ⛔ |
| 🎵 إزالة الموسيقى | [Banquet (query-bandit)](../categories/01-music-removal/README.ar.md#banquet) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT / CC-BY-NC-SA-4.0 ⛔ |
| 🎵 إزالة الموسيقى | [BS-RoFormer anvuew (ft1)](../categories/01-music-removal/README.ar.md#bs-roformer-anvuew) | ⚪ مرشّح | ❌ | ❔ | 🟡 | ✅ | ✅ | MIT (ZFTurbo MSST) / GPL-3.0 ⚠️ |
| 🎵 إزالة الموسيقى | [Facebook Denoiser (dns48 / dns64 / master64)](../categories/01-music-removal/README.ar.md#facebook-denoiser) | ⚪ مرشّح | ❔ | ❔ | 🟡 | ✅ | ✅ | CC-BY-NC-4.0 ⛔ |
| 🎵 إزالة الموسيقى | [Gabox Mel-Band RoFormer models (Vocals FV1-FV7, Inst v1-v10, small_inst)](../categories/01-music-removal/README.ar.md#mel-roformer-gabox) | ⚪ مرشّح | ❌ | ❌ | ❔ | ✅ | ✅ | MIT (ZFTurbo MSST) / none stated ❓ |
| 🎵 إزالة الموسيقى | [Demucs MDX models (mdx, mdx_extra, mdx_q, mdx_extra_q)](../categories/01-music-removal/README.ar.md#demucs-mdx-extra) | 🔴 مرفوض | ❌ | ❔ | 🟡 | ✅ | ✅ | MIT / research only (maintainer statement) ⛔ |
| 🎵 إزالة الموسيقى | [Hybrid Demucs v3 (hdemucs_mmi)](../categories/01-music-removal/README.ar.md#hdemucs-mmi) | 🔴 مرفوض | ❌ | ❔ | 🟡 | ✅ | ✅ | MIT / research only (maintainer statement) ⛔ |
| 🎵 إزالة الموسيقى | [MVSEP DnR v3 models (SCNet Large, Mel-Band, ensemble)](../categories/01-music-removal/README.ar.md#mvsep-dnr-v3) | ⚪ مرشّح | ❌ | ❌ | ❌ | ❌ | ✅ | proprietary service / not released 🔒 |
| 🎵 إزالة الموسيقى | [MVSEP hosted separation (ensembles, BS-RoFormer 124-band, SubRoformer…)](../categories/01-music-removal/README.ar.md#mvsep-hosted) | ⚪ مرشّح | ❌ | ❌ | ❌ | ❌ | ✅ | proprietary service / mostly not released 🔒 |
| 🎵 إزالة الموسيقى | [Band-SCNet (streaming)](../categories/01-music-removal/README.ar.md#band-scnet) | ⚪ مرشّح | ❔ | ❔ | ❔ | ❔ | ❔ | none found ❓ |
| 🎵 إزالة الموسيقى | [HS-TasNet (real-time, low latency)](../categories/01-music-removal/README.ar.md#hs-tasnet) | ⚪ مرشّح | ❔ | ❔ | ❔ | ❔ | ❔ | MIT (community implementation) / none released ❓ |
| 🔎 كشف الموسيقى | [TEN VAD](../categories/02-music-detection/README.ar.md#ten-vad) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 with Agora conditions 📜 |
| 🔎 كشف الموسيقى | [WebRTC VAD](../categories/02-music-detection/README.ar.md#webrtc-vad) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | BSD-3-Clause |
| 🔎 كشف الموسيقى | [Chrome Prompt API with audio input (Gemini Nano)](../categories/02-music-detection/README.ar.md#chrome-prompt-api-audio) 🧭 | ⚪ مرشّح | ❌ | 🟡 | ❌ | 🟡 | ❌ | Browser API (W3C WebML CG draft) / Proprietary (Gemini Nano, not downloadable) 🔒 |
| 🔎 كشف الموسيقى | [Essentia models (voice/instrumental and others)](../categories/02-music-detection/README.ar.md#essentia-models) | ⚪ مرشّح | ❔ | 🟡 | ✅ | ✅ | ✅ | AGPL-3.0 / CC-BY-NC-SA-4.0 ⛔ |
| 🔎 كشف الموسيقى | [Opus encoder speech/music classifier](../categories/02-music-detection/README.ar.md#opus-speech-music) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | BSD-3-Clause |
| 🔎 كشف الموسيقى | [PANNs MobileNetV1 / V2](../categories/02-music-detection/README.ar.md#panns-mobilenet) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT / CC-BY-4.0 |
| 🔎 كشف الموسيقى | [pyannote segmentation-3.0](../categories/02-music-detection/README.ar.md#pyannote-segmentation-3) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT |
| 🔎 كشف الموسيقى | [sherpa-onnx Zipformer audio tagging](../categories/02-music-detection/README.ar.md#sherpa-zipformer-audio-tagging) | ⚪ مرشّح | 🟡 | ❔ | ✅ | ✅ | ✅ | Apache-2.0 / not stated ❓ |
| 🔎 كشف الموسيقى | [Dasheng (base)](../categories/02-music-detection/README.ar.md#dasheng-base) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🔎 كشف الموسيقى | [EfficientAT mn40 (and mn20 / mn30)](../categories/02-music-detection/README.ar.md#efficientat-mn40) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT |
| 🔎 كشف الموسيقى | [HTS-AT](../categories/02-music-detection/README.ar.md#hts-at) | ⚪ مرشّح | ❌ | ❔ | 🟡 | ✅ | ✅ | MIT / not stated ❓ |
| 🔎 كشف الموسيقى | [MS-CLAP (Microsoft CLAP)](../categories/02-music-detection/README.ar.md#ms-clap) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT / MS-PL ⚠️ |
| 🔎 كشف الموسيقى | [PaSST](../categories/02-music-detection/README.ar.md#passt) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [Apple Foundation Models image input (gender question)](../categories/03-gender-recognition/README.ar.md#apple-foundation-models-gender) 🍎 | ⚪ مرشّح | 🟡 | ❌ | ❌ | 🟡 | ❌ | Apple SDK 🔒 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [ML Kit GenAI Image Description API](../categories/03-gender-recognition/README.ar.md#mlkit-genai-image-description) 🤖 | ⚪ مرشّح | 🟡 | ❌ | ❌ | ❌ | ❌ | ML Kit GenAI terms / Proprietary (Gemini Nano + task LoRA) 🔒 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [crangana/trained-gender (ResNet-50, FairFace)](../categories/03-gender-recognition/README.ar.md#crangana-trained-gender) | 🔴 مرفوض | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [OpenVINO age-gender-recognition-retail-0013](../categories/03-gender-recognition/README.ar.md#openvino-age-gender-retail-0013) | 🔴 مرفوض | ✅ | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [Sitr EdgeNeXt-XXS 160 (distilled face gender)](../categories/03-gender-recognition/README.ar.md#sitr-edgenext-xxs-160) | 🔴 مرفوض | ✅ | ✅ | ✅ | ✅ | ✅ | GPL-3.0 ⚠️ |
| 🚻 التعرف على الذكر والأنثى (صورة) | [Sitr MobileNetV3-Small 128 (distilled face gender)](../categories/03-gender-recognition/README.ar.md#sitr-mnv3s-128) | 🔴 مرفوض | ✅ | ✅ | ✅ | ✅ | ✅ | GPL-3.0 ⚠️ |
| 🚻 التعرف على الذكر والأنثى (صورة) | [SSR-Net gender](../categories/03-gender-recognition/README.ar.md#ssr-net-gender) | 🔴 مرفوض | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [Levi & Hassner gender_net (Caffe, Adience)](../categories/03-gender-recognition/README.ar.md#levi-hassner-gender-net) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | none stated ❓ |
| 🚻 التعرف على الذكر والأنثى (صورة) | [LFM2-VL 450M / 1.6B](../categories/03-gender-recognition/README.ar.md#lfm2-vl-450m) | ⚪ مرشّح | 🟡 | ❔ | ✅ | ✅ | ✅ | LFM Open License v1.0 📜 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [OpenVINO person-attributes-recognition-crossroad-0238](../categories/03-gender-recognition/README.ar.md#openvino-person-attributes-0238) | ⚪ مرشّح | 🟡 | ❔ | ✅ | 🟡 | 🟡 | Apache-2.0 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [SmolVLM 256M / 500M](../categories/03-gender-recognition/README.ar.md#smolvlm-256m) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [dima806/man_woman_face_image_detection (ViT-B/16)](../categories/03-gender-recognition/README.ar.md#dima806-man-woman-face) | ⚪ مرشّح | ❌ | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [FastVLM 0.5B / 1.5B (Apple)](../categories/03-gender-recognition/README.ar.md#fastvlm-0-5b) | ⚪ مرشّح | 🟡 | ❔ | 🟡 | ✅ | ✅ | Apple AMLR / Apple AMLR (research use) ⛔ |
| 🚻 التعرف على الذكر والأنثى (صورة) | [inaFaceAnalyzer (ResNet-50 age + gender)](../categories/03-gender-recognition/README.ar.md#inafaceanalyzer) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT / shipped with the package (licence not stated separately; unverified) ❓ |
| 🚻 التعرف على الذكر والأنثى (صورة) | [InternVL3.5-1B](../categories/03-gender-recognition/README.ar.md#internvl3-5-1b) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [PaliGemma 2 3B](../categories/03-gender-recognition/README.ar.md#paligemma2-3b) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | Gemma Terms of Use 📜 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [Qwen2.5-VL-3B](../categories/03-gender-recognition/README.ar.md#qwen2-5-vl-3b) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | Qwen Research License ⛔ |
| 🚻 التعرف على الذكر والأنثى (صورة) | [Rethinking of PAR (strong baselines)](../categories/03-gender-recognition/README.ar.md#rethinking-par) | ⚪ مرشّح | ❔ | ❔ | 🟡 | ✅ | ✅ | none stated ❓ |
| 🚻 التعرف على الذكر والأنثى (صورة) | [syntheticbot/clip-face-attribute-classifier (CLIP ViT-L/14)](../categories/03-gender-recognition/README.ar.md#syntheticbot-clip-face-attribute) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [abhilash88/age-gender-prediction (ViT, UTKFace)](../categories/03-gender-recognition/README.ar.md#abhilash88-age-gender) | 🔴 مرفوض | ❌ | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [DeepFace gender (VGG-Face)](../categories/03-gender-recognition/README.ar.md#deepface-gender) | 🔴 مرفوض | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT / inherited from training data (IMDB-WIKI, academic only) ⛔ |
| 🚻 التعرف على الذكر والأنثى (صورة) | [prithivMLmods Gender-Classifier-Mini (SigLIP2 fine-tune)](../categories/03-gender-recognition/README.ar.md#prithivmlmods-gender-classifier-mini) | 🔴 مرفوض | ❌ | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [rizvandwiki/gender-classification (ViT, HuggingPics)](../categories/03-gender-recognition/README.ar.md#rizvandwiki-gender-classification) | 🔴 مرفوض | 🟡 | 🟡 | 🟡 | ✅ | ✅ | none stated ❓ |
| 🚻 التعرف على الذكر والأنثى (صورة) | [Sitr Create ML scene print + logistic regression](../categories/03-gender-recognition/README.ar.md#sitr-createml-gender) | 🔴 مرفوض | 🟡 | ❌ | 🟡 | ✅ | ❌ | GPL-3.0 ⚠️ |
| 🚻 التعرف على الذكر والأنثى (صورة) | [AWS Rekognition DetectFaces (Gender)](../categories/03-gender-recognition/README.ar.md#aws-rekognition-gender) | ⚪ مرشّح | ❌ | ❌ | ❌ | ❌ | 🟡 | proprietary 🔒 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [FaceScanPaliGemma_Gender (NYU Abu Dhabi)](../categories/03-gender-recognition/README.ar.md#facescan-paligemma-gender) | ⚪ مرشّح | ❌ | ❌ | ❌ | 🟡 | ✅ | Gemma Terms of Use 📜 |
| 🚻 التعرف على الذكر والأنثى (صورة) | [LLaVA-NeXT-34B (reference VLM)](../categories/03-gender-recognition/README.ar.md#llava-next-34b) | ⚪ مرشّح | ❌ | ❌ | ❌ | ❌ | ✅ | Apache-2.0 / depends on the Yi-34B base model licence ❓ |
| 🚻 التعرف على الذكر والأنثى (صورة) | [OpenPAR toolkit (PromptPAR, SequencePAR, LLM-PAR…)](../categories/03-gender-recognition/README.ar.md#openpar) | ⚪ مرشّح | ❌ | ❌ | ❌ | 🟡 | ✅ | MIT / not stated ❓ |
| 🙂 كشف الوجوه (لحجبها) | [BlazeFace short-range (MediaPipe)](../categories/04-face-detection/README.ar.md#blazeface-short) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🙂 كشف الوجوه (لحجبها) | [lbpcascade_animeface](../categories/04-face-detection/README.ar.md#lbpcascade-animeface) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | no licence file ❓ |
| 🙂 كشف الوجوه (لحجبها) | [libfacedetection (CNN, C++)](../categories/04-face-detection/README.ar.md#libfacedetection) | ⚪ مرشّح | ✅ | 🟡 | ✅ | ✅ | ✅ | BSD-3-Clause |
| 🙂 كشف الوجوه (لحجبها) | [OpenCV Haar cascade (frontal face)](../categories/04-face-detection/README.ar.md#opencv-haar-face) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 / Intel BSD-style licence |
| 🙂 كشف الوجوه (لحجبها) | [Shape Detection API FaceDetector (browser)](../categories/04-face-detection/README.ar.md#shape-detection-face) 🧭 | ⚪ مرشّح | 🟡 | 🟡 | ❌ | ❌ | ❌ | Browser API / OS-provided 🔒 |
| 🙂 كشف الوجوه (لحجبها) | [Ultra-Light-Fast-Generic-Face-Detector-1MB (slim / RFB)](../categories/04-face-detection/README.ar.md#ulfg-1mb) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | MIT |
| 🙂 كشف الوجوه (لحجبها) | [YOLO face detection 320 (wesjos)](../categories/04-face-detection/README.ar.md#yolo-face-320) | ⚪ مرشّح | ✅ | 🟡 | ✅ | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🙂 كشف الوجوه (لحجبها) | [face-api.js (TinyFaceDetector / SSD MobileNetV1)](../categories/04-face-detection/README.ar.md#face-api-js) | ⚪ مرشّح | 🟡 | ✅ | 🟡 | 🟡 | 🟡 | MIT |
| 🙂 كشف الوجوه (لحجبها) | [vladmandic/human (BlazeFace-back + FaceMesh)](../categories/04-face-detection/README.ar.md#human-js) | ⚪ مرشّح | 🟡 | ✅ | 🟡 | 🟡 | 🟡 | MIT / various (bundled models) |
| 🙂 كشف الوجوه (لحجبها) | [Windows.Media.FaceAnalysis FaceDetector](../categories/04-face-detection/README.ar.md#windows-face-analysis) 🪟 | ⚪ مرشّح | ❌ | ❌ | ✅ | ✅ | ❌ | Windows OS API 🔒 |
| 🙂 كشف الوجوه (لحجبها) | [anime-face-detector (hysts)](../categories/04-face-detection/README.ar.md#hysts-anime-face-detector) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT |
| 🙂 كشف الوجوه (لحجبها) | [dlib face detectors (HOG and MMOD CNN)](../categories/04-face-detection/README.ar.md#dlib-face) | ⚪ مرشّح | 🟡 | ❌ | 🟡 | ✅ | ✅ | BSL-1.0 / Public domain |
| 🙂 كشف الوجوه (لحجبها) | [MTCNN](../categories/04-face-detection/README.ar.md#mtcnn) | ⚪ مرشّح | 🟡 | 🟡 | 🟡 | ✅ | ✅ | MIT / none stated ❓ |
| 🙂 كشف الوجوه (لحجبها) | [SCRFD-34G](../categories/04-face-detection/README.ar.md#scrfd-34g) | ⚪ مرشّح | ❌ | 🟡 | 🟡 | ✅ | ✅ | MIT / InsightFace non-commercial research only ⛔ |
| 🙂 كشف الوجوه (لحجبها) | [yolov8_animeface (YOLOv8x6)](../categories/04-face-detection/README.ar.md#yolov8-animeface) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🙂 كشف الوجوه (لحجبها) | [DSFD (Dual Shot Face Detector)](../categories/04-face-detection/README.ar.md#dsfd) | ⚪ مرشّح | ❌ | ❌ | ❌ | 🟡 | ✅ | Tencent academic-research-only licence ⛔ |
| 🙂 كشف الوجوه (لحجبها) | [FDLite](../categories/04-face-detection/README.ar.md#fdlite) | ⚪ مرشّح | ❔ | ❔ | ❔ | ❔ | ❔ | not published ❓ |
| 🙂 كشف الوجوه (لحجبها) | [Niqab-Face detector and dataset](../categories/04-face-detection/README.ar.md#niqab-face-detector) | ⚪ مرشّح | ❔ | ❔ | ❔ | ❔ | ❔ | not published ❓ |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [Apple Vision human body pose (DetectHumanBodyPoseRequest)](../categories/05-person-segmentation/README.ar.md#apple-vision-body-pose) 🍎 | 🔵 مُقاس | ✅ | ❌ | 🟡 | ✅ | ❌ | Apple SDK 🔒 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [YOLOv8n detect / seg (Ultralytics)](../categories/05-person-segmentation/README.ar.md#yolov8n) | 🔵 مُقاس | ✅ | 🟡 | ✅ | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [Apple Vision subject lifting (GenerateForegroundInstanceMaskRequest)](../categories/05-person-segmentation/README.ar.md#apple-vision-foreground-instance-mask) 🍎 | ⚪ مرشّح | 🟡 | ❌ | 🟡 | 🟡 | ❌ | Apple SDK 🔒 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [ML Kit Pose Detection](../categories/05-person-segmentation/README.ar.md#mlkit-pose-detection) 🤖🍎 | ⚪ مرشّح | ✅ | ❌ | ❌ | ❌ | ❌ | ML Kit terms 🔒 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [ML Kit Selfie Segmentation](../categories/05-person-segmentation/README.ar.md#mlkit-selfie-segmentation) 🤖🍎 | ⚪ مرشّح | ✅ | ❌ | ❌ | ❌ | ❌ | ML Kit terms 🔒 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [ML Kit Subject Segmentation](../categories/05-person-segmentation/README.ar.md#mlkit-subject-segmentation) 🤖 | ⚪ مرشّح | 🟡 | ❌ | ❌ | ❌ | ❌ | ML Kit terms 🔒 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [MODNet (portrait matting)](../categories/05-person-segmentation/README.ar.md#modnet) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [NanoDet-Plus](../categories/05-person-segmentation/README.ar.md#nanodet-plus) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [RF-DETR Atto / Femto / Pico](../categories/05-person-segmentation/README.ar.md#rf-detr-atto-pico) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | PML-1.0 ⛔ |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [YOLOv10 n / s / m](../categories/05-person-segmentation/README.ar.md#yolov10n) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [Apple Vision person instance masks (VNGeneratePersonInstanceMaskRequest)](../categories/05-person-segmentation/README.ar.md#apple-vision-person-instance-mask) 🍎 | 🔴 مرفوض | 🟡 | ❌ | 🟡 | 🟡 | ❌ | Apple SDK 🔒 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [MediaPipe Pose Landmarker (lite / full) as a body detector](../categories/05-person-segmentation/README.ar.md#mediapipe-pose-landmarker) | 🔴 مرفوض | ✅ | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [BodyPix 2.0 (TensorFlow.js)](../categories/05-person-segmentation/README.ar.md#bodypix) | ⚪ مرشّح | 🟡 | ✅ | 🟡 | ✅ | 🟡 | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [DeepLabV3 MobileNet (MediaPipe / torchvision)](../categories/05-person-segmentation/README.ar.md#deeplabv3-mobilenet) | ⚪ مرشّح | 🟡 | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [Windows AI Image Foreground Extractor (ImageForegroundExtractor)](../categories/05-person-segmentation/README.ar.md#windows-image-foreground-extractor) 🪟 | ⚪ مرشّح | ❌ | ❌ | 🟡 | ❌ | ❌ | Windows App SDK / Windows OS component 🔒 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [Windows AI Image Object Extractor (ImageObjectExtractor)](../categories/05-person-segmentation/README.ar.md#windows-image-object-extractor) 🪟 | ⚪ مرشّح | ❌ | ❌ | 🟡 | ❌ | ❌ | Windows App SDK / Windows OS component 🔒 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [D-FINE-M](../categories/05-person-segmentation/README.ar.md#d-fine-m) | 🔵 مُقاس | ❌ | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [RT-DETRv2 R50](../categories/05-person-segmentation/README.ar.md#rt-detrv2-r50) | 🔵 مُقاس | ❌ | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [BiRefNet (general / lite / portrait / matting)](../categories/05-person-segmentation/README.ar.md#birefnet) | ⚪ مرشّح | ❌ | 🟡 | 🟡 | ✅ | ✅ | MIT |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [EfficientSAM Ti / S](../categories/05-person-segmentation/README.ar.md#efficientsam) | ⚪ مرشّح | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [EfficientSAM3 / SAM3-LiteText](../categories/05-person-segmentation/README.ar.md#efficientsam3) | ⚪ مرشّح | ❔ | ❔ | 🟡 | ✅ | ✅ | Apache-2.0 / Apache-2.0 (tag) ❓ |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [Grounding DINO T / B](../categories/05-person-segmentation/README.ar.md#grounding-dino) | ⚪ مرشّح | ❌ | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [OWLv2 B/16 / L/14](../categories/05-person-segmentation/README.ar.md#owlv2) | ⚪ مرشّح | ❌ | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [Segment Anything (SAM) ViT-B / L / H](../categories/05-person-segmentation/README.ar.md#sam-vit) | ⚪ مرشّح | ❌ | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [YOLO12 n / s](../categories/05-person-segmentation/README.ar.md#yolo12n) | ⚪ مرشّح | 🟡 | 🟡 | 🟡 | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [YOLOX-M](../categories/05-person-segmentation/README.ar.md#yolox-m) | 🔴 مرفوض | 🟡 | 🟡 | 🟡 | ✅ | ✅ | Apache-2.0 |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [Apple Vision tap-to-segment (GenerateIterativeSegmentationRequest)](../categories/05-person-segmentation/README.ar.md#apple-vision-iterative-segmentation) 🍎 | ⚪ مرشّح | ❔ | ❌ | ❔ | ❔ | ❌ | Apple SDK 🔒 |
| 🎯 التتبع (ثبات التغطية في الفيديو) | [Sitr IoU tracker (Tracker.swift + JS port)](../categories/06-tracking/README.ar.md#sitr-iou-tracker) | 🟢 مستخدم فعليًا | ✅ | ✅ | ✅ | ✅ | ✅ | GPL-3.0 ⚠️ |
| 🎯 التتبع (ثبات التغطية في الفيديو) | [Apple Vision object tracking (VNTrackObjectRequest)](../categories/06-tracking/README.ar.md#apple-vision-track-object) 🍎 | ⚪ مرشّح | ✅ | ❌ | 🟡 | ✅ | ❌ | Apple SDK 🔒 |
| 🎯 التتبع (ثبات التغطية في الفيديو) | [ML Kit Object Detection & Tracking (STREAM_MODE IDs)](../categories/06-tracking/README.ar.md#mlkit-object-tracking) 🤖🍎 | ⚪ مرشّح | 🟡 | ❌ | ❌ | ❌ | ❌ | ML Kit terms 🔒 |
| 🎯 التتبع (ثبات التغطية في الفيديو) | [SORT](../categories/06-tracking/README.ar.md#sort) | ⚪ مرشّح | ✅ | ✅ | ✅ | ✅ | ✅ | GPL-3.0 ⚠️ |
| 🎯 التتبع (ثبات التغطية في الفيديو) | [Norfair](../categories/06-tracking/README.ar.md#norfair) | ⚪ مرشّح | ❌ | ❌ | ✅ | ✅ | ✅ | BSD-3-Clause |
| 🎯 التتبع (ثبات التغطية في الفيديو) | [BoxMOT (StrongSORT, Deep OC-SORT, BoostTrack, BoT-SORT…)](../categories/06-tracking/README.ar.md#boxmot) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | AGPL-3.0 / varies (Re-ID models) ⚠️ |
| 🎯 التتبع (ثبات التغطية في الفيديو) | [DeepSORT](../categories/06-tracking/README.ar.md#deepsort) | ⚪ مرشّح | 🟡 | 🟡 | 🟡 | ✅ | ✅ | GPL-3.0 / GPL-3.0 (repo) ⚠️ |
| 🚫 كشف المشاهد غير المحتشمة | [Android ContentSafetyManager (SafetyCore)](../categories/07-nsfw/README.ar.md#android-content-safety) 🤖 | ⚪ مرشّح | 🟡 | ❌ | ❌ | ❌ | ❌ | Android platform API / Proprietary (provider app, e.g. SafetyCore) 🔒 |
| 🚫 كشف المشاهد غير المحتشمة | [Apple SensitiveContentAnalysis](../categories/07-nsfw/README.ar.md#apple-sensitive-content-analysis) 🍎 | ⚪ مرشّح | 🟡 | ❌ | 🟡 | 🟡 | ❌ | Apple SDK 🔒 |
| 🚫 كشف المشاهد غير المحتشمة | [ML Kit Image Labeling (base model)](../categories/07-nsfw/README.ar.md#mlkit-image-labeling) 🤖🍎 | ⚪ مرشّح | ✅ | ❌ | ❌ | ❌ | ❌ | ML Kit terms 🔒 |
| 🚫 كشف المشاهد غير المحتشمة | [Lucid nsfw-4class](../categories/07-nsfw/README.ar.md#lucid-nsfw-4class) | ⚪ مرشّح | 🟡 | ✅ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🚫 كشف المشاهد غير المحتشمة | [Bumble Private Detector](../categories/07-nsfw/README.ar.md#bumble-private-detector) | ⚪ مرشّح | 🟡 | ❔ | ✅ | ✅ | ✅ | Apache-2.0 |
| 🚫 كشف المشاهد غير المحتشمة | [EraX-NSFW / EraX-Anti-NSFW (YOLO11 n/s/m)](../categories/07-nsfw/README.ar.md#erax-nsfw) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | AGPL-3.0 ⚠️ |
| 🚫 كشف المشاهد غير المحتشمة | [face-parsing.PyTorch (BiSeNet, CelebAMask-HQ)](../categories/07-nsfw/README.ar.md#face-parsing-bisenet) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT / unclear ❓ |
| 🚫 كشف المشاهد غير المحتشمة | [GantMan nsfw_model InceptionV3](../categories/07-nsfw/README.ar.md#gantman-inceptionv3) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT |
| 🚫 كشف المشاهد غير المحتشمة | [NudeNet v2 classifier and detector (legacy)](../categories/07-nsfw/README.ar.md#nudenet-v2) | ⚪ مرشّح | 🟡 | ❔ | ✅ | ✅ | ✅ | AGPL-3.0 / unclear ⚠️ |
| 🚫 كشف المشاهد غير المحتشمة | [OpenNSFW2](../categories/07-nsfw/README.ar.md#opennsfw2) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | MIT / BSD-2-Clause |
| 🚫 كشف المشاهد غير المحتشمة | [Yahoo open_nsfw](../categories/07-nsfw/README.ar.md#yahoo-open-nsfw) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | BSD-2-Clause |
| 🚫 كشف المشاهد غير المحتشمة | [giacomoarienti nsfw-classifier (ViT-B/16)](../categories/07-nsfw/README.ar.md#giacomoarienti-nsfw-classifier) | ⚪ مرشّح | ❌ | 🟡 | 🟡 | ✅ | ✅ | CC-BY-NC-ND-4.0 ⛔ |
| 🚫 كشف المشاهد غير المحتشمة | [SCHP (Self-Correction Human Parsing)](../categories/07-nsfw/README.ar.md#schp) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | MIT / unclear ❓ |
| 🚫 كشف المشاهد غير المحتشمة | [TostAI nsfw-image-detection-large (FocalNet)](../categories/07-nsfw/README.ar.md#tostai-nsfw-large) | ⚪ مرشّح | ❌ | ❔ | 🟡 | ✅ | ✅ | CC-BY-NC-SA-4.0 ⛔ |
| 🚫 كشف المشاهد غير المحتشمة | [LlavaGuard v1.2 7B-OV](../categories/07-nsfw/README.ar.md#llavaguard-7b) | ⚪ مرشّح | ❌ | ❌ | ❌ | 🟡 | ✅ | unclear ❓ |
| 🚫 كشف المشاهد غير المحتشمة | [Sapiens2 body-part segmentation (0.4B–5B)](../categories/07-nsfw/README.ar.md#sapiens2-seg) | ⚪ مرشّح | ❌ | ❌ | ❌ | 🟡 | ✅ | Sapiens2 License 📜 |
| 🗣️ جنس الصوت | [Apple Speech voice analytics (SFVoiceAnalytics pitch)](../categories/08-voice-gender/README.ar.md#apple-speech-voice-analytics) 🍎 | ⚪ مرشّح | 🟡 | ❌ | 🟡 | 🟡 | ❌ | Apple SDK 🔒 |
| 🗣️ جنس الصوت | [wav2vec2-base gender classification (7wolf)](../categories/08-voice-gender/README.ar.md#wav2vec2-base-gender-7wolf) | ⚪ مرشّح | 🟡 | 🟡 | ✅ | ✅ | ✅ | Apache-2.0 |
| 🗣️ جنس الصوت | [Vox-Profile WavLM-Large age & sex](../categories/08-voice-gender/README.ar.md#vox-profile-wavlm-age-sex) | ⚪ مرشّح | ❌ | ❌ | 🟡 | ✅ | ✅ | unstated / OpenRAIL (no commercial use) ⛔ |
<!-- END GENERATED: queue -->

</div>
