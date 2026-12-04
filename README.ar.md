<h1 align="center">نماذج الذكاء الاصطناعي الحلال</h1>

<p align="center">
  مقارنة بين نماذج الذكاء الاصطناعي المفتوحة لوسائط تناسب المسلمين: <b>إزالة الموسيقى</b>، و<b>التمييز بين الذكر
  والأنثى</b>، و<b>حجب الوجوه والأجسام</b>، وتغطية <b>المشاهد غير المحتشمة</b>.<br>
  مرتّبة حسب جهازك: الهاتف، أو المتصفح، أو الحاسوب، أو بطاقة الرسوميات.
</p>

<p align="center">
  <a href="README.md">English</a> · <b>العربية</b> ·
  <a href="https://haithamassoli44.github.io/halal-ai-models/?lang=ar">الجدول التفاعلي</a>
</p>

---

<div dir="rtl">

## لماذا هذا المستودع

ظهرت اليوم عدة تطبيقات مجانية تنقّي الفيديو للمسلمين: تحذف الموسيقى وتغطي الأشخاص. وكل واحد منها اضطر إلى البحث في
عشرات النماذج وتجربتها ورفض كثير منها حتى وصل، وبقيت هذه المعرفة متفرقة في نقاشات البلاغات وملاحظات القياس.
وهذا المستودع يجمعها في مكان واحد، حتى يستطيع من يأتي بعدنا **اختيار نموذج في دقائق** ومعرفة **كلفته على جهازه**.

وهو مشروع غير تجاري، ولا يُفتي في الحلال والحرام. إنما هو لمن قرر ما يريد تنقيته ويحتاج الأداة المناسبة.

## اختر في 30 ثانية

توصيتنا الحالية لكل مهمة وجهاز. اضغط على الاسم لترى التفاصيل. والاختيارات الموسومة بـ«مرشّح» في صفحة الفئة تقديرات
مدروسة لم نقسها بعد.

<!-- BEGIN GENERATED: picks -->
| الفئة | <img src="site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> الهاتف | <img src="site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> المتصفح | <img src="site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> معالج الحاسوب | <img src="site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> بطاقة رسوميات / Apple silicon | <img src="site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> خادم |
|---|---|---|---|---|---|
| <img src="site/icons/music.svg" width="16" height="16" alt="إزالة الموسيقى" title="إزالة الموسيقى"> إزالة الموسيقى | [HT-Demucs v4](categories/01-music-removal/README.ar.md#htdemucs), [Spleeter 2-stem (also 4- and 5-stem)](categories/01-music-removal/README.ar.md#spleeter-2stems) | [Spleeter 2-stem (also 4- and 5-stem)](categories/01-music-removal/README.ar.md#spleeter-2stems) | [HT-Demucs v4](categories/01-music-removal/README.ar.md#htdemucs) | [HT-Demucs v4](categories/01-music-removal/README.ar.md#htdemucs), [Mel-Band RoFormer (Kim vocals)](categories/01-music-removal/README.ar.md#mel-band-roformer-kim) | [Bandit v2 (DnR v3, multilingual)](categories/01-music-removal/README.ar.md#bandit-v2), [Mel-Band RoFormer (Kim vocals)](categories/01-music-removal/README.ar.md#mel-band-roformer-kim) |
| <img src="site/icons/audio-waveform.svg" width="16" height="16" alt="كشف الموسيقى" title="كشف الموسيقى"> كشف الموسيقى | [CED-Tiny](categories/02-music-detection/README.ar.md#ced-tiny), [YAMNet](categories/02-music-detection/README.ar.md#yamnet) | [CED-Tiny](categories/02-music-detection/README.ar.md#ced-tiny), [YAMNet](categories/02-music-detection/README.ar.md#yamnet) | [EfficientAT mn10](categories/02-music-detection/README.ar.md#efficientat-mn10), [PANNs CNN14](categories/02-music-detection/README.ar.md#panns-cnn14) | [CED-Base](categories/02-music-detection/README.ar.md#ced-base) | [CED-Base](categories/02-music-detection/README.ar.md#ced-base), [Whisper-AT](categories/02-music-detection/README.ar.md#whisper-at) |
| <img src="site/icons/users.svg" width="16" height="16" alt="التعرف على الذكر والأنثى (صورة)" title="التعرف على الذكر والأنثى (صورة)"> التعرف على الذكر والأنثى (صورة) | [InsightFace genderage (buffalo_l)](categories/03-gender-recognition/README.ar.md#insightface-genderage), [PaddleClas PULC person_attribute (PP-LCNet)](categories/03-gender-recognition/README.ar.md#pulc-person-attribute) | [Sitr MobileNetV3-Large 128 (distilled face gender)](categories/03-gender-recognition/README.ar.md#sitr-mnv3l-128) | [PaddleClas PULC person_attribute (PP-LCNet)](categories/03-gender-recognition/README.ar.md#pulc-person-attribute), [Sitr MobileNetV3-Large 128 (distilled face gender)](categories/03-gender-recognition/README.ar.md#sitr-mnv3l-128) | [FairFace gender ViT-B/16 (dima806)](categories/03-gender-recognition/README.ar.md#fairface-vit-dima806), [SigLIP2 zero-shot on body crops (base-patch16-256)](categories/03-gender-recognition/README.ar.md#siglip2-zero-shot) | [MiVOLO v2 (face + body)](categories/03-gender-recognition/README.ar.md#mivolo-v2), [SigLIP2 zero-shot on body crops (base-patch16-256)](categories/03-gender-recognition/README.ar.md#siglip2-zero-shot) |
| <img src="site/icons/scan-face.svg" width="16" height="16" alt="كشف الوجوه (لحجبها)" title="كشف الوجوه (لحجبها)"> كشف الوجوه (لحجبها) | [Apple Vision face detection](categories/04-face-detection/README.ar.md#apple-vision-face) <img src="site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [Google ML Kit Face Detection](categories/04-face-detection/README.ar.md#mlkit-face) <img src="site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"><img src="site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> | [YuNet 2023mar (OpenCV Zoo)](categories/04-face-detection/README.ar.md#yunet) | [YuNet 2023mar (OpenCV Zoo)](categories/04-face-detection/README.ar.md#yunet) | [Apple Vision face detection](categories/04-face-detection/README.ar.md#apple-vision-face) <img src="site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [SCRFD-10G (InsightFace det_10g)](categories/04-face-detection/README.ar.md#scrfd-10g) | [SCRFD-10G (InsightFace det_10g)](categories/04-face-detection/README.ar.md#scrfd-10g) |
| <img src="site/icons/person-standing.svg" width="16" height="16" alt="كشف الأشخاص وتقطيعهم (لحجب الجسم)" title="كشف الأشخاص وتقطيعهم (لحجب الجسم)"> كشف الأشخاص وتقطيعهم (لحجب الجسم) | [YOLO11n-seg (Ultralytics)](categories/05-person-segmentation/README.ar.md#yolo11n-seg), [YOLOX-Nano](categories/05-person-segmentation/README.ar.md#yolox-nano) | [YOLOX-Nano](categories/05-person-segmentation/README.ar.md#yolox-nano) | [YOLOX-S](categories/05-person-segmentation/README.ar.md#yolox-s) | [D-FINE-S](categories/05-person-segmentation/README.ar.md#d-fine-s), [YOLOX-S](categories/05-person-segmentation/README.ar.md#yolox-s) | [Faster R-CNN ResNet-50 FPN v2 (torchvision)](categories/05-person-segmentation/README.ar.md#faster-rcnn-r50-fpn-v2), [SAM 3 / SAM 3.1](categories/05-person-segmentation/README.ar.md#sam3) |
| <img src="site/icons/crosshair.svg" width="16" height="16" alt="التتبع (ثبات التغطية في الفيديو)" title="التتبع (ثبات التغطية في الفيديو)"> التتبع (ثبات التغطية في الفيديو) | [ByteTrack](categories/06-tracking/README.ar.md#bytetrack) | [ByteTrack](categories/06-tracking/README.ar.md#bytetrack) | [ByteTrack](categories/06-tracking/README.ar.md#bytetrack), [roboflow/trackers (SORT, ByteTrack, OC-SORT, C-BIoU, BoT-SORT, McByte)](categories/06-tracking/README.ar.md#roboflow-trackers) | [roboflow/trackers (SORT, ByteTrack, OC-SORT, C-BIoU, BoT-SORT, McByte)](categories/06-tracking/README.ar.md#roboflow-trackers), [SAM 2.1 video propagation](categories/06-tracking/README.ar.md#sam2-video-predictor) | [roboflow/trackers (SORT, ByteTrack, OC-SORT, C-BIoU, BoT-SORT, McByte)](categories/06-tracking/README.ar.md#roboflow-trackers), [SAM 2.1 video propagation](categories/06-tracking/README.ar.md#sam2-video-predictor) |
| <img src="site/icons/eye-off.svg" width="16" height="16" alt="كشف المشاهد غير المحتشمة" title="كشف المشاهد غير المحتشمة"> كشف المشاهد غير المحتشمة | [GantMan nsfw_model MobileNetV2 1.4-224](categories/07-nsfw/README.ar.md#gantman-mobilenetv2) | [GantMan nsfw_model MobileNetV2 1.4-224](categories/07-nsfw/README.ar.md#gantman-mobilenetv2), [NSFWJS](categories/07-nsfw/README.ar.md#nsfwjs) | [GantMan nsfw_model MobileNetV2 1.4-224](categories/07-nsfw/README.ar.md#gantman-mobilenetv2) | [Freepik nsfw_image_detector (EVA02-B)](categories/07-nsfw/README.ar.md#freepik-nsfw-eva02) | [Freepik nsfw_image_detector (EVA02-B)](categories/07-nsfw/README.ar.md#freepik-nsfw-eva02), [ShieldGemma 2 (4B)](categories/07-nsfw/README.ar.md#shieldgemma-2) |
| <img src="site/icons/mic.svg" width="16" height="16" alt="جنس الصوت" title="جنس الصوت"> جنس الصوت | [ECAPA-TDNN voice gender classifier (JaesungHuh)](categories/08-voice-gender/README.ar.md#ecapa-voice-gender) | [ECAPA-TDNN voice gender classifier (JaesungHuh)](categories/08-voice-gender/README.ar.md#ecapa-voice-gender) | [Speaker Gender (EmpirioLabs, XLS-R 300M)](categories/08-voice-gender/README.ar.md#empiriolabs-speaker-gender), [inaSpeechSegmenter (speech / music / noise + female / male)](categories/08-voice-gender/README.ar.md#ina-speech-segmenter-gender) | [Speaker Gender (EmpirioLabs, XLS-R 300M)](categories/08-voice-gender/README.ar.md#empiriolabs-speaker-gender) | [Speaker Gender (EmpirioLabs, XLS-R 300M)](categories/08-voice-gender/README.ar.md#empiriolabs-speaker-gender) |
<!-- END GENERATED: picks -->

لست متأكدًا من العمود الذي يخصك؟ انظر [فئات الأجهزة](docs/device-tiers.ar.md). ولدليل خطوة بخطوة اقرأ
[كيف تختار](docs/choosing.ar.md).

تبني لمنصة واحدة؟ في <img src="site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> Apple و<img src="site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> أندرويد و<img src="site/icons/compass.svg" width="16" height="16" alt="مدمج في المتصفح" title="مدمج في المتصفح"> المتصفح و<img src="site/icons/windows.svg" width="16" height="16" alt="ويندوز" title="ويندوز"> ويندوز نماذج مدمجة لا تحتاج إلى تنزيل: انظر
[النماذج المدمجة في كل منصة](docs/built-in.ar.md).

## الفئات

كم نموذجًا في كل فئة، وكم منها يعمل **جيدًا** على كل نوع من الأجهزة
(<img src="site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> الهاتف · <img src="site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> المتصفح · <img src="site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> معالج الحاسوب · <img src="site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> بطاقة رسوميات / Apple silicon · <img src="site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> خادم).

<!-- BEGIN GENERATED: overview -->
| الفئة | النماذج | <img src="site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> | <img src="site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> | <img src="site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> | <img src="site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> | <img src="site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> |
|---|---|---|---|---|---|---|
| <img src="site/icons/music.svg" width="16" height="16" alt="إزالة الموسيقى" title="إزالة الموسيقى"> [إزالة الموسيقى](categories/01-music-removal/README.ar.md) | 43 | 5 | 5 | 15 | 37 | 39 |
| <img src="site/icons/audio-waveform.svg" width="16" height="16" alt="كشف الموسيقى" title="كشف الموسيقى"> [كشف الموسيقى](categories/02-music-detection/README.ar.md) | 31 | 6 | 6 | 18 | 30 | 29 |
| <img src="site/icons/users.svg" width="16" height="16" alt="التعرف على الذكر والأنثى (صورة)" title="التعرف على الذكر والأنثى (صورة)"> [التعرف على الذكر والأنثى (صورة)](categories/03-gender-recognition/README.ar.md) | 52 | 11 | 11 | 18 | 42 | 45 |
| <img src="site/icons/scan-face.svg" width="16" height="16" alt="كشف الوجوه (لحجبها)" title="كشف الوجوه (لحجبها)"> [كشف الوجوه (لحجبها)](categories/04-face-detection/README.ar.md) | 37 | 21 | 14 | 22 | 30 | 28 |
| <img src="site/icons/person-standing.svg" width="16" height="16" alt="كشف الأشخاص وتقطيعهم (لحجب الجسم)" title="كشف الأشخاص وتقطيعهم (لحجب الجسم)"> [كشف الأشخاص وتقطيعهم (لحجب الجسم)](categories/05-person-segmentation/README.ar.md) | 59 | 24 | 18 | 26 | 50 | 47 |
| <img src="site/icons/crosshair.svg" width="16" height="16" alt="التتبع (ثبات التغطية في الفيديو)" title="التتبع (ثبات التغطية في الفيديو)"> [التتبع (ثبات التغطية في الفيديو)](categories/06-tracking/README.ar.md) | 16 | 7 | 5 | 8 | 14 | 13 |
| <img src="site/icons/eye-off.svg" width="16" height="16" alt="كشف المشاهد غير المحتشمة" title="كشف المشاهد غير المحتشمة"> [كشف المشاهد غير المحتشمة](categories/07-nsfw/README.ar.md) | 40 | 5 | 6 | 18 | 29 | 31 |
| <img src="site/icons/mic.svg" width="16" height="16" alt="جنس الصوت" title="جنس الصوت"> [جنس الصوت](categories/08-voice-gender/README.ar.md) | 14 | 3 | 3 | 11 | 13 | 13 |
| **المجموع** | **292** | | | | | |
<!-- END GENERATED: overview -->

## كيف تترابط الأجزاء

تربط أداة تنقية «الفيديو الحلال» المعتادة عدة نماذج من هذه في سلسلة واحدة. والروابط تحت المخطط تقود إلى كل فئة.

</div>

```mermaid
flowchart RL
  subgraph audio ["الصوت"]
    A["المسار الصوتي"] --> D{"بوابة كشف<br>الموسيقى"}
    D -- "موسيقى" --> S["إزالة الموسيقى<br>إبقاء الأصوات والحوار"]
    D -- "لا موسيقى" --> K["يبقى كما هو"]
    S --> V{"جنس الصوت<br>اختياري"}
    K --> V
  end
  subgraph video ["الفيديو"]
    F["الإطارات"] --> N{"بوابة المشاهد<br>غير المحتشمة"}
    N -- "غير آمن" --> W["تغطية الإطار كاملًا"]
    N -- "آمن" --> P["كشف الوجوه والأشخاص"]
    P --> T["التتبع"]
    T --> G["التعرف على الجنس<br>تصويت لكل مسار"]
    G --> C["تمويه أو تغطية<br>الوجه أو المستطيل أو الحدود"]
  end
```

<div dir="rtl">

- <img src="site/icons/music.svg" width="16" height="16" alt="إزالة الموسيقى" title="إزالة الموسيقى"> [إزالة الموسيقى](categories/01-music-removal/README.ar.md) · <img src="site/icons/audio-waveform.svg" width="16" height="16" alt="كشف الموسيقى" title="كشف الموسيقى"> [كشف الموسيقى](categories/02-music-detection/README.ar.md) · <img src="site/icons/mic.svg" width="16" height="16" alt="جنس الصوت" title="جنس الصوت"> [جنس الصوت](categories/08-voice-gender/README.ar.md)
- <img src="site/icons/eye-off.svg" width="16" height="16" alt="كشف المشاهد غير المحتشمة" title="كشف المشاهد غير المحتشمة"> [المشاهد غير المحتشمة](categories/07-nsfw/README.ar.md) · <img src="site/icons/scan-face.svg" width="16" height="16" alt="كشف الوجوه (لحجبها)" title="كشف الوجوه (لحجبها)"> [كشف الوجوه](categories/04-face-detection/README.ar.md) · <img src="site/icons/person-standing.svg" width="16" height="16" alt="كشف الأشخاص وتقطيعهم (لحجب الجسم)" title="كشف الأشخاص وتقطيعهم (لحجب الجسم)"> [كشف الأشخاص وتقطيعهم](categories/05-person-segmentation/README.ar.md) · <img src="site/icons/crosshair.svg" width="16" height="16" alt="التتبع (ثبات التغطية في الفيديو)" title="التتبع (ثبات التغطية في الفيديو)"> [التتبع](categories/06-tracking/README.ar.md) · <img src="site/icons/users.svg" width="16" height="16" alt="التعرف على الذكر والأنثى (صورة)" title="التعرف على الذكر والأنثى (صورة)"> [التعرف على الذكر والأنثى](categories/03-gender-recognition/README.ar.md)

## إلى أي حد تثق بالأرقام

- النماذج **<img src="site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> المستخدمة فعليًا** و**<img src="site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> المُقاسة** شغّلها أحد المشاريع الشقيقة المذكورة أدناه، على الجهاز المكتوب بجانب كل رقم.
- النماذج **<img src="site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> المرشّحة** ليس لها إلا أرقام مؤلفيها على بياناتهم، وهذه الأرقام لا تصلح للمقارنة بين النماذج.
- **لم** نُجرِ بعد مقارنتنا الموحّدة. والخطة وأداة القياس جاهزتان:
  [قائمة الاختبار](docs/test-queue.ar.md) · [أداة القياس](bench/README.ar.md) · [بيانات التقييم](bench/datasets.ar.md).

وكل رقم في الجداول مربوط بمصدره.

## محتويات المستودع

</div>

```
categories/   مجلد لكل مهمة: README بالإنجليزية وREADME.ar.md بالعربية، مع جداول المقارنة
data/models/  ملف YAML لكل نموذج: المصدر الوحيد لكل الجداول
docs/         كيف تختار، فئات الأجهزة، النماذج المدمجة في كل منصة، التراخيص، المصطلحات، قائمة الاختبار
bench/        أداة القياس (جاهزة ولم تُشغَّل بعد)، وخطط الاختبار، وبيانات التقييم
site/         الجدول التفاعلي (GitHub Pages)
scripts/      build.py: يتحقق من data/ ويعيد توليد كل الجداول
```

<div dir="rtl">

## مصدر الأرقام المقاسة

هذه المشاريع مفتوحة المصدر استخدمت النماذج المذكورة هنا أو قاستها. وملاحظات القياس فيها هي مصدر كل نموذج مستخدم فعليًا
<img src="site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> أو مُقاس <img src="site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس">.

| المشروع | ماذا يفعل | المنصات |
|---|---|---|
| [نقي](https://github.com/haithamassoli/NaqiHalalVideoFilter) | يزيل الموسيقى ويغطي الوجوه أو الأجسام في ملفات الفيديو | أندرويد، آيفون، آيباد، ماك، ويندوز، الويب |
| [سِتر](https://github.com/haithamassoli/Sitr) | يغطي النساء أو الرجال أو الجميع على الشاشة في الزمن الحقيقي، ويزيل الموسيقى في المتصفح | macOS، إضافة متصفح |
| [مباح](https://github.com/haithamassoli/mubah) | يصنع نسخة مباحة من الفيديو: بلا موسيقى، والنساء مغطّيات بالكامل | macOS |
| [Musicless](https://github.com/ieasybooks/musicless) | يزيل الموسيقى الخلفية من يوتيوب داخل المتصفح. ونسخته الأولى *nomusic* كانت تعمل بخادم محلي على macOS. | إضافة متصفح (الحاسوب وأندرويد)، وسابقًا خادم macOS |

## المساهمة

اقترح نموذجًا، أو صحّح رقمًا، أو أرسل قياسًا من جهازك: انظر [CONTRIBUTING.md](CONTRIBUTING.md#ar).
وكل الجداول مولَّدة من `data/models/`، فالتعديل في الغالب ملف YAML واحد ثم `python scripts/build.py`.

## الترخيص

الشيفرة (السكربتات وأداة القياس والموقع): [MIT](LICENSE). والتوثيق والبيانات: [CC BY 4.0](LICENSE-DOCS.md).
والنماذج نفسها ليست مضمّنة وتبقى بتراخيصها: اقرأ [التراخيص](docs/licenses.ar.md).

</div>
