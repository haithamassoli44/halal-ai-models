<p align="center"><a href="README.md">English</a> · <b>العربية</b></p>

<div dir="rtl">

# <img src="../../site/icons/crosshair.svg" width="28" height="28" alt="التتبع (ثبات التغطية في الفيديو)" title="التتبع (ثبات التغطية في الفيديو)"> التتبع (ثبات التغطية في الفيديو)

> متابعة كل شخص عبر الإطارات حتى لا ترتجف التغطية أو تنزلق.

[→ كل الفئات](../../README.ar.md) · [كيف تختار](../../docs/choosing.ar.md) · [فئات الأجهزة](../../docs/device-tiers.ar.md)

## الغرض منه

ينظر الكاشف إلى كل إطار وحده، وهذا لا يكفي في الفيديو: التغطية التي تختفي ولو إطارًا واحدًا تكشف الشخص، والتغطية التي
تقفز من مكان إلى آخر مزعجة. المتتبع يربط ما يكتشفه الكاشف للشخص نفسه عبر الإطارات، ويعطي كل شخص هوية رقمية. وبذلك تحصل
أداة التنقية على أربعة أمور لا تقدر عليها دونه:

1. **لا ارتجاف:** حين يخفق الكاشف في رؤية شخص لإطار أو إطارين (بسبب ضبابية الحركة أو الالتفات أو انخفاض الثقة)، يتنبأ
   المتتبع بمكانه فتبقى التغطية.
2. **قرار الجنس لكل شخص لا لكل إطار:** نموذج الجنس يخطئ في بعض الإطارات، والتصويت على امتداد المسار أثبت بكثير: يأخذ Naqi
   حتى خمسة أصوات للوجه في كل مسار، ويشترط صوتين متفقين قبل أن يستثني أحدًا من التغطية؛ ويموّه Mubah المسار ما لم تكن *كل*
   عيّناته ذكرًا بثقة عالية. والتعادل أو غياب التصويت يعني التغطية.
3. **يستطيع الكاشف تخطي إطارات:** يكشف Naqi عشرة إطارات في الثانية، وSitr ثمانية، والإعداد السريع في Mubah كل ثالث إطار؛
   والمتتبع يحمل التغطية في الإطارات بينها، وهذا ما يجعل الترشيح ممكنًا على الهاتف والمتصفح.
4. **تبقى التغطية قليلًا بعد الإخفاق:** يُمسك Naqi المستطيل المفقود 900 ملي ثانية على Android و300 على Apple، ويمدّ Mubah كل
   تغطية نصف ثانية. فانكشاف الشخص أسوأ من تغطية تبقى لحظة أطول من اللازم.

النجاح هنا لا يقاس بمقاييس التتبع المعتادة (MOTA وIDF1 وHOTA)، بل **بعدد الإطارات التي تبقى مغطاة** ما دام الشخص على
الشاشة. وتبدّل الهويات لا يهم إلا لأنه يعيد تصويت الجنس من البداية.

## موقعه في سلسلة المعالجة

تسير المعالجة بهذا الترتيب:

1. كاشف الأشخاص أو الوجوه كل عدد من الإطارات ([05](../05-person-segmentation/README.ar.md)، [04](../04-face-detection/README.ar.md)).
2. **المتتبع** (هذه الصفحة): يطابق ويتنبأ ويُمسك، وكاشف قطع المشهد يعيد تعيين الهويات.
3. حالة كل مسار: آخر مستطيل وأصوات الجنس ([03](../03-gender-recognition/README.ar.md)).
4. توسيع التغطية وإمساكها، ثم التمويه أو الغطاء، ثم إخراج الفيديو.

- **قبله:** كاشف أشخاص أو وجوه. ويشغّل كل من Naqi (فرق السطوع على شبكة 16×16) وSitr (على شبكة 32×32) فحصًا رخيصًا لقطع المشهد
  يعيد تعيين الهويات، حتى لا ينتقل تصويت شخص إلى شخص آخر بعد القطع.
- **هذه الصفحة:** مطابقة ما اكتُشف مع المسارات (بتداخل المستطيلات والحركة، وبالمظهر اختياريًا)، والتنبؤ بالمستطيلات في
  الإطارات التي لم يعمل فيها الكاشف، وإبقاء المسارات المفقودة حيّة مدة.
- **بعده:** يرتبط تصويت الجنس بالمسار، ويغطي المُخرِج مستطيل كل مسار بعد توسيعه.
- **نشر الأقنعة** نوع آخر من التتبع: بدل المستطيلات يحمل قناعًا بدقة البكسل من إطار إلى آخر (SAM 2.1 وEdgeTAM)، لكنه ما زال
  يحتاج كاشفًا يحدد أين يبدأ كل شخص.

## الاختيارات السريعة

توصيتنا الحالية لكل جهاز. الاختيار المعلَّم بـ«مرشّح» تقدير مدروس إلى أن نختبره بأنفسنا.

<!-- BEGIN GENERATED: picks -->
| الجهاز | المقترح |
|---|---|
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> الهاتف | [ByteTrack](#bytetrack) |
| <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> المتصفح | [ByteTrack](#bytetrack) |
| <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> معالج الحاسوب | [ByteTrack](#bytetrack), [roboflow/trackers (SORT, ByteTrack, OC-SORT, C-BIoU, BoT-SORT, McByte)](#roboflow-trackers) |
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> بطاقة رسوميات / Apple silicon | [roboflow/trackers (SORT, ByteTrack, OC-SORT, C-BIoU, BoT-SORT, McByte)](#roboflow-trackers), [SAM 2.1 video propagation](#sam2-video-predictor) |
| <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> خادم | [roboflow/trackers (SORT, ByteTrack, OC-SORT, C-BIoU, BoT-SORT, McByte)](#roboflow-trackers), [SAM 2.1 video propagation](#sam2-video-predictor) |
<!-- END GENERATED: picks -->

## حسب أخف جهاز يعمل عليه النموذج جيدًا

<!-- BEGIN GENERATED: by-tier -->
- <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> **الهاتف**: [ByteTrack](#bytetrack), [ML Kit face tracking IDs (enableTracking)](#mlkit-face-tracking) <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"><img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [Naqi IoU tracker with hold and track-level gender vote](#naqi-iou-tracker), [Sitr IoU tracker (Tracker.swift + JS port)](#sitr-iou-tracker), [Apple Vision object tracking (VNTrackObjectRequest)](#apple-vision-track-object) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [ML Kit Object Detection & Tracking (STREAM_MODE IDs)](#mlkit-object-tracking) <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"><img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [OC-SORT (and Deep OC-SORT)](#oc-sort), [SORT](#sort)
- <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> **معالج الحاسوب**: [BoT-SORT (optional Re-ID)](#bot-sort), [Norfair](#norfair), [roboflow/trackers (SORT, ByteTrack, OC-SORT, C-BIoU, BoT-SORT, McByte)](#roboflow-trackers)
- <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> **بطاقة رسوميات / Apple silicon**: [BoxMOT (StrongSORT, Deep OC-SORT, BoostTrack, BoT-SORT…)](#boxmot), [DeepSORT](#deepsort), [EdgeTAM](#edgetam), [EfficientTAM](#efficienttam), [SAM 2.1 video propagation](#sam2-video-predictor)
<!-- END GENERATED: by-tier -->

## المقارنة

<!-- BEGIN GENERATED: table -->
| النموذج | النوع | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> | <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> | <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> | <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> | <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> | الحجم | أبرز نتيجة | الترخيص | الحالة |
|---|---|---|---|---|---|---|---|---|---|---|
| [ByteTrack](#bytetrack) | متتبعات تعتمد على الحركة فقط | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | MOT17 test MOTA / IDF1 / HOTA 80.3 / 77.3 / 63.1 (MOT17 test (private detector)) | MIT | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا |
| [ML Kit face tracking IDs (enableTracking)](#mlkit-face-tracking) <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"><img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> | متتبعات تعتمد على الحركة فقط | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | — | tracks over 4 identical runs of the same video 11 / 11 / 11 / 13 (Naqi Android test clip) | ML Kit terms <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا |
| [Naqi IoU tracker with hold and track-level gender vote](#naqi-iou-tracker) | متتبعات تعتمد على الحركة فقط | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | frames covered by the body blur (vs ByteTrack) 1233 vs 1121 of 1598 (Naqi Apple body comparison, one 53 s Short) | GPL-3.0 (core, Android); Naqi Personal Non-Commercial (Apple app) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا |
| [Sitr IoU tracker (Tracker.swift + JS port)](#sitr-iou-tracker) | متتبعات تعتمد على الحركة فقط | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا |
| [Apple Vision object tracking (VNTrackObjectRequest)](#apple-vision-track-object) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> | متتبعات تعتمد على المظهر | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | — | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [ML Kit Object Detection & Tracking (STREAM_MODE IDs)](#mlkit-object-tracking) <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"><img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> | متتبعات تعتمد على الحركة فقط | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | — | — | ML Kit terms <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [OC-SORT (and Deep OC-SORT)](#oc-sort) | متتبعات تعتمد على الحركة فقط | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | MOT17 test HOTA / MOTA / IDF1 63.2 / 78.0 / 77.5 (MOT17 test (private detector)) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [SORT](#sort) | متتبعات تعتمد على الحركة فقط | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | MOT15 MOTA 34.0 (2D MOT 2015 train sequences) | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [BoT-SORT (optional Re-ID)](#bot-sort) | متتبعات تعتمد على المظهر | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | MOT17 test MOTA / IDF1 / HOTA (with Re-ID) 80.5 / 80.2 / 65.0 (MOT17 test (private detector)) | MIT / varies (Re-ID model) | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Norfair](#norfair) | متتبعات تعتمد على الحركة فقط | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | BSD-3-Clause | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [roboflow/trackers (SORT, ByteTrack, OC-SORT, C-BIoU, BoT-SORT, McByte)](#roboflow-trackers) | متتبعات تعتمد على الحركة فقط | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | MOT17 HOTA, default parameters (SORT / ByteTrack / OC-SORT / C-BIoU / BoT-SORT / BoT-SORT+ReID / McByte) 58.4 / 60.1 / 61.9 / 63.0 / 63.7 / 63.9 / 64.1 (MOT17, YOLOX detections) | Apache-2.0 / varies (optional Re-ID / SAM / Cutie for McByte) | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [BoxMOT (StrongSORT, Deep OC-SORT, BoostTrack, BoT-SORT…)](#boxmot) | متتبعات تعتمد على المظهر | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | MOT17 HOTA (BoT-SORT / StrongSORT / Deep OC-SORT / ByteTrack / OC-SORT) 69.68 / 68.05 / 67.95 / 67.68 / 66.44 (MOT17 ablation split (BoxMOT harness)) | AGPL-3.0 / varies (Re-ID models) <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [DeepSORT](#deepsort) | متتبعات تعتمد على المظهر | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | GPL-3.0 / GPL-3.0 (repo) <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [EdgeTAM](#edgetam) | نشر الأقنعة عبر الإطارات | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | video J&F 72.3 (SA-V val); 87.7 (DAVIS 2017) (SA-V val / DAVIS 2017) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [EfficientTAM](#efficienttam) | نشر الأقنعة عبر الإطارات | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [SAM 2.1 video propagation](#sam2-video-predictor) | نشر الأقنعة عبر الإطارات | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 38.9M | video J&F (tiny / large) 76.5 / 79.5 (SA-V test) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |

<sub>مولَّد من `data/models/` بواسطة `scripts/build.py`. <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> <img src="../../site/icons/compass.svg" width="16" height="16" alt="مدمج في المتصفح" title="مدمج في المتصفح"> <img src="../../site/icons/windows.svg" width="16" height="16" alt="ويندوز" title="ويندوز"> مدمج في Apple / أندرويد / المتصفح / ويندوز. <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> عملي · <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> يعمل مع قيود · <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> غير عملي · <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> غير معروف. الترخيص: <img src="../../site/icons/file-text.svg" width="16" height="16" alt="شروط خاصة" title="شروط خاصة"> شروط خاصة · <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> حقوق متروكة (copyleft) · <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> غير تجاري · <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> غير واضح · <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> مغلق.</sub>
<!-- END GENERATED: table -->

الأرقام مأخوذة من الورقة البحثية لكل نموذج أو بطاقته أو من مشاريعنا الشقيقة، على مجموعات بيانات وأجهزة مختلفة،
فقارن داخل المصدر الواحد لا بين الصفوف. مقارنتنا الموحّدة مخطط لها: انظر [قائمة الاختبار](../../docs/test-queue.ar.md).

## كيف تختار

**الكلفة ليست المشكلة.** متتبعات الحركة بضع عشرات من الأسطر الحسابية. في اختبار Naqi على الماك استغرق ByteTrack ‏0.031
ثانية لفيديو كامل مدته 53 ثانية، واستغرق متتبع IoU البسيط 0.004 ثانية. وأي جهاز يستطيع تشغيل كاشف يتحمّل أي متتبع حركة هنا؛
وحيث يُظهر الجدول <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> للهواتف أو المتصفحات فذلك لأن الحزمة مكتوبة بلغة Python فقط، والخوارزمية نفسها قصيرة يسهل نقلها.
فاختر حسب السلوك والترخيص.

- **ابدأ بـ ByteTrack ‏(MIT)** أو بمتتبع IoU بسيط مثله، ثم أضف مدة إمساك وتوسيعًا للمستطيل. يستخدم Mubah ‏ByteTrack ويسمح
  للمستطيلات بثقة تصل إلى 0.1 بتمديد المسار (لا ببدئه). ووجد Naqi أن ByteTrack بإعداداته الافتراضية غطّى إطارات أقل من
  متتبع IoU الخاص به مع الإمساك (1121 مقابل 1233 من 1598)، فاضبط مدة الاحتفاظ بالمسار من أجل التغطية لا من أجل مقاييس MOT.
- **الرقص والرياضة والحركة المتقلبة:** ‏OC-SORT يتعافى أفضل بعد الحجب.
- **الكاميرا المتحركة أو المحمولة باليد:** تعويض حركة الكاميرا في BoT-SORT يُبقي المستطيلات على الأشخاص حين تتحرك الصورة كلها.
- **المظهر (Re-ID)** لا يفيد إلا حين يجب أن يبقى قرار جنس الشخص بعد خروجه من الإطار وعودته. وهو يشغّل شبكة على كل مستطيل،
  ونادرًا ما يستحق ذلك على الهاتف في البث المباشر. استخدم BoT-SORT مع Re-ID أو Deep OC-SORT على الحاسوب أو الخادم.
- **سلاسل المعالجة بلغة Python:** في roboflow/trackers ‏(Apache-2.0) نسخ مكتوبة من الصفر لـ SORT وByteTrack وOC-SORT وC-BIoU
  وBoT-SORT خلف واجهة واحدة، فيسهل قياس أيها يبقي التغطية أطول. أما شيفرة SORT وDeepSORT الأصلية فبترخيص GPL-3.0، وBoxMOT
  بترخيص AGPL-3.0: لا بأس بها للقياس، لكنها مشكلة إن أردت شحنها في تطبيق مغلق.
- **متتبعات المنصات:** هويات الوجوه في ML Kit مجانية على Android (ويستخدمها Naqi)، لكنها غير حتمية وللوجوه فقط. ويتتبع
  VNTrackObjectRequest من Apple مستطيلًا واحدًا لكل طلب. وليس في MediaPipe متتبع عام: نماذج المعالم فيه تتتبع داخليًا في وضع
  الفيديو، فإن احتجت هويات فشغّل ByteTrack فوق ما يكتشفه MediaPipe.
- **نشر الأقنعة:** للمعالجة المسبقة على بطاقة رسوميات يحافظ متنبئ الفيديو في SAM 2.1 ‏(Apache) على أقنعة بدقة البكسل عبر
  الحجب. وعلى iPhone يعمل EdgeTAM بـ 16 إطارًا في الثانية على iPhone 15 Pro Max مع تصدير رسمي إلى Core ML. ولشخص أو شخصين
  أمام الكاميرا، فإن Robust Video Matting (في صفحة الأشخاص) بديل متكرر (recurrent).

**مباشر أم مسبق؟** الترشيح المباشر لا يرى إلا ما مضى، فهو يتنبأ ويُمسك. أما المسبق فيستطيع النظر إلى الأمام: شغّل
المتتبع على الفيديو كله، ثم مُدّ كل تغطية قليلًا *قبل* أول اكتشاف وبعد آخر اكتشاف (نصف الثانية في Mubah)، فيزول انكشاف
الإطارات الأولى الذي لا تستطيع التنقية المباشرة تجنبه.

## حدود معروفة

- **تنقطع الهويات عند القطع وحركة الكاميرا وفي الحشود:** متتبعات الحركة لا تتعرف على الأشخاص. في أحد مقاطع Naqi القصيرة
  أنتجت لقطة حشد واحدة 256 مسارًا من 433، وكان وسيط عمر المسار 101 ملي ثانية، فيعاد تصويت الجنس مرة بعد مرة. لذا يجب أن
  يميل النظام إلى الستر: المسار الذي لم يجمع أصواتًا كافية يبقى مغطّى.
- **الشخص الجديد مكشوف حتى أول اكتشاف:** مع أخذ ثمانية إطارات في الثانية تبلغ المدة 125–200 ملي ثانية (Sitr). لا تستطيع
  التنقية المباشرة تقليلها إلا بالكشف أكثر، أما المسبق فيمدّ التغطية إلى الوراء.
- **مدة الإمساك موازنة:** الإمساك الطويل يغطي فترات الإخفاق لكنه يترك تمويهًا فوق خلفية فارغة بعد خروج الشخص، والقصير يكشف
  الأشخاص حين يرمش الكاشف. تستخدم مشاريعنا ما بين 0.3 و0.9 ثانية.
- **لحظات الثقة المنخفضة تقتل المسارات:** في Mubah انقطع مسار امرأة في لقطة قريبة جدًا حين هبطت ثقة الكاشف إلى 0.10–0.27،
  وترك انتقال تدريجي بين مشهدين «شبحًا» لشخص دون تغطية. وأصلح الأمرين السماحُ للمستطيلات منخفضة الثقة بتمديد المسارات
  ومدُّ التغطية زمنيًا.
- **متتبعات المنصات لا تعطي النتيجة نفسها كل مرة:** أعطى ML Kit ‏11 و11 و11 و13 مسارًا في أربعة تشغيلات متطابقة، و4786 وجهًا
  مقابل 4550 على المدخل نفسه.
- **نشر الأقنعة ينحرف ولا يكتشف أشخاصًا جددًا:** يحتاج SAM 2.1 وEdgeTAM كاشفًا يضيف القادمين الجدد، وتزيد كلفتهما مع كل شخص
  يُتتبَّع، وقد يتسرب القناع إلى الخلفية بعد حجب طويل.
- **المقاييس المنشورة تقيس غير ما يهمنا:** ‏MOTA وIDF1 وHOTA تكافئ صحة الهويات، أما نحن فيهمنا عدد ثواني الجسم المكشوفة، ولا
  ينشره أي معيار عام؛ وهذا ما ستقيسه خطة الاختبار الخاصة بنا.

## تفاصيل النماذج

<!-- BEGIN GENERATED: details -->
<a id="bytetrack"></a>

### ByteTrack

متتبعات تعتمد على الحركة فقط · ByteDance / HUST (Zhang et al.) · 2021 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا

المتتبع الافتراضي المعتمد على الحركة: تنبؤ Kalman مع مطابقة IoU، ومرور ثانٍ يستخدم المستطيلات منخفضة الثقة لإبقاء المسارات القائمة حيّة، ويستخدمه Mubah، وكلفته شبه معدومة على أي جهاز. اختره متتبعًا أول، وأضف فوقه مدة إمساك وتوسيعًا للمستطيل.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — (no model: Kalman filter + IoU matching) |
| المدخلات | per-frame boxes with scores from any detector |
| الصيغ | cpp, pytorch |
| الترخيص | MIT — The tracker has no weights. Clean ports: supervision (MIT, used by Mubah) and roboflow/trackers (Apache-2.0). |
| روابط | [code](https://github.com/ifzhang/ByteTrack) · [paper](https://arxiv.org/abs/2110.06864) |

**نتائج منشورة**

- MOT17 test MOTA / IDF1 / HOTA 80.3 / 77.3 / 63.1 (MOT17 test (private detector)) · [المصدر](https://github.com/ifzhang/ByteTrack)
- frames covered by the body blur (vs Naqi's IoU tracker with hold) 1121 vs 1233 of 1598 (Naqi Apple body comparison, one 53 s Short, YOLO11n boxes at 5 fps) — default ByteTrack settings dropped covers that the simpler hold-based tracker kept · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)

**السرعة**

- M3 Mac, Python, whole 53 s Short (283 detection samples): 0.031 s in total (IoU tracker: 0.004 s) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)

**استُخدم في**: [Mubah](https://github.com/haithamassoli/mubah) (مستخدم فعليًا), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مُقاس)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا يملك نموذج مظهر، فتتبدل الهويات عند تقاطع الأشخاص أو بعد قطع المشهد. وبإعداداته الافتراضية ينهي المسارات أسرع من متتبع بسيط يعتمد على الإمساك (في Naqi: 1121 إطارًا مغطى مقابل 1233)، فارفع مدة الاحتفاظ بالمسار أو أبقِ التغطية مدة بعد الإخفاق. ويسمح Mubah للمستطيلات بثقة 0.1 بتمديد المسارات (لا ببدئها) ويضيف 0.5 ثانية قبل التغطية وبعدها، بعد أن انقطع مسار امرأة في لقطة قريبة.

<a id="mlkit-face-tracking"></a>

### ML Kit face tracking IDs (enableTracking)

متتبعات تعتمد على الحركة فقط · Google · 2018 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا

هويات وجوه مجانية من كاشف الوجوه في ML Kit على Android، يستخدمها Naqi لتجميع الوجوه في مسارات من أجل تصويت الجنس. لا تختره إلا لتتبع الوجوه في تطبيق Android يستخدم ML Kit أصلًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | — (part of the ML Kit face detector) |
| مدمج | <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> أندرويد · <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> Apple (iOS وiPadOS وmacOS) — مضمَّن في حزمة المطوّر; Android 5+ or iOS |
| المدخلات | camera frames or decoded video frames |
| الصيغ | api |
| الترخيص | ML Kit terms <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Closed SDK under Google's terms; blocks fully open (F-Droid) builds. |
| روابط | [docs](https://developers.google.com/ml-kit/vision/face-detection) |

**نتائج منشورة**

- tracks over 4 identical runs of the same video 11 / 11 / 11 / 13 (Naqi Android test clip) — non-deterministic; 4,786 vs 4,550 faces on identical input · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/tree/main/apps/android/docs)

**السرعة**

- Galaxy S23, ML Kit FAST mode with tracking (detection included): 1.46 ms per frame · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/tree/main/apps/android/docs)

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مستخدم فعليًا)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: للوجوه فقط، ويعتمد على الحركة بلا Re-ID: تتبدل الهويات عند القطع وحركة الكاميرا، وتختلف النتائج بين تشغيلين متطابقين. ويعتمد التتبع على توقيت الساعة الفعلي للصور، فقد يختلف التتبع في المعالجة المسبقة عنه في البث المباشر.

<a id="naqi-iou-tracker"></a>

### Naqi IoU tracker with hold and track-level gender vote

متتبعات تعتمد على الحركة فقط · Naqi project · 2026 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا

متتبع Naqi الخاص: مطابقة IoU متبادلة، وإمساك يُبقي المستطيل المفقود مغطى (900 ملي ثانية على Android و300 على Apple)، وإعادة تعيين الهويات عند قطع المشهد، وقرار الجنس يُتخذ لكل مسار من 5 أصوات للوجه كحد أقصى، لا لكل إطار. اقرأه وصفةً عملية للتغطية لا مكتبةً جاهزة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — (no model: reciprocal / greedy IoU matching, no Re-ID) |
| المدخلات | person boxes at 10 fps (Android) or face/person boxes (Apple) |
| الصيغ | cpp |
| الترخيص | GPL-3.0 (core, Android); Naqi Personal Non-Commercial (Apple app) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — The shared core and Android code are GPL-3.0; the Apple app is under the Naqi Personal Non-Commercial License. |
| روابط | [code](https://github.com/haithamassoli/NaqiHalalVideoFilter) · [docs](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/body-10fps-2026-10.md) |

**نتائج منشورة**

- frames covered by the body blur (vs ByteTrack) 1233 vs 1121 of 1598 (Naqi Apple body comparison, one 53 s Short) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)
- body-interior probes covered (women / everyone) 28/28 (Naqi Apple integration review, 3 hard cases) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-integration-review.md)

**السرعة**

- M3 Mac, whole 53 s Short (283 detection samples): 0.004 s in total · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مستخدم فعليًا), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مستخدم فعليًا)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا نموذج مظهر فيه: تتبدل الهويات عند القطع وفي الحشود (أنتجت لقطة حشد واحدة 256 مسارًا من 433، ووسيط مدة المسار 101 ملي ثانية)، فقد يبدأ تصويت الجنس من جديد. لذلك يشترط Naqi صوتين متفقين قبل استثناء أي شخص، والتعادل أو الامتناع يعني التغطية.

<a id="sitr-iou-tracker"></a>

### Sitr IoU tracker (Tracker.swift + JS port)

متتبعات تعتمد على الحركة فقط · Sitr · 2026 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا

متتبع IoU صغير كتبه Sitr بلغة Swift لتطبيق الماك ونقله إلى JavaScript لإضافة Chrome. يبيّن أن بضع عشرات من الأسطر تكفي لإبقاء تغطية الشاشة المباشرة مستقرة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — (no model: IoU matching) |
| المدخلات | person and face boxes from YOLOX + Vision (app) or YOLOX-Nano + YuNet (extension) |
| الصيغ | cpp |
| الترخيص | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> |
| روابط | [code](https://github.com/haithamassoli/Sitr) |

**استُخدم في**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr) (مستخدم فعليًا), [Sitr (browser extension)](https://github.com/haithamassoli/Sitr) (مستخدم فعليًا)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا يوجد مقياس تتبع منشور له. ومع أخذ 8 إطارات في الثانية قد يظهر شخص جديد 125–200 ملي ثانية قبل أول تغطية؛ ويعوّض Sitr ذلك بالتغطية عند الشك وعند قطع المشهد (فرق السطوع على شبكة 32×32).

<a id="apple-vision-track-object"></a>

### Apple Vision object tracking (VNTrackObjectRequest)

متتبعات تعتمد على المظهر · Apple · 2017 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

متتبع Apple المدمج: تعطيه مستطيلًا واحدًا فيتبع تلك المنطقة حسب مظهرها. مفيد على iOS لنقل التغطية بين مرات تشغيل الكاشف؛ أدرجته خطة Naqi لـ Apple ولم تختبره.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (in the OS) |
| مدمج | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> Apple (iOS وiPadOS وmacOS) — داخل نظام التشغيل; iOS 11+, macOS 10.13+ |
| المدخلات | a seed box, then video frames |
| الصيغ | api |
| الترخيص | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Built into iOS/macOS; free to use under Apple's SDK terms. |
| روابط | [docs](https://developer.apple.com/documentation/vision/vntrackobjectrequest) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: طلب واحد لكل عنصر، فتزيد الكلفة مع عدد الأشخاص، وينحرف حين يستدير الشخص أو يُحجب. لأجهزة Apple فقط.

<a id="mlkit-object-tracking"></a>

### ML Kit Object Detection & Tracking (STREAM_MODE IDs)

متتبعات تعتمد على الحركة فقط · Google · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف الأشياء العام في ML Kit، يعطي كل شيء معرّف تتبع عبر الإطارات في وضع STREAM_MODE. لا يعرف ما هو الإنسان، فلا ينفع إلا لإبقاء المعرّفات ثابتة على مستطيلات تهمك أصلًا في تطبيق أندرويد أو iOS.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | — (Bundled in the app; Google does not publish the size increase) |
| مدمج | <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> أندرويد · <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> Apple (iOS وiPadOS وmacOS) — مضمَّن في حزمة المطوّر; Android 6+ (API 23); iOS through the ML Kit pod |
| المدخلات | Camera frames (YUV_420_888 / NV21) or bitmaps |
| الصيغ | api |
| الترخيص | ML Kit terms <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Closed SDK. Bundled only (statically linked into the app), per Google's installation-paths table. |
| روابط | [docs](https://developers.google.com/ml-kit/vision/object-detection) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا توجد فئة «شخص»: المصنف الخشن المدمج لا يعرف إلا الأزياء والطعام والأدوات المنزلية والأماكن والنباتات، فيعود الأشخاص بلا تسمية أو لا يُكشفون أصلًا. يتتبع افتراضيًا الشيء الأبرز فقط، وخمسة أشياء على الأكثر مع enableMultipleObjects، وتنصح Google بعدم تتبع عدة أشياء في البث المباشر. قد يحتاج نحو 30 إطارًا قبل أول كشف، ولا يعطي معرّفات في وضع SINGLE_IMAGE_MODE. يمكن ربط مصنف TFLite خاص، لكنك حينها تشحن نموذجك أنت.

<a id="oc-sort"></a>

### OC-SORT (and Deep OC-SORT)

متتبعات تعتمد على الحركة فقط · Carnegie Mellon University (Cao et al.) · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

متتبع حركة يصحح مرشّح Kalman بعد الحجب، فيحافظ على الأشخاص في الحركة غير الخطية مثل الرقص والرياضة. اختره بدل ByteTrack للّقطات الكثيرة الحركة السريعة المتقلبة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — (no model for OC-SORT; Deep OC-SORT adds a Re-ID CNN) |
| المدخلات | per-frame boxes from any detector |
| الصيغ | pytorch |
| الترخيص | MIT — Deep OC-SORT adds an appearance (Re-ID) model; its weights carry their own terms. |
| روابط | [code](https://github.com/noahcao/OC_SORT) · [paper](https://arxiv.org/abs/2203.14360) |

**نتائج منشورة**

- MOT17 test HOTA / MOTA / IDF1 63.2 / 78.0 / 77.5 (MOT17 test (private detector)) · [المصدر](https://github.com/noahcao/OC_SORT)
- DanceTrack test HOTA 55.1 (DanceTrack test) · [المصدر](https://github.com/noahcao/OC_SORT)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يعتمد على الحركة فقط، فقد تتبدل الهويات بعد قطع المشهد. ولم يُقَس في مشاريعنا الشقيقة.

<a id="sort"></a>

### SORT

متتبعات تعتمد على الحركة فقط · Bewley et al. · 2016 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أبسط متتبع بـ Kalman وIoU، وعليه بُنيت كل متتبعات الحركة اللاحقة. استخدم ByteTrack بدلًا منه، فهو يضيف مطابقة المستطيلات منخفضة الثقة بكلفة شبه معدومة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — (no model: Kalman filter + Hungarian IoU matching) |
| المدخلات | per-frame boxes from any detector |
| الصيغ | pytorch |
| الترخيص | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — The reference code is GPL-3.0; roboflow/trackers has an Apache-2.0 clean-room SORT. |
| روابط | [code](https://github.com/abewley/sort) · [paper](https://arxiv.org/abs/1602.00763) |

**نتائج منشورة**

- MOT15 MOTA 34.0 (2D MOT 2015 train sequences) · [المصدر](https://github.com/abewley/sort)
- MOT17 HOTA (roboflow/trackers reimplementation, default parameters) 58.4 (MOT17, YOLOX detections) · [المصدر](https://github.com/roboflow/trackers)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يُسقط المسار حين يخفق الكاشف بضعة إطارات، وهذا بالضبط الوقت الذي يجب أن تبقى فيه التغطية. والشيفرة المرجعية بترخيص GPL.

<a id="bot-sort"></a>

### BoT-SORT (optional Re-ID)

متتبعات تعتمد على المظهر · Aharon, Orfaig, Bobrovsky · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

ByteTrack مع تعويض حركة الكاميرا، ونموذج Re-ID اختياري للتعرف على المظهر. اختره للّقطات المحمولة باليد أو التي تتحرك فيها الكاميرا؛ وجزء Re-ID يساعد على بقاء تصويت الجنس مرتبطًا بالشخص بعد خروجه وعودته.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — (no model without Re-ID; with Re-ID it runs a CNN per box) |
| المدخلات | per-frame boxes (+ crops for Re-ID) |
| الصيغ | pytorch |
| الترخيص | MIT / varies (Re-ID model) — Tracker code MIT. The optional FastReID weights are trained on person Re-ID datasets with their own terms; check before shipping them. |
| روابط | [code](https://github.com/NirAharon/BoT-SORT) · [paper](https://arxiv.org/abs/2206.14651) |

**نتائج منشورة**

- MOT17 test MOTA / IDF1 / HOTA (with Re-ID) 80.5 / 80.2 / 65.0 (MOT17 test (private detector)) · [المصدر](https://github.com/NirAharon/BoT-SORT)
- MOT17 test MOTA / IDF1 / HOTA (motion + camera compensation only) 80.6 / 79.5 / 64.6 (MOT17 test) · [المصدر](https://github.com/NirAharon/BoT-SORT)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: تعويض حركة الكاميرا (مطابقة الصور) يستهلك وقتًا حقيقيًا من معالج الهاتف، وRe-ID يضيف شبكة لكل شخص في كل إطار. وهو المتتبع الافتراضي في Ultralytics، لكن مستودعه الأصلي بترخيص MIT.

<a id="norfair"></a>

### Norfair

متتبعات تعتمد على الحركة فقط · Tryolabs · 2020 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مكتبة تتبع صغيرة بلغة Python تختار فيها دالة المسافة (مستطيلات أو نقاط مفصلية أو تضمينات). مفيدة للنماذج الأولية السريعة على الحاسوب؛ وفضّل roboflow/trackers للخوارزميات المقيسة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — (no model: Kalman filter with a user-defined distance) |
| المدخلات | any points or boxes |
| الصيغ | pytorch |
| الترخيص | BSD-3-Clause |
| روابط | [code](https://github.com/tryolabs/norfair) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا توجد نتائج MOT منشورة له، وهو بلغة Python فقط.

<a id="roboflow-trackers"></a>

### roboflow/trackers (SORT, ByteTrack, OC-SORT, C-BIoU, BoT-SORT, McByte)

متتبعات تعتمد على الحركة فقط · Roboflow · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

حزمة Python واحدة بترخيص متساهل تجمع متتبعات الحركة الرئيسية خلف واجهة واحدة، مع أداة لضبط المعاملات. اخترها لسلاسل المعالجة على الحاسوب أو الخادم، لتبدّل بين ByteTrack وOC-SORT وBoT-SORT وتقيس أيها يبقي التغطية أطول.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — (pip install trackers; Re-ID and McByte extras pull in torch and larger models) |
| المدخلات | per-frame detections (supervision format) |
| الصيغ | pytorch |
| الترخيص | Apache-2.0 / varies (optional Re-ID / SAM / Cutie for McByte) — Clean-room reimplementations under Apache-2.0, so no GPL from the original SORT code. |
| روابط | [code](https://github.com/roboflow/trackers) |

**نتائج منشورة**

- MOT17 HOTA, default parameters (SORT / ByteTrack / OC-SORT / C-BIoU / BoT-SORT / BoT-SORT+ReID / McByte) 58.4 / 60.1 / 61.9 / 63.0 / 63.7 / 63.9 / 64.1 (MOT17, YOLOX detections) · [المصدر](https://github.com/roboflow/trackers)
- DanceTrack HOTA (ByteTrack / BoT-SORT / McByte) 53.3 / 57.8 / 67.2 (DanceTrack) · [المصدر](https://github.com/roboflow/trackers)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: بلغة Python فقط؛ للهواتف والمتصفحات انقل الخوارزمية نفسها (وهي قصيرة). ومقياسها يقيس دقة الهويات، لا عدد الإطارات التي تبقى مغطاة، وهذا هو المهم هنا.

<a id="boxmot"></a>

### BoxMOT (StrongSORT, Deep OC-SORT, BoostTrack, BoT-SORT…)

متتبعات تعتمد على المظهر · Mikel Broström · 2020 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

منصة قياس فيها تسعة متتبعات ونماذج Re-ID قابلة للتبديل عبر واجهة أوامر واحدة. استخدمها لمقارنة متتبعات المظهر خارج التطبيق، ثم اشحن تطبيقًا بترخيص متساهل بدلها.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — (trackers are tiny; Re-ID backbones (e.g. LightMBN, OSNet) add a CNN per box) |
| المدخلات | per-frame detections + crops for Re-ID |
| الصيغ | pytorch, onnx, cpp |
| الترخيص | AGPL-3.0 / varies (Re-ID models) <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — AGPL-3.0; each Re-ID model keeps its upstream licence. |
| روابط | [code](https://github.com/mikel-brostrom/boxmot) |

**نتائج منشورة**

- MOT17 HOTA (BoT-SORT / StrongSORT / Deep OC-SORT / ByteTrack / OC-SORT) 69.68 / 68.05 / 67.95 / 67.68 / 66.44 (MOT17 ablation split (BoxMOT harness)) · [المصدر](https://github.com/mikel-brostrom/boxmot)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ترخيص AGPL-3.0. وأرقامه على MOT17 من تقسيم خاص به، فلا تطابق أرقام مجموعة الاختبار في الأوراق البحثية.

<a id="deepsort"></a>

### DeepSORT

متتبعات تعتمد على المظهر · Wojke, Bewley, Paulus · 2017 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

SORT مع شبكة مظهر صغيرة، وهي الطريقة الكلاسيكية للتعرف على الشخص من جديد بعد الحجب. تجاوزه BoT-SORT وDeep OC-SORT؛ أدرجناه مرجعًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — (Re-ID CNN giving a 128-d appearance vector per box) |
| المدخلات | per-frame boxes + person crops |
| الصيغ | tensorflow |
| الترخيص | GPL-3.0 / GPL-3.0 (repo) <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — Ships a small Re-ID CNN (mars-small128) trained on the MARS person Re-ID dataset. |
| روابط | [code](https://github.com/nwojke/deep_sort) · [paper](https://arxiv.org/abs/1703.07402) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ترخيص GPL-3.0، ونموذج Re-ID قديم مبني على TensorFlow 1 ويعمل لكل مستطيل، وهذا مكلف على الهواتف.

<a id="edgetam"></a>

### EdgeTAM

نشر الأقنعة عبر الإطارات · Meta AI · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

تتبع أقنعة بأسلوب SAM 2 صُمم للهواتف: 16 إطارًا في الثانية على iPhone 15 Pro Max مع تصدير رسمي إلى Core ML. أفضل مرشّح لحدود أشخاص ثابتة على iOS؛ زوّده بكاشف أشخاص.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — (official Core ML parts: image encoder 9.6 MB, prompt encoder 2 MB, mask decoder 8 MB) |
| المدخلات | video + a box or points per person |
| الصيغ | pytorch, coreml, onnx |
| الترخيص | Apache-2.0 |
| روابط | [code](https://github.com/facebookresearch/EdgeTAM) · [paper](https://arxiv.org/abs/2501.07256) · [onnx](https://huggingface.co/onnx-community/EdgeTAM-ONNX) |

**نتائج منشورة**

- video J&F 72.3 (SA-V val); 87.7 (DAVIS 2017) (SA-V val / DAVIS 2017) · [المصدر](https://github.com/facebookresearch/EdgeTAM)

**السرعة**

- iPhone 15 Pro Max, Core ML, no quantization: 16 FPS · [المصدر](https://github.com/facebookresearch/EdgeTAM)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: رقم 16 إطارًا لعنصر واحد على هاتف رائد؛ وسيكون أبطأ مع عدة أشخاص أو على هاتف متوسط، فهو أنسب للمعالجة المسبقة على الهاتف منه للبث المباشر. لم نختبره بعد.

<a id="efficienttam"></a>

### EfficientTAM

نشر الأقنعة عبر الإطارات · Meta AI (Xiong et al.) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نسخة أخف من SAM 2 بمشفّرات ViT بسيطة، موجهة لتتبع الفيديو على الجهاز. بديل لـ EdgeTAM إن كنت تعمل بـ PyTorch لا Core ML.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | video + a box or points per person |
| الصيغ | pytorch |
| الترخيص | Apache-2.0 |
| روابط | [code](https://github.com/yformer/EfficientTAM) · [paper](https://arxiv.org/abs/2411.18933) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا يوجد تصدير رسمي للهواتف، ولم نتحقق من أرقام سرعته على الأجهزة لهذا الدليل.

<a id="sam2-video-predictor"></a>

### SAM 2.1 video propagation

نشر الأقنعة عبر الإطارات · Meta AI · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

تحدد كل شخص مرة واحدة بمستطيل من الكاشف، فتحمل ذاكرة SAM 2.1 قناعه بدقة البكسل عبر الفيديو، حتى مع الحجب والعودة إلى المشهد. اختره للمعالجة المسبقة على بطاقة رسوميات حين يجب ألا ترتجف التغطية أو تنزلق.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 38.9M (tiny; up to 224.4M for large. Same weights as the image model (see sam2.1-tiny).) |
| المدخلات | video + a box or points per person on one frame |
| الصيغ | pytorch, onnx |
| الترخيص | Apache-2.0 |
| روابط | [code](https://github.com/facebookresearch/sam2) · [paper](https://arxiv.org/abs/2408.00714) |

**نتائج منشورة**

- video J&F (tiny / large) 76.5 / 79.5 (SA-V test) · [المصدر](https://github.com/facebookresearch/sam2)

**السرعة**

- A100 GPU (tiny / large): 91 / 40 FPS · [المصدر](https://github.com/facebookresearch/sam2)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: تزيد الكلفة مع عدد الأشخاص المتتبَّعين، ولا يكتشف أشخاصًا جددًا، فأعد تشغيل الكاشف كل بضعة إطارات وأضف القادمين الجدد. وقد ينحرف القناع إلى الخلفية بعد حجب طويل، فوسّعه.
<!-- END GENERATED: details -->

</div>
