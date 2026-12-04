<p align="center"><a href="choosing.md">English</a> · <b>العربية</b></p>

<div dir="rtl">

# كيف تختار

أربعة أسئلة تحسم كل شيء تقريبًا. أجب عنها بالترتيب، ثم انطلق من إحدى الوصفات أدناه.

## 1. مباشر أم مسبق؟

- **مباشر** (شاشة، أو مكالمة فيديو، أو فيديو يُعرض الآن): لكل إطار أو نافذة صوتية مهلة محددة، فلا يناسب إلا النماذج
  الصغيرة. وأضف متتبّعًا حتى يستطيع الكاشف تخطي بعض الإطارات.
- **مسبق** (تنقية ملف ثم مشاهدته): يمكن أن يكون النموذج أبطأ من الزمن الحقيقي عدة مرات ويبقى مفيدًا. فالنماذج الأكبر
  والأدق تناسب هنا حتى على الهاتف.

## 2. أي جهاز؟

جد عمودك في [فئات الأجهزة](device-tiers.ar.md). وإن كنت تنشر على عدة أجهزة فاختر للأضعف منها، أو خطّط لنموذج مختلف لكل
منصة (كما يفعل نقي: ML Kit على أندرويد، وApple Vision على أجهزة Apple، وYuNet على ويندوز والويب).

وابدأ بما هو مدمج في المنصة إن وُجد، فهو بلا تنزيل: انظر [النماذج المدمجة في كل منصة](built-in.ar.md).

## 3. ما درجة الصرامة؟

في تغطية الأشخاص، **الشخص الفائت أسوأ من التغطية الزائدة**. وهذا يغيّر الاختيار:

- غطِّ **الأجسام** لا الوجوه وحدها حين تهم الصرامة. فكواشف الوجوه تُفلت المنتقبات ومن يدير ظهره والبعيدين.
- احكم على الجنس **مرة واحدة لكل شخص متتبَّع** (بتصويت على عدة إطارات)، لا في كل إطار.
- اعتبر **غير المعروف مغطّى** في الوضع الصارم.
- انظر إلى الخطأ في الاتجاه المهم (امرأة ظهرت على أنها رجل)، لا إلى الدقة الإجمالية.

وفي الصوت: كل نماذج فصل الأصوات **تُبقي الغناء**. فإن أردت إزالة الغناء أيضًا فأنت تحتاج نموذجًا لفصل الحوار أو كاشفًا
للغناء، وكلاهما ما زال غير ناضج. انظر [إزالة الموسيقى](../categories/01-music-removal/README.ar.md).

## 4. هل يناسبك الترخيص؟

- تنشر تطبيقًا، ولو مجانيًا؟ تجنّب **AGPL** (Ultralytics YOLO وNudeNet v3) إلا إن كان تطبيقك بترخيص AGPL أيضًا، واقرأ
  شروط الأوزان **غير التجارية** بعناية (InsightFace وMiVOLO وأوزان htdemucs).
- للاستخدام الشخصي أو البحث؟ معظم الفهرس متاح لك.

التفاصيل: [التراخيص](licenses.ar.md).

## وصفات جاهزة

نقاط انطلاق مجمّعة من الاختيارات الحالية. وكل رابط يقود إلى فئته حيث البدائل.

### أ. تطبيق هاتف ينقّي ملفات الفيديو (مسبقًا)

| المهمة | ابدأ بـ | لماذا |
|---|---|---|
| بوابة الموسيقى | [YAMNet](../categories/02-music-detection/README.ar.md#yamnet) | 4 ميغابايت، ونحو 3.6 ملّي ثانية للنافذة على Galaxy S23، ومستخدم في نقي. ويعدّ تلاوة القرآن موسيقى: اضبط الأصناف. |
| إزالة الموسيقى | [HT-Demucs](../categories/01-music-removal/README.ar.md#htdemucs) للجودة، و[Spleeter ثنائي المسار](../categories/01-music-removal/README.ar.md#spleeter-2stems) للسرعة | كلاهما مستخدم في نقي. وHT-Demucs يقارب الزمن الحقيقي على Galaxy S23، فاستخدمه للملفات لا للتشغيل المباشر، وأوزانه للبحث فقط. |
| الوجوه | [ML Kit](../categories/04-face-detection/README.ar.md#mlkit-face) على أندرويد، و[Apple Vision](../categories/04-face-detection/README.ar.md#apple-vision-face) على iOS | مدمجان ومجانيان وسريعان. |
| الأجسام | [YOLOX-Nano](../categories/05-person-segmentation/README.ar.md#yolox-nano) (Apache) أو [YOLO11n-seg](../categories/05-person-segmentation/README.ar.md#yolo11n-seg) (AGPL، بحدود دقيقة) | |
| التتبع | [ByteTrack](../categories/06-tracking/README.ar.md#bytetrack) | رخيص وترخيصه متساهل. |
| الجنس | [InsightFace genderage](../categories/03-gender-recognition/README.ar.md#insightface-genderage) (للوجوه، أوزان غير تجارية) أو [PULC person attribute](../categories/03-gender-recognition/README.ar.md#pulc-person-attribute) (للأجسام، لم يُختبر) | |
| بوابة المشاهد | [GantMan MobileNetV2](../categories/07-nsfw/README.ar.md#gantman-mobilenetv2) | مستخدم في نقي. وفيه صنف «sexy» لحدّ أشد، ولم تُقس نسبة تغطيته الخاطئة. |

### ب. إضافة متصفح (مباشر، داخل الصفحة)

| المهمة | ابدأ بـ | لماذا |
|---|---|---|
| إزالة الموسيقى | [Spleeter ثنائي المسار](../categories/01-music-removal/README.ar.md#spleeter-2stems) عبر WASM | مستخدم في Musicless، ويعمل في متصفحات أندرويد أيضًا. ضعيف مع الموسيقى الخافتة تحت الكلام. |
| الوجوه | [YuNet](../categories/04-face-detection/README.ar.md#yunet) | 0.2 ميغابايت، بترخيص MIT، ومستخدم في إضافة سِتر. |
| الأجسام | [YOLOX-Nano](../categories/05-person-segmentation/README.ar.md#yolox-nano) | 24–27 ملّي ثانية للإطار على المعالج في إضافة سِتر. |
| الجنس | [Sitr MobileNetV3-Large 128](../categories/03-gender-recognition/README.ar.md#sitr-mnv3l-128) | 18 ملّي ثانية للوجه على مسار واحد في المتصفح. |
| بوابة المشاهد | [NSFWJS](../categories/07-nsfw/README.ar.md#nsfwjs) أو [GantMan](../categories/07-nsfw/README.ar.md#gantman-mobilenetv2) | NSFWJS غلاف JavaScript جاهز لنماذج GantMan، ومنها صنف «sexy». |

### ج. تطبيق حاسوب ينقّي الشاشة (مباشر)

| المهمة | ابدأ بـ | لماذا |
|---|---|---|
| الأجسام | [YOLOX-S](../categories/05-person-segmentation/README.ar.md#yolox-s) | بترخيص Apache، واستدعاء 85% على مجموعة COCO في سِتر، ونحو 15 ملّي ثانية على المحرك العصبي في M3. |
| الجنس | [FairFace ViT (dima806)](../categories/03-gender-recognition/README.ar.md#fairface-vit-dima806) على Apple silicon، و[Sitr MobileNetV3](../categories/03-gender-recognition/README.ar.md#sitr-mnv3l-128) على معالج عادي | |
| التتبع | [ByteTrack](../categories/06-tracking/README.ar.md#bytetrack) | |

### د. أفضل جودة، مسبقًا، على بطاقة رسوميات أو خادم

| المهمة | ابدأ بـ | لماذا |
|---|---|---|
| إزالة الموسيقى | [Mel-Band RoFormer (Kim)](../categories/01-music-removal/README.ar.md#mel-band-roformer-kim) | من أفضل نماذج الأصوات القابلة للتنزيل في MVSEP، وأكبر من أن يعمل على الهاتف. |
| كشف الموسيقى | [CED-Base](../categories/02-music-detection/README.ar.md#ced-base) | |
| الأجسام | [D-FINE-S](../categories/05-person-segmentation/README.ar.md#d-fine-s)، أو [SAM 3](../categories/05-person-segmentation/README.ar.md#sam3) لإيجاد كل شخص وتتبعه بوصف نصي واحد | |
| الجنس | [MiVOLO v2](../categories/03-gender-recognition/README.ar.md#mivolo-v2) (الوجه والجسم، ويعمل دون وجه ظاهر) | أوزانه غير تجارية. |
| بوابة المشاهد | [Freepik EVA02](../categories/07-nsfw/README.ar.md#freepik-nsfw-eva02) | فيه مستويات متدرجة، فتختار حدًّا أشد. |

### هـ. كتم أصوات النساء أو التنبيه عليها

ابدأ بـ[ECAPA لجنس الصوت](../categories/08-voice-gender/README.ar.md#ecapa-voice-gender) على الهواتف وفي المتصفح،
وبـ[inaSpeechSegmenter](../categories/08-voice-gender/README.ar.md#ina-speech-segmenter-gender) على الحاسوب لمعرفة من
يتكلم ومتى. وأصوات الأطفال تُصنَّف أنثوية كثيرًا. واختبر على لغتك أولًا.

## حين لا يناسبك شيء

- انظر إلى المدخلات المقيَّمة <img src="../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> لجهازك: كثير منها يصلح للمعالجة المسبقة وإن كان أبطأ من الاستخدام المباشر.
- راجع [قائمة الاختبار](test-queue.ar.md): لعل النموذج الذي تحتاجه موجود ولم يُختبر بعد.
- [افتح بلاغًا](https://github.com/haithamassoli44/halal-ai-models/issues/new/choose) لتقترح نموذجًا.

</div>
