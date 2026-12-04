<p align="center"><a href="README.md">English</a> · <b>العربية</b></p>

<div dir="rtl">

# <img src="../../site/icons/mic.svg" width="28" height="28" alt="جنس الصوت" title="جنس الصوت"> جنس الصوت

> تمييز صوت المرأة من صوت الرجل، لمن يريد كتم أحدهما أو التنبيه عليه.

[→ كل الفئات](../../README.ar.md) · [كيف تختار](../../docs/choosing.ar.md) · [فئات الأجهزة](../../docs/device-tiers.ar.md)

## الغرض منه

يختار بعض المسلمين ألّا يستمعوا إلى أصوات النساء في مواضع معيّنة: الأغاني والأناشيد التي تؤديها نساء، وعند
بعضهم صوت المرأة عمومًا، كما في الإعلانات والأفلام والرسوم المتحركة. وآخرون يريدون العكس، أو يكتفون بالتنبيه دون
كتم. للعلماء في هذه المسائل أقوال مختلفة، وهذا الدليل لا يرجّح بينها؛ غايته أن يعين المستخدم على تطبيق الإعداد الذي
اختاره لنفسه.

المهمة تحديد المواضع التي تتكلم فيها امرأة (أو رجل) أو تغني، ليكتمها المشغّل أو يخفض صوتها أو ينبّه عليها. والنظام
الجيد هنا:

- **يُفلت أقل ما يمكن من الفئة المطلوب كتمها.** صوت امرأة يمرّ دون كتم هو الخطأ الذي يسمعه المستخدم، أما كتم رجل
  خطأً فإزعاج أخفّ. لذا يُذكر الاستدعاء (recall) للنساء وللرجال كلٌّ على حدة، لا الدقة الإجمالية وحدها.
- **يقول «غير متأكد»** عند ضعف الثقة أو صوت طفل أو تداخل الأصوات، بدل التخمين، ليطبّق التطبيق ما اختاره المستخدم
  افتراضيًا.
- **يضبط الحدود بدقة** فلا يقتطع من كلام المتكلم المجاور.
- **يعامل الغناء معاملة مستقلة.** الأناشيد والأغاني مسألة غير الكلام، وأغلب النماذج هنا دُرّبت على الكلام وحده.

لا يستخدم أيٌّ من مشاريعنا الشقيقة (نقي، ستر، مباح، Musicless) نموذجًا لجنس الصوت حتى الآن، فكل النماذج أدناه
مرشّحة لم تُختبر.

## موقعه في سلسلة المعالجة

**الصوت ← بوابة الموسيقى والكلام ← تقسيم حسب المتكلم ← جنس الصوت لكل مقطع ← تنعيم وقاعدة «غير متأكد» ← كتم أو تنبيه**

1. **البوابة.** استبعد الصمت والموسيقى الخالصة أولًا. كاشف كلام (VAD) مثل Silero VAD، أو كاشف كلام وموسيقى من فئة
   [كشف الموسيقى](../02-music-detection/README.ar.md)، يمنع المصنِّف من التخمين على الآلات والضجيج. وأداة
   [inaSpeechSegmenter](#ina-speech-segmenter-gender) تؤدي هذه الخطوة والخطوتين التاليتين معًا.
2. **التقسيم حسب المتكلم.** أبسط طريقة نوافذ ثابتة من ثانية إلى ثلاث ثوانٍ مع تصويت بين المتجاورات. أما نماذج تقسيم
   المتكلمين (diarization) مثل pyannote (segmentation-3.0 وspeaker-diarization؛ الشيفرة بترخيص MIT والأوزان تتطلب
   طلب وصول) فتجمع كلام كل متكلم معًا، فيُصنَّف المتكلم مرة واحدة من مجموع كلامه. هذا أثبت من التصويت نافذةً
   نافذةً، ويكشف أيضًا مواضع تداخل الأصوات.
3. **صنّف كل مقطع** بنموذج من الجدول، أو بقاعدة طبقة الصوت كمرشِّح أولي رخيص.
4. **نعِّم واحكم.** ادمج التقلبات القصيرة، وأضف هامشًا صغيرًا عند طرفي كل مقطع، وأحِل المقاطع ضعيفة الثقة وأصوات
   الأطفال والأصوات المتداخلة إلى الخيار الافتراضي الذي حدده المستخدم (كتم أو إبقاء).
5. **التنفيذ**: كتم المقطع أو خفض صوته، أو وضع علامة عليه في شريط الزمن.

إذا شُغّلت [إزالة الموسيقى](../01-music-removal/README.ar.md) أولًا فصنِّف مسار الصوت البشري المفصول، مع توقّع بقايا من
الآلات والصدى فيه (انظر «حدود معروفة»).

## الاختيارات السريعة

توصيتنا الحالية لكل جهاز. الاختيار المعلَّم بـ«مرشّح» تقدير مدروس إلى أن نختبره بأنفسنا.

<!-- BEGIN GENERATED: picks -->
| الجهاز | المقترح |
|---|---|
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> الهاتف | [ECAPA-TDNN voice gender classifier (JaesungHuh)](#ecapa-voice-gender) |
| <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> المتصفح | [ECAPA-TDNN voice gender classifier (JaesungHuh)](#ecapa-voice-gender) |
| <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> معالج الحاسوب | [Speaker Gender (EmpirioLabs, XLS-R 300M)](#empiriolabs-speaker-gender), [inaSpeechSegmenter (speech / music / noise + female / male)](#ina-speech-segmenter-gender) |
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> بطاقة رسوميات / Apple silicon | [Speaker Gender (EmpirioLabs, XLS-R 300M)](#empiriolabs-speaker-gender) |
| <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> خادم | [Speaker Gender (EmpirioLabs, XLS-R 300M)](#empiriolabs-speaker-gender) |
<!-- END GENERATED: picks -->

## حسب أخف جهاز يعمل عليه النموذج جيدًا

<!-- BEGIN GENERATED: by-tier -->
- <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> **الهاتف**: [Apple Speech voice analytics (SFVoiceAnalytics pitch)](#apple-speech-voice-analytics) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [CAM++ gender classifier with confidence gate (AswanthCManoj)](#campplus-gender), [ECAPA-TDNN voice gender classifier (JaesungHuh)](#ecapa-voice-gender), [Pitch (F0) threshold heuristic (pYIN / CREPE / autocorrelation)](#pitch-f0-heuristic)
- <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> **معالج الحاسوب**: [Common-Voice-Gender-Detection (prithivMLmods, wav2vec2-base)](#prithivmlmods-common-voice-gender), [Essentia singing-voice gender (Discogs-EffNet / MusiCNN / YAMNet heads)](#essentia-singing-voice-gender), [inaSpeechSegmenter (speech / music / noise + female / male)](#ina-speech-segmenter-gender), [Speaker Gender (EmpirioLabs, XLS-R 300M)](#empiriolabs-speaker-gender), [SpeechBrain ECAPA embeddings + SVM gender (griko)](#ecapa-svm-gender-griko), [wav2vec2 XLSR-53 gender recognition (alefiury)](#wav2vec2-gender-alefiury), [wav2vec2-base gender classification (7wolf)](#wav2vec2-base-gender-7wolf), [wav2vec2-large-robust age & gender, 6 layers (audEERING)](#audeering-w2v2-age-gender-6)
- <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> **بطاقة رسوميات / Apple silicon**: [Vox-Profile WavLM-Large age & sex](#vox-profile-wavlm-age-sex), [wav2vec2-large-robust age & gender, 24 layers (audEERING)](#audeering-w2v2-age-gender-24)
<!-- END GENERATED: by-tier -->

## المقارنة

<!-- BEGIN GENERATED: table -->
| النموذج | النوع | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> | <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> | <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> | <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> | <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> | الحجم | أبرز نتيجة | الترخيص | الحالة |
|---|---|---|---|---|---|---|---|---|---|---|
| [Apple Speech voice analytics (SFVoiceAnalytics pitch)](#apple-speech-voice-analytics) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> | قواعد إشارية (طبقة الصوت) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | — | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [CAM++ gender classifier with confidence gate (AswanthCManoj)](#campplus-gender) | مصنفات للمقطع الصوتي | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 7.26M · 29.7 MB | error rate at confidence ≥ 0.9 1.97% (answers 86.1% of clips) (simulated calls, held-out speakers) | none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [ECAPA-TDNN voice gender classifier (JaesungHuh)](#ecapa-voice-gender) | مصنفات للمقطع الصوتي | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 15.5M · 16.1 MB | accuracy 98.7% (VoxCeleb1 identification test split) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Pitch (F0) threshold heuristic (pYIN / CREPE / autocorrelation)](#pitch-f0-heuristic) | قواعد إشارية (طبقة الصوت) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | typical speaking F0 adult men 90–155 Hz, adult women 165–255 Hz (phonetics reference, not a classifier test) | ISC (librosa), MIT (torchcrepe) / MIT (CREPE); none for pYIN | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Common-Voice-Gender-Detection (prithivMLmods, wav2vec2-base)](#prithivmlmods-common-voice-gender) | مصنفات للمقطع الصوتي | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 94.6M · 66.5 MB | balanced accuracy (third party) 0.959 (FLEURS test, 12 languages (measured by EmpirioLabs)) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Essentia singing-voice gender (Discogs-EffNet / MusiCNN / YAMNet heads)](#essentia-singing-voice-gender) | مصنفات للمقطع الصوتي | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 18.9 MB | normalised accuracy, 5-fold cross-validation 85.6% (Discogs-EffNet head) (in-house MTG collection, 3,311 tracks with vocals) | AGPL-3.0 / CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [inaSpeechSegmenter (speech / music / noise + female / male)](#ina-speech-segmenter-gender) | مقسّمات زمنية (من يتكلم ومتى) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 9.3 MB | female recall / IER 94.1% / 14.6% (inaGVAD test, French TV and radio) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Speaker Gender (EmpirioLabs, XLS-R 300M)](#empiriolabs-speaker-gender) | مصنفات للمقطع الصوتي | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 316M · 356.5 MB | balanced accuracy, Arabic 0.997 (Arabic read speech, unseen speakers (vendor-measured)) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [SpeechBrain ECAPA embeddings + SVM gender (griko)](#ecapa-svm-gender-griko) | مصنفات للمقطع الصوتي | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 100 MB | accuracy 92.3% (Mozilla Common Voice v10.0 English validated test) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [wav2vec2 XLSR-53 gender recognition (alefiury)](#wav2vec2-gender-alefiury) | مصنفات للمقطع الصوتي | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 315.7M · 197 MB | balanced accuracy (third party) 0.876 (FLEURS test, 12 languages (measured by EmpirioLabs)) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [wav2vec2-base gender classification (7wolf)](#wav2vec2-base-gender-7wolf) | مصنفات للمقطع الصوتي | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 94.6M · 378 MB | accuracy 98.92% (unstated evaluation set) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [wav2vec2-large-robust age & gender, 6 layers (audEERING)](#audeering-w2v2-age-gender-6) | مصنفات للمقطع الصوتي | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 90.8M · 363 MB | — | MIT / CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Vox-Profile WavLM-Large age & sex](#vox-profile-wavlm-age-sex) | مصنفات للمقطع الصوتي | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 317.8M · 1271 MB | — | unstated / OpenRAIL (no commercial use) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [wav2vec2-large-robust age & gender, 24 layers (audEERING)](#audeering-w2v2-age-gender-24) | مصنفات للمقطع الصوتي | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 317.5M · 1270 MB | accuracy (female / male / child) ≥ 91.1% (aGender, Common Voice, TIMIT, VoxCeleb2 (each test set)) | MIT / CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |

<sub>مولَّد من `data/models/` بواسطة `scripts/build.py`. <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> <img src="../../site/icons/compass.svg" width="16" height="16" alt="مدمج في المتصفح" title="مدمج في المتصفح"> <img src="../../site/icons/windows.svg" width="16" height="16" alt="ويندوز" title="ويندوز"> مدمج في Apple / أندرويد / المتصفح / ويندوز. <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> عملي · <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> يعمل مع قيود · <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> غير عملي · <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> غير معروف. الترخيص: <img src="../../site/icons/file-text.svg" width="16" height="16" alt="شروط خاصة" title="شروط خاصة"> شروط خاصة · <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> حقوق متروكة (copyleft) · <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> غير تجاري · <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> غير واضح · <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> مغلق.</sub>
<!-- END GENERATED: table -->

الأرقام مأخوذة من الورقة البحثية لكل نموذج أو بطاقته أو من مشاريعنا الشقيقة، على مجموعات بيانات وأجهزة مختلفة،
فقارن داخل المصدر الواحد لا بين الصفوف. مقارنتنا الموحّدة مخطط لها: انظر [قائمة الاختبار](../../docs/test-queue.ar.md).

## كيف تختار

لم نختبر أيًّا من هذه النماذج بعد، فكل اختيار هنا مرشّح بناءً على الترخيص والحجم والأرقام المنشورة على لغات
متعددة.

| المهمة | ابدأ بـ | السبب |
|---|---|---|
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> الهاتف، مباشرةً أو بمعالجة مسبقة | [ECAPA-TDNN int8](#ecapa-voice-gender) (16 MB، MIT) | صغير وترخيصه متساهل وسريع. وللمعالجة المسبقة حين تهم الدقة أكثر جرّب [prithivMLmods wav2vec2-base](#prithivmlmods-common-voice-gender) (66.5 MB بصيغة q4f16)، وقد سجّل 0.959 على FLEURS في اختبار مستقل. |
| <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> إضافة متصفح، صوت التبويب مباشرةً | [ECAPA-TDNN int8](#ecapa-voice-gender) على WASM | نحو 46–52 ms لكل نافذة طولها 0.75 ثانية في Chrome على الحاسوب، بحسب بطاقته. و[قاعدة طبقة الصوت](#pitch-f0-heuristic) عبر Web Audio بلا كلفة تقريبًا، وتحسم الحالات الواضحة. |
| <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> الحاسوب، فيديو محمَّل | [inaSpeechSegmenter](#ina-speech-segmenter-gender) ثم مراجعة بـ [EmpirioLabs Speaker Gender](#empiriolabs-speaker-gender) int8 | تعطي ina جدولًا زمنيًا جاهزًا بالنساء والرجال، لكن نموذج الجنس فيها مدرَّب على الفرنسية؛ ونموذج EmpirioLabs هو الوحيد الذي له رقم منشور على العربية (0.997، من قياس الشركة على كلام مقروء). |
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> بطاقة رسوميات / <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> خادم، دفعات كبيرة | [EmpirioLabs Speaker Gender](#empiriolabs-speaker-gender) | أفضل نتائج منشورة على لغات متعددة، بترخيص Apache-2.0. أضف [audEERING بأربع وعشرين طبقة](#audeering-w2v2-age-gender-24) (غير تجاري) إن كانت أصوات الأطفال تهمك، فهو الوحيد هنا الذي له فئة للطفل. |
| الأغاني والأناشيد | [Essentia لجنس صوت المغني](#essentia-singing-voice-gender) (غير تجاري) | الوحيد هنا المدرَّب على الغناء، لكنه يعطي وسمًا واحدًا للمقطوعة كلها. والطريق الآخر فصل الصوت البشري أولًا ثم تشغيل نموذج كلام على المسار المفصول، ولم يقسه أحد بعد. |

ملاحظات أخرى:

- **المباشر والمسبق.** الاستخدام المباشر يفرض نوافذ قصيرة (أقل من ثانيتين) ونموذجًا صغيرًا، فتتذبذب الأحكام؛ استخدم
  عتبتين للدخول والخروج (hysteresis) واقبل شيئًا من التأخير. أما في المعالجة المسبقة فيمكن تقسيم المتكلمين أولًا ثم الحكم على كل
  متكلم من مجموع كلامه، وهذا أكبر مكسب في الدقة.
- **التراخيص.** نماذج ECAPA وEmpirioLabs وalefiury وprithivMLmods وECAPA+SVM من griko وأداة inaSpeechSegmenter كلها
  بتراخيص متساهلة. أما audEERING وVox-Profile وEssentia فغير تجارية. ونموذج CAM++ بلا ترخيص أصلًا، وهذا مؤسف لأن
  تدريبه مع الضجيج وثقته المعايَرة التي تسمح بالامتناع عن الحكم يناسبان هذه المهمة؛ راسل صاحبه قبل استخدامه.
- **نماذج المقارنة.** نموذج [alefiury](#wav2vec2-gender-alefiury) الأكثر تنزيلًا ومرجع مفيد، لكنه مدرَّب على كتب صوتية
  إنجليزية وجاء الأدنى على FLEURS (0.876) في المقارنة المستقلة الوحيدة المتاحة.

## حدود معروفة

- **الأطفال.** أصوات الأطفال عالية الطبقة، والنماذج الثنائية تصنّفها غالبًا أنثى. وحده نموذج audEERING له فئة
  للطفل، وبطاقة EmpirioLabs تستثني الأطفال صراحةً. فمن يكتم أصوات النساء قد يجد الرسوم المتحركة للأطفال مكتومة أيضًا.
- **أصوات خارج النطاق المعتاد.** الرجل ذو الطبقة العالية، والمرأة ذات الصوت المنخفض، وكبار السن، والصياح أو الكلام
  المنفعل، كلها تقع في منطقة التداخل. قاعدة طبقة الصوت تفشل هنا أولًا، والنماذج المدرَّبة أحسن حالًا لكنها لا تسلم.
- **الغناء والتلاوة والأذان.** أغلب النماذج دُرّبت على الكلام وحده. وinaSpeechSegmenter توسم الغناء موسيقى ولا تعطيه
  جنسًا. وتذكر ورقة inaGVAD أن تحديد الجنس من الغناء أصعب منه من الكلام. والتلاوة المجوَّدة والأذان يُخرجان طبقة الصوت
  بعيدًا عن نطاق الكلام العادي.
- **تداخل المتكلمين.** المصنِّفات تفترض صوتًا واحدًا، فالمقطع الذي يجمع رجلًا وامرأة يأخذ وسمًا واحدًا. ومعيار inaGVAD
  يستبعد مواضع التداخل من التقييم، فالأرقام المنشورة لا تقول عنها شيئًا.
- **التغطية اللغوية.** أغلب بيانات التدريب إنجليزية (LibriSpeech وVoxCeleb وCommon Voice) أو فرنسية
  (inaSpeechSegmenter). وحده نموذج EmpirioLabs ينشر رقمًا على العربية، من قياس الشركة على كلام مقروء. ولا نعرف مجموعة
  اختبار عربية عامة من البث أو الأفلام أو الرسوم المتحركة، ولا تغطي الاختبارات متعددة اللغات الملايوية ولا الإندونيسية.
- **بقايا الموسيقى.** الكلام فوق الموسيقى يربك النماذج المدرَّبة على كلام نظيف، والمسار الصوتي المفصول يبقى فيه شيء من
  الآلات والصدى والتشوهات. وعلى inaGVAD كانت أسوأ نتائج inaSpeechSegmenter في إذاعات الموسيقى والقنوات العامة
  (رسوم متحركة وأفلام): خطأ تعرّف بلغ 25.5% في القنوات العامة مقابل 5.9% في الإذاعات العامة.
- **الدبلجة والأصوات المؤدّاة.** كثيرًا ما تؤدي نساء أصوات الأولاد في الرسوم المتحركة، والأصوات المعدَّلة أو المولَّدة
  آليًا شائعة على الإنترنت. كل النماذج هنا تحكم على ما يبدو عليه الصوت، لا على هوية المتكلم.
- **الأرقام غير قابلة للمقارنة.** كل بطاقة تختبر على بياناتها، وكثيرًا على المجموعة نفسها التي دُرّب عليها النموذج.
  ومقارنتنا الخاصة ينبغي أن تذكر الاستدعاء للنساء وللرجال كلًّا على حدة، مع مجموعات فرعية للعربية والأطفال والغناء.

## تفاصيل النماذج

<!-- BEGIN GENERATED: details -->
<a id="apple-speech-voice-analytics"></a>

### Apple Speech voice analytics (SFVoiceAnalytics pitch)

قواعد إشارية (طبقة الصوت) · Apple · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

يعيد مُعرِّف الكلام الأقدم من Apple طبقة الصوت ودرجة الجهر لكل إطار في كل مقطع مفرَّغ نصيًا. هذا يكفي لتخمين جنس الصوت بعتبة الطبقة دون شيفرة إضافية على iPhone وMac، لكن حساب التردد الأساسي (F0) بنفسك أبسط في الغالب وأوثق.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (Built into the OS) |
| مدمج | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> Apple (iOS وiPadOS وmacOS) — داخل نظام التشغيل; iOS 14.5+, macOS 11.3+ (SFSpeechRecognitionMetadata); speech-recognition permission |
| المدخلات | audio file or buffer through SFSpeechRecognizer; per-frame pitch, voicing, jitter and shimmer for each final transcription segment |
| الصيغ | api |
| الترخيص | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Part of the Speech framework; nothing to download or redistribute. |
| روابط | [docs](https://developer.apple.com/documentation/speech/sfvoiceanalytics) · [web](https://developer.apple.com/documentation/speech/sfvoiceanalytics/pitch) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا يأتي إلا ناتجًا جانبيًا للتعرف على الكلام: يجب أن يمنح المستخدم إذن التعرف على الكلام، ولا تصل القيم إلا مع النتائج النهائية ولا تغطي إلا المقاطع التي فرّغها المُعرِّف نصيًا، فقد لا تعيد التلاوة أو الغناء أو لغة غير مدعومة شيئًا. والطبقة لوغاريتم طبيعي لتقدير مُطبَّع لا قيمة بالهرتز، ولا توثّق Apple طريقة التطبيع، فلا تصلح عتبة 160 Hz المعتادة مباشرة. فعّل requiresOnDeviceRecognition وإلا فقد يُرسَل الصوت إلى خوادم Apple. وواجهة SpeechAnalyzer الأحدث (iOS 26) لا تعطي الطبقة. وحدود دقته هي حدود أي قاعدة تعتمد على الطبقة.

<a id="campplus-gender"></a>

### CAM++ gender classifier with confidence gate (AswanthCManoj)

مصنفات للمقطع الصوتي · AswanthCManoj (on WeSpeaker CAM++) · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج CAM++ بسبعة ملايين معامل، دُرّب مع ضجيج وثرثرة وصوت متداخل من الجنس الآخر، ويعطي ثقة معايَرة تسمح بالامتناع عن الحكم عند الشك. هو تقنيًّا الأنسب لبوابة صغيرة على الجهاز، لكن ترخيصه غير مذكور.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 7.26M · 29.7 MB (ONNX; PyTorch safetensors 29.2 MB for fine-tuning) |
| المدخلات | 16 kHz speech, one or more turns; also trained on an 8 kHz phone path |
| الصيغ | onnx, safetensors, pytorch |
| الترخيص | none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — The model card declares no licence; the base WeSpeaker CAM++ is Apache-2.0. Training sets (LibriTTS-R, VCTK, EdAcc, Kathbath) each carry their own licence. Ask the author before shipping it. |
| روابط | [weights](https://huggingface.co/AswanthCManoj/campplus-gender-classifier) · [code](https://github.com/wenet-e2e/wespeaker) |

**نتائج منشورة**

- error rate at confidence ≥ 0.9 1.97% (answers 86.1% of clips) (simulated calls, held-out speakers) · [المصدر](https://huggingface.co/AswanthCManoj/campplus-gender-classifier)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا ترخيص في البطاقة. صُمّم لكلام شبيه بالمكالمات الهاتفية، ويحكم على ما يبدو عليه الصوت لا على هوية صاحبه. وبيانات تدريبه لا تشمل العربية ولا الأطفال ولا الغناء.

<a id="ecapa-voice-gender"></a>

### ECAPA-TDNN voice gender classifier (JaesungHuh)

مصنفات للمقطع الصوتي · Jaesung Huh · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

شبكة ECAPA-TDNN صغيرة لتمثيل المتكلم مع طبقة تصنيف ثنائية، بترخيص MIT، ولها نسخة ONNX مضغوطة int8 بحجم 16 MB تعمل في المتصفح أسرع بكثير من الزمن الحقيقي. هي أول ما يُجرَّب على الهاتف وفي إضافات المتصفح.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 15.5M · 16.1 MB (int8 ONNX (v2) for transformers.js / ONNX Runtime, log-mel front end inside the graph; fp32 safetensors is 61.9 MB) |
| المدخلات | 16 kHz mono speech; the ONNX port is used on 0.75 s windows |
| الصيغ | pytorch, safetensors, onnx, transformers-js |
| الترخيص | MIT — Fine-tuned on VoxCeleb2 (celebrity interviews from YouTube); the author warns it may not represent the global population. The int8 ONNX port (Alice-Sabrina-Ivy, v2) is also MIT. |
| روابط | [code](https://github.com/JaesungHuh/voice-gender-classifier) · [weights](https://huggingface.co/JaesungHuh/voice-gender-classifier) · [onnx](https://huggingface.co/Alice-Sabrina-Ivy/voice-gender-classifier-onnx-q8-v2) |

**نتائج منشورة**

- accuracy 98.7% (VoxCeleb1 identification test split) · [المصدر](https://huggingface.co/JaesungHuh/voice-gender-classifier)
- speaker accuracy, int8 ONNX v2 100% (48/48 female, 45/45 male) (Hillenbrand vowel recordings) · [المصدر](https://huggingface.co/Alice-Sabrina-Ivy/voice-gender-classifier-onnx-q8-v2)

**السرعة**

- Desktop Chrome 150, onnxruntime-web 1.26, WASM (int8 v2): about 46–52 ms per 0.75 s window · [المصدر](https://huggingface.co/Alice-Sabrina-Ivy/voice-gender-classifier-onnx-q8-v2)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: دُرّب على مقابلات المشاهير (VoxCeleb) وأغلبها بالإنجليزية، ولا نتائج منشورة له على العربية أو أصوات الأطفال أو الغناء. شغّل نسخة int8 على WASM لا WebGPU، فبطاقتها تذكر أخطاء في WebGPU وبطئًا بأربعة أضعاف. النسخة المضغوطة الأولى فقدت شيئًا من الدقة، فاستخدم v2.

<a id="pitch-f0-heuristic"></a>

### Pitch (F0) threshold heuristic (pYIN / CREPE / autocorrelation)

قواعد إشارية (طبقة الصوت) · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

تتبّع طبقة الصوت ثم اعتبر المقطع المجهور أنثويًا إذا تجاوز وسيط التردد الأساسي (F0) نحو 160 Hz. كلفته شبه معدومة ويعمل في أي مكان، حتى في Web Audio؛ استخدمه مرشِّحًا أوليًا أو فحصًا مساعدًا، لا حكمًا نهائيًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — (pYIN and autocorrelation have no weights; CREPE / torchcrepe add a small pitch network (tiny and full sizes)) |
| المدخلات | any mono audio; frame-wise F0 in Hz plus a voiced flag |
| الصيغ | pytorch, tfjs |
| الترخيص | ISC (librosa), MIT (torchcrepe) / MIT (CREPE); none for pYIN |
| روابط | [code](https://github.com/maxrmorrison/torchcrepe) · [docs](https://librosa.org/doc/main/generated/librosa.pyin.html) · [paper](https://arxiv.org/abs/1802.06182) |

**نتائج منشورة**

- typical speaking F0 adult men 90–155 Hz, adult women 165–255 Hz (phonetics reference, not a classifier test) · [المصدر](https://en.wikipedia.org/wiki/Voice_frequency)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: قاعدة تقريبية لا نموذج مدرَّب، ولا دقة منشورة له في هذا الاستخدام. أصوات الأطفال والنساء تتداخل مع أصوات الرجال ذوي الطبقة العالية، وأصوات بعض النساء منخفضة، والرجل المنفعل أو الصائح يرتفع صوته؛ والغناء والتلاوة المجوَّدة والأذان تُخرج التردد بعيدًا عن نطاق الكلام؛ والموسيقى الخلفية أو متكلم ثانٍ يفسدان تتبع الطبقة. توقّع أخطاء كثيرة قرب العتبة.

<a id="prithivmlmods-common-voice-gender"></a>

### Common-Voice-Gender-Detection (prithivMLmods, wav2vec2-base)

مصنفات للمقطع الصوتي · prithivMLmods · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مصنِّف متوسط الحجم مبني على wav2vec2-base، بنسخ ONNX بين 66 و95 MB، وصمد جيدًا في اختبار مستقل متعدد اللغات (0.959 على FLEURS). هو الحل الوسط حين يكون ECAPA ضعيفًا ونموذج XLS-R 300M ثقيلًا، كالمعالجة المسبقة على الهاتف.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 94.6M · 66.5 MB (q4f16 ONNX; int8 95.4 MB, bnb4 84.6 MB, fp32 378 MB) |
| المدخلات | 16 kHz mono speech |
| الصيغ | safetensors, pytorch, onnx, transformers-js |
| الترخيص | Apache-2.0 — Fine-tune of facebook/wav2vec2-base-960h (English LibriSpeech pre-training) on Common Voice (CC0). An Indian-English variant (Common-Voice-Gender-Detection-IND-En, 99.46% on its own split) has the same size and ONNX builds. |
| روابط | [weights](https://huggingface.co/prithivMLmods/Common-Voice-Gender-Detection) · [onnx](https://huggingface.co/prithivMLmods/Common-Voice-Gender-Detection-ONNX) |

**نتائج منشورة**

- balanced accuracy (third party) 0.959 (FLEURS test, 12 languages (measured by EmpirioLabs)) · [المصدر](https://huggingface.co/empiriolabsai/speaker-gender)
- accuracy 98.46% (6,545 Common Voice clips (author's split)) · [المصدر](https://huggingface.co/prithivMLmods/Common-Voice-Gender-Detection)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: النموذج الأساسي مدرَّب مسبقًا على الإنجليزية وحدها. وتنبّه EmpirioLabs إلى أن مجموعة الكلام المقروء في اختبارها تشبه بيانات تدريب هذا النموذج فقد تكون نتيجته عليها مضخّمة، ورقم FLEURS أنصف.

<a id="essentia-singing-voice-gender"></a>

### Essentia singing-voice gender (Discogs-EffNet / MusiCNN / YAMNet heads)

مصنفات للمقطع الصوتي · MTG, Universitat Pompeu Fabra · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

النموذج المفتوح الوحيد هنا المدرَّب على الغناء داخل الموسيقى لا على الكلام: يحدد هل الصوت الرئيس في الأغنية لامرأة أم لرجل. جرّبه للتنبيه على الأناشيد أو الأغاني التي تؤديها نساء، وهي حالة تتعامل معها مصنِّفات الكلام وinaSpeechSegmenter بضعف.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 18.9 MB (Discogs-EffNet embedding model 18.4 MB + 0.5 MB gender head; the MusiCNN pair is about 3.3 MB) |
| المدخلات | music audio (16 kHz in Essentia), whole tracks or excerpts |
| الصيغ | tensorflow |
| الترخيص | AGPL-3.0 / CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — MTG models are CC BY-NC-SA 4.0 (proprietary licence on request); the Essentia library is AGPL-3.0. Trained on an in-house MTG collection of 3,311 full tracks. |
| روابط | [code](https://github.com/MTG/essentia) · [weights](https://essentia.upf.edu/models/classification-heads/gender/) · [docs](https://essentia.upf.edu/models.html) |

**نتائج منشورة**

- normalised accuracy, 5-fold cross-validation 85.6% (Discogs-EffNet head) (in-house MTG collection, 3,311 tracks with vocals) · [المصدر](https://essentia.upf.edu/models/classification-heads/gender/gender-discogs-effnet-1.json)
- normalised accuracy, 5-fold cross-validation 85% (MusiCNN head); 80.4% (YAMNet head) (same) · [المصدر](https://essentia.upf.edu/models.html)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يعطي وسمًا للمقطوعة كلها، فلا يحدد أين تغني المرأة داخل الأغنية، ولا يتعامل مع الثنائيات. رقم 85.6% تحقق متقاطع على مجموعة المؤلفين الخاصة (وأغلبها غربية)، ولم يُختبر على الأناشيد العربية. الأوزان غير تجارية داخل مكتبة بترخيص AGPL.

<a id="ina-speech-segmenter-gender"></a>

### inaSpeechSegmenter (speech / music / noise + female / male)

مقسّمات زمنية (من يتكلم ومتى) · INA (Doukhan et al.) · 2018 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أداة جاهزة تقسّم الملف كله إلى كلام وموسيقى وضجيج وتوسم كل مقطع كلام بأنه لامرأة أو لرجل، وقد بُنيت لقياس وقت كلام النساء في التلفاز والإذاعة. هي أسهل طريق للحصول على جدول زمني للكتم لفيديو محمَّل على الحاسوب.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 9.3 MB (keras_male_female_cnn.hdf5 6.0 MB + speech/music/noise CNN 3.2 MB) |
| المدخلات | any file ffmpeg can decode; outputs time-stamped segments |
| الصيغ | tensorflow, keras |
| الترخيص | MIT — Gender CNN trained on French speakers. The inaGVAD evaluation corpus is free for research only. |
| روابط | [code](https://github.com/ina-foss/inaSpeechSegmenter) · [weights](https://github.com/ina-foss/inaSpeechSegmenter/releases/tag/models) · [paper](https://aclanthology.org/2024.lrec-main.785/) |

**نتائج منشورة**

- female recall / IER 94.1% / 14.6% (inaGVAD test, French TV and radio) · [المصدر](https://aclanthology.org/2024.lrec-main.785.pdf)
- women's speaking-time error (Werr) -0.1 points (inaGVAD test) · [المصدر](https://aclanthology.org/2024.lrec-main.785.pdf)
- male recall 94.7% (inaGVAD test) · [المصدر](https://aclanthology.org/2024.lrec-main.785.pdf)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: نموذج الجنس فيه مدرَّب على كلام فرنسي. الغناء يُوسم موسيقى، فإنشاد المرأة لا يأخذ وسمًا بالجنس، أما الكلام فوق الموسيقى فيوسم كلامًا. يعمل بـ Python وTensorFlow فقط (لا يدعم Python 3.14)، واستعماله على الهاتف أو المتصفح يتطلب تحويل الشبكات واستخراج الخصائص بنفسك. أصعب مادة عليه كانت القنوات العامة (رسوم متحركة وأفلام): IER بلغ 25.5%.

<a id="empiriolabs-speaker-gender"></a>

### Speaker Gender (EmpirioLabs, XLS-R 300M)

مصنفات للمقطع الصوتي · EmpirioLabs · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مصنِّف مبني على wav2vec2 XLS-R 300M اختُبر على 43 لغة، وتُذكر له دقة متوازنة 0.997 على الكلام العربي المقروء، بترخيص Apache-2.0. هو الخيار الأرجح للمحتوى العربي وغير الإنجليزي على الحاسوب أو بطاقة الرسوميات أو الخادم.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 316M · 356.5 MB (int8 ONNX (scores within 0.001 of fp32 per the card); safetensors 1.26 GB) |
| المدخلات | 16 kHz mono, 2–15 s of one person speaking |
| الصيغ | safetensors, pytorch, onnx, transformers-js |
| الترخيص | Apache-2.0 — Fine-tune of facebook/wav2vec2-xls-r-300m. Card lists 43 tested languages including Arabic, Urdu, Persian, Turkish, Bengali, Uyghur and Uzbek; no Malay or Indonesian. |
| روابط | [weights](https://huggingface.co/empiriolabsai/speaker-gender) · [onnx](https://huggingface.co/empiriolabsai/speaker-gender/tree/main/onnx) · [demo](https://huggingface.co/spaces/empiriolabsai/speech-and-text-classifiers) |

**نتائج منشورة**

- balanced accuracy, Arabic 0.997 (Arabic read speech, unseen speakers (vendor-measured)) · [المصدر](https://huggingface.co/empiriolabsai/speaker-gender)
- balanced accuracy 0.973 (read speech, 40 languages (54,660 clips)) · [المصدر](https://huggingface.co/empiriolabsai/speaker-gender)
- balanced accuracy 0.971 (FLEURS test, 12 languages) · [المصدر](https://huggingface.co/empiriolabsai/speaker-gender)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: كل الأرقام من قياس الشركة نفسها وعلى كلام مقروء. تستثني البطاقة أصوات الأطفال والغناء والهمس وتداخل المتكلمين والضجيج الشديد، والنماذج الثلاثة التي تقارنها تصنّف مقاطع النساء باليابانية في FLEURS أصواتَ رجال. وحجم نسخة int8 البالغ 356 MB أكبر من أن يناسب الهاتف.

<a id="ecapa-svm-gender-griko"></a>

### SpeechBrain ECAPA embeddings + SVM gender (griko)

مصنفات للمقطع الصوتي · griko (on SpeechBrain spkrec-ecapa-voxceleb) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

طريق SpeechBrain: مُرمِّز المتكلم ECAPA المعروف مع مصنِّف SVM صغير. مفيد إن كنت تشغّل SpeechBrain أصلًا لتقسيم المتكلمين أو التعرف عليهم وتريد جنس الصوت من التمثيلات نفسها.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 100 MB (ECAPA embedding checkpoint 83.3 MB + SVM 16.7 MB (joblib)) |
| المدخلات | 16 kHz mono speech |
| الصيغ | pytorch |
| الترخيص | Apache-2.0 — SpeechBrain has no official gender model; this pairs its Apache-2.0 ECAPA speaker encoder with an SVM trained on VoxCeleb2 (1,691 speakers, balanced). |
| روابط | [weights](https://huggingface.co/griko/gender_cls_svm_ecapa_voxceleb) · [code](https://github.com/speechbrain/speechbrain) · [docs](https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb) |

**نتائج منشورة**

- accuracy 92.3% (Mozilla Common Voice v10.0 English validated test) · [المصدر](https://huggingface.co/griko/gender_cls_svm_ecapa_voxceleb)
- accuracy 98.9% (VoxCeleb2 test) · [المصدر](https://huggingface.co/griko/gender_cls_svm_ecapa_voxceleb)
- accuracy 99.6% (TIMIT test) · [المصدر](https://huggingface.co/griko/gender_cls_svm_ecapa_voxceleb)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: تنخفض دقته إلى 92.3% على الكلام المقروء الجماعي مقابل 98.9% في مجال VoxCeleb الذي دُرّب عليه. ومصنِّف SVM ملف scikit-learn، فاستخدامه على الهاتف أو المتصفح يتطلب إعادة كتابته.

<a id="wav2vec2-gender-alefiury"></a>

### wav2vec2 XLSR-53 gender recognition (alefiury)

مصنفات للمقطع الصوتي · Alef Iury · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أكثر نماذج جنس الصوت المفتوحة تنزيلًا: wav2vec2 XLSR-53 مدرَّب على كتب صوتية إنجليزية، وله نسخ ONNX جاهزة لـ transformers.js. استخدمه مرجعًا معروفًا للمقارنة، وللعربية فضّل نموذج EmpirioLabs.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 315.7M · 197 MB (q4f16 ONNX (Xenova); int8 318 MB, fp16 632 MB, fp32 safetensors 1.26 GB) |
| المدخلات | 16 kHz mono; the card's example uses 5 s clips |
| الصيغ | safetensors, pytorch, onnx, transformers-js |
| الترخيص | Apache-2.0 — Trained on LibriSpeech clean-100 (English audiobooks, CC BY 4.0). |
| روابط | [weights](https://huggingface.co/alefiury/wav2vec2-large-xlsr-53-gender-recognition-librispeech) · [onnx](https://huggingface.co/Xenova/wav2vec2-large-xlsr-53-gender-recognition-librispeech) |

**نتائج منشورة**

- balanced accuracy (third party) 0.876 (FLEURS test, 12 languages (measured by EmpirioLabs)) · [المصدر](https://huggingface.co/empiriolabsai/speaker-gender)
- balanced accuracy (third party) 0.957 (read speech, 40 languages (measured by EmpirioLabs)) · [المصدر](https://huggingface.co/empiriolabsai/speaker-gender)
- F1 0.9993 (LibriSpeech clean-100, 20% held-out split (in-domain)) · [المصدر](https://huggingface.co/alefiury/wav2vec2-large-xlsr-53-gender-recognition-librispeech)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: رقم F1 البالغ 0.9993 مقيس على مجموعة الكتب الصوتية نفسها التي دُرّب عليها. واختبار مستقل متعدد اللغات يضعه عند 0.876 على FLEURS، وهو الأدنى بين النماذج الثلاثة المقارنة هناك.

<a id="wav2vec2-base-gender-7wolf"></a>

### wav2vec2-base gender classification (7wolf)

مصنفات للمقطع الصوتي · 7wolf · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج آخر مبني على wav2vec2-base ببطاقة مولّدة آليًا. لا يستحق الاختبار إلا كنقطة مقارنة إضافية بجانب نموذج prithivMLmods الذي له الحجم نفسه وتوثيق أفضل.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 94.6M · 378 MB (fp32 safetensors; no ONNX build published) |
| المدخلات | 16 kHz mono speech |
| الصيغ | safetensors, pytorch |
| الترخيص | Apache-2.0 — Training data not stated. |
| روابط | [weights](https://huggingface.co/7wolf/wav2vec2-base-gender-classification) |

**نتائج منشورة**

- accuracy 98.92% (unstated evaluation set) · [المصدر](https://huggingface.co/7wolf/wav2vec2-base-gender-classification)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: بيانات التدريب والتقييم مجهولة، فرقم 98.92% لا يدل على الكثير.

<a id="audeering-w2v2-age-gender-6"></a>

### wav2vec2-large-robust age & gender, 6 layers (audEERING)

مصنفات للمقطع الصوتي · audEERING (Burkhardt et al.) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نسخة مختصرة بست طبقات من نموذج audEERING ذي الفئات الثلاث (امرأة، رجل، طفل)، بنحو ربع الحجم. جرّبه إن أردت فئة الطفل على المعالج، أو على الهاتف بمعالجة مسبقة بعد تحويله بنفسك إلى int8.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 90.8M · 363 MB (fp32 safetensors; no official int8 build) |
| المدخلات | 16 kHz mono speech |
| الصيغ | pytorch, safetensors |
| الترخيص | MIT / CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — Same training data as the 24-layer model, with only 6 transformer layers kept. |
| روابط | [code](https://github.com/audeering/w2v2-age-gender-how-to) · [weights](https://huggingface.co/audeering/wav2vec2-large-robust-6-ft-age-gender) · [paper](https://arxiv.org/abs/2306.16962) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: الأوزان غير تجارية. لا تذكر البطاقة دقة مستقلة لهذه النسخة الأصغر، ويُتوقع أن تكون دون نسخة الطبقات الأربع والعشرين بقليل.

<a id="vox-profile-wavlm-age-sex"></a>

### Vox-Profile WavLM-Large age & sex

مصنفات للمقطع الصوتي · Feng et al. (Vox-Profile) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج بحثي (WavLM-Large) من معيار Vox-Profile يتنبأ بالجنس والعمر معًا. لا يستحق النظر إلا على بطاقة رسوميات كرأي ثانٍ بجانب نموذج audEERING، وترخيصه يمنع الاستخدام التجاري.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 317.8M · 1271 MB (fp32 safetensors; WavLM-Large with LoRA) |
| المدخلات | 16 kHz mono speech |
| الصيغ | pytorch, safetensors |
| الترخيص | unstated / OpenRAIL (no commercial use) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — The model card lists commercial use as out of scope; the GitHub repo reports no standard licence. Trained on Common Voice, TIMIT and VoxCeleb (age-enriched). Use restrictions also exclude surveillance and privacy-invasive applications. |
| روابط | [weights](https://huggingface.co/tiantiaf/wavlm-large-age-sex) · [code](https://github.com/tiantiaf0627/vox-profile-release) · [paper](https://openreview.net/pdf?id=qmGQoZfkEN) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا تذكر البطاقة دقة صريحة، والأرقام في الورقة البحثية وحدها. وبطاقته لا تذكر إلا الإنجليزية. حجمه 1.27 GB.

<a id="audeering-w2v2-age-gender-24"></a>

### wav2vec2-large-robust age & gender, 24 layers (audEERING)

مصنفات للمقطع الصوتي · audEERING (Burkhardt et al.) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج بثلاث فئات (امرأة، رجل، طفل) مع تقدير للعمر. اختره على بطاقة الرسوميات حين تهمّك أصوات الأطفال، لأن النماذج الثنائية تميل إلى تصنيفها أنثى؛ وترخيصه غير تجاري.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 317.5M · 1270 MB (fp32 safetensors; an ONNX export is on Zenodo) |
| المدخلات | 16 kHz mono speech |
| الصيغ | pytorch, safetensors, onnx |
| الترخيص | MIT / CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — Weights are non-commercial share-alike. Trained on aGender, Mozilla Common Voice, TIMIT and VoxCeleb2. |
| روابط | [code](https://github.com/audeering/w2v2-age-gender-how-to) · [weights](https://huggingface.co/audeering/wav2vec2-large-robust-24-ft-age-gender) · [onnx](https://doi.org/10.5281/zenodo.7761387) · [paper](https://arxiv.org/abs/2306.16962) |

**نتائج منشورة**

- accuracy (female / male / child) ≥ 91.1% (aGender, Common Voice, TIMIT, VoxCeleb2 (each test set)) · [المصدر](https://arxiv.org/abs/2306.16962)
- age MAE 7.1–10.8 years (same test sets) · [المصدر](https://arxiv.org/abs/2306.16962)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: الأوزان بترخيص CC BY-NC-SA 4.0. حجمه 1.27 GB وبطيء على المعالج. لم يُختبر على العربية ولا على الغناء.
<!-- END GENERATED: details -->

</div>
