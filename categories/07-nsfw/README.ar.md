<p align="center"><a href="README.md">English</a> · <b>العربية</b></p>

<div dir="rtl">

# <img src="../../site/icons/eye-off.svg" width="28" height="28" alt="كشف المشاهد غير المحتشمة" title="كشف المشاهد غير المحتشمة"> كشف المشاهد غير المحتشمة

> تحديد الإطارات التي يجب تغطيتها كاملة، أو المناطق المكشوفة فيها.

[→ كل الفئات](../../README.ar.md) · [كيف تختار](../../docs/choosing.ar.md) · [فئات الأجهزة](../../docs/device-tiers.ar.md)

## الغرض منه

لا يريد كثير من المسلمين رؤية العري أو المشاهد الجنسية، ويريد كثيرون منهم كذلك تجنّب المشاهد غير المحتشمة:
العورة المكشوفة، واللباس الضيق أو الكاشف، والوضعيات والرقصات والمواقف الموحية. تجمع هذه الفئة نماذج تجيب
عن سؤالين بشأن إطار الفيديو:

1. **هل يجب تغطية الإطار كله؟** يعطي مصنف الصورة الكاملة درجة لكل فئة، ويغطي التطبيق الإطار (بتمويه أو بلوحة
   مصمتة) ما دامت الدرجة فوق العتبة.
2. **ما الأجزاء المكشوفة في الإطار؟** يحدد كاشف المناطق أو محلل الملابس مناطق الجسم المكشوفة، إما لتغطيتها
   وحدها وإما لتغذية قاعدة أشد.

**معيار «NSFW» الشائع ليس معيارنا.** بُني أغلب النماذج هنا لإدارة المحتوى في المنصات، وهدفها الإباحية والعري.
مشهد على الشاطئ أو فتحة عنق واسعة أو رقصة بلباس كاشف تُعدّ «آمنة» عند معظمها. والمستخدم المسلم يريد في
العادة عتبة أشد، والنماذج تتفاوت كثيرًا فيما تتيحه من ذلك:

| ما يقدمه النموذج | النماذج |
|---|---|
| فئة خفيفة مستقلة بجانب الإباحية | GantMan وNSFWJS وviddexa (`sexy`)، وsiglip2-explicit (`Enticing or Sensual`)، وLucid (`suggestive`)، وTostAI (`questionable`) |
| مستويات شدة | Freepik (`neutral` / `low` / `medium` / `high`) |
| نموذج ثنائي متشدد عمدًا | AdamCodd (إظهار أعلى الصدر أو «كثير من الجلد» يُعدّ غير لائق)؛ OwenElliott (فئة NSFW تشمل «الموحي جدًا») |
| الإباحية فقط | Yahoo open_nsfw وOpenNSFW2 وFalconsai وBumble وEraX وApple SensitiveContentAnalysis |
| مناطق الجسم مكشوفة أو مغطاة | NudeNet v3 وكاشف Pakaho YOLO26s: `BELLY` و`ARMPITS` و`FEET` و`BUTTOCKS` و`FEMALE_BREAST` وغيرها، كلٌّ منها `_EXPOSED` أو `_COVERED`، إضافة إلى `FACE_FEMALE` و`FACE_MALE` |
| الملابس مقابل الجلد الظاهر، لكل بكسل | SegFormer للملابس (الذراعان والساقان والوجه مقابل الملابس العلوية والتنورة والبنطال والفستان والوشاح)، وSapiens2 (الجذع وأعلى الذراعين والساقين وأسفلها مقابل الملابس)، ومحلل الوجه (الشعر والرقبة) |

**لا يوجد بعد مصنف مفتوح «للاحتشام».** لم نجد نموذجًا منشورًا دُرّب على تسميات مثل «عورة مكشوفة» أو «لباس ضيق»
أو «مشهد موحٍ». الصفوف أعلاه بدائل تقريبية فقط. بناء هذا المصنف فجوة تستحق السدّ، مثلًا بتقطير المعرفة من
Freepik ومن حَكَم بالرؤية واللغة يُعطى سياسة مكتوبة ومن محلل للملابس إلى نموذج صغير بحجم الهاتف (انظر
[كيف تختار](#كيف-تختار)).

**ما معنى «جيد» هنا.** قيّم النموذج بثوانٍ من الفيديو بعد التنعيم، لا بدقته على الصور المفردة:

- **معدل المشاهد الفائتة**: ثواني المحتوى الواجب تغطيته التي بقيت ظاهرة. هذا رقم السلامة، ويأتي أولًا.
- **معدل التغطية الخاطئة**: ثوانٍ غُطّيت بلا سبب (الرياضة، والرضّع، واللوحات والتماثيل، والمشاهد الطبية،
  والرسوم المتحركة، والنساء بالحجاب أو العباءة). أداة التنقية التي تغطي أكثر من اللازم يُطفئها المستخدم، فهذا الرقم يحدد هل
  سيستمر الناس في استخدامه.

تقيس خطة القياس في Naqi هذين الرقمين تحديدًا: نسبة استدعاء فترات «يجب تغطيتها» عند درجات التشدد 0 و40 و100،
وثواني التغطية الزائدة على الأمثلة السلبية الصعبة
([model-benchmark-plan.md](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/model-benchmark-plan.md)).

## موقعه في سلسلة المعالجة

```mermaid
flowchart LR
  F[إطارات الفيديو] --> S[أخذ عينات بنحو 5 إطارات في الثانية]
  S --> C[مصنف المشهد<br/>الإطار كاملًا، 224 بكسل]
  C --> T[عتبات لكل فئة<br/>يضبطها مؤشر التشدد]
  T -->|غير متأكد| V[مرحلة ثانية<br/>مصنف أكبر أو حَكَم VLM]
  V --> T
  T --> H[تنعيم<br/>هامش سابق ولاحق]
  H --> R[تغطية الإطار كاملًا]
  P[مستطيلات الأشخاص<br/>الفئتان 05 و06] --> D[كاشف مناطق أو<br/>محلل ملابس لكل شخص]
  D --> X[مناطق مكشوفة<br/>أو نسبة الجلد]
  X --> R2[تغطية المنطقة،<br/>أو التصعيد إلى الإطار كله]
```

**بوابة المشاهد هي الأساس.** تعمل على الإطار كاملًا ولا تحتاج شيئًا آخر: لا كشف وجوه ولا كشف أشخاص ولا تتبع.
يشغّل Naqi نموذج GantMan MobileNetV2 بمعدل 5 إطارات في الثانية على كل المنصات، ويغطي الإطار كله ما دامت البوابة
تعطي إشارة. خفض المعدل إلى 2.5 إطار في الثانية لم يوفّر وقتًا فعليًا وترك محتوى أكثر دون تغطية
(`video-performance-plan-v2.md`).

**تغطية الإطار كله مع هامش سابق.** يبدأ المشهد قبل أول إطار مأخوذ تتجاوز درجته العتبة، والدرجات تتذبذب من إطار
إلى آخر. لذلك تحوّل بوابة Naqi كل إشارة إلى فترة مغطاة تبدأ قبل الإطار بنصف ثانية وتنتهي بعده بثانية ونصف
([NsfwGate.kt](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/core/src/main/kotlin/com/haithamassoli/naqi/analysis/NsfwGate.kt)).
الهامش السابق سهل حين يُعالَج الملف قبل مشاهدته. أما في التشغيل المباشر فلا يتحقق إلا إذا أُخّر العرض بمقدار
الهامش على الأقل، وإلا ظهرت الإطارات الأولى من المشهد قبل أن يراها المصنف. إطالة الهامش السابق أو اللاحق تخفض
معدل المشاهد الفائتة وترفع معدل التغطية الخاطئة؛ فاضبط الاثنين عبر إعداد التشدد، لا لكل نموذج على حدة.

**أدوات المناطق تأتي بعد كشف الأشخاص.** يعمل كاشف المناطق أو محلل الملابس أفضل على صورة شخص مقصوصة من فئة
[تقطيع الأشخاص](../05-person-segmentation/README.ar.md)، يثبّتها [التتبع](../06-tracking/README.ar.md). يمكن
لمخرجاته أن تغطي منطقة واحدة، أو أن ترفع درجة المشهد (مثلًا: «وُجد بطن مكشوف، فغطِّ الإطار عند هذا التشدد»).
ومقطّع Selfie Multiclass من MediaPipe (في الفئة 05) يفصل جلد الجسم عن الملابس أيضًا، وهو أرخص إشارة للجلد على
الهاتف، لكنه يصلح للقطات القريبة فقط.

## الاختيارات السريعة

توصيتنا الحالية لكل جهاز. الاختيار المعلَّم بـ«مرشّح» تقدير مدروس إلى أن نختبره بأنفسنا.

<!-- BEGIN GENERATED: picks -->
| الجهاز | المقترح |
|---|---|
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> الهاتف | [GantMan nsfw_model MobileNetV2 1.4-224](#gantman-mobilenetv2) |
| <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> المتصفح | [GantMan nsfw_model MobileNetV2 1.4-224](#gantman-mobilenetv2), [NSFWJS](#nsfwjs) |
| <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> معالج الحاسوب | [GantMan nsfw_model MobileNetV2 1.4-224](#gantman-mobilenetv2) |
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> بطاقة رسوميات / Apple silicon | [Freepik nsfw_image_detector (EVA02-B)](#freepik-nsfw-eva02) |
| <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> خادم | [Freepik nsfw_image_detector (EVA02-B)](#freepik-nsfw-eva02), [ShieldGemma 2 (4B)](#shieldgemma-2) |
<!-- END GENERATED: picks -->

## حسب أخف جهاز يعمل عليه النموذج جيدًا

<!-- BEGIN GENERATED: by-tier -->
- <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> **الهاتف**: [GantMan nsfw_model MobileNetV2 1.4-224](#gantman-mobilenetv2), [NudeNet v3 detector (320n)](#nudenet-v3), [Android ContentSafetyManager (SafetyCore)](#android-content-safety) <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد">, [Apple Foundation Models image input (modesty check)](#apple-foundation-models-modesty) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [Apple SensitiveContentAnalysis](#apple-sensitive-content-analysis) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [Apple Vision image classifier (ClassifyImageRequest)](#apple-vision-classify-image) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [ML Kit GenAI Prompt API as a modesty check (Gemini Nano)](#mlkit-genai-prompt-nsfw) <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد">, [ML Kit Image Labeling (base model)](#mlkit-image-labeling) <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"><img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [MobileNetV4-Conv-S NSFW (taufiqdp)](#mobilenetv4-s-nsfw)
- <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> **المتصفح**: [Chrome Prompt API as a modesty check (Gemini Nano)](#chrome-prompt-api-nsfw) <img src="../../site/icons/compass.svg" width="16" height="16" alt="مدمج في المتصفح" title="مدمج في المتصفح">, [Lucid nsfw-4class](#lucid-nsfw-4class), [NSFWJS](#nsfwjs), [SegFormer-B0 clothes (mattmdjaga)](#segformer-b0-clothes)
- <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> **معالج الحاسوب**: [OwenElliott image-safety-classifier (SwiftFormer xs/s/m/l)](#owenelliott-image-safety-classifier), [Bumble Private Detector](#bumble-private-detector), [EraX-NSFW / EraX-Anti-NSFW (YOLO11 n/s/m)](#erax-nsfw), [face-parsing.PyTorch (BiSeNet, CelebAMask-HQ)](#face-parsing-bisenet), [Falconsai nsfw_image_detection (ViT-B/16)](#falconsai-nsfw-vit), [GantMan nsfw_model InceptionV3](#gantman-inceptionv3), [Marqo nsfw-image-detection-384 (ViT-Tiny)](#marqo-nsfw-384), [NudeNet v2 classifier and detector (legacy)](#nudenet-v2), [OpenNSFW2](#opennsfw2), [viddexa nsfw-detection-2 (nano / mini)](#viddexa-nsfw-detection-2), [Windows AI Image Description (ImageDescriptionGenerator)](#windows-image-description) <img src="../../site/icons/windows.svg" width="16" height="16" alt="ويندوز" title="ويندوز">, [Yahoo open_nsfw](#yahoo-open-nsfw), [YOLO26s NSFW body-region detector (Pakaho-q1)](#pakaho-yolo26s-nsfw)
- <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> **بطاقة رسوميات / Apple silicon**: [NudeNet v3 detector (640m)](#nudenet-v3-640m), [AdamCodd vit-base-nsfw-detector](#adamcodd-vit-nsfw), [Freepik nsfw_image_detector (EVA02-B)](#freepik-nsfw-eva02), [giacomoarienti nsfw-classifier (ViT-B/16)](#giacomoarienti-nsfw-classifier), [LAION CLIP-based NSFW Detector](#laion-clip-nsfw), [LlavaGuard v1.2 0.5B-OV](#llavaguard-0-5b), [SCHP (Self-Correction Human Parsing)](#schp), [SegFormer-B2 clothes (mattmdjaga)](#segformer-b2-clothes), [siglip2-x256-explicit-content](#siglip2-explicit-content), [TostAI nsfw-image-detection-large (FocalNet)](#tostai-nsfw-large)
- <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> **خادم**: [LlavaGuard v1.2 7B-OV](#llavaguard-7b), [Sapiens2 body-part segmentation (0.4B–5B)](#sapiens2-seg), [ShieldGemma 2 (4B)](#shieldgemma-2), [VisionGuardrail 4B / 9B](#visionguardrail-4b)
<!-- END GENERATED: by-tier -->

## المقارنة

<!-- BEGIN GENERATED: table -->
| النموذج | النوع | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> | <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> | <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> | <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> | <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> | الحجم | أبرز نتيجة | الترخيص | الحالة |
|---|---|---|---|---|---|---|---|---|---|---|
| [GantMan nsfw_model MobileNetV2 1.4-224](#gantman-mobilenetv2) | مصنفات للصورة كاملة | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 5.1 MB | accuracy (self-reported) ~91.5 % (author's data; via Naqi) | MIT | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا |
| [NudeNet v3 detector (320n)](#nudenet-v3) | كواشف للمناطق | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 12.2 MB | accuracy 68.0 % (UnsafeBench, independent; via Naqi) | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس |
| [Android ContentSafetyManager (SafetyCore)](#android-content-safety) <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> | مصنفات للصورة كاملة | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | — | Android platform API / Proprietary (provider app, e.g. SafetyCore) <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Apple Foundation Models image input (modesty check)](#apple-foundation-models-modesty) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> | نماذج أمان بالرؤية واللغة | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | — | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Apple SensitiveContentAnalysis](#apple-sensitive-content-analysis) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> | مصنفات للصورة كاملة | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | — | — | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Apple Vision image classifier (ClassifyImageRequest)](#apple-vision-classify-image) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> | مصنفات للصورة كاملة | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | labels 1,303; includes swimsuit, sunbathing, bellydance, leotard, dancing, nightclub, shower, bath, wedding_dress; no bikini, lingerie, cleavage or kiss label (supportedIdentifiers, revision 2 (iOS 27 SDK)) | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [ML Kit GenAI Prompt API as a modesty check (Gemini Nano)](#mlkit-genai-prompt-nsfw) <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> | نماذج أمان بالرؤية واللغة | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | — | ML Kit GenAI terms / Proprietary (Gemini Nano, not downloadable) <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [ML Kit Image Labeling (base model)](#mlkit-image-labeling) <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"><img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> | مصنفات للصورة كاملة | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0.2 MB | — | ML Kit terms <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [MobileNetV4-Conv-S NSFW (taufiqdp)](#mobilenetv4-s-nsfw) | مصنفات للصورة كاملة | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 2.5M · 10 MB | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Chrome Prompt API as a modesty check (Gemini Nano)](#chrome-prompt-api-nsfw) <img src="../../site/icons/compass.svg" width="16" height="16" alt="مدمج في المتصفح" title="مدمج في المتصفح"> | نماذج أمان بالرؤية واللغة | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | — | Browser API (W3C WebML CG draft) / Proprietary (Gemini Nano, not downloadable) <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Lucid nsfw-4class](#lucid-nsfw-4class) | مصنفات للصورة كاملة | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 5.6M · 22.5 MB | macro F1 (held-out val) 0.825 (suggestive class 0.731) (author's held-out split) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [NSFWJS](#nsfwjs) | مصنفات للصورة كاملة | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | 3.5 MB | accuracy (author's data) ~90 % (small), ~93 % (mid) (Infinite Red / GantMan test data) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [SegFormer-B0 clothes (mattmdjaga)](#segformer-b0-clothes) | تحليل الملابس وأجزاء الجسم | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 4.4 MB | — | Apache-2.0 / MIT (card) <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [OwenElliott image-safety-classifier (SwiftFormer xs/s/m/l)](#owenelliott-image-safety-classifier) | مصنفات للصورة كاملة | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 3.5M · 13.1 MB | accuracy (self-reported, 3 classes) 97.76 % (xs) to 98.20 % (l) (author's own ~320k-image set) | MIT | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس |
| [Bumble Private Detector](#bumble-private-detector) | مصنفات للصورة كاملة | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [EraX-NSFW / EraX-Anti-NSFW (YOLO11 n/s/m)](#erax-nsfw) | كواشف للمناطق | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 5.5 MB | — | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [face-parsing.PyTorch (BiSeNet, CelebAMask-HQ)](#face-parsing-bisenet) | تحليل الملابس وأجزاء الجسم | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | MIT / unclear <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Falconsai nsfw_image_detection (ViT-B/16)](#falconsai-nsfw-vit) | مصنفات للصورة كاملة | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 86M · 87 MB | accuracy 59.0 % (UnsafeBench, independent; via Naqi) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [GantMan nsfw_model InceptionV3](#gantman-inceptionv3) | مصنفات للصورة كاملة | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | accuracy (author's own data) 93 % (GantMan test data) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Marqo nsfw-image-detection-384 (ViT-Tiny)](#marqo-nsfw-384) | مصنفات للصورة كاملة | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 5.6M · 22.4 MB | accuracy (self-reported) 98.56 % (Marqo's own 20k test set) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [NudeNet v2 classifier and detector (legacy)](#nudenet-v2) | كواشف للمناطق | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 83 MB | — | AGPL-3.0 / unclear <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [OpenNSFW2](#opennsfw2) | مصنفات للصورة كاملة | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | MIT / BSD-2-Clause | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [viddexa nsfw-detection-2 (nano / mini)](#viddexa-nsfw-detection-2) | مصنفات للصورة كاملة | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 4M · 16.3 MB | F1 macro, 5 classes (nano) 93.0 % (sexy class 85.2 %) (LSPD test) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Windows AI Image Description (ImageDescriptionGenerator)](#windows-image-description) <img src="../../site/icons/windows.svg" width="16" height="16" alt="ويندوز" title="ويندوز"> | نماذج أمان بالرؤية واللغة | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | — | Windows App SDK / Windows OS component <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Yahoo open_nsfw](#yahoo-open-nsfw) | مصنفات للصورة كاملة | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 23.8 MB | — | BSD-2-Clause | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [YOLO26s NSFW body-region detector (Pakaho-q1)](#pakaho-yolo26s-nsfw) | كواشف للمناطق | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 9.47M · 38.2 MB | mAP@50 (19 classes) 0.899 (BELLY_EXPOSED AP50 0.99, ARMPITS_EXPOSED 0.95) (author's 411-image held-out test set) | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [NudeNet v3 detector (640m)](#nudenet-v3-640m) | كواشف للمناطق | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 103.5 MB | BELLY_EXPOSED detections 9 (320n: 0) (Naqi 53 s test Short with an exposed-abdomen shot, threshold 0.2) | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس |
| [AdamCodd vit-base-nsfw-detector](#adamcodd-vit-nsfw) | مصنفات للصورة كاملة | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 86M · 88.5 MB | accuracy 69.0 % (UnsafeBench, independent; via Naqi) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Freepik nsfw_image_detector (EVA02-B)](#freepik-nsfw-eva02) | مصنفات للصورة كاملة | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 86M · 172.7 MB | accuracy on "low" severity NSFW 98.3 % (Falconsai 31.3 %, AdamCodd 89.7 %) (Freepik's benchmark) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [giacomoarienti nsfw-classifier (ViT-B/16)](#giacomoarienti-nsfw-classifier) | مصنفات للصورة كاملة | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 86M · 343 MB | accuracy (self-reported) 92.0 % (author's eval split) | CC-BY-NC-ND-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [LAION CLIP-based NSFW Detector](#laion-clip-nsfw) | مصنفات للصورة كاملة | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 1.1 MB | — | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [LlavaGuard v1.2 0.5B-OV](#llavaguard-0-5b) | نماذج أمان بالرؤية واللغة | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 500M · 1787 MB | — | unclear <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [SCHP (Self-Correction Human Parsing)](#schp) | تحليل الملابس وأجزاء الجسم | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | mIoU 59.36 (LIP val) | MIT / unclear <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [SegFormer-B2 clothes (mattmdjaga)](#segformer-b2-clothes) | تحليل الملابس وأجزاء الجسم | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 110 MB | mIoU 0.69 (mean accuracy 0.80) (ATR eval split) | Apache-2.0 / NVIDIA SegFormer licence (non-commercial) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [siglip2-x256-explicit-content](#siglip2-explicit-content) | مصنفات للصورة كاملة | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 93M · 372 MB | F1, "Enticing or Sensual" class 0.928 (accuracy 91.4 % over 5 classes) (author's 26k-image test split) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [TostAI nsfw-image-detection-large (FocalNet)](#tostai-nsfw-large) | مصنفات للصورة كاملة | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 348.6 MB | — | CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [LlavaGuard v1.2 7B-OV](#llavaguard-7b) | نماذج أمان بالرؤية واللغة | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 7000M · 16000 MB | — | unclear <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Sapiens2 body-part segmentation (0.4B–5B)](#sapiens2-seg) | تحليل الملابس وأجزاء الجسم | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 398M · 1626 MB | — | Sapiens2 License <img src="../../site/icons/file-text.svg" width="16" height="16" alt="شروط خاصة" title="شروط خاصة"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [ShieldGemma 2 (4B)](#shieldgemma-2) | نماذج أمان بالرؤية واللغة | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 4000M · 8600 MB | optimal F1, sexually explicit 88.6 (Gemma 3 4B: 82.5) (Google's internal benchmark) | Gemma Terms of Use <img src="../../site/icons/file-text.svg" width="16" height="16" alt="شروط خاصة" title="شروط خاصة"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [VisionGuardrail 4B / 9B](#visionguardrail-4b) | نماذج أمان بالرؤية واللغة | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 4000M · 9079 MB | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |

<sub>مولَّد من `data/models/` بواسطة `scripts/build.py`. <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> <img src="../../site/icons/compass.svg" width="16" height="16" alt="مدمج في المتصفح" title="مدمج في المتصفح"> <img src="../../site/icons/windows.svg" width="16" height="16" alt="ويندوز" title="ويندوز"> مدمج في Apple / أندرويد / المتصفح / ويندوز. <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> عملي · <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> يعمل مع قيود · <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> غير عملي · <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> غير معروف. الترخيص: <img src="../../site/icons/file-text.svg" width="16" height="16" alt="شروط خاصة" title="شروط خاصة"> شروط خاصة · <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> حقوق متروكة (copyleft) · <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> غير تجاري · <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> غير واضح · <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> مغلق.</sub>
<!-- END GENERATED: table -->

الأرقام مأخوذة من الورقة البحثية لكل نموذج أو بطاقته أو من مشاريعنا الشقيقة، على مجموعات بيانات وأجهزة مختلفة،
فقارن داخل المصدر الواحد لا بين الصفوف. مقارنتنا الموحّدة مخطط لها: انظر [قائمة الاختبار](../../docs/test-queue.ar.md).

## كيف تختار

**ابدأ بمصنف مشاهد فيه فئة خفيفة، واجعل التشدد في عتباته.** يغيّر Naqi عتبات GantMan لكل فئة تدريجيًا مع
تحريك المستخدم مؤشر التشدد من 0 إلى 100: عتبة `porn` تنزل من 0.75 إلى 0.10، وعتبة `sexy` من 0.90 إلى 0.10،
فكلما زاد التشدد قلّت درجة `sexy` اللازمة لتغطية الإطار
([NsfwGate.kt](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/core/src/main/kotlin/com/haithamassoli/naqi/analysis/NsfwGate.kt)).
ومع Freepik الفكرة أبسط: غطِّ عند `medium` فما فوق افتراضيًا، وعند `low` فما فوق للمستخدم الأشد.

**حسب الجهاز**

| الجهاز | الاختيار | السبب |
|---|---|---|
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> الهاتف | **GantMan MobileNetV2 INT8** | الخيار الوحيد المستخدم فعليًا والمقاس على هاتف: 5.1 ميغابايت، ونحو 6 ملي ثانية للإطار في الأداء المستمر على Galaxy S23 (XNNPACK، 4 خيوط). وعلى أجهزة Apple يشغّل Naqi نسخة fp32 عبر Core ML بدلًا منها (0.67 ملي ثانية على Mac M3). مرشحون لاستبداله بعد القياس: MobileNetV4-S NSFW (أرخص بنحو 4 مرات، بلا دقة منشورة)، وviddexa nano (له F1 منشور لفئة `sexy`)، وOwenElliott xs/s على iPhone عبر Core ML. |
| <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> المتصفح | **GantMan MobileNetV2 INT8** أو **NSFWJS** | يشغّل تطبيق Naqi للويب ملف ONNX نفسه بدقة INT8 في onnxruntime-web (WASM). وتغلّف NSFWJS عائلة النماذج نفسها بواجهة JavaScript تدعم WebGPU وWebGL. ولنظرة ثانية أشد على الإطارات القريبة من العتبة، فإن AdamCodd بدقة INT8 (88.5 ميغابايت، عبر transformers.js) هو الخيار المتشدد عمدًا. |
| <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> معالج الحاسوب | **GantMan MobileNetV2 INT8** | سريع بما يكفي للفيديو المباشر. ولمعالجة الملفات مسبقًا أضف مرحلة ثانية (Marqo ViT-Tiny أو AdamCodd) على الإطارات التي يتردد فيها GantMan. |
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> بطاقة رسوميات / Apple silicon | **Freepik EVA02** (مرشّح) | مستوياته الأربعة تناسب مؤشر التشدد، ونتائجه المنشورة على المحتوى الخفيف أفضل من أي نموذج مفتوح آخر. استخدمه للفحص المسبق ومعلّمًا لنموذج أصغر. |
| <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> خادم | **Freepik EVA02** و**ShieldGemma 2** (مرشّحان) | Freepik على كل إطار مأخوذ، وShieldGemma 2 (أو LlavaGuard) حَكَمًا على الإطارات المفتاحية أو المقاطع المُعلَّمة، مع سياسة مكتوبة تصف ما يجب تغطيته. |

**حسب المهمة**

- **المباشر** (فيديو يُعرض، أو الشاشة، أو مكالمة): مصنف صغير واحد بدقة 224 بكسل، بنحو 5 إطارات في الثانية، مع تنعيم
  وتغطية للإطار كله. لا تصغّر المدخل طلبًا للسرعة: في اختبار Naqi وافقت نتيجة 192 بكسل نتيجة 224 بكسل في 71.7٪
  من الإطارات فقط، مقابل 91.1٪ لنسخة INT8 بدقة 224. وكواشف المناطق أقل ثباتًا من أن تكون خط الدفاع الوحيد في الفيديو المباشر.
- **المعالجة المسبقة** (تنظيف ملف قبل مشاهدته): المصنف نفسه مع هامش سابق، ومرحلة ثانية على الإطارات غير المؤكدة، وكاشف
  مناطق أو محلل ملابس على صور الأشخاص إن شئت. ويمكن لحَكَم VLM أن يراجع المقاطع القليلة التي يبقى فيها الشك.

**كواشف المناطق.** لدى NudeNet v3 أنفع التسميات لفحص مناطق العورة (البطن والإبطان والقدمان وغيرها، كلٌّ منها
مكشوف أو مغطى)، لكننا لا نوصي به خيارًا افتراضيًا. فقد أزاله Naqi من تطبيق أندرويد: يذكر ملف `NOTICE` أن التزامات
ترخيص AGPL منعت شحنه، وأن مهمته الوحيدة هناك، وهي التصويت على جنس كل وجه، أُلغيت بعد أن أعطى `FACE_FEMALE` درجات
عالية لصور رجال أيضًا. وتسجّل خطة القياس في Naqi كذلك أن المركز الكندي لحماية الطفل (C3P) أعلن في 2025-10-22 أن
مجموعة صور NudeNet احتوت على نحو 680 صورة معروفة أو مشتبهًا بها من مواد الاعتداء الجنسي على الأطفال
([NOTICE](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/NOTICE)،
[model-benchmark-plan.md](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/model-benchmark-plan.md)).
وكل كاشف مفتوح للمناطق المكشوفة وجدناه (NudeNet وEraX ونموذج Pakaho YOLO26s) مضبوط بأدوات Ultralytics، فترخيصه
AGPL. إن احتجت المناطق اليوم فنموذج Pakaho هو ما يُقارَن بـ NudeNet؛ وإلا فمحلل الملابس لبنة أنظف من حيث الترخيص.

**سدّ فجوة الاحتشام.** طريق عملي إلى مصنف الاحتشام المفقود:

1. اكتب السياسة أولًا. مجموعة الاختبار المخططة في Naqi لها ثلاث درجات: *يجب تغطيته* (الصريح)، و*يُغطّى حسب التشدد*
   (ملابس السباحة، والملابس الداخلية، واللباس الكاشف)، و*يجب ألا يُغطّى* (الرياضة، والباليه، والرضّع، والفن،
   والتماثيل، والجراحة، والرسوم المتحركة، والحجاب والعباءة)، مبنية من فئات Open Images ومن UnsafeBench، دون
   بيانات NudeNet ودون صور LAION الأصلية.
2. وسِّم الإطارات مبدئيًا بنماذج معلّمة: Freepik، وحَكَم VLM (VisionGuardrail أو LlavaGuard أو ShieldGemma 2)
   يُعطى السياسة المكتوبة، ومحلل ملابس (SegFormer للملابس أو Sapiens2) لنسبة الجلد الظاهر.
3. اجعل بشرًا يراجعون التسميات، ثم قطّر المعرفة إلى نموذج صغير بحجم الهاتف (MobileNetV4 أو ما يشبهه)، وقِس ثواني
   المشاهد الفائتة والتغطية الخاطئة مقارنةً بـ GantMan.

## حدود معروفة

- **الدقة المعلنة لا تصمد أمام الاختبارات المستقلة.** تعلن بطاقات النماذج نحو 98٪. وعلى UnsafeBench
  (CCS 2025)، كما جمعه Naqi، سجّل Falconsai نسبة 59.0٪ وNudeNet نسبة 68.0٪ وAdamCodd نسبة 69.0٪. اعتبر كل
  «أبرز نتيجة» في الجدول أعلاه ادعاءً من المؤلف على بياناته.
- **المحتوى الخفيف هو موضع الفشل والاختلاف.** وهو نفسه أكثر ما يهم أداة تنقية تراعي الاحتشام. في مقارنة Freepik لم يلتقط
  Falconsai إلا 31٪ من صور مستوى «low». وتوقّع أن تقيّم النماذج المختلفة ملابس السباحة والرياضة والرقص واللباس
  الضيق تقييمات متباعدة جدًا.
- **لا يعرف أي نموذج أحكام العورة.** ما يجب ستره يختلف بين الرجل والمرأة، والمصنفات لا تميّز الجنس: إنها تقيّم
  المشهد لا الشخص. والكاشف المفتوح الوحيد ذو التسميات المفرّقة بين الجنسين غير موثوق في ذلك (أعطى `FACE_FEMALE`
  في NudeNet درجة 0.65 فأكثر لصور رجال في اختبار Naqi).
- **التغطية الخاطئة نادرًا ما تُقاس.** لم يُقس معدل التغطية الخاطئة لنموذج GantMan قط، ومجموعات اختبار Naqi
  للشواطئ والصالات الرياضية والملابس الداخلية والرسوم المتحركة ما زالت معلّقة. والأمثلة السلبية الصعبة التي يخطط
  Naqi لاختبارها هي الرياضة والباليه والرضّع والفن والتماثيل والجراحة والرسوم المتحركة والنساء بالحجاب أو العباءة.
- **كواشف المناطق تخطئ في الاتجاهين.** في اختبار Naqi على Apple ترك NudeNet 320n لقطة بطن مكشوف دون تغطية، ولم
  يجد بطنًا مكشوفًا في المقطع كله (بينما وجد 640m تسع حالات)، وأبلغ عن صدر مكشوف على كاميرا ويد. والأشخاص الصغار في
  اللقطات الواسعة أصعب الحالات.
- **محللات الملابس دُرّبت على صور الأزياء.** تتوقع شخصًا واحدًا واقفًا، وتسمّي الذراعين والساقين دون أن تحكم هل
  يسترها الكمّ جيدًا، وقد تسمّي الحجاب شعرًا أو قبعة.
- **الرسوم المتحركة والأنمي** تحتاج نماذج فيها فئات للرسوم (GantMan وviddexa وsiglip2-explicit). والنماذج الثنائية
  المدرّبة على الصور الفوتوغرافية وحدها تخطئ فيها في الاتجاهين.
- **درجات الإطارات تتذبذب.** دون تنعيم وهامش سابق تومض التغطية وتتسرب الإطارات الأولى من المشهد. والموازنة بين
  ثواني المشاهد الفائتة وثواني التغطية الخاطئة يجب أن تُضبط على فيديوهات حقيقية.
- **بيانات التدريب.** دُرّب معظم النماذج على صور ويب مجمّعة آليًا وغير منشورة. ومجموعة بيانات NudeNet هي موضوع
  ما أعلنه C3P أعلاه. وعدة نماذج شائعة غير تجارية الترخيص (TostAI وgiacomoarienti وSegFormer-B2 للملابس)، وكل كواشف
  المناطق المكشوفة بترخيص AGPL.
- **حكّام VLM بطيئة ولم تُختبر على سياسات الاحتشام.** هي أبطأ بكثير من المصنفات لكل صورة حتى على بطاقة رسوميات،
  ولا نعرف أحدًا قاس مدى التزامها بسياسة احتشام مكتوبة.

## تفاصيل النماذج

<!-- BEGIN GENERATED: details -->
<a id="gantman-mobilenetv2"></a>

### GantMan nsfw_model MobileNetV2 1.4-224

مصنفات للصورة كاملة · GantMan (Gant Laborde) · 2020 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا

مصنف للإطار كاملًا بخمس فئات (رسوم، رسوم إباحية، محايد، إباحي، مثير) يستخدمه Naqi على كل المنصات بوابةً للمشاهد. وجود فئة «sexy» المستقلة يجعله من النماذج الصغيرة القليلة التي يمكن ضبطها نحو عتبة احتشام أشد؛ اختره للاستخدام المباشر أو على الجهاز.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 5.1 MB (Naqi's static INT8 ONNX (per-channel QDQ). The fp32 ONNX is 17.3 MB; the upstream release zip is about 100 MB.) |
| المدخلات | 224x224 RGB, 0-1 scaling, no mean/std |
| الصيغ | keras, tensorflow, tfjs, onnx, coreml |
| الترخيص | MIT — LICENSE.md is MIT with a preamble about third-party material, so GitHub shows NOASSERTION. Naqi's NOTICE still lists it as unresolved; Naqi's benchmark plan reads LICENSE.md as MIT. Trained on 60+ GB of web images gathered with nsfw_data_scraper; the data is not distributed. |
| روابط | [code](https://github.com/GantMan/nsfw_model) · [weights](https://github.com/GantMan/nsfw_model/releases/tag/1.2.0) |

**نتائج منشورة**

- accuracy (self-reported) ~91.5 % (author's data; via Naqi) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/model-benchmark-plan.md)
- INT8 recall of the fp32 covered timeline 99.2 % (643 s video, Galaxy S23 (INT8 covers 16.2 s more than fp32)) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/app/src/main/java/com/haithamassoli/naqi/ml/Models.kt)
- INT8 vs fp32 top-class agreement 96.1 % (360 real video frames) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/app/src/main/java/com/haithamassoli/naqi/ml/Models.kt)

**السرعة**

- Galaxy S23, ONNX Runtime XNNPACK 4 threads, INT8 (p50 sustained): 6.0 ms/frame · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/baseline-2026-10.md)
- Galaxy S23, in app, INT8: 7.5 ms/frame (+3.2 ms pre/post) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/model-benchmark-plan.md)
- M3 Mac, Core ML NeuralNetwork, fp32 batch 1: 0.67 ms/frame · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/apple-port/spec-inference-apple.md)
- M3 Mac, ONNX Runtime CPU 4 threads, INT8: 2.3 ms/frame · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/apple-port/spec-inference-apple.md)

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مستخدم فعليًا), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مستخدم فعليًا), [Naqi (web)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مستخدم فعليًا), [Naqi (Windows)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مستخدم فعليًا), [Naqi (server)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مستخدم فعليًا)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لم يُقس معدل التغطية الخاطئة فيه قط، ومجموعات اختبار Naqi للشواطئ والصالات الرياضية والملابس الداخلية والرسوم ما زالت معلّقة. نموذج قديم (2020) دُرّب على صور ويب مجمّعة آليًا؛ تصغير المدخل إلى 192 بكسل أو أقل يفقده كثيرًا من دقته، وصيغة fp16 على XNNPACK تفشل في أندرويد.

<a id="nudenet-v3"></a>

### NudeNet v3 detector (320n)

كواشف للمناطق · notAI-tech · 2024 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس

كاشف YOLOv8 صغير يحدد 18 منطقة من الجسم، كلٌّ منها مكشوفة (EXPOSED) أو مغطاة (COVERED): الصدر والأرداف والبطن والإبطان والقدمان والعورة المغلظة، إضافة إلى وجوه النساء والرجال. هو أقرب نموذج مفتوح لفحص مناطق العورة؛ اختره للبحث والمقارنة مع مراعاة ترخيصه وتاريخ بياناته.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 12.2 MB (ONNX; the .pt is 6.2 MB) |
| المدخلات | 320x320, letterboxed |
| الصيغ | onnx, pytorch, coreml |
| الترخيص | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — Ultralytics YOLOv8n fine-tune, so the weights are AGPL whatever a mirror says (deepghs/nudenet_onnx is tagged Apache-2.0). Naqi's benchmark plan records that C3P reported on 2025-10-22 that the NudeNet image dataset contained about 680 known or suspected child sexual abuse images, and treats NudeNet's training data as tainted. |
| روابط | [code](https://github.com/notAI-tech/NudeNet) · [weights](https://github.com/notAI-tech/NudeNet/releases/tag/v3.4-weights) · [onnx](https://huggingface.co/deepghs/nudenet_onnx) |

**نتائج منشورة**

- accuracy 68.0 % (UnsafeBench, independent; via Naqi) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/video-performance-plan-v2.md)
- BELLY_EXPOSED detections 0 (640m: 9) (Naqi 53 s test Short with an exposed-abdomen shot, threshold 0.2) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)

**السرعة**

- M3 Mac, Core ML FP16 (all compute units): 0.71 ms/frame median · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)
- M3 Mac, ONNX Runtime CPU 1 thread: 26.3 ms/frame median · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)
- Galaxy S23, ONNX Runtime XNNPACK (first smoke run): 76 ms · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/m0-spikes.md)

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مرفوض), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مُقاس)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: أزاله Naqi من تطبيق أندرويد. يذكر ملف NOTICE في Naqi أن التزامات ترخيص AGPL منعت شحنه، وأن مهمته الوحيدة هناك، وهي التصويت على جنس كل وجه، أُلغيت (إذ أعطى FACE_FEMALE درجة 0.65 فأكثر لصور رجال أيضًا، حسب m0-spikes.md). وتذكر خطة القياس في Naqi بشكل منفصل ما أعلنه C3P عن مجموعة بيانات NudeNet (انظر ملاحظة الترخيص). في اختبار Naqi على Apple فات نموذج 320 لقطة بطن مكشوف، وأبلغ عن صدر مكشوف على كاميرا ويد.

<a id="android-content-safety"></a>

### Android ContentSafetyManager (SafetyCore)

مصنفات للصورة كاملة · Google · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نظير SensitiveContentAnalysis من Apple على أندرويد: الدالة requestContentClassification() تطلب من مزوّد أمان المحتوى في النظام (SafetyCore، المحرك وراء تحذيرات العري في Google Messages) تقييم الوسائط بأنها مسموحة أو تستحق تحذيرًا أو محجوبة، على الجهاز نفسه. اختره إشارة إضافية اختيارية على إصدارات أندرويد الحديثة فقط.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (Nothing to ship) |
| مدمج | <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> أندرويد — داخل نظام التشغيل; Android 17 QPR2 (API 37.2) and a content-safety provider such as Android System SafetyCore |
| المدخلات | A ClassifiableContent (MIME type plus Uri or file descriptor) |
| الصيغ | api |
| الترخيص | Android platform API / Proprietary (provider app, e.g. SafetyCore) <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Part of the Android SDK; classification is done by whichever app holds the content-safety role. |
| روابط | [docs](https://developer.android.com/reference/android/app/contentsafety/ContentSafetyManager) · [web](https://support.google.com/product-documentation/answer/16001929) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يعيد TYPE_UNCLASSIFIED ما لم يفعّل المستخدم ميزة أمان المحتوى (تحقق عبر isContentSafetyEnabled())، والحكم يتبع إعدادات المستخدم لا إعداداتك. متاح فقط من أندرويد 17 QPR2 (صدر لهواتف Pixel في نوفمبر 2026) فما بعد، فلا تكاد توجد أجهزة تدعمه بعد. ولا توثّق Google ما يكشفه ولا أنواع الوسائط التي يقبلها؛ وهو في تطبيق الرسائل تحذير من العري، فلا تتوقع منه شيئًا في المشاهد غير المحتشمة مع وجود لباس. حكم واحد لكل عنصر، بلا مناطق ولا درجات، ولا دقة منشورة.

<a id="apple-foundation-models-modesty"></a>

### Apple Foundation Models image input (modesty check)

نماذج أمان بالرؤية واللغة · Apple · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج اللغة في Apple Intelligence، ويقبل الصور منذ iOS 27 وmacOS 27. اطرح عليه سؤالًا ثابتًا عن الاحتشام، وألزمه بإجابة نعم/لا عبر @Generable. لا يحتاج التطبيق إلى تنزيل أي شيء، وإذا حجبت ضوابط الأمان المدمجة صورةً للبالغين فهذا الرفض نفسه إشارة مفيدة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (Built into the OS. The system downloads the on-device model with Apple Intelligence: AFM 3 Core (3B) or, on newer devices, AFM 3 Core Advanced (20B sparse). The app ships nothing.) |
| مدمج | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> Apple (iOS وiPadOS وmacOS) — داخل نظام التشغيل; iOS 27+, iPadOS 27+, macOS 27+; Apple Intelligence device (iPhone 15 Pro or later, iPad or Mac with M1 or later) |
| المدخلات | CGImage, CIImage, CVPixelBuffer or image URL as an Attachment plus a text prompt; the framework rescales the image |
| الصيغ | api |
| الترخيص | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Use is bound by Apple's acceptable-use requirements for the Foundation Models framework. |
| روابط | [docs](https://developer.apple.com/documentation/foundationmodels/analyzing-images-with-multimodal-prompting) · [web](https://developer.apple.com/documentation/foundationmodels/improving-the-safety-of-generative-model-output) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يعمل على أجهزة Apple Intelligence وحدها، وبعد أن ينزّل النظام النموذج، ويتوقف توفره على اللغة والمنطقة والمساحة الفارغة؛ أما أجهزة iPhone الأقدم وأجهزة Mac بمعالجات Intel فلا تحصل عليه. لا تنشر Apple دقة ولا زمن معالجة للصور، فتوقّع استدعاء نموذج لغة لكل صورة، وهو أبطأ بكثير من المصنِّف، فخذ عيّنات من الإطارات. قد تطلق ضوابط الأمان، المصممة لحجب «المواد الخاصة بالبالغين»، خطأ guardrailViolation أو refusal بدل الإجابة؛ ووضع permissiveContentTransformations لا يسري على مخرجات @Generable، فسجّل حالات الرفض إشارةً. هذه الضوابط لم تُضبط على معايير اللباس المحتشم، والنموذج يتغير مع كل تحديث للنظام، فأعد اختبار أسئلتك بعد كل تحديث.

<a id="apple-sensitive-content-analysis"></a>

### Apple SensitiveContentAnalysis

مصنفات للصورة كاملة · Apple · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

فحص العري المدمج في أجهزة Apple، يمكن استدعاؤه مجانًا من تطبيق iOS أو macOS. اختره إشارة إضافية اختيارية على أجهزة Apple فقط.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | — |
| مدمج | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> Apple (iOS وiPadOS وmacOS) — داخل نظام التشغيل; iOS 17+, macOS 14+; app entitlement and the user's Sensitive Content Warning setting |
| الصيغ | api |
| الترخيص | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Built into iOS and macOS; no model file to ship. |
| روابط | [docs](https://developer.apple.com/documentation/sensitivecontentanalysis) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا يعيد حكمًا إلا إذا فعّل المستخدم ميزة Sensitive Content Warning أو Communication Safety. إجابته نعم/لا للعري فقط، فلا يقول شيئًا عن المشاهد غير المحتشمة مع وجود لباس. يعمل على منصات Apple فقط.

<a id="apple-vision-classify-image"></a>

### Apple Vision image classifier (ClassifyImageRequest)

مصنفات للصورة كاملة · Apple · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مصنّف المشاهد العام في Vision، مدمج في كل أجهزة Apple، وفيه 1,303 فئات. بعضها (swimsuit وsunbathing وbellydance وleotard وnightclub) يدل على إطارات تستحق فحصًا أدق، فيصلح بوابة سياق مجانية قبل نموذج حقيقي لكشف المشاهد غير المحتشمة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (Built into the OS) |
| مدمج | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> Apple (iOS وiPadOS وmacOS) — داخل نظام التشغيل; iOS 13+, macOS 10.15+ |
| المدخلات | any image or pixel buffer; returns a confidence for every label in the taxonomy |
| الصيغ | api |
| الترخيص | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Part of iOS, iPadOS and macOS; nothing to download or redistribute. |
| روابط | [docs](https://developer.apple.com/documentation/vision/classifyimagerequest) · [web](https://developer.apple.com/documentation/vision/classifying-images-for-categorization-and-search) |

**نتائج منشورة**

- labels 1,303; includes swimsuit, sunbathing, bellydance, leotard, dancing, nightclub, shower, bath, wedding_dress; no bikini, lingerie, cleavage or kiss label (supportedIdentifiers, revision 2 (iOS 27 SDK)) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/model-benchmark-plan.md)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: إشارة سياق لا حكم: ليست فيه فئات للعري أو الملابس الداخلية أو التقبيل، ولا يحدد مواضع، فلا يقول من يُغطّى ولا ما يُغطّى. لا تنشر Apple دقة كل فئة. ودرجاته للأشخاص الصغار في اللقطات الواسعة غير معروفة، وقد تتغير قائمة الفئات بين المراجعات. وفيه أيضًا فئات music وmusical_instrument وguitar وconcert، وقد تكون تلميحًا بصريًا ضعيفًا على وجود الموسيقى.

<a id="mlkit-genai-prompt-nsfw"></a>

### ML Kit GenAI Prompt API as a modesty check (Gemini Nano)

نماذج أمان بالرؤية واللغة · Google · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

واجهة Prompt API نفسها لنموذج Gemini Nano على الجهاز، مع معيار احتشام تكتبه أنت (مثل «هل الكتفان أو الفخذان أو البطن مكشوفة؟») ومخطط JSON للإجابة. الطريقة المجانية الوحيدة على أندرويد لطلب تعريف خاص لعدم الاحتشام بدل العري الصريح فقط.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (Gemini Nano is managed by Android AICore and shared by all apps.) |
| مدمج | <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> أندرويد — داخل نظام التشغيل; Android 8+ (API 26) on an AICore device with Gemini Nano (Pixel 9/10/11, Galaxy S25/S26, other recent flagships) |
| المدخلات | Up to 10 images plus a text prompt; about 4,000 tokens of context in total |
| الصيغ | api |
| الترخيص | ML Kit GenAI terms / Proprietary (Gemini Nano, not downloadable) <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — ML Kit GenAI API Additional Terms: 18+ only, no apps likely used by under-18s; you may not try to bypass the built-in safety features. |
| روابط | [docs](https://developers.google.com/ml-kit/genai/prompt/android) · [code](https://github.com/googlesamples/mlkit/tree/master/android/genai) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: تجريبي، وللأجهزة المذكورة فقط، وفي الواجهة فقط (BACKGROUND_USE_BLOCKED)، ومع حصص لكل تطبيق؛ فيناسب الفحص على بضعة إطارات مهمة لا على كل إطار من الفيديو. وقد ترفض طبقة الأمان في Gemini Nano الصور الصريحة أو تحجبها بدل تصنيفها، فاعتبر الرفض أو الخطأ إشارة إلى التغطية. وتختلف الإجابات بين إصدارات Gemini Nano. وتمنع الشروط التطبيقات التي يُرجّح أن يستخدمها من هم دون 18 عامًا. لا دقة منشورة.

<a id="mlkit-image-labeling"></a>

### ML Kit Image Labeling (base model)

مصنفات للصورة كاملة · Google · 2018 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مصنف صور عام ومجاني بأكثر من 400 تسمية. تضم قائمته Swimwear (لباس سباحة) وSkin (بشرة) وShorts وLeggings وBathing وSwimming وPool وBeach وMuscle، فيصلح بوابة أولى رخيصة ترسل الإطارات المشبوهة إلى نموذج حقيقي لكشف المحتوى غير المحتشم.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0.2 MB (Unbundled Play-services variant (play-services-mlkit-image-labeling): about 200 KB in the app. The bundled variant (com.google.mlkit:image-labeling) adds about 5.7 MB.) |
| مدمج | <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> أندرويد · <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> Apple (iOS وiPadOS وmacOS) — خدمات Google Play; Android 6+ (API 23) with Google Play services; iOS bundles the model |
| المدخلات | Any image or video frame |
| الصيغ | api |
| الترخيص | ML Kit terms <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Closed SDK under Google's terms. |
| روابط | [docs](https://developers.google.com/ml-kit/vision/image-labeling) · [web](https://developers.google.com/ml-kit/vision/image-labeling/label-map) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ليس نموذجًا لكشف المحتوى غير المحتشم: لا توجد تسمية Bikini ولا Underwear ولا Brassiere ولا Lingerie ولا Nudity، ولا تسمية Woman أو Man كذلك (فقط Person وBaby وBride وSelfie). وستظهر Swimwear وSkin في مشاهد الشاطئ والرياضة، فاستخدمه لرفع الشك لا لتبرئة إطار. لا دقة منشورة. على أندرويد تنزّل خدمات Play النموذج غير المضمّن عند أول استخدام، والنسخة المضمّنة (5.7 ميغابايت) تتجنب هذا الانتظار.

<a id="mobilenetv4-s-nsfw"></a>

### MobileNetV4-Conv-S NSFW (taufiqdp)

مصنفات للصورة كاملة · taufiqdp · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

عمود فقري حديث من MobileNetV4-Small مضبوط على NSFW، أرخص بنحو 4 مرات من بوابة GantMan. اختره أول مرشح لاستبدال GantMan على الهواتف، بعد قياس دقته.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 2.5M · 10 MB (fp32 ONNX in the repo) |
| المدخلات | 224x224 |
| الصيغ | pytorch, safetensors, onnx |
| الترخيص | Apache-2.0 — Empty model card: training data and classes are undocumented upstream. Naqi's plan reports the same five classes as GantMan. |
| روابط | [weights](https://huggingface.co/taufiqdp/mobilenetv4_conv_small.e2400_r224_in1k_nsfw_classifier) |

**السرعة**

- Mac host CPU, ONNX Runtime INT8: 1.7 ms/frame · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/model-benchmark-plan.md)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لم تُنشر له أي دقة، وبطاقة النموذج فارغة. يذكر Naqi أنه يحتاج إعادة تصدير بـ opset 17 أو أعلى ليُكمَّم INT8 لكل قناة.

<a id="chrome-prompt-api-nsfw"></a>

### Chrome Prompt API as a modesty check (Gemini Nano)

نماذج أمان بالرؤية واللغة · Google · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج Gemini Nano المدمج في Chrome لسطح المكتب، مع معيار احتشام تكتبه أنت ومخطط JSON للإجابة (responseConstraint). مناسب جدًا لإضافة ترشيح: لا نموذج لتضمينه، ويستطيع قراءة الإطارات مباشرة من عناصر <video> في الصفحة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (Nothing to ship; Chrome downloads Gemini Nano once.) |
| مدمج | <img src="../../site/icons/compass.svg" width="16" height="16" alt="مدمج في المتصفح" title="مدمج في المتصفح"> مدمج في المتصفح — داخل المتصفح; Desktop Chrome 148+ on Windows 10/11, macOS 13+, Linux or Chromebook Plus; GPU with >4 GB VRAM or 16 GB RAM and 4 cores; 22 GB free disk |
| المدخلات | Text plus images, including the current frame of a <video> element |
| الصيغ | api |
| الترخيص | Browser API (W3C WebML CG draft) / Proprietary (Gemini Nano, not downloadable) <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — The model is downloaded by Chrome on first use and shared across sites. |
| روابط | [docs](https://developer.chrome.com/docs/ai/prompt-api) · [demo](https://chrome.dev/web-ai-demos/canvas-image-prompt/) · [code](https://github.com/webmachinelearning/prompt-api) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: في Chrome لسطح المكتب فقط، بمتطلبات عتاد عالية وتنزيل أول بعدة غيغابايتات. أبطأ من أن يعمل على كل إطار: استخدمه على عينات من الإطارات أو على إطارات أشارت إليها أداة أخرى. وقد يرفض النموذج بسبب ضبط الأمان الصور الصريحة بدل تصنيفها، فاعتبر الرفض إشارة إلى التغطية. لا دقة منشورة للاحتشام أو العري.

<a id="lucid-nsfw-4class"></a>

### Lucid nsfw-4class

مصنفات للصورة كاملة · darshan12222 (Lucid extension) · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج ViT الصغير من Marqo أعيد تدريبه على أربع فئات (صريح، دموي، محايد، موحٍ) لإضافة متصفح تحجب الصور المصغرة في مواقع التواصل. اختره لتجربة فئة «suggestive» في المتصفح.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 5.6M · 22.5 MB (fp32 ONNX) |
| المدخلات | 384x384 |
| الصيغ | onnx |
| الترخيص | Apache-2.0 — Fine-tuned from Marqo nsfw-image-detection-384 on about 5.6k images. |
| روابط | [weights](https://huggingface.co/darshan12222/lucid-nsfw-4class) · [code](https://github.com/darshanbajgain/lucid) |

**نتائج منشورة**

- macro F1 (held-out val) 0.825 (suggestive class 0.731) (author's held-out split) · [المصدر](https://huggingface.co/darshan12222/lucid-nsfw-4class)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: جديد جدًا ويكاد لا يُستخدم؛ دُرّب على بضعة آلاف من الصور فقط، وفئة الموحي هي الأضعف فيه (F1 0.73).

<a id="nsfwjs"></a>

### NSFWJS

مصنفات للصورة كاملة · Infinite Red · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مكتبة JavaScript محدّثة تشغّل نماذج GantMan ذات الفئات الخمس (ومنها «sexy») في المتصفح عبر WebGPU أو WebGL أو WASM. اخترها لصفحة ويب أو إضافة متصفح إن أردت واجهة جاهزة بدل ربط ONNX Runtime بنفسك.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> |
| الحجم | 3.5 MB (bundled MobileNetV2 (about 2.6 MB if self-hosted); MobileNetV2Mid and InceptionV3 are larger) |
| المدخلات | 224x224 (MobileNetV2) or 299x299 (InceptionV3) |
| الصيغ | tfjs |
| الترخيص | MIT — Ships GantMan's models converted to TensorFlow.js. |
| روابط | [code](https://github.com/infinitered/nsfwjs) · [demo](https://nsfwjs.com) |

**نتائج منشورة**

- accuracy (author's data) ~90 % (small), ~93 % (mid) (Infinite Red / GantMan test data) · [المصدر](https://github.com/infinitered/nsfwjs)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: من عائلة gantman-mobilenetv2 نفسها وفيه نقاط ضعفها نفسها؛ استخدامه في React Native يحتاج tfjs-react-native.

<a id="segformer-b0-clothes"></a>

### SegFormer-B0 clothes (mattmdjaga)

تحليل الملابس وأجزاء الجسم · mattmdjaga · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

الشقيق الصغير لنموذج SegFormer-B2 للملابس، بتسميات الملابس وأجزاء الجسم نفسها ونسخة ONNX مكمّاة بحجم 4.4 ميغابايت للمتصفح. اختره لتجربة تقدير الجلد المكشوف على الهاتف أو في إضافة متصفح.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 4.4 MB (Xenova quantized ONNX (fp16 7.9 MB, fp32 15.2 MB)) |
| المدخلات | RGB image |
| الصيغ | pytorch, safetensors, onnx, transformers-js |
| الترخيص | Apache-2.0 / MIT (card) <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — The card says MIT, but it starts from NVIDIA's SegFormer (MiT-b0) weights, which carry a non-commercial licence; the B2 sibling is tagged accordingly. Fine-tuned on ATR. |
| روابط | [weights](https://huggingface.co/mattmdjaga/segformer_b0_clothes) · [onnx](https://huggingface.co/Xenova/segformer_b0_clothes) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا دقة منشورة له، وتوقّع أقنعة أخشن من B2. ترخيصه ملتبس بسبب أوزان NVIDIA الأساسية.

<a id="owenelliott-image-safety-classifier"></a>

### OwenElliott image-safety-classifier (SwiftFormer xs/s/m/l)

مصنفات للصورة كاملة · Owen Elliott · 2026 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس

مصنف صغير بثلاث فئات (لائق، غير لائق، دموي) تشمل فئة NSFW فيه صراحةً الصور «الموحية جدًا». اختره على أجهزة Apple حيث تستفيد نسخة Core ML من المحرك العصبي، أو إن أردت إشارة للمشاهد الدموية أيضًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 3.5M · 13.1 MB (xs ONNX with preprocessing built in; s 6.1M / 23.7 MB, m 12.1M / 46.3 MB, l 28.5M) |
| المدخلات | 224x224, 0-255 pixels (normalisation baked into the ONNX) |
| الصيغ | pytorch, safetensors, onnx, coreml |
| الترخيص | MIT — Base SwiftFormer weights are Apache-2.0. Fine-tuned on a proprietary set of about 320k scraped web images. |
| روابط | [weights](https://huggingface.co/OwenElliott/image-safety-classifier-xs) · [coreml](https://huggingface.co/InspiratioNULL/image-safety-classifier-s-CoreML) |

**نتائج منشورة**

- accuracy (self-reported, 3 classes) 97.76 % (xs) to 98.20 % (l) (author's own ~320k-image set) · [المصدر](https://huggingface.co/OwenElliott/image-safety-classifier-s)

**السرعة**

- Mac host CPU, ONNX Runtime (xs): 9.38 ms/frame (0.78x the speed of the GantMan gate) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/video-performance-plan-v2.md)

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مُقاس)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: على المعالج المركزي (اختبار Naqi على حاسوب Mac) كان أبطأ بنسبة 22٪ من نموذج GantMan القديم: 84 عقدة فقط من 362 تعمل على XNNPACK. رقم 0.7 ملي ثانية المنشور مقاس على المحرك العصبي في iPhone. الدقة مقاسة على بيانات المؤلف فقط.

<a id="bumble-private-detector"></a>

### Bumble Private Detector

مصنفات للصورة كاملة · Bumble · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مصنف EfficientNet-v2 بنته Bumble لحجب الصور الفاضحة غير المرغوبة في المحادثات. اختره خطَّ أساس إضافيًا فقط؛ فهو لم يُبنَ لمشاهد الأفلام والفيديو.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | RGB image |
| الصيغ | tensorflow |
| الترخيص | Apache-2.0 — Trained on Bumble's internal dataset of lewd images. |
| روابط | [code](https://github.com/bumble-tech/private-detector) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ثنائي (فاضح/غير فاضح) ومضبوط على الصور الذاتية الصريحة؛ دقته منشورة في ورقة بيضاء فقط. متاح بصيغة TensorFlow SavedModel فقط، فاستخدامه على الهاتف والمتصفح يحتاج تحويلًا منك.

<a id="erax-nsfw"></a>

### EraX-NSFW / EraX-Anti-NSFW (YOLO11 n/s/m)

كواشف للمناطق · EraX AI · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كواشف YOLO11 للمناطق الصريحة مع فئة للمشهد كاملًا (make_love)، ووضع يحجب الصورة كلها. اختره صمام أمان للمحتوى الصريح فقط؛ فلا تسميات فيه للباس غير المحتشم.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 5.5 MB (YOLO11n .pt (s 19.2 MB, m 40.5 MB); V1.0 and Anti-NSFW V1.1 have the same sizes) |
| المدخلات | 640x640 |
| الصيغ | pytorch |
| الترخيص | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — The card says Apache-2.0, but these are Ultralytics YOLO11 fine-tunes, which Ultralytics treats as AGPL. Trained on 40k private images collected from the internet. |
| روابط | [weights](https://huggingface.co/erax-ai/EraX-Anti-NSFW-V1.1) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: فئاته للصريح فقط. لم تُنشر مقاييسه («قريبًا»). متاح بصيغة Ultralytics .pt فقط، وترخيصه فعليًا AGPL.

<a id="face-parsing-bisenet"></a>

### face-parsing.PyTorch (BiSeNet, CelebAMask-HQ)

تحليل الملابس وأجزاء الجسم · zllrunning · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

محلل للوجه بتسع عشرة تسمية منها الشعر والرقبة والقبعة واللباس. اختره لاختبار فحص يشبه فحص الحجاب على صور الوجوه المقصوصة: هل يظهر الشعر أو الرقبة حول الوجه؟

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | 512x512 face crop |
| الصيغ | pytorch |
| الترخيص | MIT / unclear <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — Trained on CelebAMask-HQ, whose terms are non-commercial research (unverified). |
| روابط | [code](https://github.com/zllrunning/face-parsing.PyTorch) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: دُرّب على وجوه مشاهير قلّما تظهر فيها أغطية رأس، فقد يُسمّى الحجاب شعرًا أو قبعة. شروط الأوزان غير واضحة. يعمل على صور الوجوه المقصوصة فقط.

<a id="falconsai-nsfw-vit"></a>

### Falconsai nsfw_image_detection (ViT-B/16)

مصنفات للصورة كاملة · Falconsai · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أكثر مصنفات NSFW تنزيلًا على Hugging Face: نموذج ViT ثنائي (عادي/غير لائق). يستحق الاختبار خطَّ أساس مألوفًا، لكنه ليس خيارًا جيدًا لأداة تنقية تراعي الاحتشام لأنه يمرّر أغلب المحتوى الخفيف.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 86M · 87 MB (INT8 ONNX; fp32 is 343 MB and q4f16 about 50 MB) |
| المدخلات | 224x224 |
| الصيغ | pytorch, safetensors, onnx, transformers-js |
| الترخيص | Apache-2.0 — Trained on about 80k images from an undisclosed proprietary set. |
| روابط | [weights](https://huggingface.co/Falconsai/nsfw_image_detection) · [onnx](https://huggingface.co/onnx-community/nsfw_image_detection-ONNX) |

**نتائج منشورة**

- accuracy 59.0 % (UnsafeBench, independent; via Naqi) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/video-performance-plan-v2.md)
- recall, sexual images 40.7 % (UnsafeBench-Sexual; via Naqi) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/model-benchmark-plan.md)
- accuracy on "low" severity NSFW 31.3 % (Freepik's benchmark) · [المصدر](https://huggingface.co/Freepik/nsfw_image_detector)
- eval accuracy (self-reported) 98.0 % (author's own set) · [المصدر](https://huggingface.co/Falconsai/nsfw_image_detection)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: الاختبارات المستقلة تضعه أدنى بكثير من نسبة 98٪ التي يعلنها. أسقطه Naqi من قائمة المرشحين بسبب استدعاء 40.7٪ على UnsafeBench-Sexual. يكاد يفوته المحتوى الموحي وملابس السباحة كليًا.

<a id="gantman-inceptionv3"></a>

### GantMan nsfw_model InceptionV3

مصنفات للصورة كاملة · GantMan (Gant Laborde) · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

الشقيق الأكبر لنموذج GantMan MobileNetV2، بالفئات الخمس نفسها ومنها «sexy». اختره للمعالجة المسبقة فقط حين تهمّك نقاط قليلة من الدقة أكثر من السرعة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | 299x299 RGB |
| الصيغ | keras, tensorflow, tfjs |
| الترخيص | MIT — Same LICENSE.md as the MobileNetV2 model (MIT with a third-party preamble; GitHub shows NOASSERTION). |
| روابط | [code](https://github.com/GantMan/nsfw_model) |

**نتائج منشورة**

- accuracy (author's own data) 93 % (GantMan test data) · [المصدر](https://github.com/GantMan/nsfw_model)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يحتاج حسابًا أكبر بعدة أضعاف من نسخة MobileNetV2 مقابل تحسّن صغير، مقاس على بيانات المؤلف فقط.

<a id="marqo-nsfw-384"></a>

### Marqo nsfw-image-detection-384 (ViT-Tiny)

مصنفات للصورة كاملة · Marqo · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مصنف NSFW ثنائي على ViT صغير جدًا، أصغر بنحو 20 مرة من نماذج ViT-Base مع نتيجة معلنة مشابهة. اختره فحصًا ثانيًا خفيفًا للإطارات التي تشير إليها بوابة أسرع.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 5.6M · 22.4 MB (fp32 safetensors; Naqi's Apple plan cites an fp16 Core ML port of about 11 MB) |
| المدخلات | 384x384 |
| الصيغ | pytorch, safetensors, onnx, coreml |
| الترخيص | Apache-2.0 — Trained on a proprietary set of 220k images. |
| روابط | [weights](https://huggingface.co/Marqo/nsfw-image-detection-384) · [onnx](https://huggingface.co/KanariKanaru/nsfw-image-detection-384-onnx) |

**نتائج منشورة**

- accuracy (self-reported) 98.56 % (Marqo's own 20k test set) · [المصدر](https://huggingface.co/Marqo/nsfw-image-detection-384)

**السرعة**

- Mac host CPU, ONNX Runtime INT8: 84 ms/frame · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/model-benchmark-plan.md)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: بدقة 384 بكسل يحتاج نحو 3.2 GMACs، أي 5.5 أضعاف بوابة GantMan المستخدمة، لذلك أبقاه Naqi مرحلة ثانية فقط. مخرجه ثنائي، ودقته مقيسة على بيانات Marqo نفسها.

<a id="nudenet-v2"></a>

### NudeNet v2 classifier and detector (legacy)

كواشف للمناطق · notAI-tech · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مصنف NudeNet القديم (آمن/غير آمن) وكاشف الأجزاء القديم. حلّ محله الإصدار الثالث؛ مدرج للاكتمال فقط.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 83 MB (classifier ONNX/TFLite; the v2 detector checkpoints are about 146 MB) |
| الصيغ | tflite, onnx, tensorflow |
| الترخيص | AGPL-3.0 / unclear <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — The repository is AGPL-3.0 today; the 2019 release assets carry no separate licence. Same NudeNet dataset concern as v3. |
| روابط | [code](https://github.com/notAI-tech/NudeNet) · [weights](https://github.com/notAI-tech/NudeNet/releases/tag/v0) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: أكبر وأقدم من الإصدار الثالث وتسمياته المفيدة أقل، ويحمل أسئلة الترخيص وبيانات التدريب نفسها.

<a id="opennsfw2"></a>

### OpenNSFW2

مصنفات للصورة كاملة · bhky · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نقل محدَّث لنموذج Yahoo open_nsfw إلى Keras 3 مع أداة جاهزة لتقييم إطارات الفيديو. اختره خطَّ أساس سهلًا في Python لفحص ملفات الفيديو مسبقًا، لا أداةً رئيسية لتنقية المشاهد غير المحتشمة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | 224x224 |
| الصيغ | keras, tensorflow, pytorch, jax |
| الترخيص | MIT / BSD-2-Clause — Weights are a port of Yahoo open_nsfw (BSD-2-Clause). |
| روابط | [code](https://github.com/bhky/opennsfw2) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يرث تصنيف open_nsfw الثنائي المخصّص للإباحية فقط، فيفوته أغلب المحتوى غير المحتشم غير الصريح.

<a id="viddexa-nsfw-detection-2"></a>

### viddexa nsfw-detection-2 (nano / mini)

مصنفات للصورة كاملة · viddexa (Bozgan, Kırman, Akyön) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مصنفات EfficientNet بالفئات الخمس نفسها في GantMan (عادي، رسم، رسوم إباحية، إباحي، مثير) مع نتيجة منشورة لفئة «sexy» وحدها. اختر nano مرشحًا بحجم الهاتف لاستبدال GantMan، وmini حيث يحتمل الجهاز 70 ميغابايت.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 4M · 16.3 MB (nano (EfficientNet-B0) safetensors; mini is 17M params / 70.8 MB) |
| المدخلات | 224x224 |
| الصيغ | pytorch, safetensors |
| الترخيص | Apache-2.0 — Evaluated on LSPD, a research dataset; Naqi rates the training data as needing review. |
| روابط | [weights](https://huggingface.co/viddexa/nsfw-detection-2-nano) · [code](https://github.com/viddexa/moderators) |

**نتائج منشورة**

- F1 macro, 5 classes (nano) 93.0 % (sexy class 85.2 %) (LSPD test) · [المصدر](https://huggingface.co/viddexa/nsfw-detection-2-nano)
- F1 macro (mini) 96.1 % (sexy class 90.9 %) (LSPD test) · [المصدر](https://huggingface.co/viddexa/nsfw-detection-2-nano)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: النتائج معلنة من المؤلفين على LSPD. لا توجد نسخة ONNX أو TFLite منشورة، فعليك تحويله بنفسك. البطاقة متناقضة: قسم منها يقول إن المحتوى الموحي يُصنّف آمنًا، بينما فئة «sexy» تغطيه.

<a id="windows-image-description"></a>

### Windows AI Image Description (ImageDescriptionGenerator)

نماذج أمان بالرؤية واللغة · Microsoft · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مولّد أوصاف الصور الذي يعمل على أجهزة Copilot+ PC، وهو متاح لتطبيقات ويندوز. اضبط مرشح الصور (RacyContentLevel وAdultContentLevel) على مستوى منخفض، فتصبح الحالة ImageBlockedByContentModeration إشارة مجانية إلى الصور الخادشة؛ ونص الوصف («امرأة في ثوب سباحة…») تلميح إضافي عن الجنس واللباس.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (Built into the OS on Copilot+ PCs (Florence image encoder feeding Phi Silica)) |
| مدمج | <img src="../../site/icons/windows.svg" width="16" height="16" alt="ويندوز" title="ويندوز"> ويندوز — داخل نظام التشغيل; Windows 11 Copilot+ PC (NPU); Windows App SDK 1.7+; packaged app with the systemAIModels capability |
| المدخلات | ImageBuffer; description kind Brief, Detailed, Diagram or Accessible; optional ContentFilterOptions |
| الصيغ | api |
| الترخيص | Windows App SDK / Windows OS component <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — The model is a Windows component on Copilot+ PCs; the app ships only the Windows App SDK. |
| روابط | [docs](https://learn.microsoft.com/en-us/windows/ai/apis/image-description) · [web](https://learn.microsoft.com/en-us/windows/ai/apis/content-moderation) |

**السرعة**

- Copilot+ PC NPU (Microsoft, 2025): about 4 s for a short description, about 7 s for a long one · [المصدر](https://blogs.windows.com/windowsexperience/2025/04/25/enabling-multimodal-functionality-for-phi-silica/)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يعمل على أجهزة Copilot+ PC المزودة بمعالج عصبي (NPU) فقط، وغير متاح في الصين، ويجب أن يُحزَم التطبيق بصيغة MSIX مع صلاحية systemAIModels. لا يمكنك أن تطرح سؤالك الخاص: هناك أربعة أنواع ثابتة من الأوصاف فقط، ومضبوطة للإنجليزية. يستغرق ثوانيَ لكل صورة، فخذ عيّنات من الإطارات. لا تحدد Microsoft ما يشمله مرشح الصور الخادشة، ولم يُصمَّم على معايير اللباس المحتشم؛ وقد تخطئ الأوصاف أيضًا، وتنصح Microsoft بعدم الاعتماد عليها حيث تكون الدقة حاسمة. ويحل Aion Instruct محل Phi Silica، نموذج اللغة الذي يولّد الأوصاف، ابتداءً من يناير 2027، فقد تتغير النتائج.

<a id="yahoo-open-nsfw"></a>

### Yahoo open_nsfw

مصنفات للصورة كاملة · Yahoo · 2016 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مقياس NSFW المرجعي من 2016: احتمال واحد للمحتوى الإباحي. مفيد خطَّ أساس تاريخيًا؛ فضّل OpenNSFW2 إن أردت هذا النموذج في بيئة تشغيل حديثة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 23.8 MB (Caffe model (ResNet-50 thin)) |
| المدخلات | 224x224 |
| الصيغ | caffe |
| الترخيص | BSD-2-Clause |
| روابط | [code](https://github.com/yahoo/open_nsfw) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ثنائي ومعايَر للإباحية فقط: ملابس السباحة والملابس الداخلية وغيرها من المشاهد غير المحتشمة غير الصريحة تنال درجة منخفضة. المستودع مؤرشف والنموذج متاح بصيغة Caffe فقط.

<a id="pakaho-yolo26s-nsfw"></a>

### YOLO26s NSFW body-region detector (Pakaho-q1)

كواشف للمناطق · Pakaho-q1 · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف YOLO26s من 2026 بتسميات NudeNet الثماني عشرة للمناطق المكشوفة والمغطاة إضافة إلى اليد (HAND). اختره مرشحًا لكاشف المناطق يقارَن بـ NudeNet.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 9.47M · 38.2 MB (v2 ONNX (the v2 .pt is 20.3 MB)) |
| المدخلات | 640x640 (768/960 for small regions) |
| الصيغ | pytorch, onnx |
| الترخيص | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — Ultralytics YOLO26 fine-tune. Pre-trained on 84k auto-labelled images, then fine-tuned on 3.3k human-checked images; image sources are not documented. Uses NudeNet's label scheme as a reference. |
| روابط | [weights](https://huggingface.co/Pakaho-q1/yolo26-nsfw-labels) |

**نتائج منشورة**

- mAP@50 (19 classes) 0.899 (BELLY_EXPOSED AP50 0.99, ARMPITS_EXPOSED 0.95) (author's 411-image held-out test set) · [المصدر](https://huggingface.co/Pakaho-q1/yolo26-nsfw-labels)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ترخيصه AGPL، والبطاقة لا توضح كيف وُسمت صور ما قبل التدريب البالغة 84 ألفًا. نتائجه من مجموعة اختبار صغيرة للمؤلف، وفئات مناطق الرجال ضعيفة في الإصدار الثاني. يدرجه Naqi ضمن كواشف المناطق المعلّقة على قرار المالك ولم يُختبر.

<a id="nudenet-v3-640m"></a>

### NudeNet v3 detector (640m)

كواشف للمناطق · notAI-tech · 2024 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس

كاشف NudeNet v3 الأكبر بالتسميات الثماني عشرة نفسها (مكشوف/مغطى)؛ يجد مناطق صغيرة في اللقطات الواسعة يفوتها 320n. اختره للفحص المسبق على بطاقة رسوميات أو Apple silicon، مع المخاوف نفسها بشأن الترخيص والبيانات.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 103.5 MB (ONNX; the .pt is 52 MB) |
| المدخلات | 640x640, letterboxed |
| الصيغ | onnx, pytorch, coreml |
| الترخيص | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — Ultralytics YOLOv8m fine-tune (AGPL). Same training-data concern as nudenet-v3: Naqi's benchmark plan cites C3P's 2025-10-22 report of about 680 known or suspected child sexual abuse images in the NudeNet dataset. |
| روابط | [code](https://github.com/notAI-tech/NudeNet) · [weights](https://github.com/notAI-tech/NudeNet/releases/tag/v3.4-weights) |

**نتائج منشورة**

- BELLY_EXPOSED detections 9 (320n: 0) (Naqi 53 s test Short with an exposed-abdomen shot, threshold 0.2) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)

**السرعة**

- M3 Mac, Core ML (all compute units): 7.1 ms/frame median · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)
- M3 Mac, ONNX Runtime CPU 1 thread: 827 ms/frame median · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)

**استُخدم في**: [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مُقاس)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: بطيء جدًا على المعالج المركزي وحده (نحو 0.8 ثانية للإطار على نواة M3 واحدة)؛ ومناسب مع Core ML أو CUDA. لم يستخدمه Naqi في أي إصدار.

<a id="adamcodd-vit-nsfw"></a>

### AdamCodd vit-base-nsfw-detector

مصنفات للصورة كاملة · AdamCodd · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج ViT ثنائي يصفه مؤلفه بأنه متشدد عمدًا: إظهار أعلى الصدر أو كثير من الجلد يُعدّ غير لائق. هذا الميل قريب مما تحتاجه أداة تنقية تراعي الاحتشام، فاختره للفحص المسبق أو رأيًا ثانيًا للإطارات التي تتردد فيها بوابة صغيرة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 86M · 88.5 MB (INT8 ONNX in the repo; fp32 344 MB, fp16 172 MB, q4f16 50 MB) |
| المدخلات | 384x384 |
| الصيغ | pytorch, safetensors, onnx, transformers-js |
| الترخيص | Apache-2.0 |
| روابط | [weights](https://huggingface.co/AdamCodd/vit-base-nsfw-detector) |

**نتائج منشورة**

- accuracy 69.0 % (UnsafeBench, independent; via Naqi) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/video-performance-plan-v2.md)
- accuracy on "low" severity NSFW 89.7 % (Freepik's benchmark) · [المصدر](https://huggingface.co/Freepik/nsfw_image_detector)
- accuracy (self-reported) 96.5 % (AI-generated images 86 %) (author's eval set) · [المصدر](https://huggingface.co/AdamCodd/vit-base-nsfw-detector)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ViT-Base بدقة 384 بكسل ثقيل على الفيديو المباشر في الهواتف ومعالجات الحاسوب. له مخرج واحد فقط، فلا يمكنك فصل الصريح عن غير المحتشم الخفيف؛ توقّع تغطية خاطئة أكثر في لقطات الرياضة والشواطئ.

<a id="freepik-nsfw-eva02"></a>

### Freepik nsfw_image_detector (EVA02-B)

مصنفات للصورة كاملة · Freepik · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أربعة مستويات شدة (محايد، منخفض، متوسط، مرتفع) بدل إجابة نعم/لا، وأفضل نتيجة معلنة بفارق كبير على المحتوى الخفيف. اختره على بطاقة رسوميات للفحص المسبق، ولإعدادات تشدد يختارها المستخدم، ومعلّمًا لتدريب نموذج صغير للهاتف.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 86M · 172.7 MB (safetensors; community ONNX port exists) |
| المدخلات | 448x448 |
| الصيغ | pytorch, safetensors, onnx |
| الترخيص | MIT — Trained on 100k synthetically labelled images. |
| روابط | [weights](https://huggingface.co/Freepik/nsfw_image_detector) · [onnx](https://huggingface.co/sitatech/freepik_nsfw_detector_onnx) |

**نتائج منشورة**

- accuracy on "low" severity NSFW 98.3 % (Falconsai 31.3 %, AdamCodd 89.7 %) (Freepik's benchmark) · [المصدر](https://huggingface.co/Freepik/nsfw_image_detector)
- F1 (independent) 81.1 (independent results (KidsNanny, UnsafeBench); best open model per Naqi) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/model-benchmark-plan.md)

**السرعة**

- RTX 3090, BF16: 10 ms/image (tensor input), 28 ms (from PIL) · [المصدر](https://huggingface.co/Freepik/nsfw_image_detector)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: EVA02-Base بدقة 448 بكسل أثقل من الاستخدام المباشر على الهاتف. مستوى «low» فيه هو تعريف Freepik للمحتوى غير اللائق الخفيف، لا معيارًا للاحتشام؛ تحقق من تصنيفه لملابس السباحة والملابس الضيقة قبل الاعتماد عليه.

<a id="giacomoarienti-nsfw-classifier"></a>

### giacomoarienti nsfw-classifier (ViT-B/16)

مصنفات للصورة كاملة · giacomoarienti · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مصنف ViT-B/16 شائع يغطي الصور الإباحية والرسوم الإباحية والمثيرة. مدرج لكثرة تنزيله؛ اختر بدلًا منه نموذجًا بترخيص متساهل.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 86M · 343 MB (fp32 safetensors) |
| المدخلات | 224x224 |
| الصيغ | pytorch, safetensors, onnx, transformers-js |
| الترخيص | CC-BY-NC-ND-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — Trained on deepghs/nsfw_detect. |
| روابط | [weights](https://huggingface.co/giacomoarienti/nsfw-classifier) · [onnx](https://huggingface.co/onnx-community/nsfw-classifier-ONNX) |

**نتائج منشورة**

- accuracy (self-reported) 92.0 % (author's eval split) · [المصدر](https://huggingface.co/giacomoarienti/nsfw-classifier)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ترخيص CC BY-NC-ND: لا استخدام تجاري ولا نسخ معدّلة، فلا يمكنك ضبطه ومشاركته. يصنفه Naqi محجوبًا بسبب الترخيص.

<a id="laion-clip-nsfw"></a>

### LAION CLIP-based NSFW Detector

مصنفات للصورة كاملة · LAION (Christoph Schuhmann) · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

طبقة صغيرة تحوّل تضمين CLIP للصورة إلى درجة NSFW. اخترها إن كانت سلسلتك تحسب تضمينات CLIP أصلًا، مثلًا لتصنيف الجنس أو المشهد بلا تدريب، فيصبح فحص NSFW شبه مجاني.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 1.1 MB (Autokeras head for CLIP ViT-L/14 embeddings (B/32 head 0.2 MB, H/14 head 22 MB). The CLIP image encoder itself is hundreds of MB.) |
| المدخلات | CLIP image embedding (768-d for ViT-L/14, 512-d for B/32) |
| الصيغ | keras, pytorch |
| الترخيص | MIT — license.md is MIT (GitHub shows NOASSERTION). The head was trained on CLIP embeddings of LAION web images; Naqi's test-set plan deliberately excludes LAION originals. |
| روابط | [code](https://github.com/LAION-AI/CLIP-based-NSFW-Detector) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا دقة منشورة له، ومخرجه ثنائي، وصُمّم لتصفية مجموعات بيانات الويب الضخمة لا الفيديو. تشغيل CLIP ViT-L/14 لأجله وحده مكلف.

<a id="llavaguard-0-5b"></a>

### LlavaGuard v1.2 0.5B-OV

نماذج أمان بالرؤية واللغة · TU Darmstadt AIML · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

حَكَم أمان صغير بالرؤية واللغة يقيّم الصورة وفق سياسة قابلة للتعديل فيها فئات مثل O3 المحتوى الجنسي وO4 العري، ويشرح تقييمه. اختره لتجربة سياسة احتشام مكتوبة على بطاقة رسوميات منزلية.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 500M · 1787 MB (safetensors) |
| المدخلات | image + safety policy prompt |
| الصيغ | pytorch, safetensors |
| الترخيص | unclear <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — No explicit licence on the card; it says the model is mainly meant for research. Base is LLaVA-OneVision (Qwen2). |
| روابط | [weights](https://huggingface.co/AIML-TUDA/LlavaGuard-v1.2-0.5B-OV) · [paper](https://arxiv.org/abs/2406.05113) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا أرقام في البطاقة، والترخيص غير واضح، وقد لا يلتزم نموذج بحجم 0.5B جيدًا بسياسة مخصّصة طويلة. أبطأ بكثير من أن يعمل على كل إطار.

<a id="schp"></a>

### SCHP (Self-Correction Human Parsing)

تحليل الملابس وأجزاء الجسم · Peike Li et al. (GoGoDuck912) · 2020 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

محلل أكاديمي قوي لأجزاء الإنسان (ResNet-101) بثلاث مجموعات تسميات، منها فئات LIP العشرون التي تشمل الذراعين والساقين والوجه وقطع الملابس. اختره لتوسيم البيانات مسبقًا أو لمراجعة محلل أصغر.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | RGB image (473x473 for LIP) |
| الصيغ | pytorch |
| الترخيص | MIT / unclear <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — Weights are trained on LIP, ATR and Pascal-Person-Part, whose terms are research-oriented (not verified here). |
| روابط | [code](https://github.com/GoGoDuck912/Self-Correction-Human-Parsing) · [paper](https://arxiv.org/abs/1910.09777) |

**نتائج منشورة**

- mIoU 59.36 (LIP val) · [المصدر](https://github.com/GoGoDuck912/Self-Correction-Human-Parsing)
- mIoU 82.29 (ATR) · [المصدر](https://github.com/GoGoDuck912/Self-Correction-Human-Parsing)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ثقيل ويعمل بـ PyTorch فقط، وشروط أوزانه غير واضحة. قديم (2019–2020) ومضبوط على المقاييس الأكاديمية.

<a id="segformer-b2-clothes"></a>

### SegFormer-B2 clothes (mattmdjaga)

تحليل الملابس وأجزاء الجسم · mattmdjaga · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

تحليل للإنسان على مستوى البكسل بـ 18 تسمية: الملابس (علوية، تنورة، بنطال، فستان، وشاح، قبعة) وأجزاء الجسم الظاهرة (الوجه، الذراعان، الساقان). اختره لبنةً لحساب نسبة «الجلد المكشوف» في صورة شخص مقصوصة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 110 MB (fp32 ONNX in the repo) |
| المدخلات | RGB image, any size (512 px works well) |
| الصيغ | pytorch, safetensors, onnx, transformers-js |
| الترخيص | Apache-2.0 / NVIDIA SegFormer licence (non-commercial) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — The card's licence is "other": SegFormer weights fall under NVIDIA's non-commercial licence. Fine-tuned on the ATR human-parsing dataset. |
| روابط | [weights](https://huggingface.co/mattmdjaga/segformer_b2_clothes) · [code](https://github.com/mattmdjaga/segformer_b2_clothes) |

**نتائج منشورة**

- mIoU 0.69 (mean accuracy 0.80) (ATR eval split) · [المصدر](https://huggingface.co/mattmdjaga/segformer_b2_clothes)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: أوزانه غير تجارية. دُرّب على صور أزياء لشخص واحد، فيضعف مع الحشود والأشخاص الصغار والوضعيات غير المعتادة. يسمّي الأطراف ولا يحكم على الاحتشام، فقاعدة الاحتشام عليك أنت.

<a id="siglip2-explicit-content"></a>

### siglip2-x256-explicit-content

مصنفات للصورة كاملة · prithivMLmods · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج SigLIP2 مضبوط على خمس فئات، إحداها «Enticing or Sensual» (مغرٍ أو حسّي)، وهي أقرب تسمية للمحتوى غير المحتشم غير الصريح. اختره للفحص المسبق على بطاقة رسوميات أو معلّمًا للتوسيم.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 93M · 372 MB (fp32 safetensors (SigLIP2 B/16-256)) |
| المدخلات | 256x256 |
| الصيغ | pytorch, safetensors |
| الترخيص | Apache-2.0 — Training data is not documented on the card. |
| روابط | [weights](https://huggingface.co/prithivMLmods/siglip2-x256-explicit-content) |

**نتائج منشورة**

- F1, "Enticing or Sensual" class 0.928 (accuracy 91.4 % over 5 classes) (author's 26k-image test split) · [المصدر](https://huggingface.co/prithivMLmods/siglip2-x256-explicit-content)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: حجمه 372 ميغابايت بدقة fp32 ولا توجد نسخة ONNX في البطاقة. النتائج من المؤلف نفسه، وحدود الفئات غير معرّفة بالتفصيل.

<a id="tostai-nsfw-large"></a>

### TostAI nsfw-image-detection-large (FocalNet)

مصنفات للصورة كاملة · TostAI · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مصنف FocalNet-base بثلاثة مستويات (آمن، مشكوك فيه، غير آمن). المستوى الأوسط مثير للاهتمام لتصفية الاحتشام، لكن الترخيص يجعله مرجعًا فقط.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 348.6 MB (FocalNet-base safetensors) |
| الصيغ | pytorch, safetensors |
| الترخيص | CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> |
| روابط | [weights](https://huggingface.co/TostAI/nsfw-image-detection-large) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ترخيص CC BY-NC-SA، ولا دقة منشورة له. يصنفه Naqi محجوبًا بسبب الترخيص.

<a id="llavaguard-7b"></a>

### LlavaGuard v1.2 7B-OV

نماذج أمان بالرؤية واللغة · TU Darmstadt AIML · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

حَكَم LlavaGuard بحجم 7B بالسياسة القابلة للتعديل والشرح نفسيهما في نموذج 0.5B، مع التزام أفضل بالتعليمات. اختره على خادم لتوسيم البيانات مسبقًا أو معلّمًا لمجموعة بيانات احتشام.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 7000M · 16000 MB (bf16 safetensors (four shards)) |
| المدخلات | image + safety policy prompt |
| الصيغ | pytorch, safetensors |
| الترخيص | unclear <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — No explicit licence on the card; it says the model is mainly meant for research. 13B and 34B v1.1 versions also exist. |
| روابط | [weights](https://huggingface.co/AIML-TUDA/LlavaGuard-v1.2-7B-OV-hf) · [paper](https://arxiv.org/abs/2406.05113) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا أرقام منشورة والترخيص غير واضح. يحتاج بطاقة رسوميات كبيرة.

<a id="sapiens2-seg"></a>

### Sapiens2 body-part segmentation (0.4B–5B)

تحليل الملابس وأجزاء الجسم · Meta · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج Meta المتخصص في الإنسان، بتسع وعشرين فئة على مستوى البكسل تفصل الملابس (لباس عام، ملابس علوية وسفلية) عن أجزاء الجسم الظاهرة (الجذع، أعلى الذراعين وأسفلهما، الساقان، الوجه والرقبة، اليدان، القدمان). اختره على خادم لأدق قياس لما ظهر من جسم الشخص، أو لتوسيم بيانات التدريب.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 398M · 1626 MB (0.4B backbone, safetensors; 0.8B, 1B and 5B versions exist) |
| المدخلات | 1024x768 |
| الصيغ | pytorch, safetensors |
| الترخيص | Sapiens2 License <img src="../../site/icons/file-text.svg" width="16" height="16" alt="شروط خاصة" title="شروط خاصة"> — Custom Meta licence: royalty-free use and redistribution, with a list of banned uses (for example surveillance); read it before shipping. |
| روابط | [weights](https://huggingface.co/facebook/sapiens2-seg-0.4b) · [code](https://github.com/facebookresearch/sapiens2) · [paper](https://arxiv.org/abs/2604.21681) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ثقيل جدًا (1.26 TFLOPs لعمود 0.4B بدقة 1024x768). أبطأ من الاستخدام المباشر، والترخيص يقيّد بعض الاستخدامات.

<a id="shieldgemma-2"></a>

### ShieldGemma 2 (4B)

نماذج أمان بالرؤية واللغة · Google · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

حَكَم أمان للصور من Google مبني على Gemma 3 4B، يجيب بنعم أو لا وفق سياسة مكتوبة (جنسي صريح، خطير، عنف). اختره على خادم لمراجعة الإطارات المفتاحية أو المقاطع المُعلَّمة، وجرّب سياسة مخصّصة تصف اللباس غير المحتشم.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 4000M · 8600 MB (bf16 safetensors (two shards)) |
| المدخلات | image + policy text |
| الصيغ | pytorch, safetensors |
| الترخيص | Gemma Terms of Use <img src="../../site/icons/file-text.svg" width="16" height="16" alt="شروط خاصة" title="شروط خاصة"> — Custom Gemma terms with a prohibited-use policy; commercial use is allowed. Gated download. |
| روابط | [weights](https://huggingface.co/google/shieldgemma-2-4b-it) |

**نتائج منشورة**

- optimal F1, sexually explicit 88.6 (Gemma 3 4B: 82.5) (Google's internal benchmark) · [المصدر](https://huggingface.co/google/shieldgemma-2-4b-it)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: أبطأ بكثير من المصنفات لكل صورة حتى على بطاقة رسوميات، فاستخدمه على إطارات قليلة لا على كل إطار. سياسته المدمجة تخص المحتوى الصريح، ونجاح سياسة احتشام مخصّصة لم يُختبر.

<a id="visionguardrail-4b"></a>

### VisionGuardrail 4B / 9B

نماذج أمان بالرؤية واللغة · prithivMLmods · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

حَكَم صور (آمن/غير آمن) مبني على Qwen3.5 بترخيص Apache ونسخ GGUF. تذكر خطة Naqi لأجهزة Apple أن موجّهه المتشدد يُعلِّم أصلًا إظهار أعلى الصدر وملابس السباحة والملابس الداخلية، فاختره لتوسيم بيانات الاحتشام مسبقًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 4000M · 9079 MB (bf16 safetensors; GGUF quantizations exist for 4B and 9B) |
| المدخلات | image + prompt |
| الصيغ | pytorch, safetensors, ggml |
| الترخيص | Apache-2.0 — Fine-tuned from Qwen3.5-4B on the ImageShield-Guardrail-Pro dataset. Marked experimental and for research and content-safety use. |
| روابط | [weights](https://huggingface.co/prithivMLmods/VisionGuardrail-4B) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: إصدار تجريبي بلا دقة منشورة. بطيء لكل صورة؛ استخدمه على إطارات منتقاة أو لبناء مجموعة تدريب، لا للاستخدام المباشر.
<!-- END GENERATED: details -->

</div>
