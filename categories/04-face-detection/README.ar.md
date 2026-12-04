<p align="center"><a href="README.md">English</a> · <b>العربية</b></p>

<div dir="rtl">

# <img src="../../site/icons/scan-face.svg" width="28" height="28" alt="كشف الوجوه (لحجبها)" title="كشف الوجوه (لحجبها)"> كشف الوجوه (لحجبها)

> إيجاد كل وجه في الإطار لتمويهه أو تغطيته.

[→ كل الفئات](../../README.ar.md) · [كيف تختار](../../docs/choosing.ar.md) · [فئات الأجهزة](../../docs/device-tiers.ar.md)

## الغرض منه

يغض كثير من المسلمين أبصارهم عن وجوه من لا يحل لهم النظر إليهم، وأكثر ذلك وجوه النساء الأجنبيات. وعلى الشاشة
يعني هذا تغطية الوجوه حين تظهر: في فيلم أو مقطع إخباري أو مدونة مرئية أو مكالمة فيديو. يجد كاشف الوجوه كل وجه في
الإطار ويعيد مستطيلًا حوله، فيُموَّه الوجه أو يُغطّى ويبقى باقي المشهد صالحًا للمشاهدة. وفي Naqi تذهب المستطيلات نفسها
إلى مصنِّف للجنس، فيستطيع المستخدم أن يغطي وجوه النساء وحدها أو الرجال وحدهم
([التعرف على الذكر والأنثى](../03-gender-recognition/README.ar.md)).

المعيار هنا **ألا يبقى وجه مكشوفًا ولو لحظة**: أن يُغطّى كل وجه في كل إطار، ومنها الوجوه الصغيرة والجانبية والمحجوبة
جزئيًا، دون أن يغطي النموذج أشياء كثيرة حتى يفسد الفيديو. إن فوات وجه أسوأ من تغطية مصباح. وأقرب مقياس عام لهذا هو
قسم *hard* من WIDER FACE (وجوه صغيرة ومموهة ومحجوبة)، لكن الرقم الذي يهم فعلًا هو ما يخطط Naqi لقياسه: عدد ثواني
الوجوه المكشوفة في كل دقيقة فيديو عند نسبة ثابتة من التغطية الخاطئة.

**تمويه الوجه هو الخيار الأخف.** لا يرى كاشف الوجوه الوجه خلف النقاب (لا يظهر إلا العينان)، ولا مؤخرة الرأس، ولا
الشخص البعيد، ولا يغطي الشعر ولا الجسم أبدًا. فإن كان المطلوب تغطية صارمة فاستعمل
[كشف الأشخاص وتقطيعهم](../05-person-segmentation/README.ar.md) لتغطية الشخص كله، واترك تمويه الوجه لمن يريد حجب
الوجوه فقط.

## موقعه في سلسلة المعالجة

```mermaid
flowchart LR
  A[إطار مفكوك<br/>5–10 إطارات/ث] --> B[كاشف الوجوه]
  B --> C[متتبع<br/>ربط وتوسيع وإبقاء]
  C --> D{من نغطي؟}
  D -->|الجميع| F[تمويه أو تغطية]
  D -->|النساء أو الرجال فقط| E[مصنف الجنس<br/>لكل مسار] --> F
```

- **قبله:** يُفك ترميز الإطار ويُصغَّر. وحجم مدخل الكاشف يحدد أصغر وجه يمكنه رؤيته، فلا تصغّر إطارًا بدقة 1080p إلى
  320 بكسل ثم تنتظر أن يجد الوجوه في حشد.
- **بعده:** يربط [المتتبع](../06-tracking/README.ar.md) المستطيلات من إطار إلى آخر، ويوسّعها، ويُبقي التغطية مدة قصيرة
  بعد آخر اكتشاف، حتى لا يظهر وجه فاته الكاشف في إطار واحد. خادم Naqi يُبقي التغطية 900 ملي ثانية بعد آخر ظهور
  للوجه ويبدؤها قبله بـ 300 ملي ثانية. ثم يأتي تصويت اختياري على الجنس لكل مسار، ثم التمويه.
- **بجانبه:** كاشف أشخاص لتغطية الجسم، ومرشِّح للمشاهد غير المحتشمة يعمل على الإطار كاملًا. يلتقطان ما لا يستطيعه
  كاشف الوجوه.

## الاختيارات السريعة

توصيتنا الحالية لكل جهاز. الاختيار المعلَّم بـ«مرشّح» تقدير مدروس إلى أن نختبره بأنفسنا.

<!-- BEGIN GENERATED: picks -->
| الجهاز | المقترح |
|---|---|
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> الهاتف | [Apple Vision face detection](#apple-vision-face) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [Google ML Kit Face Detection](#mlkit-face) <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"><img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> |
| <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> المتصفح | [YuNet 2023mar (OpenCV Zoo)](#yunet) |
| <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> معالج الحاسوب | [YuNet 2023mar (OpenCV Zoo)](#yunet) |
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> بطاقة رسوميات / Apple silicon | [Apple Vision face detection](#apple-vision-face) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [SCRFD-10G (InsightFace det_10g)](#scrfd-10g) |
| <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> خادم | [SCRFD-10G (InsightFace det_10g)](#scrfd-10g) |
<!-- END GENERATED: picks -->

## حسب أخف جهاز يعمل عليه النموذج جيدًا

<!-- BEGIN GENERATED: by-tier -->
- <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> **الهاتف**: [Apple Vision face detection](#apple-vision-face) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [Google ML Kit Face Detection](#mlkit-face) <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"><img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [YuNet 2023mar (OpenCV Zoo)](#yunet), [BlazeFace full-range (and sparse)](#blazeface-full-range), [BlazeFace short-range (MediaPipe)](#blazeface-short), [CenterFace](#centerface), [deepghs anime_face_detection (YOLOv8 n / s)](#deepghs-anime-face), [lbpcascade_animeface](#lbpcascade-animeface), [libfacedetection (CNN, C++)](#libfacedetection), [Lightweight-Face-Detection (Qualcomm AI Hub)](#qualcomm-lightweight-face), [MediaPipe Face Detector task](#mediapipe-face-detector), [OpenCV Haar cascade (frontal face)](#opencv-haar-face), [RetinaFace MobileNet-0.25](#retinaface-mnet025), [SCRFD-2.5G](#scrfd-2.5g), [SCRFD-500M](#scrfd-500m), [Shape Detection API FaceDetector (browser)](#shape-detection-face) <img src="../../site/icons/compass.svg" width="16" height="16" alt="مدمج في المتصفح" title="مدمج في المتصفح">, [Ultra-Light-Fast-Generic-Face-Detector-1MB (slim / RFB)](#ulfg-1mb), [YOLO face detection 320 (wesjos)](#yolo-face-320), [YOLO-face family (YOLO11 / 12 / 26, akanametov)](#yolo26n-face), [YOLOv5-Face (n-0.5 to l)](#yolov5-face), [YOLOv8n-face](#yolov8n-face), [YuNet 2026may (dynamic input)](#yunet-2026may)
- <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> **المتصفح**: [face-api.js (TinyFaceDetector / SSD MobileNetV1)](#face-api-js), [vladmandic/human (BlazeFace-back + FaceMesh)](#human-js)
- <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> **معالج الحاسوب**: [SCRFD-10G (InsightFace det_10g)](#scrfd-10g), [DamoFD (0.5G / 2.5G / 10G / 34G)](#damofd), [Windows.Media.FaceAnalysis FaceDetector](#windows-face-analysis) <img src="../../site/icons/windows.svg" width="16" height="16" alt="ويندوز" title="ويندوز">
- <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> **بطاقة رسوميات / Apple silicon**: [anime-face-detector (hysts)](#hysts-anime-face-detector), [dlib face detectors (HOG and MMOD CNN)](#dlib-face), [MTCNN](#mtcnn), [RetinaFace ResNet-50](#retinaface-r50), [SCRFD-34G](#scrfd-34g), [YOLO Face+Person Detector (YOLOv8x)](#yolo-face-person), [yolov8_animeface (YOLOv8x6)](#yolov8-animeface)
- <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> **خادم**: [DSFD (Dual Shot Face Detector)](#dsfd)
- <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> **غير معروف (لا أوزان منشورة أو لا تقارير بعد)**: [FDLite](#fdlite), [Niqab-Face detector and dataset](#niqab-face-detector)
<!-- END GENERATED: by-tier -->

## المقارنة

<!-- BEGIN GENERATED: table -->
| النموذج | النوع | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> | <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> | <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> | <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> | <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> | الحجم | أبرز نتيجة | الترخيص | الحالة |
|---|---|---|---|---|---|---|---|---|---|---|
| [Apple Vision face detection](#apple-vision-face) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> | واجهات مدمجة في النظام | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | smallest faces found 17–23 px long side (5.7% of a 360 px frame) (Naqi QA clip test-video.mp4, 360×640 detector buffer) | Apple OS API <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا |
| [Google ML Kit Face Detection](#mlkit-face) <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"><img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> | واجهات مدمجة في النظام | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 6.9 MB | returned boxes that were not faces ~23% (Naqi QA clips (two vlogs), FAST mode) | Proprietary (Google APIs ToS) <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا |
| [YuNet 2023mar (OpenCV Zoo)](#yunet) | كشف الوجوه | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 0.23 MB | WIDER FACE hard AP 0.750 (easy 0.884, medium 0.866) (WIDER FACE val (OpenCV Zoo table; the zoo intro gives 0.834 / 0.824 / 0.708)) | MIT | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا |
| [BlazeFace full-range (and sparse)](#blazeface-full-range) | كشف الوجوه | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 1.08 MB | average recall / precision (perceived gender groups) 98.9% / 99.8% (Google fairness set of consented images (model card); not WIDER FACE) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [BlazeFace short-range (MediaPipe)](#blazeface-short) | كشف الوجوه | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 0.23 MB | average recall / precision (perceived gender groups) 98.4% / 99.9% (Google fairness set of consented selfie-style AR images (model card)) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [CenterFace](#centerface) | كشف الوجوه | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 7.3 MB | WIDER FACE hard AP 0.875 (easy 0.935, medium 0.924) (WIDER FACE val) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [deepghs anime_face_detection (YOLOv8 n / s)](#deepghs-anime-face) | وجوه الرسوم المتحركة | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 3.01M | F1 (v1.4_n) 0.94 (deepghs anime face validation set) | MIT / MIT on the card; AGPL-3.0 in practice <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [lbpcascade_animeface](#lbpcascade-animeface) | وجوه الرسوم المتحركة | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | no licence file <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [libfacedetection (CNN, C++)](#libfacedetection) | كشف الوجوه | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | BSD-3-Clause | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Lightweight-Face-Detection (Qualcomm AI Hub)](#qualcomm-lightweight-face) | كشف الوجوه | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 0.878M · 0.97 MB | — | BSD-3-Clause | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [MediaPipe Face Detector task](#mediapipe-face-detector) | واجهات مدمجة في النظام | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | 0.23 MB | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [OpenCV Haar cascade (frontal face)](#opencv-haar-face) | كشف الوجوه | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | Apache-2.0 / Intel BSD-style licence | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [RetinaFace MobileNet-0.25](#retinaface-mnet025) | كشف الوجوه | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 1.7 MB | WIDER FACE hard AP 73.82 (easy 90.70, medium 88.16) (WIDER FACE val, original scale (biubug6 port)) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [SCRFD-2.5G](#scrfd-2.5g) | كشف الوجوه | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 0.67M · 2.8 MB | WIDER FACE hard AP 77.87 (easy 93.78, medium 92.16) (WIDER FACE val) | MIT / InsightFace non-commercial research only <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [SCRFD-500M](#scrfd-500m) | كشف الوجوه | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 0.57M · 2.5 MB | WIDER FACE hard AP 68.51 (easy 90.57, medium 88.12) (WIDER FACE val) | MIT / InsightFace non-commercial research only <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Shape Detection API FaceDetector (browser)](#shape-detection-face) <img src="../../site/icons/compass.svg" width="16" height="16" alt="مدمج في المتصفح" title="مدمج في المتصفح"> | واجهات مدمجة في النظام | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | — | Browser API / OS-provided <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Ultra-Light-Fast-Generic-Face-Detector-1MB (slim / RFB)](#ulfg-1mb) | كشف الوجوه | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 1.04 MB | WIDER FACE hard AP (RFB, 640×480) 0.579 (easy 0.855, medium 0.822) (WIDER FACE val) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [YOLO face detection 320 (wesjos)](#yolo-face-320) | كشف الوجوه | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 2.53M · 5.5 MB | mAP50-95 0.914 (author's own auto-labelled validation set (5,797 images), not WIDER FACE) | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [YOLO-face family (YOLO11 / 12 / 26, akanametov)](#yolo26n-face) | كشف الوجوه | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 5.9 MB | — | GPL-3.0 / AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [YOLOv5-Face (n-0.5 to l)](#yolov5-face) | كشف الوجوه | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 1.73M | WIDER FACE hard AP (YOLOv5n-face) 80.32 (easy 93.74, medium 91.54) (WIDER FACE val) | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [YOLOv8n-face](#yolov8n-face) | كشف الوجوه | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 6.4 MB | WIDER FACE hard AP (derronqi n) 79.6 (easy 94.6, medium 92.3) (WIDER FACE val) | GPL-3.0 / AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [YuNet 2026may (dynamic input)](#yunet-2026may) | كشف الوجوه | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 0.23 MB | — | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [face-api.js (TinyFaceDetector / SSD MobileNetV1)](#face-api-js) | كشف الوجوه | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | 0.19 MB | — | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [vladmandic/human (BlazeFace-back + FaceMesh)](#human-js) | كشف الوجوه | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | — | — | MIT / various (bundled models) | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [SCRFD-10G (InsightFace det_10g)](#scrfd-10g) | كشف الوجوه | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 4.23M · 16.9 MB | WIDER FACE hard AP (10G_KPS, the det_10g build) 82.80 (easy 95.40, medium 94.01) (WIDER FACE val) | MIT / InsightFace non-commercial research only <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا |
| [DamoFD (0.5G / 2.5G / 10G / 34G)](#damofd) | كشف الوجوه | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 0.44M | WIDER FACE hard AP (2.5G) 78.70 (easy 92.82, medium 91.48) (WIDER FACE val) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Windows.Media.FaceAnalysis FaceDetector](#windows-face-analysis) <img src="../../site/icons/windows.svg" width="16" height="16" alt="ويندوز" title="ويندوز"> | واجهات مدمجة في النظام | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | — | Windows OS API <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [anime-face-detector (hysts)](#hysts-anime-face-detector) | وجوه الرسوم المتحركة | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [dlib face detectors (HOG and MMOD CNN)](#dlib-face) | كشف الوجوه | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | BSL-1.0 / Public domain | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [MTCNN](#mtcnn) | كشف الوجوه | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [RetinaFace ResNet-50](#retinaface-r50) | كشف الوجوه | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | WIDER FACE hard AP 84.43 (easy 95.48, medium 94.04) (WIDER FACE val, original scale (biubug6 port)) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [SCRFD-34G](#scrfd-34g) | كشف الوجوه | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 9.8M · 39.7 MB | WIDER FACE hard AP 85.29 (easy 96.06, medium 94.92) (WIDER FACE val) | MIT / InsightFace non-commercial research only <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [YOLO Face+Person Detector (YOLOv8x)](#yolo-face-person) | كشف الوجوه | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 68.2M · 136 MB | — | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [yolov8_animeface (YOLOv8x6)](#yolov8-animeface) | وجوه الرسوم المتحركة | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | mAP50 / mAP50-95 0.953 / 0.532 (author's own Safebooru validation split (self-reported)) | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [DSFD (Dual Shot Face Detector)](#dsfd) | كشف الوجوه | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | Tencent academic-research-only licence <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [FDLite](#fdlite) | كشف الوجوه | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | 0.26M | WIDER FACE hard AP 82.2 (easy 92.3, medium 89.8) (WIDER FACE val (paper; not re-checked)) | not published <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Niqab-Face detector and dataset](#niqab-face-detector) | كشف الوجوه | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | — | — | not published <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |

<sub>مولَّد من `data/models/` بواسطة `scripts/build.py`. <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> <img src="../../site/icons/compass.svg" width="16" height="16" alt="مدمج في المتصفح" title="مدمج في المتصفح"> <img src="../../site/icons/windows.svg" width="16" height="16" alt="ويندوز" title="ويندوز"> مدمج في Apple / أندرويد / المتصفح / ويندوز. <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> عملي · <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> يعمل مع قيود · <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> غير عملي · <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> غير معروف. الترخيص: <img src="../../site/icons/file-text.svg" width="16" height="16" alt="شروط خاصة" title="شروط خاصة"> شروط خاصة · <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> حقوق متروكة (copyleft) · <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> غير تجاري · <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> غير واضح · <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> مغلق.</sub>
<!-- END GENERATED: table -->

الأرقام مأخوذة من الورقة البحثية لكل نموذج أو بطاقته أو من مشاريعنا الشقيقة، على مجموعات بيانات وأجهزة مختلفة،
فقارن داخل المصدر الواحد لا بين الصفوف. مقارنتنا الموحّدة مخطط لها: انظر [قائمة الاختبار](../../docs/test-queue.ar.md).

## كيف تختار

**حسب الجهاز**

| الجهاز | ابدأ بـ | لماذا | إن لم يناسبك |
|---|---|---|---|
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> أندرويد | ML Kit Face Detection | مستخدم في Naqi: ‏1.46 ملي ثانية للإطار على Galaxy S23، ومعه معرّفات تتبع مدمجة | اخفض `minFaceSize` من 0.1 إلى 0.05 لالتقاط وجوه أصغر (أرخص تحسين في خطة Naqi). تحتاج مصدرًا مفتوحًا أو F-Droid؟ استعمل YuNet أو BlazeFace full-range. ‏SCRFD-2.5G أدق لكن ترخيصه غير تجاري، وYOLOv5n-face إن قبلت GPL |
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> iPhone وiPad | Apple Vision | مستخدم في Naqi، بلا تنزيل، ويجد وجوهًا حتى نحو 20 بكسل | النماذج المفتوحة نفسها عبر Core ML أو ONNX Runtime |
| <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> متصفح أو إضافة | YuNet ‏(ONNX Runtime Web بتقنية WASM) | مستخدم في إضافة Sitr وفي Naqi للويب: ‏12–16 ملي ثانية للإطار على 4 خيوط WASM ‏(M3) | BlazeFace full-range عبر MediaPipe Tasks للويب. تجنّب face-api.js (متوقف تطويره) وShape Detection API (لا يعمل إلا بتفعيل خيار تجريبي) |
| <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> معالج الحاسوب | YuNet | مستخدم في Naqi لويندوز، وحجمه 0.23 MB، ومدمج في OpenCV | في المعالجة المسبقة للملفات شغّله بالدقة الكاملة (نسخة 2026may تقبل أي حجم) أو على أجزاء من الإطار |
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> Mac | Apple Vision | مستخدم في Sitr: نحو 4 ملي ثانية لإطار بعرض 1280 بكسل على M3 | — |
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> بطاقة NVIDIA | SCRFD-10G | مستخدم في خادم Naqi، ودقته عالية على الوجوه الصعبة | أوزانه غير تجارية. لنموذج متساهل الترخيص جرّب CenterFace أو RetinaFace-ResNet50 أو DamoFD-10G |
| <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> خادم | SCRFD-10G | مستخدم، وضبطه Naqi على عتبة 0.35 دون حد أدنى لحجم الوجه | SCRFD-34G أو RetinaFace-ResNet50 مع تقسيم الإطار لالتقاط آخر الوجوه الصغيرة |

كل الاختيارات أعلاه مستخدمة فعلًا في مشروع شقيق. والاختيار الوحيد الذي فيه مشكلة ترخيص هو SCRFD-10G (أوزان InsightFace
للبحث غير التجاري)، وقد اخترناه لأنه كاشف بطاقة الرسوميات الوحيد الذي شُغّل فعلًا وضُبط لهذه المهمة. وأول نموذجين
متساهلين سنقارنهما به هما CenterFace وDamoFD.

**حسب المهمة**

- **مباشر (الشاشة، الإضافة، مكالمة الفيديو، فيديو قيد التشغيل):** كاشف صغير مع متتبع. اكشف بمعدل 5–10 إطارات في
  الثانية ودع المتتبع يحمل المستطيلات بين الاكتشافات. واحذر عند خفض المعدل: في Naqi خفّض الانتقال من 10 إلى 5 إطارات
  في الثانية زمن التحليل 73% لكنه ترك وجهًا مكشوفًا تمامًا، فوسّع المستطيلات وأطل إبقاءها إن قلّلت العينات.
- **مسبقًا (تنقية ملف قبل مشاهدته):** استعمل نموذجًا أكبر ومدخلًا أكبر وقسّم إطارات 1080p و4K إلى أجزاء في
  الحشود، واخفض عتبة الثقة. تغطية بعض الأشياء خطأً رخيصة، وفوات وجه ليس كذلك.
- **الرسوم المتحركة والأنمي:** الكواشف المدربة على الوجوه الحقيقية تفوتها الوجوه المرسومة. للأنمي ابدأ بـ
  `anime_face_detection` من deepghs (نموذج ONNX بثلاثة ملايين معامل)، وكاشف hysts هو خيار MIT على بطاقة الرسوميات.
  أما الرسوم الغربية والتحريك ثلاثي الأبعاد فلم يختبرها أي نموذج هنا، فارجع فيها إلى تغطية الجسم أو المشهد.
- **الترخيص:** الأوزان غير التجارية (SCRFD وباقي إصدارات InsightFace وDSFD) لا تصلح لتطبيق مدفوع أو منشور في
  المتاجر، ونماذج GPL/AGPL ‏(YOLOv5-Face وكل نماذج YOLO للوجوه المدربة بـ Ultralytics) تلزمك بنشر مصدرك. أما YuNet
  وBlazeFace وCenterFace وRetinaFace (نسخة biubug6) وULFG وlibfacedetection فتراخيصها متساهلة.

**احكم بالتغطية لا بالعدد.** وجد Naqi أن عدد الوجوه أو المسارات مقياس سيئ: أعاد ML Kit ‏4,786 وجهًا ثم 4,550 في
تشغيلين متطابقين، وبدا عدد المسارات *أفضل* عند 5 إطارات في الثانية بينما بقي وجه مكشوفًا. قارن الكواشف بثواني الوجوه
المكشوفة، مقسمة حسب حجم الوجه، عند النسبة نفسها من التغطية الخاطئة.

## حدود معروفة

- **ما لا يظهر وجهًا لا يُغطّى أبدًا.** النقاب لا يُبقي إلا العينين، والكواشف المدربة على WIDER لا تعدّهما وجهًا، وتفوتها
  كذلك مؤخرة الرأس والشخص البعيد واليد على الوجه والتمويه الشديد من الحركة. وتقول خطة Naqi نفسها إن من يولّي ظهره
  والوجوه البعيدة والمحجوبة لا تُغطّى في أي وضع. استعمل تغطية الجسم حين يهمك ذلك، أو كاشفًا فيه فئة *الرأس* (مثل
  YOLO-Wholebody34 من PINTO، المدرج في فئة كشف الأشخاص).
- **الشعر والجسم يبقيان ظاهرين.** مستطيل الوجه لا يغطي الشعر تحت غطاء رأس فضفاض ولا ما تحت الذقن.
- **الوجوه الصغيرة.** لكل نموذج حد أدنى يحدده حجم مدخله. الإعداد الافتراضي `minFaceSize` = 0.1 في ML Kit يعادل نحو
  36 بكسل في إطار بعرض 360 بكسل، بينما وجد Apple Vision وجوهًا بين 17 و23 بكسل في المقطع نفسه. وBlazeFace مصمم فقط
  للوجوه التي لا تقل عن 5% (full-range) أو 20% (short-range) من ضلع الصورة. تقسيم الإطار يساعد لكنه يكلّف وقتًا.
- **الارتجاف.** الكشف إطارًا بإطار يُسقط وجوهًا في إطارات متفرقة، ودون متتبع وتوسيع وإبقاء ترمش التغطية. والتتبع في
  ML Kit يعتمد على الحركة فقط، فتنقطع المعرّفات عند تبدل المشهد والتحريك السريع للكاميرا.
- **الاكتشافات الكاذبة.** نحو 23% من صور الوجوه المقتطعة التي أعادها ML Kit في اختبارات Naqi لم تكن وجوهًا (كلب وأقراط
  وعجلة). هذا في التمويه تغطية زائدة لا ضرر فيها، لكنه يفسد التصويت على الجنس.
- **عدم الحتمية.** أعطى ML Kit أعدادًا مختلفة من الوجوه على المدخل نفسه.
- **بيانات التدريب.** يكاد كل كاشف مفتوح يُدرَّب على WIDER FACE، وهي صور من الويب بشروط بحثية وفيها قليل من النساء
  بالحجاب أو النقاب. وبطاقات BlazeFace من Google تقيس العدالة حسب لون البشرة والمنطقة، لا حسب الستر. والعمل الوحيد
  الخاص بالنقاب الذي وجدناه (Niqab-Face) لم تُنشر أوزانه.
- **قوة التمويه.** التمويه الضعيف يترك الوجه معروفًا. احتاجت معايرة Sitr إلى نصف قطر Gaussian لا يقل عن نحو 0.083 من
  ارتفاع الوجه حتى توقف Apple Vision عن إيجاد الوجه.
- **الأرقام.** النتائج المنشورة في معظمها من مؤلفي النماذج أنفسهم على WIDER FACE val، وأرقام المشاريع الشقيقة من هاتف
  Galaxy S23 واحد وحاسوب M3 واحد. لم يُقارن شيء هنا مقارنة متكافئة بعد.

## تفاصيل النماذج

<!-- BEGIN GENERATED: details -->
<a id="apple-vision-face"></a>

### Apple Vision face detection

واجهات مدمجة في النظام · Apple · 2017 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا

كاشف الوجوه المدمج في كل iPhone وiPad وMac: بلا تنزيل، وبضعة ملي ثوانٍ للإطار، ويلتقط وجوهًا أصغر مما يلتقطه ML Kit بإعداده الافتراضي. مستخدم في Naqi لأجهزة Apple وفي Sitr، وهو الخيار الافتراضي على أجهزة Apple.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (Built into the OS) |
| مدمج | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> Apple (iOS وiPadOS وmacOS) — داخل نظام التشغيل; iOS 11+, macOS 10.13+ |
| المدخلات | Any CVPixelBuffer or CGImage; no minimum-size setting |
| الصيغ | api |
| الترخيص | Apple OS API <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Part of iOS, iPadOS and macOS; nothing to download or redistribute. |
| روابط | [docs](https://developer.apple.com/documentation/vision/vndetectfacerectanglesrequest) |

**نتائج منشورة**

- smallest faces found 17–23 px long side (5.7% of a 360 px frame) (Naqi QA clip test-video.mp4, 360×640 detector buffer) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/apple-port/vision-tuning.md)

**السرعة**

- M3 Mac, 1280 px frame, quiet: 4.1 ms p50 / 4.6 ms p95 · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md)
- M3 Mac, 360×640 frames, revision 3 / revision 4: 6.90 ms / 8.49 ms median · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)

**استُخدم في**: [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md) (مستخدم فعليًا), [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md) (مستخدم فعليًا)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: تفوته الوجوه الجانبية بشدة والمحجوبة (في Sitr: 6 من 48 صورة جانبية بلا وجه، و3 من 4 وجوه واضحة في صورة مركّبة مزدحمة). المراجعة 4 (الافتراضية في iOS 27) أبطأ من المراجعة 3 ووجدت وجوهًا أقل قليلًا في مقارنة Naqi. لا تتبع في هذا الطلب: اقرنه بـ VNTrackObjectRequest أو بمتتبع خاص.

<a id="mlkit-face"></a>

### Google ML Kit Face Detection

واجهات مدمجة في النظام · Google · 2018 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا

كاشف الوجوه من Google على الجهاز لأندرويد وiOS، مع معرّفات تتبع مدمجة ونقاط معالم وحدود، بنحو 1.5 ملي ثانية للإطار على Galaxy S23. مستخدم في Naqi على أندرويد، وهو الخيار العملي الافتراضي على أندرويد.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 6.9 MB (App-size increase for the bundled model; about 0.8 MB with the unbundled Play-services model) |
| مدمج | <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> أندرويد · <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> Apple (iOS وiPadOS وmacOS) — مضمَّن في حزمة المطوّر; Android 5+ or iOS; optional unbundled model via Google Play services |
| المدخلات | Any; Google asks for faces of at least 100×100 px (200×200 for contours). minFaceSize defaults to 0.1 of image width. |
| الصيغ | api |
| الترخيص | Proprietary (Google APIs ToS) <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Free to use, closed source; blocks F-Droid distribution. |
| روابط | [docs](https://developers.google.com/ml-kit/vision/face-detection) |

**نتائج منشورة**

- returned boxes that were not faces ~23% (Naqi QA clips (two vlogs), FAST mode) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/plan-censor-who.md)

**السرعة**

- Galaxy S23, FAST mode with tracking, NV21 input (benchmark build): 1.46 ms per frame · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/perf-plan-v5.md)
- Galaxy S23, same, debuggable build: 1.59 ms per frame · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/perf-plan-v3.md)

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/model-benchmark-plan.md) (مستخدم فعليًا)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: مغلق وغير حتمي (4,786 وجهًا مقابل 4,550 في تشغيلين متطابقين). الحد الافتراضي لحجم الوجه (0.1) يُسقط الوجوه الصغيرة، ولا يجد أبدًا من يولّي ظهره ولا الوجوه البعيدة أو المحجوبة. ونحو 23% مما أعاده في اختبار Naqi لم يكن وجوهًا (كلب وأقراط وعجلة). والتتبع يعتمد على الحركة فقط، فتتبدل المعرّفات عند تبدّل المشهد.

<a id="yunet"></a>

### YuNet 2023mar (OpenCV Zoo)

كشف الوجوه · Shiqi Yu et al. / OpenCV · 2023 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا

كاشف وجوه بحجم 0.23 MB وترخيص MIT مع نقاط معالم الوجه، مدمج في OpenCV ومستخدم في Naqi (ويندوز والويب) وفي إضافة Sitr. الخيار الافتراضي للمتصفح ولمعالج الحاسوب.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 0.23 MB (face_detection_yunet_2023mar.onnx, fp32 (233 kB). int8 and block-quantized int8 files exist with almost the same AP.) |
| المدخلات | Fixed shape per export (Naqi and Sitr feed 640 px); detects faces of roughly 10–300 px; 5 landmarks |
| الصيغ | onnx, cpp |
| الترخيص | MIT — Trained on WIDER FACE (via libfacedetection.train); WIDER's own terms are for research use. |
| روابط | [code](https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet) · [weights](https://huggingface.co/opencv/face_detection_yunet) · [docs](https://docs.opencv.org/4.x/df/d20/classcv_1_1FaceDetectorYN.html) |

**نتائج منشورة**

- WIDER FACE hard AP 0.750 (easy 0.884, medium 0.866) (WIDER FACE val (OpenCV Zoo table; the zoo intro gives 0.834 / 0.824 / 0.708)) · [المصدر](https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet)

**السرعة**

- M3 Mac, Chrome 152, ONNX Runtime Web WASM, 1 thread / 4 threads, 640 px (noisy): 26–31 ms / 12–16 ms per frame · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)

**استُخدم في**: [Naqi (Windows)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/windows/README.md) (مستخدم فعليًا), [Naqi (web)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/web/src/vision/yunet.ts) (مستخدم فعليًا), [Sitr (browser extension)](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md) (مستخدم فعليًا)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: تنخفض قدرته على الالتقاط مع الوجوه الجانبية والصغيرة والمحجوبة جزئيًا. عتبات Naqi في ويندوز والويب (0.6 للثقة و0.3 لـ NMS) اختيرت يدويًا ولم تُقارن بـ ML Kit على المقاطع نفسها.

<a id="blazeface-full-range"></a>

### BlazeFace full-range (and sparse)

كشف الوجوه · Google (MediaPipe) · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نسخة BlazeFace لمشاهد الكاميرا الخلفية: وجوه حتى نحو 5 أمتار، بحجم 1 MB وترخيص Apache-2.0، وتعمل حيث تعمل MediaPipe. أنظف الكواشف الصغيرة ترخيصًا ومرشح قوي للهاتف والمتصفح.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 1.08 MB (blaze_face_full_range.tflite fp16 (1,083,786 bytes). The sparse variant is 0.68 MB with similar recall.) |
| المدخلات | 192×192 RGB |
| الصيغ | tflite, mediapipe |
| الترخيص | Apache-2.0 |
| روابط | [weights](https://huggingface.co/litert-community/MediaPipe-FaceDetector-BlazeFace-Full-Range) · [docs](https://developers.google.com/edge/mediapipe/solutions/vision/face_detector) |

**نتائج منشورة**

- average recall / precision (perceived gender groups) 98.9% / 99.8% (Google fairness set of consented images (model card); not WIDER FACE) · [المصدر](https://huggingface.co/litert-community/MediaPipe-FaceDetector-BlazeFace-Full-Range)

**السرعة**

- Pixel 4, CPU (XNNPACK) / GPU: ~145 FPS / ~165 FPS · [المصدر](https://huggingface.co/litert-community/MediaPipe-FaceDetector-BlazeFace-Full-Range)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: مصمم للوجوه التي لا يقل مستطيلها عن 5% من ضلع الصورة، لأن الإطار كله يُصغَّر إلى 192 بكسل، فتضيع الوجوه الصغيرة في حشد بدقة 1080p ما لم تقسّم الإطار إلى أجزاء. لا توجد له أرقام منشورة على WIDER FACE.

<a id="blazeface-short"></a>

### BlazeFace short-range (MediaPipe)

كشف الوجوه · Google (MediaPipe) · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف وجوه صغير جدًا مصمم لكاميرا السيلفي، وهو النموذج الافتراضي في Face Detector من MediaPipe. لا تختره إلا لإطارات كاميرا الويب أو مكالمات الفيديو حيث الوجوه كبيرة وقريبة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 0.23 MB (blaze_face_short_range.tflite, fp16 (229,746 bytes)) |
| المدخلات | 128×128 RGB |
| الصيغ | tflite, mediapipe, tfjs |
| الترخيص | Apache-2.0 |
| روابط | [weights](https://huggingface.co/litert-community/MediaPipe-FaceDetector-BlazeFace-Short-Range) · [docs](https://developers.google.com/edge/mediapipe/solutions/vision/face_detector) · [paper](https://arxiv.org/abs/1907.05047) |

**نتائج منشورة**

- average recall / precision (perceived gender groups) 98.4% / 99.9% (Google fairness set of consented selfie-style AR images (model card)) · [المصدر](https://huggingface.co/litert-community/MediaPipe-FaceDetector-BlazeFace-Short-Range)

**السرعة**

- Pixel 6, CPU / GPU (MediaPipe Tasks, end to end): 2.94 ms / 7.41 ms · [المصدر](https://developers.google.com/edge/mediapipe/solutions/vision/face_detector)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: تحصره بطاقة النموذج في الوجوه الأقرب من مترين تقريبًا التي لا يقل مستطيلها عن 20% من ضلع الصورة، وتضع حدًا أعلى لعدد الوجوه المكتشفة، وتستثني الحشود والوجوه المُشيحة عن الكاميرا. استبعده Naqi لهذه الأسباب دون قياس. لا يصلح للأفلام.

<a id="centerface"></a>

### CenterFace

كشف الوجوه · Star-Clouds · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف بحجم 7 MB بلا مراسٍ، نتيجته على WIDER hard قوية على غير المعتاد لحجمه، وترخيصه MIT، وعليه تعتمد أداة إخفاء الوجوه deface. أفضل مرشح متساهل الترخيص للوجوه الصغيرة على الحاسوب وبطاقات الرسوميات.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 7.3 MB (ONNX in the repo) |
| المدخلات | Any size (anchor-free) |
| الصيغ | onnx, ncnn, mnn |
| الترخيص | MIT — Trained on WIDER FACE. Naqi's Android plan flagged possible InsightFace annotation contamination (landmark labels). |
| روابط | [code](https://github.com/Star-Clouds/CenterFace) · [paper](https://arxiv.org/abs/1911.03599) · [demo](https://github.com/ORB-HD/deface) |

**نتائج منشورة**

- WIDER FACE hard AP 0.875 (easy 0.935, medium 0.924) (WIDER FACE val) · [المصدر](https://github.com/Star-Clouds/CenterFace)

**السرعة**

- RTX 2080 Ti, VGA / 1080p: 5.5 ms / 8.7 ms · [المصدر](https://github.com/Star-Clouds/CenterFace)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لم يُحدَّث المستودع منذ 2021. أدرجه Naqi بديلًا فقط إن فاتت YuNet الوجوه الصعبة. أرقامه على WIDER من مؤلفيه ولم نُعِد قياسها.

<a id="deepghs-anime-face"></a>

### deepghs anime_face_detection (YOLOv8 n / s)

وجوه الرسوم المتحركة · deepghs (dghs-imgutils) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كواشف صغيرة لوجوه الأنمي بصيغة ONNX تُستخدم عبر حزمة imgutils في Python، والنسخة النانو 3 ملايين معامل. أول ما يُجرَّب لتغطية وجوه الرسوم المتحركة والأنمي على أي جهاز.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 3.01M (n variants; s variants are 11.1M params) |
| الصيغ | onnx |
| الترخيص | MIT / MIT on the card; AGPL-3.0 in practice <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — The card says MIT, but the models are YOLOv8 trained with Ultralytics. Training set: deepghs/anime_face_detection. |
| روابط | [weights](https://huggingface.co/deepghs/anime_face_detection) · [code](https://github.com/deepghs/imgutils) |

**نتائج منشورة**

- F1 (v1.4_n) 0.94 (deepghs anime face validation set) · [المصدر](https://huggingface.co/deepghs/anime_face_detection)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: مدرّب على رسوم الأنمي، ولم يُختبر على الرسوم الغربية أو التحريك ثلاثي الأبعاد. وللمجموعة نفسها نموذج anime_person_detection الأنسب لتغطية الجسم كاملًا.

<a id="lbpcascade-animeface"></a>

### lbpcascade_animeface

وجوه الرسوم المتحركة · nagadomi · 2011 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

سلسلة LBP صغيرة جدًا في OpenCV لوجوه الأنمي الأمامية. لا تصلح إلا احتياطًا بلا كلفة حيث لا تعمل أي شبكة عصبية.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| الصيغ | cpp |
| الترخيص | no licence file <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> |
| روابط | [code](https://github.com/nagadomi/lbpcascade_animeface) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: التقاطه ضعيف، وللوجوه الأمامية فقط، وبلا ترخيص.

<a id="libfacedetection"></a>

### libfacedetection (CNN, C++)

كشف الوجوه · Shiqi Yu · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

YuNet مترجمًا إلى C/C++ خالص مع SIMD ودون أي اعتماديات تشغيل. اختره لتطبيقات الحاسوب الأصلية أو الأنظمة المدمجة التي لا يمكنك فيها إضافة ONNX Runtime أو OpenCV.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| الصيغ | cpp |
| الترخيص | BSD-3-Clause — Weights are embedded in the C++ source; same YuNet lineage and WIDER FACE training. |
| روابط | [code](https://github.com/ShiqiYu/libfacedetection) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: حدود دقته هي حدود YuNet نفسها. يحتاج تشغيله في المتصفح إلى بناء WASM بنفسك.

<a id="qualcomm-lightweight-face"></a>

### Lightweight-Face-Detection (Qualcomm AI Hub)

كشف الوجوه · Qualcomm · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف أصغر من 1 MB مضبوط لوحدات المعالجة العصبية في Qualcomm، يعمل عليها في جزء من الملي ثانية. يستحق الاختبار على هواتف Snapdragon، لكن دقته غير منشورة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 0.878M · 0.97 MB (w8a8 build; w8a16 1.09 MB, fp32 3.37 MB) |
| المدخلات | 480×640 |
| الصيغ | onnx, tflite |
| الترخيص | BSD-3-Clause — Per the model card; trained on a proprietary dataset. |
| روابط | [weights](https://huggingface.co/qualcomm/Lightweight-Face-Detection) |

**السرعة**

- Snapdragon 8 Elite, NPU, w8a8: 0.19–0.25 ms · [المصدر](https://huggingface.co/qualcomm/Lightweight-Face-Detection)
- Snapdragon 8 Elite, fp32: ~1.0 ms · [المصدر](https://huggingface.co/qualcomm/Lightweight-Face-Detection)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا أرقام دقة له وبيانات تدريبه غير معلنة. يحتاج تشغيله على وحدة NPU إلى بيئة QNN من Qualcomm، ووجد Naqi ترخيصها مقيِّدًا.

<a id="mediapipe-face-detector"></a>

### MediaPipe Face Detector task

واجهات مدمجة في النظام · Google (MediaPipe) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

غلاف جاهز من MediaPipe Tasks يشغّل BlazeFace على أندرويد وiOS والويب وPython وFlutter بواجهة واحدة. اختره لنموذج أولي سريع متعدد المنصات، وحمّل نموذج full-range لكل ما ليس صورة سيلفي.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> |
| الحجم | 0.23 MB (With the default BlazeFace short-range model; full-range is 1.08 MB) |
| المدخلات | Image, video or live stream; the model sets the resolution (128 or 192 px) |
| الصيغ | mediapipe, tflite |
| الترخيص | Apache-2.0 |
| روابط | [docs](https://developers.google.com/edge/mediapipe/solutions/vision/face_detector) · [code](https://github.com/google-ai-edge/mediapipe) |

**السرعة**

- Pixel 6, CPU / GPU, short-range model: 2.94 ms / 7.41 ms · [المصدر](https://developers.google.com/edge/mediapipe/solutions/vision/face_detector)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: دقته هي دقة نموذج BlazeFace الذي تحمّله (انظر blazeface-short وblazeface-full-range). لا يعطي معرّفات تتبع.

<a id="opencv-haar-face"></a>

### OpenCV Haar cascade (frontal face)

كشف الوجوه · Viola & Jones / Intel / OpenCV · 2001 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

خط الأساس السابق للتعلم العميق، موجود في كل نسخة من OpenCV ومنها OpenCV.js. لا يفيد إلا احتياطًا لا يحتاج تنزيلًا، وأي كاشف عصبي هنا أفضل منه بكثير.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — (XML cascade files of under 1 MB) |
| الصيغ | cpp |
| الترخيص | Apache-2.0 / Intel BSD-style licence |
| روابط | [code](https://github.com/opencv/opencv/tree/4.x/data/haarcascades) · [docs](https://docs.opencv.org/4.x/db/d28/tutorial_cascade_classifier.html) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: للوجوه الأمامية فقط، وإنذاراته الكاذبة كثيرة، وضعيف جدًا مع الوجوه الصغيرة أو المائلة أو المغطاة جزئيًا.

<a id="retinaface-mnet025"></a>

### RetinaFace MobileNet-0.25

كشف الوجوه · Deng et al. (InsightFace); PyTorch port by biubug6 · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نسخة RetinaFace الخفيفة الكلاسيكية مع 5 نقاط معالم ومنافذ مجتمعية كثيرة (ncnn وTFLite). بديل معقول على الهاتف بترخيص MIT، لكن SCRFD-2.5G أفضل منه بكلفة مماثلة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 1.7 MB (PyTorch weights from the biubug6 repo) |
| المدخلات | Any size (paper numbers at original scale) |
| الصيغ | pytorch, onnx, ncnn, tflite |
| الترخيص | MIT — Trained on WIDER FACE with InsightFace's landmark annotations; Naqi's Android plan flagged possible InsightFace-terms contamination. |
| روابط | [code](https://github.com/biubug6/Pytorch_Retinaface) · [paper](https://arxiv.org/abs/1905.00641) |

**نتائج منشورة**

- WIDER FACE hard AP 73.82 (easy 90.70, medium 88.16) (WIDER FACE val, original scale (biubug6 port)) · [المصدر](https://github.com/biubug6/Pytorch_Retinaface)
- WIDER FACE hard AP (original MXNet weights) 80.99 (easy 88.67, medium 87.09) (WIDER FACE val) · [المصدر](https://github.com/biubug6/Pytorch_Retinaface)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لم تعتمده خطة Naqi على أندرويد لأن تعليقات التدريب قد تخضع لشروط InsightFace. وتختلف الأرقام بين النسخة المنقولة والأوزان الأصلية.

<a id="scrfd-2.5g"></a>

### SCRFD-2.5G

كشف الوجوه · InsightFace (Guo et al.) · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف بحجم 3 MB نتيجته على WIDER hard أعلى من YuNet ‏(77.9 مقابل 75.0) بكلفة تناسب الهاتف. خيار قوي لحجمه إن كان ترخيص الأوزان غير التجاري مقبولًا لك.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 0.67M · 2.8 MB (PyTorch checkpoint (2.8 MB; 3.3 MB for the keypoint version, 0.82M params). ONNX export is similar.) |
| المدخلات | 640×640 (VGA) in the paper |
| الصيغ | onnx, pytorch, ncnn, mnn |
| الترخيص | MIT / InsightFace non-commercial research only <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — Trained on WIDER FACE. |
| روابط | [code](https://github.com/deepinsight/insightface/tree/master/detection/scrfd) · [paper](https://arxiv.org/abs/2105.04714) |

**نتائج منشورة**

- WIDER FACE hard AP 77.87 (easy 93.78, medium 92.16) (WIDER FACE val) · [المصدر](https://github.com/deepinsight/insightface/tree/master/detection/scrfd)

**السرعة**

- GPU (model not stated in the README), VGA: 4.2 ms · [المصدر](https://github.com/deepinsight/insightface/tree/master/detection/scrfd)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ترخيص الأوزان غير التجاري يمنع نشره في متاجر التطبيقات أو استعماله في منتج مدفوع، ولهذا أبقته خطة Naqi على أندرويد مرجعًا للمقارنة فقط.

<a id="scrfd-500m"></a>

### SCRFD-500M

كشف الوجوه · InsightFace (Guo et al.) · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أصغر نماذج SCRFD من InsightFace، في فئة حجم YuNet تقريبًا. لا تختره إلا لعمل خاص غير تجاري تستخدم فيه InsightFace أصلًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 0.57M · 2.5 MB (det_500m.onnx from InsightFace buffalo_s (2,524,817 bytes, with keypoints)) |
| المدخلات | 640×640 (VGA) in the paper; any size works |
| الصيغ | onnx, pytorch, ncnn, mnn |
| الترخيص | MIT / InsightFace non-commercial research only <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — Released weights are for non-commercial research; trained on WIDER FACE. |
| روابط | [code](https://github.com/deepinsight/insightface/tree/master/detection/scrfd) · [paper](https://arxiv.org/abs/2105.04714) |

**نتائج منشورة**

- WIDER FACE hard AP 68.51 (easy 90.57, medium 88.12) (WIDER FACE val) — model without keypoints; the keypoint version shipped as det_500m scores 69.49 hard (easy 90.97, medium 88.44) · [المصدر](https://github.com/deepinsight/insightface/tree/master/detection/scrfd)

**السرعة**

- AMD Ryzen 3950X, 1 CPU thread, PyTorch, VGA: 28.3 ms · [المصدر](https://github.com/deepinsight/insightface/tree/master/detection/scrfd)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: الأوزان لغير الاستخدام التجاري. ونتيجته على مجموعة WIDER hard ‏(68.5) أدنى من YuNet ‏(0.75 في جدول OpenCV Zoo)، فلا مبرر لقبول ترخيصه.

<a id="shape-detection-face"></a>

### Shape Detection API FaceDetector (browser)

واجهات مدمجة في النظام · W3C WICG / Chromium · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف وجوه أصيل في المتصفح يستدعي كاشف نظام التشغيل دون تنزيل نموذج. مثير للاهتمام للإضافات، لكن كشف الوجوه في Chrome ما زال لا يعمل إلا بتفعيل خيار تجريبي.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (Nothing to download) |
| مدمج | <img src="../../site/icons/compass.svg" width="16" height="16" alt="مدمج في المتصفح" title="مدمج في المتصفح"> مدمج في المتصفح — داخل المتصفح; Chrome behind an experimental flag; uses the OS face detector underneath |
| الصيغ | api |
| الترخيص | Browser API / OS-provided <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — The browser forwards to the operating system's detector, so behaviour differs per OS. |
| روابط | [docs](https://developer.chrome.com/docs/capabilities/shape-detection) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: كشف الوجوه فيه لا يعمل إلا بتفعيل الخيار التجريبي experimental-web-platform-features، والنتائج تختلف حسب نظام التشغيل، وبعض المنصات لا تدعمه. لا يصلح لإضافة عامة اليوم.

<a id="ulfg-1mb"></a>

### Ultra-Light-Fast-Generic-Face-Detector-1MB (slim / RFB)

كشف الوجوه · Linzaer · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف سريع جدًا بحجم 1 MB له منافذ لكل بيئات التشغيل تقريبًا. لا يصلح إلا للأجهزة الضعيفة جدًا مع وجوه كبيرة وقريبة، فـ YuNet بالحجم نفسه ويلتقط وجوهًا صغيرة أكثر بكثير.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 1.04 MB (slim fp32 (RFB 1.11 MB); about 300 KB as int8 MNN) |
| المدخلات | 320×240 or 640×480 |
| الصيغ | pytorch, onnx, ncnn, mnn, caffe, tflite, paddle |
| الترخيص | MIT — Trained on WIDER FACE (cleaned). |
| روابط | [code](https://github.com/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB) |

**نتائج منشورة**

- WIDER FACE hard AP (RFB, 640×480) 0.579 (easy 0.855, medium 0.822) (WIDER FACE val) · [المصدر](https://github.com/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB)
- WIDER FACE hard AP (slim, 640×480) 0.539 (easy 0.853, medium 0.819) (WIDER FACE val) · [المصدر](https://github.com/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB)

**السرعة**

- iPhone 6s Plus, MNN, slim 320×240: 6.3 ms · [المصدر](https://github.com/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB)
- Raspberry Pi 4, MNN int8, 320×240: 9.5–29 ms · [المصدر](https://github.com/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: التقاطه ضعيف في مجموعة WIDER hard ‏(0.54–0.58 عند 640، وأقل بكثير عند 320)، فتفوته الوجوه الصغيرة والبعيدة.

<a id="yolo-face-320"></a>

### YOLO face detection 320 (wesjos)

كشف الوجوه · wesjos (Hugging Face) · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نماذج YOLO نانو حديثة للوجوه دُرّبت على 320 بكسل لسرعة الهاتف. تستحق تجربة سريعة فقط إن كانت نماذج 640 بكسل بطيئة على هاتفك.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 2.53M · 5.5 MB (yolo26n-face320.pt; YOLOv8n, YOLO11n and YOLOv5nu builds are 5.5–6.5 MB) |
| المدخلات | 320×320 fixed (accuracy drops at 640) |
| الصيغ | pytorch |
| الترخيص | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — Training labels came from an automatic detector and were not hand-checked; the dataset is not named. |
| روابط | [weights](https://huggingface.co/wesjos/YOLO-face-detection320) |

**نتائج منشورة**

- mAP50-95 0.914 (author's own auto-labelled validation set (5,797 images), not WIDER FACE) · [المصدر](https://huggingface.co/wesjos/YOLO-face-detection320)

**السرعة**

- RTX 4090, FP16, batch 1 (yolo26n-face320): 6.41 ms · [المصدر](https://huggingface.co/wesjos/YOLO-face-detection320)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: الدقة المنخفضة للمدخل تُضيع الوجوه الصغيرة، ونتيجة 0.914 على بيانات معلَّمة آليًا لا تُقارن بـ WIDER FACE. الترخيص AGPL.

<a id="yolo26n-face"></a>

### YOLO-face family (YOLO11 / 12 / 26, akanametov)

كشف الوجوه · akanametov (now YapaLab) · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أحدث نماذج YOLO للوجوه، ومنها YOLO26n-face، مع نماذج أشخاص مقابلة في الإصدار نفسه. اختره لتختبر هل تتفوق أعمدة YOLO الأحدث على YOLOv8n-face في الوجوه الصغيرة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 5.9 MB (yolo26n-face.pt. yolov11n-face is 5.5 MB (.pt) / 10.6 MB (ONNX); yolov12n-face ONNX 10.6 MB; s/m/l sizes also released.) |
| المدخلات | 640×640 |
| الصيغ | pytorch, onnx |
| الترخيص | GPL-3.0 / AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — Ultralytics-trained weights are AGPL in practice; an enterprise licence is offered. Trained on WIDER FACE. |
| روابط | [code](https://github.com/akanametov/yolo-face) · [weights](https://github.com/akanametov/yolo-face/releases) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا توجد نتائج رقمية منشورة على WIDER FACE (رسوم بيانية فقط). الترخيص AGPL.

<a id="yolov5-face"></a>

### YOLOv5-Face (n-0.5 to l)

كشف الوجوه · deepcam-cn (Qi et al.) · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

YOLOv5 معدّل للوجوه مع نقاط المعالم، بخمسة أحجام ومنافذ كثيرة للهواتف، وأعلى دقة على WIDER hard بين النماذج الصغيرة جدًا (80.3 لحجم n). اختر حجم n للهاتف إن كان ترخيص GPL مقبولًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 1.73M (YOLOv5n-face. Family: n-0.5 0.45M, n 1.73M, s 7.08M, m 21.1M, l 46.6M params.) |
| المدخلات | 640×640 |
| الصيغ | pytorch, onnx, ncnn, mnn, tflite |
| الترخيص | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — Trained on WIDER FACE. |
| روابط | [code](https://github.com/deepcam-cn/yolov5-face) · [paper](https://arxiv.org/abs/2105.12931) · [weights](https://huggingface.co/qualcomm/YoloV5-Face) |

**نتائج منشورة**

- WIDER FACE hard AP (YOLOv5n-face) 80.32 (easy 93.74, medium 91.54) (WIDER FACE val) · [المصدر](https://github.com/deepcam-cn/yolov5-face)
- WIDER FACE hard AP (n-0.5 / s / m / l) 73.82 / 83.03 / 85.28 / 86.13 (WIDER FACE val) · [المصدر](https://github.com/deepcam-cn/yolov5-face)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ترخيص GPL-3.0 يلزم أي تطبيق يضمّنه بنشر مصدره بالترخيص نفسه. مدرج في خطة Naqi ‏(FACE-3) ولم يُختبر.

<a id="yolov8n-face"></a>

### YOLOv8n-face

كشف الوجوه · derronqi; also akanametov (separate training) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أشهر نماذج YOLO للوجوه، سهل التصدير إلى ONNX، ودقته على WIDER hard أعلى قليلًا من SCRFD-2.5G. اختره إن كنت تشغّل أصلًا خط معالجة Ultralytics وتقبل ترخيص AGPL.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 6.4 MB (akanametov yolov8n-face.pt (ONNX 12.7 MB). derronqi's build is a separate checkpoint with 5 landmarks; size not listed.) |
| المدخلات | 640×640 |
| الصيغ | pytorch, onnx |
| الترخيص | GPL-3.0 / AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — Both repos say GPL-3.0, but weights trained with Ultralytics are AGPL derivatives in practice. Trained on WIDER FACE. |
| روابط | [code](https://github.com/derronqi/yolov8-face) · [weights](https://github.com/akanametov/yolo-face/releases) |

**نتائج منشورة**

- WIDER FACE hard AP (derronqi n) 79.6 (easy 94.6, medium 92.3) (WIDER FACE val) · [المصدر](https://github.com/derronqi/yolov8-face)
- WIDER FACE hard AP (derronqi lite-t / lite-s / s / m) 73.3 / 78.6 / 83.1 / 84.7 (WIDER FACE val) · [المصدر](https://github.com/derronqi/yolov8-face)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يحمل هذا الاسم نموذجان مختلفان، والأرقام هنا لنموذج derronqi. ويشمل ترخيص AGPL الاستخدام عبر الشبكة، فالخدمة المستضافة ملزمة بنشر مصدرها. لم تعتمد خطة Naqi على أندرويد مستودعات YOLO-face لأسباب الترخيص.

<a id="yunet-2026may"></a>

### YuNet 2026may (dynamic input)

كشف الوجوه · OpenCV · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أوزان YuNet نسخة 2023mar نفسها بعد تصديرها بمدخل ديناميكي لمحرك ONNX Runtime في OpenCV 5، وهي الآن النسخة الافتراضية في OpenCV Zoo. اخترها إن أردت تشغيل YuNet بنسبة أبعاد الإطار الأصلية بدل مربع ثابت.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 0.23 MB (ONNX fp32. A re-export of the 2023mar weights with symbolic height and width.) |
| المدخلات | Any H×W (dynamic), no resize needed |
| الصيغ | onnx |
| الترخيص | MIT — Same WIDER FACE training data as YuNet 2023mar. |
| روابط | [code](https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet) · [weights](https://huggingface.co/pollen-robotics/face_detection_yunet_2026may) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا أرقام دقة جديدة له، فتوقّع جودة نسخة 2023mar. تذكر خطة Naqi نسختين YuNet-n وYuNet-s (55–76 ألف معامل، و0.75–0.81 على WIDER hard) بهذا الاسم، لكن صفحة OpenCV Zoo التي راجعناها لا تذكرهما (غير موثّق).

<a id="face-api-js"></a>

### face-api.js (TinyFaceDetector / SSD MobileNetV1)

كشف الوجوه · justadudewhohacks; fork by vladmandic · 2018 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أشهر مكتبة وجوه بـ TensorFlow.js، وما زالت في دروس كثيرة. لكنها قديمة: فضّل YuNet أو MediaPipe في مشاريع المتصفح الجديدة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> |
| الحجم | 0.19 MB (TinyFaceDetector, quantized; SSD MobileNetV1 is about 5.4 MB) |
| المدخلات | TinyFaceDetector 128–608 px, configurable |
| الصيغ | tfjs |
| الترخيص | MIT |
| روابط | [code](https://github.com/justadudewhohacks/face-api.js) · [web](https://github.com/vladmandic/face-api) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: توقف تطوير الأصل، والنسخة المتفرعة التي كانت تُطوَّر بدلًا منه أُرشفت عام 2025. لا أرقام له على WIDER FACE.

<a id="human-js"></a>

### vladmandic/human (BlazeFace-back + FaceMesh)

كشف الوجوه · Vladimir Mandic · 2020 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مجموعة أدوات شاملة بـ TensorFlow.js (الوجه وشبكة الوجه ووضعية الجسم وتقطيع الصور الشخصية) تعمل على WebGPU أو WebGL أو WASM. اخترها إن أراد مشروع متصفح الوجوه والأجسام من مكتبة واحدة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> |
| الحجم | — |
| الصيغ | tfjs |
| الترخيص | MIT / various (bundled models) |
| روابط | [code](https://github.com/vladmandic/human) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: كاشف الوجوه فيها نسخة من BlazeFace، فيرث ضعفه مع الوجوه الصغيرة. آخر تحديث في ديسمبر 2025.

<a id="scrfd-10g"></a>

### SCRFD-10G (InsightFace det_10g)

كشف الوجوه · InsightFace (Guo et al.) · 2021 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا

أكثر كواشف الوجوه الدقيقة انتشارًا (الافتراضي في InsightFace)، ويعمل في خادم Naqi على بطاقة رسوميات. اختره لمعالجة الفيديو مسبقًا على بطاقة رسوميات إن كان ترخيص الأوزان غير التجاري مقبولًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 4.23M · 16.9 MB (det_10g.onnx from buffalo_l, with keypoints (16,923,827 bytes). 3.86M params without keypoints.) |
| المدخلات | 640×640 (VGA) in the paper; Naqi server runs 640 px |
| الصيغ | onnx, pytorch |
| الترخيص | MIT / InsightFace non-commercial research only <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — Shipped inside buffalo_l, whose models are for non-commercial research. Trained on WIDER FACE. |
| روابط | [code](https://github.com/deepinsight/insightface/tree/master/detection/scrfd) · [paper](https://arxiv.org/abs/2105.04714) · [weights](https://github.com/deepinsight/insightface/tree/master/python-package) |

**نتائج منشورة**

- WIDER FACE hard AP (10G_KPS, the det_10g build) 82.80 (easy 95.40, medium 94.01) (WIDER FACE val) · [المصدر](https://github.com/deepinsight/insightface/tree/master/detection/scrfd)

**السرعة**

- GPU (model not stated in the README), VGA: 5.0 ms · [المصدر](https://github.com/deepinsight/insightface/tree/master/detection/scrfd)

**استُخدم في**: [Naqi (server)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/server/naqi_analyze.py) (مستخدم فعليًا)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: الأوزان لغير الاستخدام التجاري. يشغّله Naqi بعتبة 0.35 ودون حد أدنى لحجم الوجه، لأن العتبة 0.5 مع حد أدنى للحجم فوّتت وجوهًا صغيرة على الشاشات وفي الحشود. للبديل ذي الترخيص المتساهل في هذه الفئة جرّب CenterFace أو RetinaFace-ResNet50 أو DamoFD-10G.

<a id="damofd"></a>

### DamoFD (0.5G / 2.5G / 10G / 34G)

كشف الوجوه · Alibaba DAMO Academy (Liu et al.) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

خليفة لـ SCRFD صُمم بالبحث الآلي عن البنية (ICLR 2023)، يعادل SCRFD أو يتفوق عليه في كل حجم، وشيفرته بترخيص Apache-2.0. أكثر بدائل SCRFD المتساهلة ترخيصًا وعدًا إن ثبتت شروط الأوزان.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 0.44M (DamoFD-2.5G. 0.5G 0.26M, 10G 1.27M, 34G 6.24M params (keypoint versions slightly larger).) |
| المدخلات | VGA (SCRFD protocol) |
| الصيغ | pytorch |
| الترخيص | Apache-2.0 — Trained on WIDER FACE. Weights are on Google Drive and ModelScope. |
| روابط | [code](https://github.com/ly19965/DamoFD) · [paper](https://openreview.net/forum?id=NkJOhtNKX91) · [weights](https://github.com/ly19965/FaceMaas/tree/master/face_project/face_detection/DamoFD) |

**نتائج منشورة**

- WIDER FACE hard AP (2.5G) 78.70 (easy 92.82, medium 91.48) (WIDER FACE val) · [المصدر](https://github.com/ly19965/DamoFD)
- WIDER FACE hard AP (0.5G / 10G / 34G) 71.03 / 84.07 / 85.08 (WIDER FACE val) · [المصدر](https://github.com/ly19965/DamoFD)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا يوجد تصدير ONNX منشور، فتحتاج إلى ModelScope أو شيفرة PyTorch في المستودع. مدرج في خطة Naqi لأجهزة Apple ولم يُختبر.

<a id="windows-face-analysis"></a>

### Windows.Media.FaceAnalysis FaceDetector

واجهات مدمجة في النظام · Microsoft · 2015 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف الوجوه المدمج في ويندوز 10 و11 ‏(WinRT)، ومعه FaceTracker للفيديو. خيار بلا تنزيل لتطبيق ويندوز، لكنه غير مختبر ولا دقة منشورة له.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (Built into Windows 10 and 11) |
| مدمج | <img src="../../site/icons/windows.svg" width="16" height="16" alt="ويندوز" title="ويندوز"> ويندوز — داخل نظام التشغيل; Windows 10+ |
| المدخلات | SoftwareBitmap; settable min and max face size in pixels |
| الصيغ | api |
| الترخيص | Windows OS API <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> |
| روابط | [docs](https://learn.microsoft.com/en-us/uwp/api/windows.media.faceanalysis.facedetector) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: واجهة قديمة (موثقة منذ 2015) وجودتها مع الوجوه الصغيرة مجهولة، ويستخدم تطبيق Naqi على ويندوز YuNet بدلًا منها.

<a id="hysts-anime-face-detector"></a>

### anime-face-detector (hysts)

وجوه الرسوم المتحركة · hysts · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف وجوه أنمي بترخيص MIT ‏(Faster R-CNN أو YOLOv3) مع نموذج معالم من 28 نقطة، ويعمل الآن بـ PyTorch خالص. الخيار المتساهل ترخيصًا للأنمي على بطاقة رسوميات.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| الصيغ | pytorch |
| الترخيص | MIT |
| روابط | [code](https://github.com/hysts/anime-face-detector) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: مصمم للوجوه شبه الأمامية. لا دقة منشورة له، ولا تصدير ONNX من مؤلفه.

<a id="dlib-face"></a>

### dlib face detectors (HOG and MMOD CNN)

كشف الوجوه · Davis King (dlib) · 2016 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

الكواشف التي تعتمد عليها حزمة face_recognition الشهيرة في Python. مذكورة للاكتمال، فنسخة HOG تفوتها الوجوه الصغيرة والمائلة، ونسخة CNN بطيئة دون CUDA.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| الصيغ | cpp |
| الترخيص | BSL-1.0 / Public domain — The MMOD training set mixes images from ImageNet, AFLW, Pascal VOC, VGG, WIDER and FaceScrub. |
| روابط | [code](https://github.com/davisking/dlib) · [weights](https://github.com/davisking/dlib-models) |

<a id="mtcnn"></a>

### MTCNN

كشف الوجوه · Zhang et al. · 2016 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

سلسلة كلاسيكية من ثلاث مراحل ما زالت في كثير من دروس التعرف على الوجوه (facenet-pytorch وipazc/mtcnn). مذكورة للاكتمال، فالكواشف الحديثة أحادية المرور أسرع وتلتقط وجوهًا صغيرة أكثر.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| الصيغ | pytorch, tensorflow |
| الترخيص | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — Weights are ported from the original authors' release, which states no licence. |
| روابط | [code](https://github.com/timesler/facenet-pytorch) · [paper](https://arxiv.org/abs/1604.02878) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يزداد زمن تشغيله مع عدد الوجوه، وهذا يضر في الحشود. ولا ترخيص واضحًا لأوزانه.

<a id="retinaface-r50"></a>

### RetinaFace ResNet-50

كشف الوجوه · Deng et al. (InsightFace); PyTorch port by biubug6 · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف ثقيل ودقيق للمعالجة المسبقة على بطاقة رسوميات أو خادم، وترخيص مستودعه MIT. بديل أقل تقييدًا من SCRFD-10G حين يهم التقاط الوجوه الصعبة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | Any size |
| الصيغ | pytorch, onnx |
| الترخيص | MIT — Trained on WIDER FACE with InsightFace's landmark annotations. |
| روابط | [code](https://github.com/biubug6/Pytorch_Retinaface) · [paper](https://arxiv.org/abs/1905.00641) |

**نتائج منشورة**

- WIDER FACE hard AP 84.43 (easy 95.48, medium 94.04) (WIDER FACE val, original scale (biubug6 port)) · [المصدر](https://github.com/biubug6/Pytorch_Retinaface)
- WIDER FACE hard AP (original MXNet weights) 89.60 (easy 94.82, medium 93.84) (WIDER FACE val) · [المصدر](https://github.com/biubug6/Pytorch_Retinaface)

<a id="scrfd-34g"></a>

### SCRFD-34G

كشف الوجوه · InsightFace (Guo et al.) · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أكبر نماذج SCRFD. اختره لمهام المعالجة المسبقة على الخادم حين يهم التقاط كل وجه صغير ولا يشكل الترخيص عائقًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 9.8M · 39.7 MB (PyTorch checkpoint) |
| المدخلات | 640×640 (VGA) in the paper |
| الصيغ | pytorch, onnx |
| الترخيص | MIT / InsightFace non-commercial research only <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — Trained on WIDER FACE. |
| روابط | [code](https://github.com/deepinsight/insightface/tree/master/detection/scrfd) · [paper](https://arxiv.org/abs/2105.04714) |

**نتائج منشورة**

- WIDER FACE hard AP 85.29 (easy 96.06, medium 94.92) (WIDER FACE val) · [المصدر](https://github.com/deepinsight/insightface/tree/master/detection/scrfd)

**السرعة**

- GPU (model not stated in the README), VGA: 11.7 ms · [المصدر](https://github.com/deepinsight/insightface/tree/master/detection/scrfd)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: الأوزان لغير الاستخدام التجاري، ولا يضيف إلا نقطتين على WIDER hard مقارنة بـ SCRFD-10G مقابل نحو 2.4 ضعف الزمن.

<a id="yolo-face-person"></a>

### YOLO Face+Person Detector (YOLOv8x)

كشف الوجوه · iitolstykh (MiVOLO authors) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

تمريرة واحدة لنموذج YOLOv8x ثقيل تعطي مستطيلات الوجوه والأشخاص معًا، وهو الكاشف الذي يسبق MiVOLO. اختره للمعالجة المسبقة على الخادم حين تحتاج الوجوه والأجسام معًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 68.2M · 136 MB (fp16 weights) |
| الصيغ | pytorch, safetensors |
| الترخيص | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — Trained on about 150k proprietary images. |
| روابط | [weights](https://huggingface.co/iitolstykh/YOLO-Face-Person-Detector) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا أرقام دقة منشورة. الترخيص AGPL وبيانات التدريب مغلقة.

<a id="yolov8-animeface"></a>

### yolov8_animeface (YOLOv8x6)

وجوه الرسوم المتحركة · Fuyucchi (Hugging Face) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف كبير ودقيق لوجوه الأنمي. اختره لتنقية الأنمي مسبقًا على بطاقة رسوميات حين تفوت نماذج deepghs الصغيرة بعض الوجوه.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| الصيغ | pytorch |
| الترخيص | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — Trained on about 10k Safebooru images. |
| روابط | [weights](https://huggingface.co/Fuyucchi/yolov8_animeface) |

**نتائج منشورة**

- mAP50 / mAP50-95 0.953 / 0.532 (author's own Safebooru validation split (self-reported)) · [المصدر](https://huggingface.co/Fuyucchi/yolov8_animeface)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ثقيل (حجم x6) وترخيصه AGPL.

<a id="dsfd"></a>

### DSFD (Dual Shot Face Detector)

كشف الوجوه · Tencent Youtu · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف كبير وقديم عالي الدقة من عام 2019. لا يفيد إلا مرجعًا للدقة على خادم.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| الصيغ | pytorch |
| الترخيص | Tencent academic-research-only licence <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — License.txt allows use only for academic research. |
| روابط | [code](https://github.com/Tencent/FaceDetection-DSFD) · [paper](https://arxiv.org/abs/1810.10220) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ترخيصه للبحث الأكاديمي فقط ويعتمد على إصدار قديم من PyTorch. الكواشف الأحدث (SCRFD-34G وRetinaFace-R50) تبلغ جودة قريبة بسرعة أكبر بكثير.

<a id="fdlite"></a>

### FDLite

كشف الوجوه · academic (arXiv 2406.19107) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف بحثي بـ 0.26 مليون معامل، نتيجته المعلنة على WIDER hard تقارب SCRFD-10G. راقبه، لكن لم يثبت نشر شيفرته وأوزانه.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> |
| الحجم | 0.26M (from the paper (secondary source)) |
| الترخيص | not published <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> |
| روابط | [paper](https://arxiv.org/abs/2406.19107) |

**نتائج منشورة**

- WIDER FACE hard AP 82.2 (easy 92.3, medium 89.8) (WIDER FACE val (paper; not re-checked)) · [المصدر](https://arxiv.org/abs/2406.19107)

<a id="niqab-face-detector"></a>

### Niqab-Face detector and dataset

كشف الوجوه · Alashbi, Sunar et al. · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

الكاشف الوحيد الذي وجدناه مدرّبًا خصيصًا على الوجوه المغطاة بالنقاب، ومعه مجموعة بيانات Niqab-Face. أهميته الأساسية مجموعة تقييم تكشف مقدار ما تفوّته الكواشف العامة من الوجوه المغطاة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> |
| الحجم | — |
| الترخيص | not published <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> |
| روابط | [paper](https://jitm.ut.ac.ir/article_84888.html) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لم يثبت نشر الأوزان، والتحسن المعلن مأخوذ من مصدر ثانوي لم نتحقق منه.
<!-- END GENERATED: details -->

</div>
