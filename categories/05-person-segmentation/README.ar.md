<p align="center"><a href="README.md">English</a> · <b>العربية</b></p>

<div dir="rtl">

# <img src="../../site/icons/person-standing.svg" width="28" height="28" alt="كشف الأشخاص وتقطيعهم (لحجب الجسم)" title="كشف الأشخاص وتقطيعهم (لحجب الجسم)"> كشف الأشخاص وتقطيعهم (لحجب الجسم)

> إيجاد الأشخاص كاملين، كمستطيل أو كحدود دقيقة، لتغطية الجسم بالكامل.

[→ كل الفئات](../../README.ar.md) · [كيف تختار](../../docs/choosing.ar.md) · [فئات الأجهزة](../../docs/device-tiers.ar.md)

## الغرض منه

لا يكفي حجب الوجه عند كثير من المشاهدين المسلمين، فما يريدون ستره في الغالب هو الجسم كله: الشعر والذراعان والقوام
وما تُظهره الملابس من تفاصيل. ثم إن حجب الوجه يخفق في أهم المواضع: المرأة التي تظهر من الخلف أو من بعيد أو من جانبها
لا يُكتشف لها وجه، فيتركها حجب الوجوه وحده ظاهرة تمامًا.

النماذج في هذه الصفحة تجد **الأشخاص كاملين**، إما مستطيلًا يحيط بالشخص وإما حدودًا دقيقة (قناعًا) ترسم هيئته، ليُموَّه
الجسم كله أو يُغطّى. وتُستخدم في مهمتين مختلفتين:

- **تغطية الجميع:** يُغطّى كل شخص في الإطار. هذا هو الخيار الآمن الافتراضي، ولا يحتاج شيئًا آخر.
- **تغطية بعض الأشخاص:** كتغطية النساء دون الرجال. وهذا يتطلب قرارًا بجنس كل شخص (انظر
  [التعرف على الذكر والأنثى](../03-gender-recognition/README.ar.md))، وهذا القرار هو الحلقة الأضعف، فيجب أن يميل إلى
  الستر: كل من لا يتيقن النظام منه يبقى مغطّى.

النموذج الجيد هنا ليس صاحب أعلى درجة في COCO، بل الذي **لا يترك جسمًا مكشوفًا**. عليه أن يجد الأشخاص الصغار والبعيدين،
ومن يظهر من الخلف، ومن يقطعه طرف الإطار، ومن هم وسط الحشود، وأن تصل تغطيته إلى أطراف الجسم. أما تغطية جزء من الخلفية
خطأً فمشكلة أهون بكثير من ترك شخص ظاهر.

## موقعه في سلسلة المعالجة

تسير المعالجة بهذا الترتيب:

1. إطار الفيديو، بعد تصغيره (أو تقسيمه إلى مربعات).
2. **كاشف الأشخاص أو مقطِّعهم** (هذه الصفحة).
3. [المتتبع](../06-tracking/README.ar.md)، ومعه حالة كل شخص، وتصويت الجنس لكل مسار ([03](../03-gender-recognition/README.ar.md)) إن أردت تغطية انتقائية.
4. توسيع المستطيل أو القناع، وإمساك التغطية بعد إخفاق الكاشف.
5. التمويه أو الغطاء المصمت، ثم إخراج الفيديو.

- **قبله:** تؤخذ عينات من الإطارات (يحلل Naqi عشرة إطارات في الثانية، وSitr ثمانية، وMubah كل إطار أو كل ثالث إطار)،
  وتُحجَّم إلى مقاس مدخل الكاشف. ومقاس مدخل الشبكة هو ما يحدد عدد الأشخاص الصغار الذين ستجدهم (انظر أدناه).
- **هذه الصفحة:** مستطيلات أو أقنعة لكل شخص.
- **بعده:** [متتبع](../06-tracking/README.ar.md) يُبقي تغطية كل شخص ثابتة بين مرات الكشف ويحمل تصويت الجنس. ثم تُكبَّر
  التغطية (في Naqi: المستطيل +12٪، وفي Mubah: +12٪ من كل جانب و+4٪ لكل إطار متخطّى) وتُمسَك مدة قصيرة بعد أن يخفق
  الكاشف في رؤية الشخص.
- **بالتوازي معه:** كاشف وجوه ([04](../04-face-detection/README.ar.md)) يغذّي تصويت الجنس، وبوابة كشف المشاهد غير المحتشمة
  ([07](../07-nsfw/README.ar.md)) تغطي الإطارات التي ينبغي سترها بالكامل.

## الاختيارات السريعة

توصيتنا الحالية لكل جهاز. الاختيار المعلَّم بـ«مرشّح» تقدير مدروس إلى أن نختبره بأنفسنا.

<!-- BEGIN GENERATED: picks -->
| الجهاز | المقترح |
|---|---|
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> الهاتف | [YOLO11n-seg (Ultralytics)](#yolo11n-seg), [YOLOX-Nano](#yolox-nano) |
| <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> المتصفح | [YOLOX-Nano](#yolox-nano) |
| <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> معالج الحاسوب | [YOLOX-S](#yolox-s) |
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> بطاقة رسوميات / Apple silicon | [D-FINE-S](#d-fine-s), [YOLOX-S](#yolox-s) |
| <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> خادم | [Faster R-CNN ResNet-50 FPN v2 (torchvision)](#faster-rcnn-r50-fpn-v2), [SAM 3 / SAM 3.1](#sam3) |
<!-- END GENERATED: picks -->

## حسب أخف جهاز يعمل عليه النموذج جيدًا

<!-- BEGIN GENERATED: by-tier -->
- <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> **الهاتف**: [YOLO11n-seg (Ultralytics)](#yolo11n-seg), [YOLOX-Nano](#yolox-nano), [Apple Vision human body pose (DetectHumanBodyPoseRequest)](#apple-vision-body-pose) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [Apple Vision human rectangles (VNDetectHumanRectanglesRequest)](#apple-vision-human-rectangles) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [Apple Vision person segmentation (VNGeneratePersonSegmentationRequest)](#apple-vision-person-segmentation) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [YOLO11n / s / m detect (Ultralytics)](#yolo11n), [YOLO26n / s / m detect (Ultralytics)](#yolo26n), [YOLO26n / s / m-seg (Ultralytics)](#yolo26n-seg), [YOLOv8n detect / seg (Ultralytics)](#yolov8n), [Apple Vision subject lifting (GenerateForegroundInstanceMaskRequest)](#apple-vision-foreground-instance-mask) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [D-FINE-N](#d-fine-n), [DEIMv2 Atto / Femto / Pico / N / S](#deimv2), [MediaPipe Object Detector (EfficientDet-Lite0 / SSD-MobileNetV2)](#mediapipe-efficientdet-lite0), [MediaPipe Selfie Segmenter (square / landscape)](#mediapipe-selfie-segmenter), [ML Kit Pose Detection](#mlkit-pose-detection) <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"><img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [ML Kit Selfie Segmentation](#mlkit-selfie-segmentation) <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"><img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [ML Kit Subject Segmentation](#mlkit-subject-segmentation) <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد">, [MODNet (portrait matting)](#modnet), [NanoDet-Plus](#nanodet-plus), [PP-PicoDet XS / S / M / L](#pp-picodet), [RF-DETR Atto / Femto / Pico](#rf-detr-atto-pico), [RTMDet tiny / s / m (detect)](#rtmdet), [YOLO-Wholebody34 N / T / S / C / E (PINTO)](#yolo-wholebody34), [YOLOv10 n / s / m](#yolov10n), [Apple Vision person instance masks (VNGeneratePersonInstanceMaskRequest)](#apple-vision-person-instance-mask) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [MediaPipe Pose Landmarker (lite / full) as a body detector](#mediapipe-pose-landmarker), [YOLOX-Tiny](#yolox-tiny)
- <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> **المتصفح**: [BodyPix 2.0 (TensorFlow.js)](#bodypix), [DeepLabV3 MobileNet (MediaPipe / torchvision)](#deeplabv3-mobilenet), [MobileSAM / MobileSAMv2](#mobilesam), [Robust Video Matting (RVM) MobileNetV3 / ResNet50](#robust-video-matting)
- <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> **معالج الحاسوب**: [YOLOX-S](#yolox-s), [deepghs anime_person_detection](#deepghs-anime-person), [DEIM (D-FINE / RT-DETRv2 based) N / S / M](#deim-d-fine), [MediaPipe Selfie Multiclass 256](#mediapipe-selfie-multiclass), [RTMDet-Ins tiny / s / m](#rtmdet-ins-s), [Windows AI Image Foreground Extractor (ImageForegroundExtractor)](#windows-image-foreground-extractor) <img src="../../site/icons/windows.svg" width="16" height="16" alt="ويندوز" title="ويندوز">, [Windows AI Image Object Extractor (ImageObjectExtractor)](#windows-image-object-extractor) <img src="../../site/icons/windows.svg" width="16" height="16" alt="ويندوز" title="ويندوز">, [YOLO (MultimediaTechLab, MIT YOLOv9/v7)](#yolo-multimediatechlab)
- <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> **بطاقة رسوميات / Apple silicon**: [D-FINE-S](#d-fine-s), [Faster R-CNN ResNet-50 FPN v2 (torchvision)](#faster-rcnn-r50-fpn-v2), [D-FINE-M](#d-fine-m), [RT-DETRv2 R18 (also RT-DETR R18/R34)](#rt-detrv2-r18), [RT-DETRv2 R50](#rt-detrv2-r50), [BiRefNet (general / lite / portrait / matting)](#birefnet), [EfficientSAM Ti / S](#efficientsam), [EfficientSAM3 / SAM3-LiteText](#efficientsam3), [Grounding DINO T / B](#grounding-dino), [OWLv2 B/16 / L/14](#owlv2), [RF-DETR Nano / Small / Medium / Large](#rf-detr), [RF-DETR-Seg Nano / Small / Medium / Large](#rf-detr-seg), [RT-DETRv4 S / M / L / X](#rt-detrv4), [SAM 2.1 tiny (also small / base+ / large)](#sam2.1-tiny), [Segment Anything (SAM) ViT-B / L / H](#sam-vit), [YOLO-World v2.1 S / M / L / X](#yolo-world), [YOLO12 n / s](#yolo12n), [YOLOX-M](#yolox-m)
- <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> **خادم**: [SAM 3 / SAM 3.1](#sam3)
- <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> **غير معروف (لا أوزان منشورة أو لا تقارير بعد)**: [Apple Vision tap-to-segment (GenerateIterativeSegmentationRequest)](#apple-vision-iterative-segmentation) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">
<!-- END GENERATED: by-tier -->

## المقارنة

<!-- BEGIN GENERATED: table -->
| النموذج | النوع | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> | <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> | <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> | <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> | <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> | الحجم | أبرز نتيجة | الترخيص | الحالة |
|---|---|---|---|---|---|---|---|---|---|---|
| [YOLO11n-seg (Ultralytics)](#yolo11n-seg) | تقطيع الأشخاص (حدود دقيقة) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 2.9M · 5.8 MB | COCO mask mAP50-95 (box) 32.0 (38.9) (COCO val2017) | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا |
| [YOLOX-Nano](#yolox-nano) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 0.91M · 3.7 MB | women shown (whole Sitr pipeline, hide-women strict) 1 of 299 (0.3 %) (366 Wikimedia Commons photos) | Apache-2.0 | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا |
| [Apple Vision human body pose (DetectHumanBodyPoseRequest)](#apple-vision-body-pose) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> | واجهات مدمجة في النظام | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | person recall (box = hull of joints, centre rule) 16.6 % overall; 54.4 % large, 22.4 % back views, 0 % small (Sitr COCO person-recall set (796 people)) | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس |
| [Apple Vision human rectangles (VNDetectHumanRectanglesRequest)](#apple-vision-human-rectangles) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> | واجهات مدمجة في النظام | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | person recall (IoU ≥ 0.5), revision 2 25.8 % full body; 37.8 % full ∪ upper body (Sitr COCO person-recall set (796 people)) | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس |
| [Apple Vision person segmentation (VNGeneratePersonSegmentationRequest)](#apple-vision-person-segmentation) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> | واجهات مدمجة في النظام | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | body-interior points covered (fast / balanced / accurate) 28/28, 25/28, 26/28 (Naqi Apple review, 3 hard cases from two YouTube Shorts) | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس |
| [YOLO11n / s / m detect (Ultralytics)](#yolo11n) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 2.6M | COCO box mAP50-95 (n / s / m) 39.5 / 47.0 / 51.5 (COCO val2017) | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس |
| [YOLO26n / s / m detect (Ultralytics)](#yolo26n) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 2.4M · 9.9 MB | COCO box mAP50-95 (n / s / m) 40.9 / 48.6 / 53.1 (COCO val2017) | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس |
| [YOLO26n / s / m-seg (Ultralytics)](#yolo26n-seg) | تقطيع الأشخاص (حدود دقيقة) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 2.7M · 5.5 MB | COCO mask mAP50-95 (box), n / s / m 33.9 (39.6) / 40.0 (47.3) / 44.1 (52.5) (COCO val2017) | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس |
| [YOLOv8n detect / seg (Ultralytics)](#yolov8n) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 3.2M | COCO box mAP50-95 (det n); seg n mask (box) 37.3; 30.5 (36.7) (COCO val2017) | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس |
| [Apple Vision subject lifting (GenerateForegroundInstanceMaskRequest)](#apple-vision-foreground-instance-mask) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> | واجهات مدمجة في النظام | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | — | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [D-FINE-N](#d-fine-n) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 4M · 4.5 MB | COCO box mAP50-95 42.8 (COCO val2017) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [DEIMv2 Atto / Femto / Pico / N / S](#deimv2) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 0.5M | COCO box mAP50-95 (Atto / Femto / Pico / N / S) 23.8 / 31.0 / 38.5 / 43.0 / 50.9 (COCO val2017) | DEIMv2 License / DEIMv2 License (non-commercial) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [MediaPipe Object Detector (EfficientDet-Lite0 / SSD-MobileNetV2)](#mediapipe-efficientdet-lite0) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [MediaPipe Selfie Segmenter (square / landscape)](#mediapipe-selfie-segmenter) | تقطيع الصور الشخصية وفصل الخلفية | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 0.106M · 0.25 MB | mask IoU 96.5 % (Google's 1,594-image evaluation set (model card)) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [ML Kit Pose Detection](#mlkit-pose-detection) <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"><img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> | واجهات مدمجة في النظام | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 10.1 MB | — | ML Kit terms <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [ML Kit Selfie Segmentation](#mlkit-selfie-segmentation) <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"><img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> | واجهات مدمجة في النظام | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | — | — | ML Kit terms <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [ML Kit Subject Segmentation](#mlkit-subject-segmentation) <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> | واجهات مدمجة في النظام | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | — | — | ML Kit terms <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [MODNet (portrait matting)](#modnet) | تقطيع الصور الشخصية وفصل الخلفية | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 6.6 MB | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [NanoDet-Plus](#nanodet-plus) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [PP-PicoDet XS / S / M / L](#pp-picodet) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 1.18M | COCO box mAP50-95 (XS-320 / S-416 / M-416 / L-640) 23.5 / 32.5 / 37.5 / 42.6 (COCO val2017) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [RF-DETR Atto / Femto / Pico](#rf-detr-atto-pico) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 7.4M | COCO box mAP50-95 (Atto / Femto / Pico) 30.5 / 37.8 / 41.6 (COCO val2017) | PML-1.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [RTMDet tiny / s / m (detect)](#rtmdet) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 4.8M | COCO box mAP50-95 (tiny / s / m) 41.1 / 44.6 / 49.4 (COCO val2017) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [YOLO-Wholebody34 N / T / S / C / E (PINTO)](#yolo-wholebody34) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 2.4 MB | body AP50-95 (N / T / S / C / E) 0.606 / 0.743 / 0.850 / 0.877 / 0.894 (author's own validation set (not comparable with COCO)) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [YOLOv10 n / s / m](#yolov10n) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 2.3M | COCO box mAP50-95 (n / s / m) 38.5 / 46.3 / 51.1 (COCO val2017) | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Apple Vision person instance masks (VNGeneratePersonInstanceMaskRequest)](#apple-vision-person-instance-mask) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> | واجهات مدمجة في النظام | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | principal people found / body points covered 10/11, 22/28 (Naqi Apple review, 107 frames) | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [MediaPipe Pose Landmarker (lite / full) as a body detector](#mediapipe-pose-landmarker) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | frames covered by the body blur (lite / full) 1332 / 1241 of 1598 (Naqi Apple body comparison, one 53 s Short) | Apache-2.0 | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [YOLOX-Tiny](#yolox-tiny) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 5.06M · 10.3 MB | person recall (IoU ≥ 0.5) 78.9 % at 1280×768; 71.0 % at 640×384 (Sitr COCO person-recall set (200 images, 796 people ≥ 40 px)) | Apache-2.0 | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [BodyPix 2.0 (TensorFlow.js)](#bodypix) | تقطيع الصور الشخصية وفصل الخلفية | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | — | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [DeepLabV3 MobileNet (MediaPipe / torchvision)](#deeplabv3-mobilenet) | تقطيع الصور الشخصية وفصل الخلفية | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 2.78 MB | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [MobileSAM / MobileSAMv2](#mobilesam) | تقطيع بالتلقين (عائلة SAM) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 9.66M | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Robust Video Matting (RVM) MobileNetV3 / ResNet50](#robust-video-matting) | تقطيع الصور الشخصية وفصل الخلفية | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [YOLOX-S](#yolox-s) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 9.0M · 18.2 MB | person recall (IoU ≥ 0.5) 85.1 % (677/796) (Sitr COCO person-recall set, 1280×768 input) | Apache-2.0 | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا |
| [deepghs anime_person_detection](#deepghs-anime-person) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | MIT / MIT (model card) / AGPL in practice <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [DEIM (D-FINE / RT-DETRv2 based) N / S / M](#deim-d-fine) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 4M | COCO box mAP50-95 (DEIM-D-FINE N / S / M) 43.0 / 49.0 / 52.7 (COCO val2017) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [MediaPipe Selfie Multiclass 256](#mediapipe-selfie-multiclass) | تقطيع الصور الشخصية وفصل الخلفية | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 16.4 MB | mean IoU over 6 classes 77.2 % (Google's 918-image evaluation set (model card)) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [RTMDet-Ins tiny / s / m](#rtmdet-ins-s) | تقطيع الأشخاص (حدود دقيقة) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 10.2M | COCO mask mAP50-95 (box), tiny / s / m 35.4 (40.5) / 38.7 (44.0) / 42.1 (48.8) (COCO val2017) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Windows AI Image Foreground Extractor (ImageForegroundExtractor)](#windows-image-foreground-extractor) <img src="../../site/icons/windows.svg" width="16" height="16" alt="ويندوز" title="ويندوز"> | واجهات مدمجة في النظام | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | — | Windows App SDK / Windows OS component <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Windows AI Image Object Extractor (ImageObjectExtractor)](#windows-image-object-extractor) <img src="../../site/icons/windows.svg" width="16" height="16" alt="ويندوز" title="ويندوز"> | واجهات مدمجة في النظام | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | — | Windows App SDK / Windows OS component <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [YOLO (MultimediaTechLab, MIT YOLOv9/v7)](#yolo-multimediatechlab) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [D-FINE-S](#d-fine-s) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 10M | COCO box mAP50-95 48.5 (COCO val2017) | Apache-2.0 | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا |
| [Faster R-CNN ResNet-50 FPN v2 (torchvision)](#faster-rcnn-r50-fpn-v2) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 43.7M · 167 MB | COCO box mAP50-95 46.7 (COCO val2017) | BSD-3-Clause | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا |
| [D-FINE-M](#d-fine-m) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 19M | COCO box mAP50-95 52.3 (COCO val2017) | Apache-2.0 | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس |
| [RT-DETRv2 R18 (also RT-DETR R18/R34)](#rt-detrv2-r18) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 20M | COCO box mAP50-95 (v2-S, R18) 48.1 (COCO val2017) | Apache-2.0 | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس |
| [RT-DETRv2 R50](#rt-detrv2-r50) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 42M | COCO box mAP50-95 (v2-M R50) 51.9 (COCO val2017) | Apache-2.0 | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس |
| [BiRefNet (general / lite / portrait / matting)](#birefnet) | تقطيع الصور الشخصية وفصل الخلفية | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 115 MB | — | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [EfficientSAM Ti / S](#efficientsam) | تقطيع بالتلقين (عائلة SAM) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [EfficientSAM3 / SAM3-LiteText](#efficientsam3) | تقطيع بالتلقين (عائلة SAM) | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | Apache-2.0 / Apache-2.0 (tag) <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Grounding DINO T / B](#grounding-dino) | كشف بمفردات مفتوحة (وصف نصي) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 719 MB | COCO zero-shot box AP (T) 48.4 (COCO val2017) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [OWLv2 B/16 / L/14](#owlv2) | كشف بمفردات مفتوحة (وصف نصي) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 128 MB | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [RF-DETR Nano / Small / Medium / Large](#rf-detr) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 30.5M · 28.8 MB | COCO box mAP50-95 (N / S / M / L) 48.4 / 53.0 / 54.7 / 56.5 (COCO val2017) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [RF-DETR-Seg Nano / Small / Medium / Large](#rf-detr-seg) | تقطيع الأشخاص (حدود دقيقة) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 33.6M | COCO mask mAP50-95 (N / S / M / L) 40.3 / 43.1 / 45.3 / 47.1 (COCO val2017) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [RT-DETRv4 S / M / L / X](#rt-detrv4) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | COCO box mAP50-95 (S / M / L / X) 49.8 / 53.7 / 55.4 / 57.0 (COCO val2017) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [SAM 2.1 tiny (also small / base+ / large)](#sam2.1-tiny) | تقطيع بالتلقين (عائلة SAM) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 38.9M | video J&F (tiny / small / base+ / large) 76.5 / 76.6 / 78.2 / 79.5 (SA-V test) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Segment Anything (SAM) ViT-B / L / H](#sam-vit) | تقطيع بالتلقين (عائلة SAM) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 636M | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [YOLO-World v2.1 S / M / L / X](#yolo-world) | كشف بمفردات مفتوحة (وصف نصي) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | LVIS zero-shot AP (S / M / L / X) 18.5 / 24.1 / 26.8 / 28.6 (LVIS minival) | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [YOLO12 n / s](#yolo12n) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 2.6M | COCO box mAP50-95 (n / s) 40.6 / 48.0 (COCO val2017) | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [YOLOX-M](#yolox-m) | كشف الأشخاص (مستطيلات) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 25.3M · 50.8 MB | person recall (IoU ≥ 0.5) 87.1 % at 1280×768 (Sitr COCO person-recall set) | Apache-2.0 | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [SAM 3 / SAM 3.1](#sam3) | تقطيع بالتلقين (عائلة SAM) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 848M | — | SAM License / SAM License (gated) <img src="../../site/icons/file-text.svg" width="16" height="16" alt="شروط خاصة" title="شروط خاصة"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Apple Vision tap-to-segment (GenerateIterativeSegmentationRequest)](#apple-vision-iterative-segmentation) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> | واجهات مدمجة في النظام | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | — | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |

<sub>مولَّد من `data/models/` بواسطة `scripts/build.py`. <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> <img src="../../site/icons/compass.svg" width="16" height="16" alt="مدمج في المتصفح" title="مدمج في المتصفح"> <img src="../../site/icons/windows.svg" width="16" height="16" alt="ويندوز" title="ويندوز"> مدمج في Apple / أندرويد / المتصفح / ويندوز. <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> عملي · <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> يعمل مع قيود · <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> غير عملي · <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> غير معروف. الترخيص: <img src="../../site/icons/file-text.svg" width="16" height="16" alt="شروط خاصة" title="شروط خاصة"> شروط خاصة · <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> حقوق متروكة (copyleft) · <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> غير تجاري · <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> غير واضح · <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> مغلق.</sub>
<!-- END GENERATED: table -->

الأرقام مأخوذة من الورقة البحثية لكل نموذج أو بطاقته أو من مشاريعنا الشقيقة، على مجموعات بيانات وأجهزة مختلفة،
فقارن داخل المصدر الواحد لا بين الصفوف. مقارنتنا الموحّدة مخطط لها: انظر [قائمة الاختبار](../../docs/test-queue.ar.md).

## كيف تختار

**1. مستطيل أم حدود دقيقة؟** المستطيل يحيط بالجسم كله، فهو التغطية الأسلم. يموّه Mubah مستطيلات موسّعة، وتخلّى عن الأقنعة
عن قصد. وفي اختبارات Naqi ترك قناع YOLO11n-seg شريطًا من البطن ظاهرًا في لقطة قريبة غطّاها المستطيل، لذلك يستخدم Naqi
مستطيلًا موسّعًا في وضع «الجسم» العادي، ولا يستخدم الأقنعة إلا في وضع «الجسم بدقة». لا تختر الأقنعة إلا إذا كان تمويه
الخلفية يزعج المشاهد فعلًا، ووسّعها دائمًا.

**2. انتبه إلى الترخيص (فخ Ultralytics).** نماذج Ultralytics ‏YOLOv8 وYOLO11 وYOLO12 وYOLO26، ونموذج YOLOv10 من جامعة
تسينغهوا، و*كل* نموذج دُرّب بمكتبة Ultralytics (بما فيها النماذج المعدّلة للوجوه وNudeNet، أيًّا كان ما تقوله بطاقتها)
خاضعة لترخيص AGPL-3.0. هذا مقبول لتطبيق مفتوح المصدر ينشر شيفرته كاملة، حتى لو كان عرضًا تجريبيًا مستضافًا على الويب،
لكنه فخ لمن يريد لاحقًا تطبيقًا مغلقًا أو مدفوعًا. وتوجد بدائل بترخيص متساهل بكل الأحجام:

| الحاجة | خيار Apache أو MIT أو BSD | تجنّبه إن لم تستطع نشر الشيفرة |
|---|---|---|
| كاشف مستطيلات صغير جدًا (هاتف، متصفح) | YOLOX-Nano وPP-PicoDet وD-FINE-N وYOLO-Wholebody34 (MIT) | YOLO26n وYOLO11n |
| كاشف مستطيلات متوسط | YOLOX-S وD-FINE-S وDEIM وRT-DETRv2/v4 وRTMDet | YOLO11s/m |
| أعلى دقة | RF-DETR بأحجام N إلى L، وFaster R-CNN v2 (BSD) | — |
| حدود دقيقة | RF-DETR-Seg وRTMDet-Ins | YOLO11n-seg وYOLO26n-seg |

وانتبه أيضًا: DEIMv2 للاستخدام غير التجاري فقط، وأحجام RF-DETR الصغيرة (Atto وFemto وPico) بترخيص PML الخاص بـ Roboflow،
وRVM وYOLO-World بترخيص GPL، ولـ SAM 3 ترخيص خاص من Meta.

**3. حسب الجهاز:**

- <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> **الهاتف:** ‏YOLOX-Nano ‏(3.7 ميغابايت، Apache) هو الاختيار بترخيص متساهل، وYOLO11n-seg هو المقيس فعلًا: على Galaxy S23
  بعشرة إطارات في الثانية يضيف إلى المعالجة المسبقة نحو 1.4 ضعف طول الفيديو، ويعطي الأقنعة أيضًا. وعلى iPhone تصلح
  مستطيلات الأشخاص في Apple Vision (المراجعة 3) احتياطًا لا يحتاج تنزيلًا، أما المراجعة 2 فضعيفة جدًا (استدعاء 25.8٪).
  والمرشحان التاليان للاختبار بترخيص Apache هما D-FINE-N وPP-PicoDet.
- <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> **المتصفح:** يعمل YOLOX-Nano في إضافة Sitr لمتصفح Chrome بزمن 24–27 ملي ثانية للإطار على أربعة خيوط WASM. ولـ D-FINE-N
  وRF-DETR-Nano نسخ جاهزة لـ transformers.js تعمل مع WebGPU، ولم نختبرها.
- <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> **معالج الحاسوب:** ‏YOLOX-S، فاستدعاؤه أفضل ما وُثّق بين الكواشف هنا (85٪ على مجموعة Sitr من COCO بدقة 1280×768). وإن كان
  بطيئًا فانزل إلى مدخل 640، مع العلم أن استدعاء الأشخاص الصغار سينخفض.
- <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> **بطاقة الرسوميات وApple silicon:** يعمل YOLOX-S على المحرك العصبي (Neural Engine) في 15 ملي ثانية بدقة 1280×768 (Sitr، حجب الشاشة المباشر).
  ولمعالجة ملفات الفيديو مسبقًا فإن D-FINE-S ‏(Mubah) بدقة 640–960 خيار جيد بترخيص Apache، وRF-DETR-Seg هو المرشح مفتوح
  الترخيص للحدود الدقيقة.
- <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> **الخادم:** وجد Faster R-CNN v2 بدقة 1280 أكبر عدد من الأشخاص في صورة الحشد عند Mubah. ويقبل SAM 3 وصفًا نصيًا («امرأة»)
  ويتتبع الأقنعة عبر الفيديو، لكنه يحتاج بطاقة رسوميات كبيرة ومراجعة لترخيصه الخاص.

**4. مقاس المدخل أهم من النموذج.** وجد YOLOX-S ‏72.2٪ من الأشخاص بمدخل 640×384، و85.1٪ بمدخل 1280×768؛ أما دقة الالتقاط
(1280 أو 1920) فلم تغيّر شيئًا. الأشخاص الصغار يحتاجون مدخلًا كبيرًا أو تقسيم الإطار إلى مربعات. والاستثناء نماذج DETR
المدرّبة على 640 ‏(D-FINE وRT-DETR): يسوء أداؤها فوق نحو 960 (وجد D-FINE-S ‏36 شخصًا بدقة 960 و16 بدقة 1280 في صورة الحشد
نفسها)، فقسّم الإطار بدل تكبيره لها.

**5. مباشر أم مسبق؟**

| | مباشر (شاشة، مكالمة، فيديو قيد التشغيل) | مسبق (تنظيف ملف) |
|---|---|---|
| الميزانية | نحو 33 ملي ثانية للإطار، وغالبًا أقل | دقائق لكل فيديو مقبولة |
| الكاشف | صغير جدًا أو صغير، يعمل كل 2–4 إطارات | نموذج أكبر، كل إطار، بدقة أعلى |
| بين مرات الكشف | تنبؤ المتتبع مع الإمساك | يمكن النظر إلى الأمام وتمديد التغطية إلى الوراء زمنيًا |
| الحدود | مستطيل أو قناع رخيص | أقنعة، ونشر SAM 2.1، وفصل دقيق للخلفية |

**6. التغطية الانتقائية.** الكواشف المعتادة لا تقول إلا «شخص». ولاستثناء الرجال أو النساء تحتاج قرار جنس لكل مسار
([03](../03-gender-recognition/README.ar.md))، وكل المشاريع هنا تجعله يميل إلى الستر. أما نماذج المفردات المفتوحة (YOLO-World
وGrounding DINO و«امرأة» في SAM 3) وصفتا الذكر والأنثى في YOLO-Wholebody34 فتجارب مثيرة للاهتمام، لا بديل عن تلك القاعدة.

## حدود معروفة

- **الأشخاص الصغار والبعيدون:** وهو أكثر الإخفاقات شيوعًا. بقي المارة الذين طولهم نحو 20 بكسل في إطار التحليل عند Naqi
  (بدقة 640) ظاهرين؛ ووجدت مستطيلات Apple Vision (المراجعة 2) ‏1.6٪ فقط من الأشخاص الصغار في مجموعة Sitr؛ وحتى YOLOX-S
  بدقة 1280×768 وجد 78.4٪ منهم. وفات نموذجَي YOLO في مراجعة Naqi شخصٌ يظهر على شاشة داخل الفيديو (شاشة كاميرا أو تلفاز).
- **الأقنعة تترك فجوات:** الحدود الدقيقة تفوتها الملابس الفضفاضة والأصابع والأطراف، وفي إحدى لقطات Naqi القريبة ظهر البطن
  من فجوة في القناع. وسّع الأقنعة أو استخدم المستطيلات.
- **اللقطات القريبة جدًا والتأطير الغريب:** قد تهبط ثقة الكاشف إلى 0.10–0.27 في لقطة يملأ فيها الوجه الإطار؛ وبهذا فقد
  Mubah مسار امرأة حتى سمح للمستطيلات منخفضة الثقة بتمديد المسارات. والمشاهد المجمّعة والشاشات المقسومة تربك الكواشف أيضًا
  (فات Vision في مراجعته الثانية مشهدٌ مجمّع من ثلاث لقطات).
- **الحشود:** يتفاوت عدد المستطيلات في الحشود تفاوتًا كبيرًا بين النماذج والدقات، وتتفتت المسارات (أنتجت لقطة حشد واحدة عند
  Naqi ‏256 مسارًا). وتغطية المنطقة كلها، أو الإطار كله، كثيرًا ما تكون الحل الصادق.
- **الرسوم المتحركة والأنمي:** تعمل كواشف COCO جزئيًا على الرسوم ثلاثية الأبعاد وبضعف على الأنمي؛ ويلزم نموذج مخصص
  (deepghs anime_person_detection) لم يُختبر بعد.
- **تأخر التغطية الأولى:** مع أخذ ثمانية إطارات في الثانية قد يظهر الشخص الجديد 125–200 ملي ثانية قبل أول تغطية (Sitr).
  المعالجة المسبقة تستطيع مدّ التغطية إلى الوراء زمنيًا، أما المباشرة فلا.
- **الجنس ليس كشفًا:** النماذج التي تكشف كل الأشخاص لا تستطيع وحدها تنفيذ «النساء فقط»، والأوصاف النصية دون تدريب مسبق
  تحمل تحيزًا. اجعل «تغطية الجميع» هي الإعداد الافتراضي.
- **الأدلة محدودة:** قاست مشاريعنا الشقيقة على هاتف Galaxy S23 واحد وحاسوب M3 واحد، ولا توجد أرقام لهاتف متوسط أو Windows أو
  بطاقات NVIDIA أو WebGPU في المتصفح. ومجموعة الاستدعاء عند Sitr ‏200 صورة من COCO، ولا توجد بعدُ مجموعة موسومة للمحجبات
  والمنتقبات ولابسات العباءة، أو لأشخاص بلباس محتشم يظهرون من الخلف، أو للرسوم المتحركة. وأرقام الحشود عند Mubah عدد
  مستطيلات لا نسبة استدعاء.

## تفاصيل النماذج

<!-- BEGIN GENERATED: details -->
<a id="yolo11n-seg"></a>

### YOLO11n-seg (Ultralytics)

تقطيع الأشخاص (حدود دقيقة) · Ultralytics · 2024 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا

كاشف الجسم الذي يستخدمه Naqi على Android وiOS والويب والخادم: نموذج واحد بحجم 6–12 ميغابايت يعطي مستطيلات الأشخاص وحدودهم معًا، وقد قيس على هاتف حقيقي. اختره للتطبيقات مفتوحة المصدر التي تقبل ترخيص AGPL، وإلا فاستخدم YOLOX أو RF-DETR-Seg.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 2.9M · 5.8 MB (Core ML MLProgram fp16 as shipped by Naqi (Apple); the ONNX fp32 export is 11.7 MB) |
| المدخلات | 640×640 letterbox |
| الصيغ | pytorch, onnx, coreml, tflite, tfjs, openvino, ncnn |
| الترخيص | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — AGPL-3.0 or a paid Ultralytics Enterprise licence. Anything you train with Ultralytics is treated as AGPL too, and AGPL covers network use, so a hosted demo must publish its source. COCO-trained. |
| روابط | [code](https://github.com/ultralytics/ultralytics) · [docs](https://docs.ultralytics.com/models/yolo11/) |

**نتائج منشورة**

- COCO mask mAP50-95 (box) 32.0 (38.9) (COCO val2017) · [المصدر](https://docs.ultralytics.com/models/yolo11/)
- principal people found / body points covered (union of masks) 10/11 people, 26/28 points (Naqi Apple review, 107 frames from two YouTube Shorts (diagnostic, not recall)) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)
- face→body unique association 8/8 (YOLO26n-seg 6/8) (same Naqi review) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)
- mean covered area vs old face-only output box 0.723, mask 0.620 (before 0.585) (Naqi Android, 53 s Short) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/body-10fps-2026-10.md)

**السرعة**

- Galaxy S23, CPU (ONNX Runtime XNNPACK, 4 threads), 10 fps sampling: 74.8 s analysis for a 53.3 s Short (≈1.3–1.4× the source length) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/body-10fps-2026-10.md)
- M3 Mac, Core ML, all compute units: 7.02 ms per frame (CPU+GPU 11.93 ms, CPU only 17.73 ms) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)
- M3 Mac, ONNX Runtime CPU, 4 threads: 43.0 ms boxes, 44.1 ms with masks (p50) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/body-10fps-2026-10.md)

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مستخدم فعليًا), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مستخدم فعليًا), [Naqi (web)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مستخدم فعليًا), [Naqi (server)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مستخدم فعليًا)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ترخيص AGPL: أي تطبيق يضمّنه يجب أن ينشر مصدره بالترخيص نفسه (أو يشتري ترخيصًا). يبقى المارة الذين طولهم نحو 20 بكسل في إطار تحليل بدقة 640 ظاهرين. وتركت الأقنعة وحدها شريطًا من البطن وثقوبًا في الملابس ظاهرة في اختبارات Naqi، لذلك يغطي Naqi مستطيلًا موسّعًا بنسبة 12٪ في وضع الجسم العادي.

<a id="yolox-nano"></a>

### YOLOX-Nano

كشف الأشخاص (مستطيلات) · Megvii · 2021 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا

كاشف أشخاص بحجم 3.7 ميغابايت وترخيص Apache، يعمل فعلًا في إضافة Sitr لمتصفح Chrome بنحو 25 ملي ثانية للإطار على المعالج. اختره إن احتجت كاشف مستطيلات صغيرًا وبترخيص متساهل ومجرَّبًا في المتصفح أو على الهاتف.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 0.91M · 3.7 MB (official yolox_nano.onnx, fp32) |
| المدخلات | 416×416 |
| الصيغ | pytorch, onnx, ncnn, openvino |
| الترخيص | Apache-2.0 — Trained on COCO train2017 (annotations CC BY 4.0, images under their Flickr licences). |
| روابط | [code](https://github.com/Megvii-BaseDetection/YOLOX) · [paper](https://arxiv.org/abs/2107.08430) |

**نتائج منشورة**

- women shown (whole Sitr pipeline, hide-women strict) 1 of 299 (0.3 %) (366 Wikimedia Commons photos) — YOLOX-Nano + YuNet + MobileNetV3 gender model; a half-size second pass rescues small people · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)
- COCO box mAP50-95 25.8 (COCO val2017) · [المصدر](https://github.com/Megvii-BaseDetection/YOLOX)

**السرعة**

- M3 Mac, Chrome, ONNX Runtime Web WASM, 4 threads: 24–27 ms per frame (p50) · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)
- M3 Mac, Chrome, ONNX Runtime Web WASM, 1 thread: 36–50 ms per frame (p50) · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)

**استُخدم في**: [Sitr (browser extension)](https://github.com/haithamassoli/Sitr) (مستخدم فعليًا)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: دقته على COCO منخفضة (25.8). يفوته الأشخاص الصغار أو البعيدون ومن يحجبهم شيء آخر؛ لذلك يضيف Sitr مرورًا ثانيًا بنصف الحجم ويغطي الإطار كله عند الشك. قد يظهر شخص جديد 125–200 ملي ثانية قبل أن تظهر التغطية عند أخذ 8 إطارات في الثانية.

<a id="apple-vision-body-pose"></a>

### Apple Vision human body pose (DetectHumanBodyPoseRequest)

واجهات مدمجة في النظام · Apple · 2020 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس

هيكل الجسم ثنائي الأبعاد في Vision (‏19 مفصلًا لكل شخص)، متاح مجانًا على كل iPhone وiPad وMac منذ iOS 14. قد يجد جسمًا وجهُه مخفي، ويحدد موضع الجذع والساقين، لكنه في اختبار Sitr وجد أشخاصًا أقل من طلب مستطيلات الأشخاص، فاستخدمه إشارة إضافية فقط.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (Built into the OS) |
| مدمج | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> Apple (iOS وiPadOS وmacOS) — داخل نظام التشغيل; iOS 14+, macOS 11+ (revision 2 with hands: iOS 18+, macOS 15+) |
| المدخلات | any image or pixel buffer; returns one observation of up to 19 named body joints per person |
| الصيغ | api |
| الترخيص | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Part of iOS, iPadOS and macOS; nothing to download or redistribute. |
| روابط | [docs](https://developer.apple.com/documentation/vision/detecthumanbodyposerequest) · [web](https://developer.apple.com/documentation/vision/vndetecthumanbodyposerequest) |

**نتائج منشورة**

- person recall (box = hull of joints, centre rule) 16.6 % overall; 54.4 % large, 22.4 % back views, 0 % small (Sitr COCO person-recall set (796 people)) · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md)
- joints per person 19 (revision 1) · [المصدر](https://developer.apple.com/documentation/vision/vnhumanbodyposeobservation/jointname)

**السرعة**

- M3 Mac, Vision, 1280 px CGImage (noisy run): 32.0 ms p50 / 73.3 ms p95 · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md)

**استُخدم في**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md) (مُقاس)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يعطي مفاصل لا مستطيلًا ولا قناعًا: تبني التغطية من الغلاف المحيط بالمفاصل، ويجب توسيعها بسخاء. في مجموعة Sitr من COCO وجد 16.6٪ من الأشخاص (مقابل 25.8٪ لمستطيلات الأشخاص)، ولم يجد أي شخص أقصر من 80 بكسل، ولم يجد إلا 22.4٪ من الأشخاص المصوَّرين من الخلف. وإضافته إلى مستطيلات الأشخاص رفعت نسبة الاكتشاف أقل من نقطة واحدة بضعف الكلفة. لا نتائج منشورة للجالسين، ولا للباس الفضفاض كالعباءة الذي يخفي الأطراف، ولا للفيديو.

<a id="apple-vision-human-rectangles"></a>

### Apple Vision human rectangles (VNDetectHumanRectanglesRequest)

واجهات مدمجة في النظام · Apple · 2019 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس

مستطيلات أشخاص مجانية مدمجة في iOS وmacOS. المراجعة 3 (iOS 27) أفضل بكثير من المراجعة 2، وكانت إحدى نقطتَي البداية اللتين أوصى بهما Naqi؛ احتفظ بها احتياطًا لا يحتاج تنزيلًا، لا كاشفًا رئيسيًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (in the OS) |
| مدمج | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> Apple (iOS وiPadOS وmacOS) — داخل نظام التشغيل; iOS 13+, macOS 10.15+ (full body from iOS 15) |
| المدخلات | any image; optional upperBodyOnly |
| الصيغ | api |
| الترخيص | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Built into iOS/macOS. Revision 3 ships with iOS 27. |
| روابط | [docs](https://developer.apple.com/documentation/vision/vndetecthumanrectanglesrequest) |

**نتائج منشورة**

- person recall (IoU ≥ 0.5), revision 2 25.8 % full body; 37.8 % full ∪ upper body (Sitr COCO person-recall set (796 people)) — small people 1.6 %, back views 43.5 %; YOLOX-S got 85.1 % on the same set · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md)
- principal people found (rev 2 / rev 3) 7/11 / 10/11 (Naqi Apple review, 107 frames) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)

**السرعة**

- M3 Mac, Vision, quiet run, 1280 px: 2.7 ms p50 · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md)
- M3 Mac, Vision, 360×640 frames (rev 2 / rev 3): 6.44 / 8.78 ms · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)

**استُخدم في**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr) (مرفوض), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مُقاس)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: وجدت المراجعة 2 نسبة 25.8٪ فقط من الأشخاص في مجموعة Sitr من COCO، ولم تكد تجد الأشخاص الصغار (1.6٪)؛ وإضافة وضعية الجسم زادت أقل من نقطة بضعف الكلفة. وفاتها أيضًا مشهد مجمّع من ثلاث لقطات في مراجعة Naqi. رفضها Sitr كاشفًا رئيسيًا.

<a id="apple-vision-person-segmentation"></a>

### Apple Vision person segmentation (VNGeneratePersonSegmentationRequest)

واجهات مدمجة في النظام · Apple · 2021 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس

قناع أشخاص مجاني لا يحتاج تنزيلًا على iPhone والماك، ومستوى «fast» سريع بما يكفي للفيديو. اختره إن أردت تغطية الجميع في تطبيق Apple دون تضمين نموذج.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (in the OS) |
| مدمج | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> Apple (iOS وiPadOS وmacOS) — داخل نظام التشغيل; iOS 15+, macOS 12+ |
| المدخلات | any image; quality levels fast / balanced / accurate |
| الصيغ | api |
| الترخيص | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Built into iOS/macOS; free to use in apps under Apple's SDK terms. Nothing to download. |
| روابط | [docs](https://developer.apple.com/documentation/vision/vngeneratepersonsegmentationrequest) |

**نتائج منشورة**

- body-interior points covered (fast / balanced / accurate) 28/28, 25/28, 26/28 (Naqi Apple review, 3 hard cases from two YouTube Shorts) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)

**السرعة**

- M3 Mac, Vision (fast / balanced / accurate): 8.30 / 18.88 / 60.67 ms per frame · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)

**استُخدم في**: [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مُقاس)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: قناع واحد لكل الأشخاص، فلا يمكنه استثناء الرجال أو النساء انتقائيًا. ولأجهزة Apple فقط. اختبره Naqi لكنه اعتمد YOLO11n-seg نموذجًا واحدًا لكل إصدارات iOS التي يدعمها.

<a id="yolo11n"></a>

### YOLO11n / s / m detect (Ultralytics)

كشف الأشخاص (مستطيلات) · Ultralytics · 2024 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس

نسخة YOLO11 للمستطيلات فقط، وقد اختارت مقارنة Naqi للجسم (2026-10-05) «مستطيل YOLO11n مع متتبع IoU» نقطةَ بداية. اختره إن كنت تحتاج المستطيلات فقط وتقبل ترخيص AGPL.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 2.6M (n; s 9.4M, m 20.1M) |
| المدخلات | 640×640 (Naqi's Apple test exported n at 320) |
| الصيغ | pytorch, onnx, coreml, tflite, tfjs, openvino, ncnn |
| الترخيص | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — AGPL-3.0 or Ultralytics Enterprise. COCO-trained. |
| روابط | [code](https://github.com/ultralytics/ultralytics) · [docs](https://docs.ultralytics.com/models/yolo11/) |

**نتائج منشورة**

- COCO box mAP50-95 (n / s / m) 39.5 / 47.0 / 51.5 (COCO val2017) · [المصدر](https://docs.ultralytics.com/models/yolo11/)
- frames covered by the body blur 1233 of 1598 (IoU tracker) vs 849 for face-only (Naqi Apple body comparison, one 53 s Short) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)

**السرعة**

- M3 Mac, Core ML fp16, all compute units, 320 input: 2.21 ms per frame (p50) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)
- M3 Mac, LiteRT CPU XNNPACK, 1 thread: 22.1 ms per frame (p50) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)
- T4 GPU, TensorRT (n / s / m): 1.5 / 2.5 / 4.7 ms · [المصدر](https://docs.ultralytics.com/models/yolo11/)

**استُخدم في**: [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مُقاس)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ترخيص AGPL. والمستطيل يحجب جزءًا من الخلفية حول الشخص، وهذا ثمن عدم ترك أي جلد ظاهر عند الأطراف.

<a id="yolo26n"></a>

### YOLO26n / s / m detect (Ultralytics)

كشف الأشخاص (مستطيلات) · Ultralytics · 2026 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس

أحدث كاشف من Ultralytics: لا يحتاج NMS وسريع على المعالج (أسرع بنحو 1.4 مرة لكل استدلال من YOLO11n-seg على S23). اختره إن أردت أسرع كاشف مستطيلات وتقبل AGPL.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 2.4M · 9.9 MB (n ONNX fp32 (int8 2.85 MB); s 9.5M, m 20.4M params) |
| المدخلات | 640×640 |
| الصيغ | pytorch, onnx, coreml, tflite, tfjs, openvino, ncnn |
| الترخيص | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — AGPL-3.0 or Ultralytics Enterprise. COCO-trained. |
| روابط | [code](https://github.com/ultralytics/ultralytics) · [docs](https://docs.ultralytics.com/models/yolo26/) · [onnx](https://huggingface.co/onnx-community/yolo26n-ONNX) |

**نتائج منشورة**

- COCO box mAP50-95 (n / s / m) 40.9 / 48.6 / 53.1 (COCO val2017) · [المصدر](https://docs.ultralytics.com/models/yolo26/)

**السرعة**

- M3 Mac, ONNX Runtime CPU, 4 threads: 25.4–25.7 ms per frame (p50) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/body-10fps-2026-10.md)
- Galaxy S23, CPU (ONNX Runtime), 10 fps sampling: 52.4 s analysis for a 53.3 s Short (every frame: 154.7 s) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/body-10fps-2026-10.md)
- CPU, ONNX (Ultralytics docs; n / s / m): 38.9 / 87.2 / 220 ms · [المصدر](https://docs.ultralytics.com/models/yolo26/)

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مُقاس)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ترخيص AGPL. كان أساس وضع الجسم الأول في Naqi على Android (2026-10-02)، ثم استُبدل بعد عشرة أيام بـ YOLO11n-seg الذي يعطي الأقنعة أيضًا وربط الوجوه بالأجسام أفضل في اختبار Apple (8/8 مقابل 6/8).

<a id="yolo26n-seg"></a>

### YOLO26n / s / m-seg (Ultralytics)

تقطيع الأشخاص (حدود دقيقة) · Ultralytics · 2026 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس

أحدث نموذج تقطيع من Ultralytics، وأعلى دقة أقنعة بين نماذج nano بترخيص AGPL. اختره إن أردت حدود الأشخاص بسرعة YOLO وتقبل AGPL.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 2.7M · 5.5 MB (n-seg Core ML fp16 weights as measured by Naqi; ONNX fp32 9.29 MB; s 10.4M, m 23.6M params) |
| المدخلات | 640×640 |
| الصيغ | pytorch, onnx, coreml, tflite, tfjs, openvino, ncnn |
| الترخيص | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — AGPL-3.0 or Ultralytics Enterprise. COCO-trained. |
| روابط | [code](https://github.com/ultralytics/ultralytics) · [docs](https://docs.ultralytics.com/models/yolo26/) · [web](https://huggingface.co/qualcomm/YOLO26-Segmentation) |

**نتائج منشورة**

- COCO mask mAP50-95 (box), n / s / m 33.9 (39.6) / 40.0 (47.3) / 44.1 (52.5) (COCO val2017) · [المصدر](https://docs.ultralytics.com/models/yolo26/)
- principal people found / body points 10/11, 26/28; face→body association 6/8 (Naqi Apple review, 107 frames) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)

**السرعة**

- M3 Mac, Core ML, all compute units: 7.84 ms per frame · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)
- Snapdragon 8 Elite, NPU (Qualcomm AI Hub, n-seg): 1.7–3.5 ms · [المصدر](https://huggingface.co/qualcomm/YOLO26-Segmentation)

**استُخدم في**: [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مُقاس)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ترخيص AGPL. في مراجعة Naqi على Apple أعطى مستطيلين متداخلين لشخص واحد، وكان ربطه للوجوه بالأجسام أضعف من YOLO11n-seg (6/8 مقابل 8/8). وعند استخدام كل وحدات الحساب نقص أحد الإطارات من اكتشافين إلى واحد.

<a id="yolov8n"></a>

### YOLOv8n detect / seg (Ultralytics)

كشف الأشخاص (مستطيلات) · Ultralytics · 2023 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس

خط الأساس الأقدم من Ultralytics الذي بُنيت عليه نماذج كثيرة معدّلة (للوجوه وNudeNet). تجاوزه YOLO11 وYOLO26، فاحتفظ به مرجعًا للمقارنة فقط.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 3.2M (det n; seg n 3.4M; s/m variants 11–27M) |
| المدخلات | 640×640 (Naqi's Apple test exported det at 320) |
| الصيغ | pytorch, onnx, coreml, tflite, tfjs, openvino, ncnn |
| الترخيص | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — AGPL-3.0 or Ultralytics Enterprise. COCO-trained. |
| روابط | [code](https://github.com/ultralytics/ultralytics) · [docs](https://docs.ultralytics.com/models/yolov8/) |

**نتائج منشورة**

- COCO box mAP50-95 (det n); seg n mask (box) 37.3; 30.5 (36.7) (COCO val2017) · [المصدر](https://docs.ultralytics.com/models/yolov8/)
- frames covered by the body blur (boxes / masks) 1191 / 1381 of 1598 (Naqi Apple body comparison, one 53 s Short) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)

**السرعة**

- M3 Mac, Core ML fp16, all compute units: 2.22 ms det (320 input), 7.34 ms seg (p50) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)
- M3 Mac, LiteRT CPU XNNPACK, 1 thread: 28 ms det (p50) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)

**استُخدم في**: [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مُقاس)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ترخيص AGPL. أبطأ وأقل دقة من YOLO11n في اختبار الماك نفسه.

<a id="apple-vision-foreground-instance-mask"></a>

### Apple Vision subject lifting (GenerateForegroundInstanceMaskRequest)

واجهات مدمجة في النظام · Apple · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

محرك «رفع العنصر من الخلفية» الذي تقوم عليه ملصقات iOS، وهو متاح للتطبيقات: استدعاء واحد يعيد قناعًا لكل عنصر بارز في الصورة. طريقة بلا تنزيل لقصّ العنصر الرئيسي في صورة ثابتة إذا كان شخصًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (Built into the OS) |
| مدمج | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> Apple (iOS وiPadOS وmacOS) — داخل نظام التشغيل; iOS 17+, macOS 14+ |
| المدخلات | any image or pixel buffer; returns an instance mask of the salient foreground objects |
| الصيغ | api |
| الترخيص | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Part of iOS, iPadOS and macOS; nothing to download or redistribute. |
| روابط | [docs](https://developer.apple.com/documentation/vision/generateforegroundinstancemaskrequest) · [web](https://developer.apple.com/documentation/vision/vngenerateforegroundinstancemaskrequest) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ليس كاشف أشخاص: يرفع كل ما يبدو العنصرَ الرئيسي (حيوانًا أليفًا أو كوبًا أو سيارة)، وقد يُغفل الأشخاص في الخلفية. وللأشخاص وحدهم، فطلبا أقنعة الأشخاص وتقطيع الأشخاص من Apple أنسب. لا تنشر Apple أرقامًا لدقته أو سرعته، ولا نعرف اختبارًا له على إطارات الفيديو.

<a id="d-fine-n"></a>

### D-FINE-N

كشف الأشخاص (مستطيلات) · USTC (Peterande) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف بترخيص Apache بحجم 4 ميغابايت (int8) يتفوق على YOLO11n في COCO ويعمل فعلًا في transformers.js. أقوى مرشّح بترخيص متساهل للهواتف والمتصفحات، ولم نختبره بعد.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 4M · 4.5 MB (int8 ONNX; fp32 ONNX 15.3 MB) |
| المدخلات | 640×640 |
| الصيغ | pytorch, onnx, transformers-js |
| الترخيص | Apache-2.0 — COCO-only weights. |
| روابط | [code](https://github.com/Peterande/D-FINE) · [paper](https://arxiv.org/abs/2410.13842) · [onnx](https://huggingface.co/onnx-community/dfine_n_coco-ONNX) |

**نتائج منشورة**

- COCO box mAP50-95 42.8 (COCO val2017) · [المصدر](https://github.com/Peterande/D-FINE)

**السرعة**

- T4 GPU, TensorRT: 2.12 ms · [المصدر](https://github.com/Peterande/D-FINE)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا توجد أزمنة مقيسة على هاتف أو متصفح بعد. ومفككات المحوّلات (transformer decoders) قد تكون أبطأ على معالجات الهواتف مما توحي به عدد عملياتها.

<a id="deimv2"></a>

### DEIMv2 Atto / Femto / Pico / N / S

كشف الأشخاص (مستطيلات) · Intellindust AI Lab · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كواشف صغيرة جدًا مبنية على DINOv3: يصل Pico إلى دقة 38.5 بـ 1.5 مليون معامل فقط. اخترها لتطبيق هاتف مجاني غير تجاري؛ وينشر PINTO أيضًا نماذج DEIMv2-Wholebody34 التي تضيف صفتي ذكر وأنثى.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 0.5M (Atto; Femto 1.0M, Pico 1.5M, N 3.6M, S 9.7M) |
| المدخلات | 320 (Atto–Pico), 640 (N, S) |
| الصيغ | pytorch, onnx |
| الترخيص | DEIMv2 License / DEIMv2 License (non-commercial) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — Custom licence that allows non-commercial use only. Uses a DINOv3-based backbone. |
| روابط | [code](https://github.com/Intellindust-AI-Lab/DEIMv2) |

**نتائج منشورة**

- COCO box mAP50-95 (Atto / Femto / Pico / N / S) 23.8 / 31.0 / 38.5 / 43.0 / 50.9 (COCO val2017) · [المصدر](https://github.com/Intellindust-AI-Lab/DEIMv2)

**السرعة**

- T4 GPU, TensorRT (Atto / Femto / Pico / N / S): 1.10 / 1.45 / 2.13 / 2.32 / 5.78 ms · [المصدر](https://github.com/Intellindust-AI-Lab/DEIMv2)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ترخيص غير تجاري: يصلح لتطبيق مجاني، لكن من يبيع التطبيق لاحقًا أو يربح منه لا يمكنه استخدام هذه الأوزان.

<a id="mediapipe-efficientdet-lite0"></a>

### MediaPipe Object Detector (EfficientDet-Lite0 / SSD-MobileNetV2)

كشف الأشخاص (مستطيلات) · Google · 2020 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

فئة «شخص» الجاهزة في MediaPipe Tasks على Android وiOS والويب. اختره إن كنت تستخدم MediaPipe أصلًا وتريد مستطيلات دون إضافة محرك تشغيل جديد.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — (EfficientDet-Lite0 int8 is a few MB; Lite2 is larger) |
| المدخلات | 320×320 (Lite0), 448 (Lite2), 256 (SSD-MobileNetV2) |
| الصيغ | tflite, mediapipe |
| الترخيص | Apache-2.0 — Licence per MediaPipe model cards, not re-checked for each file. |
| روابط | [docs](https://developers.google.com/edge/mediapipe/solutions/vision/object_detector) |

**السرعة**

- Pixel 6, CPU, EfficientDet-Lite0 int8: 29.3 ms · [المصدر](https://developers.google.com/edge/mediapipe/solutions/vision/object_detector)
- Pixel 6, GPU, SSD-MobileNetV2: 24 ms · [المصدر](https://developers.google.com/edge/mediapipe/solutions/vision/object_detector)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: دقة مدخلاته منخفضة، فهو ضعيف مع الأشخاص الصغار أو البعيدين، وهم الأهم عند تغطية الأجسام في اللقطات الواسعة.

<a id="mediapipe-selfie-segmenter"></a>

### MediaPipe Selfie Segmenter (square / landscape)

تقطيع الصور الشخصية وفصل الخلفية · Google · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج بحجم 250 كيلوبايت يفصل شخصًا أو شخصين قريبين من الكاميرا عن الخلفية، صُمم لمكالمات الفيديو. اختره لتغطية مقدّم أو شخص في فيديو بأسلوب السيلفي، لا للقطات الواسعة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 0.106M · 0.25 MB (fp16 TFLite) |
| المدخلات | 256×256 (square) or 144×256 (landscape) |
| الصيغ | tflite, mediapipe, tfjs |
| الترخيص | Apache-2.0 |
| روابط | [docs](https://developers.google.com/edge/mediapipe/solutions/vision/image_segmenter) · [weights](https://huggingface.co/litert-community/MediaPipe-ImageSegmenter-Selfie-Square) · [web](https://huggingface.co/qualcomm/MediaPipe-Selfie-Segmentation) |

**نتائج منشورة**

- mask IoU 96.5 % (Google's 1,594-image evaluation set (model card)) — female 96.25 %, male 96.86 % · [المصدر](https://huggingface.co/litert-community/MediaPipe-ImageSegmenter-Selfie-Square)

**السرعة**

- Pixel 6, CPU: 33.5 ms (whole pipeline) · [المصدر](https://developers.google.com/edge/mediapipe/solutions/vision/image_segmenter)
- Snapdragon 8 Elite, NPU (Qualcomm AI Hub): 0.12–0.38 ms · [المصدر](https://huggingface.co/qualcomm/MediaPipe-Selfie-Segmentation)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: تستبعد بطاقة النموذج الأشخاص الأبعد من 4 أمتار عن الكاميرا وتعدد الأشخاص بأحجام متباينة. ويعطي قناعًا واحدًا لكل الأشخاص، فلا يمكنه استثناء أحد من التغطية.

<a id="mlkit-pose-detection"></a>

### ML Kit Pose Detection

واجهات مدمجة في النظام · Google · 2020 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

هيكل الجسم من Google بـ33 نقطة لأندرويد وiOS، مع درجة لكل نقطة تبيّن هل هي داخل الإطار. يجد الجسم حتى إن كان الوجه مُدارًا أو محجوبًا، فيمكن رسم غطاء حول الشخص حيث لا يرى كاشف الوجوه شيئًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 10.1 MB (Android app-size increase for the base SDK; about 13.3 MB for the accurate SDK. Up to 29.6 MB (base) on iOS.) |
| مدمج | <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> أندرويد · <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> Apple (iOS وiPadOS وmacOS) — مضمَّن في حزمة المطوّر; Android 6+ (API 23); iOS through the ML Kit pod |
| المدخلات | Camera frames or still images; Google suggests at least 480x360 px for real time |
| الصيغ | api |
| الترخيص | ML Kit terms <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Closed SDK, beta. Bundled only: the model ships inside the app; there is no Play-services variant. |
| روابط | [docs](https://developers.google.com/ml-kit/vision/pose-detection) |

**السرعة**

- Pixel 3 XL, base SDK: about 30 fps · [المصدر](https://developers.google.com/ml-kit/vision/pose-detection/android)
- Pixel 3 XL, accurate SDK: about 23 fps on CPU, about 30 fps on GPU · [المصدر](https://developers.google.com/ml-kit/vision/pose-detection/android)
- iPhone X, base SDK: about 45 fps · [المصدر](https://developers.google.com/ml-kit/vision/pose-detection)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: شخص واحد فقط في كل صورة: إن تعدد الأشخاص أعاد أوثقهم، فلا يصلح لتغطية مجموعة. تجريبي (beta) بلا ضمان خدمة. والهيكل ليس قناعًا: عليك توسيع النقاط إلى مستطيل أو غلاف بنفسك. يضيف نحو 10 ميغابايت إلى التطبيق (13 للنموذج الدقيق).

<a id="mlkit-selfie-segmentation"></a>

### ML Kit Selfie Segmentation

واجهات مدمجة في النظام · Google · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج Google الجاهز لتقطيع صور السيلفي على Android وiOS، وهو غلاف لنموذج MediaPipe Selfie. لا تختره إلا إن كان تطبيقك يستخدم ML Kit أصلًا، وإلا فاستخدم نموذج MediaPipe مباشرة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | — |
| مدمج | <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> أندرويد · <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> Apple (iOS وiPadOS وmacOS) — مضمَّن في حزمة المطوّر; Android 5+ or iOS |
| المدخلات | camera frames or bitmaps |
| الصيغ | api |
| الترخيص | ML Kit terms <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Closed SDK, free to use under Google's ML Kit / Google APIs terms; blocks F-Droid style fully-open builds. |
| روابط | [docs](https://developers.google.com/ml-kit/vision/selfie-segmentation) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: له حدود MediaPipe Selfie Segmenter نفسها: للأشخاص القريبين فقط، وقناع واحد للجميع.

<a id="mlkit-subject-segmentation"></a>

### ML Kit Subject Segmentation

واجهات مدمجة في النظام · Google · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

يعطي قناعًا منفصلًا لكل عنصر (أشخاص وحيوانات وأشياء) على Android. يصلح لتغطية الأشخاص في الصور لا في الفيديو.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | — |
| مدمج | <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> أندرويد — خدمات Google Play; Android with Google Play services (beta) |
| المدخلات | still images only |
| الصيغ | api |
| الترخيص | ML Kit terms <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Closed SDK, beta; the model downloads through Google Play services. |
| روابط | [docs](https://developers.google.com/ml-kit/vision/subject-segmentation) |

**السرعة**

- Pixel 7 Pro: about 200 ms per image · [المصدر](https://developers.google.com/ml-kit/vision/subject-segmentation)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: تجريبي، وعلى Android فقط، وللصور الثابتة فقط، ولا يحدد أي العناصر شخص.

<a id="modnet"></a>

### MODNet (portrait matting)

تقطيع الصور الشخصية وفصل الخلفية · ZHKKKe · 2020 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج لفصل الشخص عن الخلفية دون الحاجة إلى trimap، يعطي حوافّ ناعمة دقيقة حتى عند الشعر لشخص واحد في المقدمة. اختره لفيديو شخص يتحدث أمام الكاميرا حين يهمك حدّ نظيف.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 6.6 MB (uint8 ONNX; fp32 25.9 MB) |
| المدخلات | portrait image, any size (resized internally) |
| الصيغ | pytorch, onnx, transformers-js |
| الترخيص | Apache-2.0 |
| روابط | [code](https://github.com/ZHKKKe/MODNet) · [onnx](https://huggingface.co/Xenova/modnet) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: للصور الشخصية ولشخص واحد فقط، ولا يملك تنعيمًا زمنيًا، فقد يرتجف في الفيديو.

<a id="nanodet-plus"></a>

### NanoDet-Plus

كشف الأشخاص (مستطيلات) · RangiLyu · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف خفيف جدًا بترخيص Apache، وله أمثلة ناضجة على Android عبر ncnn وMNN. أدرجه Sitr ثم توقف حين تجاوز YOLOX الحد الأدنى للاستدعاء؛ لا تلجأ إليه إلا إن لم يناسبك YOLOX-Nano أو PicoDet.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | 320 / 416 |
| الصيغ | pytorch, onnx, ncnn, mnn, openvino |
| الترخيص | Apache-2.0 — COCO-trained. |
| روابط | [code](https://github.com/RangiLyu/nanodet) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: أقدم (2021) وأقل دقة من D-FINE-N بكلفة مشابهة، وصيانته الحديثة قليلة.

<a id="pp-picodet"></a>

### PP-PicoDet XS / S / M / L

كشف الأشخاص (مستطيلات) · Baidu PaddlePaddle · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أصغر كواشف بترخيص Apache لها أزمنة منشورة على معالج هاتف (S-416 في 15 ملي ثانية على Snapdragon 865). اختره بديلًا بترخيص متساهل لـ YOLOX-Nano على الهواتف الأقدم.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 1.18M (S; XS 0.70M, M 3.46M, L 5.80M) |
| المدخلات | 320 / 416 / 640 |
| الصيغ | paddle, onnx, openvino, ncnn, mnn |
| الترخيص | Apache-2.0 — COCO-trained. |
| روابط | [code](https://github.com/PaddlePaddle/PaddleDetection/tree/release/2.8/configs/picodet) · [paper](https://arxiv.org/abs/2111.00902) |

**نتائج منشورة**

- COCO box mAP50-95 (XS-320 / S-416 / M-416 / L-640) 23.5 / 32.5 / 37.5 / 42.6 (COCO val2017) · [المصدر](https://github.com/PaddlePaddle/PaddleDetection/tree/release/2.8/configs/picodet)

**السرعة**

- Snapdragon 865, ARM CPU (Paddle Lite): XS-320 7.8 ms, S-416 15.2 ms · [المصدر](https://github.com/PaddlePaddle/PaddleDetection/tree/release/2.8/configs/picodet)
- Core i7-10750H, OpenVINO, S-320: 4.8 ms · [المصدر](https://github.com/PaddlePaddle/PaddleDetection/tree/release/2.8/configs/picodet)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: أدواته مبنية حول Paddle أولًا، وقد يحتاج التصدير إلى ONNX فصلَ المعالجة اللاحقة. والنماذج الصغيرة يفوتها الأشخاص الصغار. أدرجه Naqi مرشّحًا (9.6 ملي ثانية على SD865) ولم يختبره.

<a id="rf-detr-atto-pico"></a>

### RF-DETR Atto / Femto / Pico

كشف الأشخاص (مستطيلات) · Roboflow · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أحجام صغيرة من RF-DETR موجهة للهواتف. جذابة تقنيًا، لكن ترخيصها يربطها بمنصة Roboflow؛ ففضّل D-FINE-N أو YOLOX-Nano.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 7.4M (Atto; Femto 7.9M, Pico 8.4M) |
| المدخلات | 380 / 384 / 560 |
| الصيغ | pytorch, onnx |
| الترخيص | PML-1.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — Roboflow Platform Model License (rfdetr[plus]); commercial use only through Roboflow or an Enterprise licence. |
| روابط | [code](https://github.com/roboflow/rf-detr) |

**نتائج منشورة**

- COCO box mAP50-95 (Atto / Femto / Pico) 30.5 / 37.8 / 41.6 (COCO val2017) · [المصدر](https://github.com/roboflow/rf-detr)

**السرعة**

- T4 GPU, TensorRT (Atto / Femto / Pico): 1.0 / 1.4 / 1.7 ms · [المصدر](https://github.com/roboflow/rf-detr)

<a id="rtmdet"></a>

### RTMDet tiny / s / m (detect)

كشف الأشخاص (مستطيلات) · OpenMMLab · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف OpenMMLab الفوري بترخيص Apache، وله دعم للهواتف عبر MMDeploy، وأدرج Naqi نسخة RTMDet-nano الخاصة بالأشخاص مرشّحًا. اختره إن كنت تستخدم أدوات OpenMMLab أصلًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 4.8M (tiny; s 8.89M, m 24.7M. MMPose also ships a person-only RTMDet-nano.) |
| المدخلات | 640×640 |
| الصيغ | pytorch, onnx, ncnn |
| الترخيص | Apache-2.0 — COCO-trained. |
| روابط | [code](https://github.com/open-mmlab/mmdetection/tree/main/configs/rtmdet) · [paper](https://arxiv.org/abs/2212.07784) |

**نتائج منشورة**

- COCO box mAP50-95 (tiny / s / m) 41.1 / 44.6 / 49.4 (COCO val2017) · [المصدر](https://github.com/open-mmlab/mmdetection/tree/main/configs/rtmdet)

**السرعة**

- T4 GPU, TensorRT fp16 (tiny / s / m): 2.34 / 2.96 / 6.41 ms · [المصدر](https://github.com/open-mmlab/mmdetection/tree/main/configs/rtmdet)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: نشاط مستودع MMDetection قليل منذ 2024، والتصدير يحتاج إلى MMDeploy.

<a id="yolo-wholebody34"></a>

### YOLO-Wholebody34 N / T / S / C / E (PINTO)

كشف الأشخاص (مستطيلات) · Katsuya Hyodo (PINTO0309) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف صغير بترخيص MIT يخرج في مرور واحد الجسم والرأس والوجه واليدين واتجاه الشخص (أمام أو خلف) وصفتي ذكر وأنثى، وقد أدرجه Naqi مرشّحًا. يستحق الاختبار لأنه قد يجد الأشخاص ويفرزهم حسب الجنس دون نموذج ثانٍ.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 2.4 MB (N; larger T/S/C/E sizes are in the same folder) |
| المدخلات | any (resize is inside the ONNX graph) |
| الصيغ | onnx, tflite |
| الترخيص | MIT — Trained on COCO-derived images (incl. CD-COCO) that the author re-annotated by hand; the training set is not published. Built on the MIT MultimediaTechLab YOLO. |
| روابط | [code](https://github.com/PINTO0309/PINTO_model_zoo/tree/main/471_YOLO-Wholebody34) |

**نتائج منشورة**

- body AP50-95 (N / T / S / C / E) 0.606 / 0.743 / 0.850 / 0.877 / 0.894 (author's own validation set (not comparable with COCO)) · [المصدر](https://github.com/PINTO0309/PINTO_model_zoo/tree/main/471_YOLO-Wholebody34)
- male / female AP50-95 (N; T) 0.59 / 0.43; 0.77 / 0.72 (same author set) · [المصدر](https://github.com/PINTO0309/PINTO_model_zoo/tree/main/471_YOLO-Wholebody34)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: كل أرقام الدقة من مجموعة بيانات خاصة بالمؤلف. وصفة الأنثى ضعيفة في الحجم N (دقة 0.43)، فلا تعتمد عليها وحدها لتقرير من يبقى ظاهرًا دون احتياط؛ الاستخدام الآمن أن تغطي كل ما يصنّفه «جسمًا».

<a id="yolov10n"></a>

### YOLOv10 n / s / m

كشف الأشخاص (مستطيلات) · Tsinghua University (THU-MIG) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أول YOLO لا يحتاج NMS، وله نسخة جاهزة لـ transformers.js. تجاوزه YOLO26، ولا يستحق النظر إلا لعرض تجريبي في المتصفح بترخيص AGPL.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 2.3M (n; s 7.2M, m 15.4M) |
| المدخلات | 640×640 |
| الصيغ | pytorch, onnx, transformers-js |
| الترخيص | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — Built on the Ultralytics codebase. |
| روابط | [code](https://github.com/THU-MIG/yolov10) · [paper](https://arxiv.org/abs/2405.14458) · [onnx](https://huggingface.co/onnx-community/yolov10n) |

**نتائج منشورة**

- COCO box mAP50-95 (n / s / m) 38.5 / 46.3 / 51.1 (COCO val2017) · [المصدر](https://github.com/THU-MIG/yolov10)

**السرعة**

- T4 GPU, TensorRT (n / s / m): 1.84 / 2.49 / 4.74 ms · [المصدر](https://github.com/THU-MIG/yolov10)

<a id="apple-vision-person-instance-mask"></a>

### Apple Vision person instance masks (VNGeneratePersonInstanceMaskRequest)

واجهات مدمجة في النظام · Apple · 2023 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

أقنعة Apple لكل شخص على حدة، وهي تسمح نظريًا بتغطية بعض الأشخاص دون غيرهم. لكنها بطيئة ومحدودة (4 أشخاص) للفيديو؛ ويبقيها Sitr في خطته للإصدار الثاني للصور الثابتة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (in the OS) |
| مدمج | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> Apple (iOS وiPadOS وmacOS) — داخل نظام التشغيل; iOS 17+, macOS 14+ |
| المدخلات | any image |
| الصيغ | api |
| الترخيص | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Built into iOS 17+ / macOS 14+. |
| روابط | [docs](https://developer.apple.com/documentation/vision/generatepersoninstancemaskrequest) |

**نتائج منشورة**

- principal people found / body points covered 10/11, 22/28 (Naqi Apple review, 107 frames) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)

**السرعة**

- M3 Mac, Vision: 112.86 ms per frame (132 ms with mask creation) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)

**استُخدم في**: [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: 4 أشخاص كحد أقصى في الإطار؛ وفي مراجعة Naqi قسّم جسمًا واحدًا إلى عدة هويات، وكان أبطأ 13 مرة من القناع الدلالي «fast».

<a id="mediapipe-pose-landmarker"></a>

### MediaPipe Pose Landmarker (lite / full) as a body detector

كشف الأشخاص (مستطيلات) · Google · 2023 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

يحوّل 33 نقطة من نقاط الجسم إلى غلاف للتغطية. مفيد إن كنت تحتاج الوضعية أيضًا، لكن كاشف المستطيلات العادي يغطي الجسم بموثوقية أكبر.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | 256×256 crop after a person detector |
| الصيغ | tflite, mediapipe |
| الترخيص | Apache-2.0 — Licence per MediaPipe model cards. |
| روابط | [docs](https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker) |

**نتائج منشورة**

- frames covered by the body blur (lite / full) 1332 / 1241 of 1598 (Naqi Apple body comparison, one 53 s Short) — blurred hands and camera but left the abdomen visible on the 28.5 s close-up · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)

**السرعة**

- M3 Mac, MediaPipe CPU, video mode (lite / full): 16.49 / 21.50 ms per frame (p50) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)

**استُخدم في**: [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: في مقارنة Naqi ترك البطن ظاهرًا في لقطة قريبة، وفُضّلت مستطيلات YOLO11n. يتتبع عددًا قليلًا من الأشخاص، وصُمم لشخص رئيسي واحد.

<a id="yolox-tiny"></a>

### YOLOX-Tiny

كشف الأشخاص (مستطيلات) · Megvii · 2021 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

خطوة وسطى بين YOLOX-Nano وYOLOX-S. اختره للهواتف التي لا تتحمل YOLOX-S وتحتاج استدعاءً أفضل من Nano.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 5.06M · 10.3 MB (Core ML fp16 as converted by Sitr; the .pth is 40.8 MB) |
| المدخلات | 416×416 upstream; Sitr tried 640×384 and 1280×768 |
| الصيغ | pytorch, onnx, coreml, ncnn, openvino |
| الترخيص | Apache-2.0 — COCO-trained. |
| روابط | [code](https://github.com/Megvii-BaseDetection/YOLOX) · [paper](https://arxiv.org/abs/2107.08430) |

**نتائج منشورة**

- person recall (IoU ≥ 0.5) 78.9 % at 1280×768; 71.0 % at 640×384 (Sitr COCO person-recall set (200 images, 796 people ≥ 40 px)) · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md)
- COCO box mAP50-95 32.8 (COCO val2017) · [المصدر](https://github.com/Megvii-BaseDetection/YOLOX)

**السرعة**

- M3 Mac, Core ML, Neural Engine, 1280×768 (noisy run): 17.9 ms p50 · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md)

**استُخدم في**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: رفضه Sitr في تطبيق الماك لأن نسبة الاستدعاء (78.9٪) كانت دون الحد الأدنى الذي وضعه (85٪)؛ ووجد 69.5٪ من الأشخاص الصغار مقابل 78.4٪ لـ YOLOX-S.

<a id="bodypix"></a>

### BodyPix 2.0 (TensorFlow.js)

تقطيع الصور الشخصية وفصل الخلفية · Google (TensorFlow.js) · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج قديم لتقطيع الأشخاص في المتصفح، ويستطيع أيضًا تقسيم الجسم إلى 24 جزءًا. أُوقف لصالح حزمة body-segmentation في TF.js (المبنية على MediaPipe Selfie)؛ أدرجناه للاكتمال.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> |
| الحجم | — (MobileNetV1 or ResNet50 backbones; download depends on the configuration) |
| المدخلات | variable |
| الصيغ | tfjs |
| الترخيص | Apache-2.0 |
| روابط | [code](https://github.com/tensorflow/tfjs-models) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: متوقف وغير مصان.

<a id="deeplabv3-mobilenet"></a>

### DeepLabV3 MobileNet (MediaPipe / torchvision)

تقطيع الصور الشخصية وفصل الخلفية · Google / torchvision · 2018 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج تقطيع دلالي عام فيه فئة «شخص» ضمن فئات PASCAL VOC. يتفوق عليه Selfie Segmenter في اللقطات القريبة وYOLO-seg في المشاهد؛ احتفظ به خطَّ أساس.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 2.78 MB (MediaPipe TFLite) |
| المدخلات | 257×257 |
| الصيغ | tflite, mediapipe, pytorch |
| الترخيص | Apache-2.0 — MediaPipe model Apache-2.0; torchvision deeplabv3_mobilenet_v3_large and lraspp_mobilenet_v3_large are BSD-3. |
| روابط | [docs](https://developers.google.com/edge/mediapipe/solutions/vision/image_segmenter) · [code](https://github.com/pytorch/vision) |

**السرعة**

- Pixel 6, CPU / GPU: 124 ms / 103 ms · [المصدر](https://developers.google.com/edge/mediapipe/solutions/vision/image_segmenter)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: قناع واحد لكل الأشخاص، وبطيء نسبةً إلى حجمه.

<a id="mobilesam"></a>

### MobileSAM / MobileSAMv2

تقطيع بالتلقين (عائلة SAM) · Kyung Hee University · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نسخة من SAM بمشفّر صغير، لتحويل مستطيل الشخص إلى قناع على عتاد خفيف. اختره لتحويل المستطيلات إلى حدود دقيقة في الصور الثابتة أو الإطارات المفتاحية.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 9.66M (total; the image encoder is about 5M) |
| المدخلات | 1024×1024; box / point prompts |
| الصيغ | pytorch, onnx |
| الترخيص | Apache-2.0 |
| روابط | [code](https://github.com/ChaoningZhang/MobileSAM) · [paper](https://arxiv.org/abs/2306.14289) |

**السرعة**

- GPU (README, unnamed): about 12 ms per image · [المصدر](https://github.com/ChaoningZhang/MobileSAM)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: للصور فقط: لا ذاكرة للفيديو، فيُعاد حساب القناع في كل إطار وقد يرتجف. ونحو 3 ثوانٍ للصورة على معالج i5 حسب المستودع.

<a id="robust-video-matting"></a>

### Robust Video Matting (RVM) MobileNetV3 / ResNet50

تقطيع الصور الشخصية وفصل الخلفية · ByteDance (Peter Lin) · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج فصل متكرر (recurrent) يحمل ذاكرة من إطار إلى آخر، فيبقى قناع الشخص مستقرًا في الفيديو دون متتبع. اختره لتغطية المقدّمين وصانعي المحتوى بسلاسة في الفيديو المباشر أو المسجّل، إن قبلت ترخيص GPL.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | video frames, any resolution (downsample ratio set per input) |
| الصيغ | pytorch, onnx, tfjs, coreml, tensorflow |
| الترخيص | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> |
| روابط | [code](https://github.com/PeterL1n/RobustVideoMatting) · [paper](https://arxiv.org/abs/2108.11515) |

**السرعة**

- RTX 3090, fp16: HD 172 FPS, 4K 154 FPS · [المصدر](https://github.com/PeterL1n/RobustVideoMatting)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ترخيص GPL-3.0. صُمم لشخص أو أشخاص قليلين في المقدمة، ويعطي قناعًا واحدًا للجميع فلا يمكن الاختيار بين الأشخاص.

<a id="yolox-s"></a>

### YOLOX-S

كشف الأشخاص (مستطيلات) · Megvii · 2021 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا

الكاشف الذي يستخدمه Sitr لحجب الشاشة: ترخيصه Apache، وهو أفضل كاشف أشخاص قيس في مشاريعنا الشقيقة (استدعاء 85٪، و78٪ للأشخاص الصغار بدقة 1280×768). اختره على Apple silicon أو أي حاسوب إن أردت كاشفًا بترخيص متساهل معروف الاستدعاء.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 9.0M · 18.2 MB (Core ML fp16 at 1280×768 as shipped by Sitr; the .pth is 72.1 MB) |
| المدخلات | 640×640 upstream; Sitr ships 1280×768 |
| الصيغ | pytorch, onnx, coreml, ncnn, openvino |
| الترخيص | Apache-2.0 — COCO-trained. |
| روابط | [code](https://github.com/Megvii-BaseDetection/YOLOX) · [paper](https://arxiv.org/abs/2107.08430) |

**نتائج منشورة**

- person recall (IoU ≥ 0.5) 85.1 % (677/796) (Sitr COCO person-recall set, 1280×768 input) — small 78.4 %, back view 91.8 %, partial 83.3 %, crowd regions 96.7 % · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md)
- person recall at 640×384 72.2 % (same set) — input size, not capture size, is the lever · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md)
- COCO box mAP50-95 40.5 (COCO val2017) · [المصدر](https://github.com/Megvii-BaseDetection/YOLOX)

**السرعة**

- M3 Mac, Core ML, CPU + Neural Engine, 1280×768 (quiet run): 15.2 ms p50, 16.9 ms p95 · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md)

**استُخدم في**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr) (مستخدم فعليًا)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يحتاج مدخلًا كبيرًا (1280×768) ليجد الأشخاص الصغار، وهذا يكلف نحو أربعة أضعاف حساب دقة 640. واضطر Sitr إلى إعادة كتابة طبقات SPP لتبقى كل العمليات على المحرك العصبي (كان الزمن 132–185 ملي ثانية قبل الإصلاح).

<a id="deepghs-anime-person"></a>

### deepghs anime_person_detection

كشف الأشخاص (مستطيلات) · deepghs (dghs-imgutils) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف أشخاص لرسوم الأنمي والرسوم المتحركة، حيث تفشل كواشف COCO. اختره لرسوم الأطفال المتحركة، إلى جانب كاشف عادي للتصوير الحي.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | 640 |
| الصيغ | onnx |
| الترخيص | MIT / MIT (model card) / AGPL in practice <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — The card says MIT, but the models are YOLOv8 trained with Ultralytics, which treats trained weights as AGPL derivatives. |
| روابط | [weights](https://huggingface.co/deepghs/anime_person_detection) · [code](https://github.com/deepghs/imgutils) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا توجد دقة منشورة. والترخيص متناقض (البطاقة تقول MIT، والتدريب تم بـ Ultralytics).

<a id="deim-d-fine"></a>

### DEIM (D-FINE / RT-DETRv2 based) N / S / M

كشف الأشخاص (مستطيلات) · Intellindust AI Lab · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نسخة من D-FINE أُعيد تدريبها بطريقة مطابقة أفضل: الأحجام والسرعة نفسها، مع نحو نصف نقطة زيادة في الدقة. اختره بدل D-FINE حين يتوفر تصدير له لمحرك التشغيل الذي تستخدمه.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 4M (DEIM-D-FINE-N; S 10M, M 19M) |
| المدخلات | 640×640 |
| الصيغ | pytorch, onnx |
| الترخيص | Apache-2.0 — Code is Apache-2.0; the README names no separate weight licence. COCO-trained. |
| روابط | [code](https://github.com/Intellindust-AI-Lab/DEIM) · [paper](https://arxiv.org/abs/2412.04234) |

**نتائج منشورة**

- COCO box mAP50-95 (DEIM-D-FINE N / S / M) 43.0 / 49.0 / 52.7 (COCO val2017) · [المصدر](https://github.com/Intellindust-AI-Lab/DEIM)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لم نجد نسخة جاهزة بصيغة ONNX أو لـ transformers.js، فعليك تصديره بنفسك.

<a id="mediapipe-selfie-multiclass"></a>

### MediaPipe Selfie Multiclass 256

تقطيع الصور الشخصية وفصل الخلفية · Google · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

يقسّم الشخص إلى شعر وبشرة الوجه وبشرة الجسم وملابس وإكسسوارات. اختره إن أردت تغطية الشعر المكشوف أو الجلد الظاهر فقط بدل الشخص كله، في اللقطات القريبة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 16.4 MB (fp32 TFLite) |
| المدخلات | 256×256 |
| الصيغ | tflite, mediapipe |
| الترخيص | Apache-2.0 |
| روابط | [docs](https://developers.google.com/edge/mediapipe/solutions/vision/image_segmenter) · [weights](https://huggingface.co/litert-community/MediaPipe-ImageSegmenter-Selfie-Multiclass) |

**نتائج منشورة**

- mean IoU over 6 classes 77.2 % (Google's 918-image evaluation set (model card)) — female 77.3 %, male 77.1 %; darkest skin tones 68.3 % · [المصدر](https://huggingface.co/litert-community/MediaPipe-ImageSegmenter-Selfie-Multiclass)

**السرعة**

- Pixel 6, CPU / GPU: 218 ms / 71 ms · [المصدر](https://developers.google.com/edge/mediapipe/solutions/vision/image_segmenter)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يصلح لإطار السيلفي فقط، وبطيء على معالج الهاتف (218 ملي ثانية). ودقته أقل مع أدكن ألوان البشرة (68٪). وأقنعة الجلد تفوتها بكسلات عند الحواف، فقد تترك التغطية الجزئية جلدًا ظاهرًا.

<a id="rtmdet-ins-s"></a>

### RTMDet-Ins tiny / s / m

تقطيع الأشخاص (حدود دقيقة) · OpenMMLab · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

بديل بترخيص Apache لـ YOLO-seg بحجم مشابه: دقة أقنعة RTMDet-Ins-s أعلى من YOLO11s-seg. اختره إن احتجت حدود الأشخاص دون AGPL واستطعت التصدير عبر MMDeploy.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 10.2M (s; tiny 5.6M, m 27.6M) |
| المدخلات | 640×640 |
| الصيغ | pytorch, onnx |
| الترخيص | Apache-2.0 — COCO-trained. |
| روابط | [code](https://github.com/open-mmlab/mmdetection/tree/main/configs/rtmdet) · [paper](https://arxiv.org/abs/2212.07784) |

**نتائج منشورة**

- COCO mask mAP50-95 (box), tiny / s / m 35.4 (40.5) / 38.7 (44.0) / 42.1 (48.8) (COCO val2017) · [المصدر](https://github.com/open-mmlab/mmdetection/tree/main/configs/rtmdet)

**السرعة**

- RTX 3090, TensorRT (tiny / s / m): 1.70 / 1.93 / 2.69 ms · [المصدر](https://github.com/open-mmlab/mmdetection/tree/main/configs/rtmdet)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: أدرجه Mubah في خطته ثم تخلى عن الأقنعة لصالح مستطيلات موسّعة، فلم يُختبر قط. والتصدير للهواتف عبر MMDeploy مرهق.

<a id="windows-image-foreground-extractor"></a>

### Windows AI Image Foreground Extractor (ImageForegroundExtractor)

واجهات مدمجة في النظام · Microsoft · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

إزالة الخلفية المدمجة في أجهزة Copilot+ PC: استدعاء واحد يعيد قناعًا متدرجًا لمقدمة الصورة دون حاجة إلى تلميحات. طريقة بلا تنزيل لقصّ العنصر الرئيسي في صورة ثابتة داخل تطبيق ويندوز إذا كان شخصًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (Built into the OS on Copilot+ PCs) |
| مدمج | <img src="../../site/icons/windows.svg" width="16" height="16" alt="ويندوز" title="ويندوز"> ويندوز — داخل نظام التشغيل; Windows 11 Copilot+ PC (NPU); Windows App SDK 2.0 experimental only; packaged app with the systemAIModels capability |
| المدخلات | SoftwareBitmap or ImageBuffer; returns a Gray8 soft mask (0 background to 255 foreground) |
| الصيغ | api |
| الترخيص | Windows App SDK / Windows OS component <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Marked Experimental in the Windows App SDK. |
| روابط | [docs](https://learn.microsoft.com/en-us/windows/ai/apis/image-foreground-extractor) · [web](https://learn.microsoft.com/en-us/windows/windows-app-sdk/api/winrt/microsoft.windows.ai.imaging.imageforegroundextractor) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: متاح في القناة التجريبية من Windows App SDK فقط، فلا يصلح بعد لإصدار في المتجر مبني على النسخة المستقرة. يعمل على أجهزة Copilot+ PC المزودة بمعالج عصبي (NPU) فقط. وليس كاشف أشخاص: يفصل ما يراه النموذج مقدمةً للصورة، وقد يُسقط الأشخاص في الخلفية أو يُبقي أشياء أخرى. لا سرعة ولا دقة منشورتين.

<a id="windows-image-object-extractor"></a>

### Windows AI Image Object Extractor (ImageObjectExtractor)

واجهات مدمجة في النظام · Microsoft · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أداة تقطيع بالتلقين مدمجة في أجهزة Copilot+ PC: تعطيها مستطيلًا أو بضع نقاط فتعيد قناع ذلك العنصر وحده. اقرنها بأي كاشف أشخاص لتحويل مستطيلات الأشخاص إلى حدود أجسامهم في تطبيق ويندوز، دون أي تنزيل.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (Built into the OS on Copilot+ PCs) |
| مدمج | <img src="../../site/icons/windows.svg" width="16" height="16" alt="ويندوز" title="ويندوز"> ويندوز — داخل نظام التشغيل; Windows 11 Copilot+ PC (NPU); Windows App SDK 1.7+; packaged app with the systemAIModels capability |
| المدخلات | SoftwareBitmap or ImageBuffer plus hints: include points, exclude points and/or a rectangle (at most 32 coordinates); returns a Gray8 mask |
| الصيغ | api |
| الترخيص | Windows App SDK / Windows OS component <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — The model is a Windows component on Copilot+ PCs; the app ships only the Windows App SDK. |
| روابط | [docs](https://learn.microsoft.com/en-us/windows/ai/apis/image-object-extractor) · [web](https://learn.microsoft.com/en-us/windows/windows-app-sdk/api/winrt/microsoft.windows.ai.imaging.imageobjectextractor) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يعمل على أجهزة Copilot+ PC المزودة بمعالج عصبي (NPU) فقط (أما أجهزة ويندوز العادية فتعيد NotSupportedOnCurrentSystem)، ويجب أن يُحزَم التطبيق بصيغة MSIX مع صلاحية systemAIModels. يحتاج إلى تلميح، فلا يجد الأشخاص بنفسه؛ وعنصر واحد في كل استدعاء، وتحذّر Microsoft من أن وضع عدة مستطيلات في تلميح واحد يعطي قناعًا رديئًا. لا سرعة ولا دقة منشورتين، ولم يجرّبه تطبيق Naqi على ويندوز.

<a id="yolo-multimediatechlab"></a>

### YOLO (MultimediaTechLab, MIT YOLOv9/v7)

كشف الأشخاص (مستطيلات) · MultimediaTechLab (Kin-Yiu Wong et al.) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

إعادة كتابة لـ YOLOv9 بترخيص MIT من مؤلفه الأصلي، وعليها بُنيت نماذج YOLO-Wholebody من PINTO. اختره إن أردت تدريبًا على طريقة YOLO دون AGPL أو GPL.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — (v9-t / s / m / c variants) |
| المدخلات | 640×640 |
| الصيغ | pytorch, onnx |
| الترخيص | MIT — COCO-trained. The original WongKinYiu/yolov9 repo is GPL-3.0; this clean reimplementation is MIT. |
| روابط | [code](https://github.com/MultimediaTechLab/YOLO) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لم نتحقق من جدول دقة منشور لهذا المستودع، ويُتوقع أن تقارب أرقامه YOLOv9. وأدوات التصدير فيه أقل نضجًا من Ultralytics.

<a id="d-fine-s"></a>

### D-FINE-S

كشف الأشخاص (مستطيلات) · USTC (Peterande) · 2024 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا

الكاشف الذي يستخدمه Mubah في إعداديه السريع والمتوازن: ترخيصه Apache، ولا يحتاج NMS، ودقته تقارب YOLO11s. اختره لمعالجة الفيديو مسبقًا على بطاقة رسوميات أو Apple silicon إن أردت نموذجًا بترخيص متساهل بدقة حديثة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 10M |
| المدخلات | 640×640 (Mubah also runs 960) |
| الصيغ | pytorch, onnx, transformers-js |
| الترخيص | Apache-2.0 — COCO-only weights used by Mubah; the Objects365-pretrained variants may carry Objects365 dataset terms. |
| روابط | [code](https://github.com/Peterande/D-FINE) · [paper](https://arxiv.org/abs/2410.13842) · [weights](https://huggingface.co/ustc-community/dfine-small-coco) |

**نتائج منشورة**

- COCO box mAP50-95 48.5 (COCO val2017) · [المصدر](https://github.com/Peterande/D-FINE)
- raw person boxes on a crowd photo (no ground truth) 31 at 640, 36 at 960, 16 at 1280 (Mubah detector spike, 6 Commons photos) — 640-trained DETRs collapse above ~960; never scale them to 1280 · [المصدر](https://github.com/haithamassoli/mubah/blob/main/docs/decisions.md)

**السرعة**

- M3 Mac, PyTorch MPS fp32: 51.3 ms at 640, 93.9 ms at 960 · [المصدر](https://github.com/haithamassoli/mubah/tree/main/scratch/spike_det)
- M3 Mac, whole Mubah job (fast preset, every 3rd frame, incl. htdemucs): 5.5× the clip length (60 s 1080p clip in 327.6 s) · [المصدر](https://github.com/haithamassoli/mubah/blob/main/docs/perf.md)
- T4 GPU, TensorRT: 3.49 ms · [المصدر](https://github.com/Peterande/D-FINE)

**استُخدم في**: [Mubah](https://github.com/haithamassoli/mubah) (مستخدم فعليًا)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا تشغّله بدقة أعلى من نحو 960 بكسل: وجد في صورة الحشد عند Mubah 16 شخصًا بدقة 1280 مقابل 36 بدقة 960. ويحتاج إلى ترقيع مع MPS في transformers 5.13 (تضمينات موضعية بنوع float64). واستخدامه على الهاتف أو المتصفح يتطلب تصديرًا بنفسك إلى ONNX أو Core ML، ولا توجد نسخة جاهزة لـ transformers.js إلا للحجم N.

<a id="faster-rcnn-r50-fpn-v2"></a>

### Faster R-CNN ResNet-50 FPN v2 (torchvision)

كشف الأشخاص (مستطيلات) · PyTorch / torchvision · 2022 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا

كاشف كلاسيكي بمرحلتين يبقى فعالًا بالدقة العالية: وجد في صورة الحشد عند Mubah ضعف عدد الأشخاص الذي وجدته نماذج DETR. اختره للمعالجة المسبقة البطيئة الدقيقة، حين يكون الأشخاص الصغار في الحشود أهم من السرعة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 43.7M · 167 MB |
| المدخلات | any; Mubah runs it at a 1280 long side |
| الصيغ | pytorch, onnx |
| الترخيص | BSD-3-Clause — torchvision weights, COCO-trained. |
| روابط | [code](https://github.com/pytorch/vision) · [docs](https://docs.pytorch.org/vision/main/models/generated/torchvision.models.detection.fasterrcnn_resnet50_fpn_v2.html) |

**نتائج منشورة**

- COCO box mAP50-95 46.7 (COCO val2017) · [المصدر](https://docs.pytorch.org/vision/main/models/generated/torchvision.models.detection.fasterrcnn_resnet50_fpn_v2.html)
- raw person boxes on a crowd photo (no ground truth) 72 at 1280 (D-FINE-S: 36 at 960) (Mubah detector spike) · [المصدر](https://github.com/haithamassoli/mubah/blob/main/docs/decisions.md)

**السرعة**

- M3 Mac, PyTorch MPS fp32: 307 ms per frame at 1280 · [المصدر](https://github.com/haithamassoli/mubah/tree/main/scratch/spike_det)
- M3 Mac, whole Mubah job (thorough preset, every frame): 25.1× the clip length · [المصدر](https://github.com/haithamassoli/mubah/blob/main/docs/perf.md)

**استُخدم في**: [Mubah](https://github.com/haithamassoli/mubah) (مستخدم فعليًا)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: بطيء (نحو 25 ضعف طول الفيديو من البداية إلى النهاية على M3)، وغير عملي على الهواتف أو في المتصفح. ورقم الحشد عند Mubah عدد مستطيلات لا نسبة استدعاء مقابل بيانات مرجعية.

<a id="d-fine-m"></a>

### D-FINE-M

كشف الأشخاص (مستطيلات) · USTC (Peterande) · 2024 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس

النسخة المتوسطة من D-FINE. قاسها Mubah ولم يجد تحسنًا في الحشود فوق D-FINE-S مع زمن أطول بـ 1.6 مرة، ففضّل D-FINE-S ما لم يقل قياس آخر غير ذلك.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 19M |
| المدخلات | 640×640 |
| الصيغ | pytorch, onnx |
| الترخيص | Apache-2.0 — COCO-only weights; Objects365-pretrained variants may carry dataset terms. |
| روابط | [code](https://github.com/Peterande/D-FINE) · [paper](https://arxiv.org/abs/2410.13842) · [weights](https://huggingface.co/ustc-community/dfine-medium-coco) |

**نتائج منشورة**

- COCO box mAP50-95 52.3 (COCO val2017) · [المصدر](https://github.com/Peterande/D-FINE)
- raw person boxes on a crowd photo (no ground truth) 28 at 640, 37 at 960 (Mubah detector spike) · [المصدر](https://github.com/haithamassoli/mubah/tree/main/scratch/spike_det)

**السرعة**

- M3 Mac, PyTorch MPS fp32: 82.0 ms at 640, 153.7 ms at 960 · [المصدر](https://github.com/haithamassoli/mubah/tree/main/scratch/spike_det)
- T4 GPU, TensorRT: 5.62 ms · [المصدر](https://github.com/Peterande/D-FINE)

**استُخدم في**: [Mubah](https://github.com/haithamassoli/mubah) (مُقاس)

<a id="rt-detrv2-r18"></a>

### RT-DETRv2 R18 (also RT-DETR R18/R34)

كشف الأشخاص (مستطيلات) · Baidu (lyuwenyu) · 2024 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس

أول DETR فوري، بترخيص Apache ومتوفر في transformers وtransformers.js. اختره إن كانت أدواتك تستخدم RT-DETR أصلًا، وإلا فإن D-FINE-S بالسرعة نفسها وأدق قليلًا في اختبار Mubah.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 20M |
| المدخلات | 640×640 |
| الصيغ | pytorch, paddle, onnx, transformers-js |
| الترخيص | Apache-2.0 — COCO-trained. |
| روابط | [code](https://github.com/lyuwenyu/RT-DETR) · [paper](https://arxiv.org/abs/2407.17140) · [weights](https://huggingface.co/PekingU/rtdetr_v2_r18vd) · [onnx](https://huggingface.co/onnx-community/rtdetr_v2_r18vd-ONNX) |

**نتائج منشورة**

- COCO box mAP50-95 (v2-S, R18) 48.1 (COCO val2017) · [المصدر](https://github.com/lyuwenyu/RT-DETR)
- raw person boxes on a crowd photo (no ground truth) 33 at 640, 35 at 960, 19 at 1280 (Mubah detector spike) · [المصدر](https://github.com/haithamassoli/mubah/tree/main/scratch/spike_det)

**السرعة**

- M3 Mac, PyTorch MPS fp32: 57.9 ms at 640, 113.0 ms at 960 · [المصدر](https://github.com/haithamassoli/mubah/tree/main/scratch/spike_det)
- T4 GPU, TensorRT fp16 (RT-DETR R18): 217 FPS · [المصدر](https://github.com/lyuwenyu/RT-DETR)

**استُخدم في**: [Mubah](https://github.com/haithamassoli/mubah) (مُقاس)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: مثل غيره من نماذج DETR المدرّبة على 640، يفقد أشخاصًا عند تشغيله بدقة أعلى من نحو 960 بكسل. لم يختره Mubah.

<a id="rt-detrv2-r50"></a>

### RT-DETRv2 R50

كشف الأشخاص (مستطيلات) · Baidu (lyuwenyu) · 2024 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس

النسخة الأكبر من RT-DETRv2. وجد أشخاصًا أكثر في صورة الحشد عند Mubah من نماذج DETR الصغيرة، لكنه أبطأ بثلاث مرات من D-FINE-S، ففاز Faster R-CNN v2 بالإعداد الدقيق بدلًا منه.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 42M |
| المدخلات | 640×640 |
| الصيغ | pytorch, paddle, onnx |
| الترخيص | Apache-2.0 — COCO-trained. |
| روابط | [code](https://github.com/lyuwenyu/RT-DETR) · [paper](https://arxiv.org/abs/2407.17140) · [weights](https://huggingface.co/PekingU/rtdetr_v2_r50vd) |

**نتائج منشورة**

- COCO box mAP50-95 (v2-M R50) 51.9 (COCO val2017) · [المصدر](https://github.com/lyuwenyu/RT-DETR)
- raw person boxes on a crowd photo (no ground truth) 39 at 640, 47 at 960, 49 at 1280 (Mubah detector spike) · [المصدر](https://github.com/haithamassoli/mubah/tree/main/scratch/spike_det)

**السرعة**

- M3 Mac, PyTorch MPS fp32: 177.0 ms at 640, 275.6 ms at 960 · [المصدر](https://github.com/haithamassoli/mubah/tree/main/scratch/spike_det)
- T4 GPU, TensorRT fp16 (RT-DETR R50): 108 FPS · [المصدر](https://github.com/lyuwenyu/RT-DETR)

**استُخدم في**: [Mubah](https://github.com/haithamassoli/mubah) (مُقاس)

<a id="birefnet"></a>

### BiRefNet (general / lite / portrait / matting)

تقطيع الصور الشخصية وفصل الخلفية · ZhengPeng7 · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أعلى جودة مفتوحة لفصل المقدمة عن الخلفية. اختره للصور الثابتة أو العمل المسبق البطيء حين يجب أن تتبع التغطية الشعر والأصابع بدقة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 115 MB (lite fp16 ONNX (fp32 224 MB); the full Swin-L model is several times larger) |
| المدخلات | 1024×1024 |
| الصيغ | pytorch, onnx, transformers-js |
| الترخيص | MIT |
| روابط | [code](https://github.com/ZhengPeng7/BiRefNet) · [onnx](https://huggingface.co/onnx-community/BiRefNet_lite-ONNX) |

**السرعة**

- RTX 4090, fp16, 1024²: about 17 FPS · [المصدر](https://github.com/ZhengPeng7/BiRefNet)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ثقيل وغير مستقر زمنيًا، ومبالغ فيه للفيديو. ويقطع العنصر البارز في المقدمة لا كل شخص في الصورة.

<a id="efficientsam"></a>

### EfficientSAM Ti / S

تقطيع بالتلقين (عائلة SAM) · Meta AI (Xiong et al.) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نسخة خفيفة أخرى من SAM لتحويل المستطيل إلى قناع في الصور. دورها مثل MobileSAM؛ اختر أيهما أسهل تصديرًا لمحرك التشغيل لديك.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — (Ti about 10M and S about 26M parameters (unverified)) |
| المدخلات | 1024×1024; box / point prompts |
| الصيغ | pytorch, onnx |
| الترخيص | Apache-2.0 |
| روابط | [code](https://github.com/yformer/EfficientSAM) · [paper](https://arxiv.org/abs/2312.00863) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: للصور فقط، بلا ذاكرة للفيديو.

<a id="efficientsam3"></a>

### EfficientSAM3 / SAM3-LiteText

تقطيع بالتلقين (عائلة SAM) · Zeng et al. (SMU) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

بحث مبكر يقطّر SAM 3 في نماذج أصغر (بمشفّر نصوص MobileCLIP). تابعه: نموذج بحجم يناسب الهاتف يقطّع «كل امرأة» سيغيّر هذه الفئة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | images; text prompts |
| الصيغ | pytorch |
| الترخيص | Apache-2.0 / Apache-2.0 (tag) <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — Tagged Apache-2.0, but distilled from SAM 3; how the SAM License applies to a distilled student is unclear. |
| روابط | [weights](https://huggingface.co/Simon7108528/EfficientSAM3) · [paper](https://arxiv.org/abs/2511.15833) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ادعاءات الدقة من المؤلفين أنفسهم، ولم نجد أزمنة على أجهزة طرفية ولا تصديرًا جاهزًا.

<a id="grounding-dino"></a>

### Grounding DINO T / B

كشف بمفردات مفتوحة (وصف نصي) · IDEA Research · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف قوي يعمل بالوصف النصي («امرأة»، «رجل بثوب»). بطيء جدًا للاستخدام المباشر؛ اختره لتوسيم البيانات مسبقًا أو لتقطير كاشف صغير.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 719 MB (tiny fp32 ONNX (int8 204 MB)) |
| المدخلات | image + text prompt |
| الصيغ | pytorch, onnx, transformers-js |
| الترخيص | Apache-2.0 |
| روابط | [code](https://github.com/IDEA-Research/GroundingDINO) · [paper](https://arxiv.org/abs/2303.05499) · [onnx](https://huggingface.co/onnx-community/grounding-dino-tiny-ONNX) |

**نتائج منشورة**

- COCO zero-shot box AP (T) 48.4 (COCO val2017) · [المصدر](https://github.com/IDEA-Research/GroundingDINO)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: حجمه مئات الميغابايت وبطيء لكل إطار. ونسختا Grounding DINO 1.5 و1.6 متاحتان عبر واجهة برمجية فقط.

<a id="owlv2"></a>

### OWLv2 B/16 / L/14

كشف بمفردات مفتوحة (وصف نصي) · Google · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف بمفردات مفتوحة يقبل أيضًا صورة مثال بدل النص. اختره للتجارب والمعالجة المسبقة، فهو أثقل من أن يُستخدم للتغطية المباشرة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 128 MB (B/16 q4f16 ONNX (fp32 614 MB)) |
| المدخلات | 960×960 + text or image queries |
| الصيغ | jax, pytorch, onnx, transformers-js |
| الترخيص | Apache-2.0 |
| روابط | [code](https://github.com/google-research/scenic) · [paper](https://arxiv.org/abs/2306.09683) · [onnx](https://huggingface.co/Xenova/owlv2-base-patch16-ensemble) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ثقيل، ولم نتحقق من رقم LVIS أو COCO له في هذا الدليل.

<a id="rf-detr"></a>

### RF-DETR Nano / Small / Medium / Large

كشف الأشخاص (مستطيلات) · Roboflow · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أدق كاشف فوري بترخيص Apache (Nano بدقة 48.4، بمستوى YOLO11s)، وعموده الفقري DINOv2 يُتوقع أن يساعد مع الوضعيات غير المعتادة. أدرجه Sitr ولم يحتج إلى اختباره، وهو مرشّح قوي لبطاقات الرسوميات والهواتف الرائدة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 30.5M · 28.8 MB (Nano int8 ONNX (fp32 108 MB, q4f16 19 MB); S 32.1M, M 33.7M, L 33.9M params) |
| المدخلات | 384 (N) / 512 (S) / 576 (M) / 704 (L) |
| الصيغ | pytorch, onnx, transformers-js, tflite |
| الترخيص | Apache-2.0 — Only N/S/M/L detection and all Seg sizes are Apache; the smaller Atto/Femto/Pico and the XL sizes are under PML 1.0 (see rf-detr-atto-pico). |
| روابط | [code](https://github.com/roboflow/rf-detr) · [onnx](https://huggingface.co/onnx-community/rfdetr_nano-ONNX) · [web](https://huggingface.co/qualcomm/RF-DETR) |

**نتائج منشورة**

- COCO box mAP50-95 (N / S / M / L) 48.4 / 53.0 / 54.7 / 56.5 (COCO val2017) · [المصدر](https://github.com/roboflow/rf-detr)

**السرعة**

- T4 GPU, TensorRT fp16 (N / S / M / L): 2.3 / 3.5 / 4.4 / 6.8 ms · [المصدر](https://github.com/roboflow/rf-detr)
- Snapdragon 8 Elite, NPU (Qualcomm AI Hub, Small): 15–18 ms (29 ms on 8 Gen 3) · [المصدر](https://huggingface.co/qualcomm/RF-DETR)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: نحو 30 مليون معامل حتى في Nano، فهو ثقيل على الهواتف المتوسطة وعلى WASM العادي؛ استخدم int8 أو WebGPU.

<a id="rf-detr-seg"></a>

### RF-DETR-Seg Nano / Small / Medium / Large

تقطيع الأشخاص (حدود دقيقة) · Roboflow · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أفضل نموذج تقطيع أشخاص بترخيص Apache وجدناه: دقة أقنعة Nano ‏(40.3) تعادل YOLO26s-seg ‏(40.0). اختره بديلًا بترخيص متساهل لـ YOLO-seg على بطاقة رسوميات أو Apple silicon أو خادم، ولم نختبره بعد.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 33.6M (N; S 33.7M, M 35.7M, L 36.2M) |
| المدخلات | 312 (N) / 384 (S) / 432 (M) / 504 (L) |
| الصيغ | pytorch, onnx |
| الترخيص | Apache-2.0 — All Seg sizes are Apache-2.0. COCO-trained. |
| روابط | [code](https://github.com/roboflow/rf-detr) |

**نتائج منشورة**

- COCO mask mAP50-95 (N / S / M / L) 40.3 / 43.1 / 45.3 / 47.1 (COCO val2017) · [المصدر](https://github.com/roboflow/rf-detr)

**السرعة**

- T4 GPU, TensorRT (N / S / M / L): 3.4 / 4.4 / 5.9 / 8.8 ms · [المصدر](https://github.com/roboflow/rf-detr)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: نحو 34 مليون معامل حتى في Nano، ولا توجد أزمنة على هاتف أو متصفح بعد. وتبقى في الأقنعة فجوات عند حواف الملابس، فوسّعها أو غطِّ المستطيل.

<a id="rt-detrv4"></a>

### RT-DETRv4 S / M / L / X

كشف الأشخاص (مستطيلات) · RT-DETRs team · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أحدث نسخة من RT-DETR بترخيص Apache (نوفمبر 2025): حجم S بسرعة D-FINE-S تقريبًا مع نحو نقطة زيادة في الدقة. مرشّح للمعالجة المسبقة على بطاقة رسوميات.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | 640×640 |
| الصيغ | pytorch, onnx |
| الترخيص | Apache-2.0 — COCO-trained. |
| روابط | [code](https://github.com/RT-DETRs/RT-DETRv4) |

**نتائج منشورة**

- COCO box mAP50-95 (S / M / L / X) 49.8 / 53.7 / 55.4 / 57.0 (COCO val2017) · [المصدر](https://github.com/RT-DETRs/RT-DETRv4)

**السرعة**

- T4 GPU, TensorRT (S / M / L / X): 3.66 / 5.91 / 8.07 / 12.90 ms · [المصدر](https://github.com/RT-DETRs/RT-DETRv4)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: حديث، ولم نجد له تصديرًا لـ transformers.js أو للهواتف. ولا يذكر المستودع عدد المعاملات.

<a id="sam2.1-tiny"></a>

### SAM 2.1 tiny (also small / base+ / large)

تقطيع بالتلقين (عائلة SAM) · Meta AI · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

يحوّل مستطيل الشخص القادم من الكاشف إلى قناع بدقة البكسل، وفي الفيديو يحمل هذا القناع إطارًا بعد إطار حتى مع الحجب. اختره للمعالجة المسبقة حين يحدد كاشف سريع الأشخاص ويحافظ SAM 2.1 على ثبات حدودهم؛ وانظر صفحة التتبع لجانب الفيديو.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 38.9M (tiny; small 46M, base+ 80.8M, large 224.4M) |
| المدخلات | 1024×1024 image encoder; prompts are boxes, points or masks |
| الصيغ | pytorch, onnx, transformers-js |
| الترخيص | Apache-2.0 — Trained on SA-1B and SA-V. |
| روابط | [code](https://github.com/facebookresearch/sam2) · [paper](https://arxiv.org/abs/2408.00714) · [weights](https://huggingface.co/facebook/sam2.1-hiera-tiny) · [onnx](https://huggingface.co/onnx-community/sam2.1-hiera-tiny-ONNX) |

**نتائج منشورة**

- video J&F (tiny / small / base+ / large) 76.5 / 76.6 / 78.2 / 79.5 (SA-V test) · [المصدر](https://github.com/facebookresearch/sam2)

**السرعة**

- A100 GPU (tiny / small / base+ / large): 91 / 85 / 64 / 40 FPS · [المصدر](https://github.com/facebookresearch/sam2)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا يجد الأشخاص بنفسه، بل يحتاج تلقينًا (مستطيلًا أو نقطة) من كاشف. ومشفّر الصورة ثقيل على الهواتف؛ استخدم EdgeTAM على iPhone بدلًا منه. وقد تفوت الأقنعة حوافّ الملابس الفضفاضة.

<a id="sam-vit"></a>

### Segment Anything (SAM) ViT-B / L / H

تقطيع بالتلقين (عائلة SAM) · Meta AI · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج التقطيع بالتلقين الأصلي. تجاوزه SAM 2.1 (أفضل وأسرع ويتعامل مع الفيديو)؛ أدرجناه مرجعًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 636M (ViT-H; ViT-B and ViT-L are smaller) |
| المدخلات | 1024×1024; box / point prompts |
| الصيغ | pytorch, onnx |
| الترخيص | Apache-2.0 — Trained on SA-1B. |
| روابط | [code](https://github.com/facebookresearch/segment-anything) · [paper](https://arxiv.org/abs/2304.02643) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: للصور فقط وبطيء، والتصدير إلى ONNX يشمل المفكك الخفيف فقط، ويبقى المشفّر منفصلًا.

<a id="yolo-world"></a>

### YOLO-World v2.1 S / M / L / X

كشف بمفردات مفتوحة (وصف نصي) · Tencent AI Lab (AILab-CVC) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف فوري بمفردات مفتوحة: تكتب «woman, girl, man» مرة واحدة، فتُدمج الكلمات في الأوزان، ثم تشغّله مثل أي YOLO عادي. اختره لتجربة التغطية الانتقائية على بطاقة رسوميات، أو على الهاتف بالنموذج الصغير بعد دمج المفردات.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | 640 |
| الصيغ | pytorch, onnx, tflite |
| الترخيص | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — Commercial licence by contacting the authors. The Ultralytics YOLO-World and YOLOE ports are AGPL. |
| روابط | [code](https://github.com/AILab-CVC/YOLO-World) · [paper](https://arxiv.org/abs/2401.17270) |

**نتائج منشورة**

- LVIS zero-shot AP (S / M / L / X) 18.5 / 24.1 / 26.8 / 28.6 (LVIS minival) · [المصدر](https://github.com/AILab-CVC/YOLO-World)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ترخيص GPL-3.0. كلمات الجنس دون تدريب مسبق أقل موثوقية بكثير من كشفه لـ«شخص»؛ فاعتبرها إشارة مساعدة، واحتفظ باحتياط يغطي كل شخص غير مؤكد.

<a id="yolo12n"></a>

### YOLO12 n / s

كشف الأشخاص (مستطيلات) · Tian, Ye, Doermann (hosted by Ultralytics) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نسخة من YOLO تعتمد على الانتباه (attention). تنصح Ultralytics نفسها باستخدام YOLO11 أو YOLO26 في الإنتاج، فتجاوزه إلا إن كنت تقارن المعماريات.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 2.6M (n; s 9.3M) |
| المدخلات | 640×640 |
| الصيغ | pytorch, onnx |
| الترخيص | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> |
| روابط | [code](https://github.com/sunsmarterjie/yolov12) · [docs](https://docs.ultralytics.com/models/yolo12/) |

**نتائج منشورة**

- COCO box mAP50-95 (n / s) 40.6 / 48.0 (COCO val2017) · [المصدر](https://docs.ultralytics.com/models/yolo12/)

**السرعة**

- T4 GPU, TensorRT (n / s): 1.64 / 2.61 ms · [المصدر](https://docs.ultralytics.com/models/yolo12/)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ترخيص AGPL. طبقات الانتباه تجعله أبطأ على المعالج والهاتف مما توحي به أرقامه على بطاقة الرسوميات، وتذكر Ultralytics عدم استقرار في التدريب واستهلاكًا أكبر للذاكرة.

<a id="yolox-m"></a>

### YOLOX-M

كشف الأشخاص (مستطيلات) · Megvii · 2021 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

النسخة الأكبر من YOLOX. لا تختره إلا للمعالجة المسبقة على بطاقة رسوميات، حين تستحق نقطتان إضافيتان من الاستدعاء فوق YOLOX-S كلفةَ حساب أكبر بنحو 2.5 مرة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 25.3M · 50.8 MB (Core ML fp16 as converted by Sitr; the .pth is 203 MB) |
| المدخلات | 640×640 upstream; Sitr tried 640×384 and 1280×768 |
| الصيغ | pytorch, onnx, coreml, ncnn, openvino |
| الترخيص | Apache-2.0 — COCO-trained. |
| روابط | [code](https://github.com/Megvii-BaseDetection/YOLOX) · [paper](https://arxiv.org/abs/2107.08430) |

**نتائج منشورة**

- person recall (IoU ≥ 0.5) 87.1 % at 1280×768 (Sitr COCO person-recall set) — small 80.5 %, back 97.6 %, partial 87.7 % · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md)
- COCO box mAP50-95 46.9 (COCO val2017) · [المصدر](https://github.com/Megvii-BaseDetection/YOLOX)

**السرعة**

- M3 Mac, Core ML, Neural Engine, 1280×768 (noisy run): 44.2 ms p50 · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md)

**استُخدم في**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: رفضه Sitr: حجمه 50.8 ميغابايت ويكلف نحو 2.5 ضعف حساب YOLOX-S مقابل نقطتين فقط من الاستدعاء.

<a id="sam3"></a>

### SAM 3 / SAM 3.1

تقطيع بالتلقين (عائلة SAM) · Meta AI · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج واحد يأخذ وصفًا نصيًا مثل «امرأة» ويعيد كل شخص مطابق قناعًا يُتتبَّع عبر الفيديو. اختره للمعالجة المسبقة على الخادم ولتوسيم البيانات لتدريب نماذج أصغر؛ ويضيف SAM 3.1 تتبعًا أسرع لعدة أشخاص في الحشود.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 848M |
| المدخلات | images or video; text prompts ('woman', 'person') or boxes/points |
| الصيغ | pytorch, onnx |
| الترخيص | SAM License / SAM License (gated) <img src="../../site/icons/file-text.svg" width="16" height="16" alt="شروط خاصة" title="شروط خاصة"> — Custom Meta licence, not open source in the OSI sense: royalty-free and commercial use is not excluded, but it bans military/ITAR uses and redistribution must include the agreement. Weights are gated on Hugging Face. |
| روابط | [code](https://github.com/facebookresearch/sam3) · [weights](https://huggingface.co/facebook/sam3) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يحتاج بطاقة رسوميات CUDA بذاكرة كبيرة، ولا يصلح للهواتف أو المتصفحات. والأوصاف النصية مثل «امرأة» تحمل مخاطر التحيز والخطأ نفسها التي في أي مصنف للجنس، فتحقق منها قبل الاعتماد على تغطية انتقائية. ولا يوجد تصدير مجتمعي إلى ONNX إلا لجزء التتبع.

<a id="apple-vision-iterative-segmentation"></a>

### Apple Vision tap-to-segment (GenerateIterativeSegmentationRequest)

واجهات مدمجة في النظام · Apple · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أداة التقطيع بالتلقين من Apple، الجديدة في iOS 27 وmacOS 27: تعطيها نقطة أو مستطيلًا فتعيد قناع ذلك العنصر وحده. غذِّها بمستطيل من طلب مستطيلات الأشخاص في Vision لتحويل مستطيل الشخص إلى حدود جسمه، دون أن يحمل تطبيقك نموذجًا من نوع SAM.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (Built into the OS; the model is fetched once by the system (downloadAssets / assetStatus), size not published) |
| مدمج | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> Apple (iOS وiPadOS وmacOS) — داخل نظام التشغيل; iOS 27+, macOS 27+; the OS downloads the model on first use |
| المدخلات | image plus a seed point, box or scribble; up to 13 refinement points (11 when seeded with a box); returns one grey mask |
| الصيغ | api |
| الترخيص | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Part of iOS 27 and macOS 27; the model is an Apple-hosted asset, not shipped with the app. |
| روابط | [docs](https://developer.apple.com/documentation/vision/generateiterativesegmentationrequest) · [web](https://developer.apple.com/videos/play/wwdc2026/237/) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: عنصر واحد لكل طلب، فالإطار الذي فيه خمسة أشخاص يحتاج خمسة استدعاءات. ويجب تنزيل النموذج قبل أول استخدام، وهذا يحتاج اتصالًا بالشبكة مرة واحدة. لا تذكر Apple اسم النموذج ولا سرعته ولا دقته ولا الأجهزة المدعومة، فعامله أداةً للصور الثابتة أو الإطارات المفتاحية حتى يقيسه أحد على الفيديو.
<!-- END GENERATED: details -->

</div>
