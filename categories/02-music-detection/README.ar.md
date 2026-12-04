<p align="center"><a href="README.md">English</a> · <b>العربية</b></p>

<div dir="rtl">

# <img src="../../site/icons/audio-waveform.svg" width="28" height="28" alt="كشف الموسيقى" title="كشف الموسيقى"> كشف الموسيقى

> تحديد مواضع الموسيقى لكتمها أو لتشغيل الفصل عليها فقط.

[→ كل الفئات](../../README.ar.md) · [كيف تختار](../../docs/choosing.ar.md) · [فئات الأجهزة](../../docs/device-tiers.ar.md)

## الغرض منه

يتجنّب كثير من المسلمين الاستماع إلى المعازف، وقلّما يخلو فيديو أو تسجيل صوتي اليوم من موسيقى في موضع ما: مقدّمة،
أو فاصل بين الفقرات، أو خلفية تحت درس، أو أغنية في رسوم متحركة. كاشف الموسيقى يجيب عن سؤال واحد لكل نافذة قصيرة من
الصوت: **هل هنا موسيقى؟** ثم يستعمل التطبيق الجواب في أحد أمرين:

- **تخطّي الفصل حيث لا موسيقى.** فصل الصوت البشري عن الموسيقى (انظر [إزالة الموسيقى](../01-music-removal/README.ar.md))
  هو الخطوة المكلفة. في تطبيق نقي يكلّف YAMNet نحو 1% مما يكلّفه htdemucs لكل ثانية صوت، فكل نافذة يُجيزها الكاشف
  تكاد تكون مجانية. وفي ذلك حفظ للجودة أيضًا: الفاصل إذا مرّ على كلام نظيف أو تلاوة غيّر فيهما شيئًا (htdemucs يُذهب
  بعض صدى المكان)، أما النافذة التي تُجيزها البوابة فتبقى كما هي تمامًا.
- **الكتم المباشر.** حيث تعزف الموسيقى بلا كلام (المقدّمات والخواتيم والفواصل) يكون الكتم أرخص وأنظف من الفصل.

معنى «الجودة» هنا، بحسب الأولوية:

1. **ألا تفوته موسيقى.** كل ثانية موسيقى يفوّتها الكاشف يسمعها المستخدم. وأصعب الحالات الخلفية الهادئة تحت الكلام
   والمقاطع الموسيقية القصيرة (انظر «حدود معروفة» أدناه).
2. **ألا يكتم كلامًا.** إن استُعملت النتيجة للكتم، فكل إنذار كاذب يُسكت متكلمًا.
3. **توفير العمل.** نسبة الصوت الخالي من الموسيقى التي تمرّ دون فصل.
4. **التلاوة والأذان والأناشيد بلا معازف.** أغلب النماذج هنا دُرِّبت على AudioSet، وفيها يقع الترتيل والإنشاد بجوار
   الموسيقى، فتعدّ تلاوة القرآن والأذان «موسيقى» من غير تعديل. وفهرس موجّه للمسلمين يجب أن يعامل هذا شرطًا أساسيًا لا
   حالة هامشية.

## موقعه في سلسلة المعالجة

</div>

```
الصوت ─► أحادي، إعادة تردد (16 أو 32 kHz) ─► فحص الصمت ─► كاشف الموسيقى، لكل نافذة 1–3 ثوانٍ
                                                              │
           ┌──────────────────────────────────────────────────┼─────────────────────────────┐
           ▼                                                  ▼                             ▼
   لا موسيقى: يمرّ كما هو               موسيقى بلا كلام (ويؤكد VAD): كتم      موسيقى تحت الكلام أو شك:
                                                                            فاصل الأصوات (الفئة 01)
```

<div dir="rtl">

- **قبله:** فكّ الترميز وإعادة التردد، وفحص بسيط للصمت (يتخطى نقي النوافذ الأخفض من −60 dBFS قبل تشغيل أي نموذج).
- **بعده:** الفاصل أو الكتم. وأضِف **مُهلة**: عامِل النافذة التالية لنافذة فيها موسيقى معاملة الموسيقى أيضًا، لأن
  الخلفيات تخفت ببطء. يوسّع نقي كل قرار موسيقى بمقطع أو مقطعين، ويفصل Musicless النافذة التي تلي أي نافذة غيّرها الفاصل.
- **اختياري:** كاشف كلام (VAD) مثل Silero أو WebRTC أو TEN، يُستعمل حقَّ نقض فقط، فلا يُتّخذ قرار الكتم ما دام أحد
  يتكلم. ولا يحكم VAD أبدًا بوجود موسيقى.
- **ما توفّره البوابة يتوقف على المحتوى لا على النموذج وحده.** البوابة لا تتخطى إلا نافذة كاملة. قاس نقي ذلك على شبكة
  مقاطعه: في فيديو تغلب عليه الموسيقى لم يكن ممكنًا تخطّي أكثر من 3% من المقاطع مع أن 15% من الصوت بلا موسيقى، لأن
  الفجوات الخالية منها أقصر من مقطع. وفي مدوّنة فيديو لشخص يتحدث أمكن تخطّي 46%
  ([قياس نقي](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/video-performance-plan-v2.md)).

## الاختيارات السريعة

توصيتنا الحالية لكل جهاز. الاختيار المعلَّم بـ«مرشّح» تقدير مدروس إلى أن نختبره بأنفسنا.

<!-- BEGIN GENERATED: picks -->
| الجهاز | المقترح |
|---|---|
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> الهاتف | [CED-Tiny](#ced-tiny), [YAMNet](#yamnet) |
| <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> المتصفح | [CED-Tiny](#ced-tiny), [YAMNet](#yamnet) |
| <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> معالج الحاسوب | [EfficientAT mn10](#efficientat-mn10), [PANNs CNN14](#panns-cnn14) |
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> بطاقة رسوميات / Apple silicon | [CED-Base](#ced-base) |
| <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> خادم | [CED-Base](#ced-base), [Whisper-AT](#whisper-at) |
<!-- END GENERATED: picks -->

## حسب أخف جهاز يعمل عليه النموذج جيدًا

<!-- BEGIN GENERATED: by-tier -->
- <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> **الهاتف**: [YAMNet](#yamnet), [Apple SoundAnalysis built-in classifier](#apple-soundanalysis) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [CED-Tiny](#ced-tiny), [Silero VAD](#silero-vad), [TEN VAD](#ten-vad), [WebRTC VAD](#webrtc-vad)
- <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> **المتصفح**: [CED-Mini / CED-Small](#ced-mini), [Chrome Prompt API with audio input (Gemini Nano)](#chrome-prompt-api-audio) <img src="../../site/icons/compass.svg" width="16" height="16" alt="مدمج في المتصفح" title="مدمج في المتصفح">
- <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> **معالج الحاسوب**: [inaSpeechSegmenter](#ina-speech-segmenter), [PANNs CNN14](#panns-cnn14), [EfficientAT mn04 / mn05](#efficientat-mn04), [EfficientAT mn10](#efficientat-mn10), [Essentia models (voice/instrumental and others)](#essentia-models), [Opus encoder speech/music classifier](#opus-speech-music), [PANNs MobileNetV1 / V2](#panns-mobilenet), [pyannote segmentation-3.0](#pyannote-segmentation-3), [sherpa-onnx Zipformer audio tagging](#sherpa-zipformer-audio-tagging), [TVSM CRNN (speech and music activity)](#tvsm-crnn), [inaVAMOS](#inavamos), [PretrainedSED frame_mn06 / frame_mn10](#pretrainedsed-mn06)
- <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> **بطاقة رسوميات / Apple silicon**: [AST (Audio Spectrogram Transformer)](#ast), [BEATs](#beats), [CED-Base](#ced-base), [Dasheng (base)](#dasheng-base), [EfficientAT mn40 (and mn20 / mn30)](#efficientat-mn40), [HTS-AT](#hts-at), [LAION CLAP](#laion-clap), [MS-CLAP (Microsoft CLAP)](#ms-clap), [MTUCI MusicDetection (WavLM)](#mtuci-music-detection), [PaSST](#passt), [Whisper-AT](#whisper-at)
<!-- END GENERATED: by-tier -->

## المقارنة

<!-- BEGIN GENERATED: table -->
| النموذج | النوع | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> | <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> | <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> | <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> | <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> | الحجم | أبرز نتيجة | الترخيص | الحالة |
|---|---|---|---|---|---|---|---|---|---|---|
| [YAMNet](#yamnet) | تصنيف صوتي عام (AudioSet) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 3.7M · 4.1 MB | music F1 (frame-level) 90.3 (MIREX2015 + OpenBMAT + Seyerlehner (mean)) | Apache-2.0 | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا |
| [Apple SoundAnalysis built-in classifier](#apple-soundanalysis) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> | تصنيف صوتي عام (AudioSet) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | labels 303, incl. music, singing, choir_singing, humming, speech; no chant label | Apple SDK terms <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [CED-Tiny](#ced-tiny) | تصنيف صوتي عام (AudioSet) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 5.5M · 6.7 MB | AudioSet mAP 48.1 (AudioSet eval (AS-2M training)) | GPL-3.0 / Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Silero VAD](#silero-vad) | كشف وجود الكلام | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 2.2 MB | speech F1 95.0 (InaGVAD test (French TV and radio)) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [TEN VAD](#ten-vad) | كشف وجود الكلام | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 0.3 MB | — | Apache-2.0 with Agora conditions <img src="../../site/icons/file-text.svg" width="16" height="16" alt="شروط خاصة" title="شروط خاصة"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [WebRTC VAD](#webrtc-vad) | كشف وجود الكلام | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | BSD-3-Clause | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [CED-Mini / CED-Small](#ced-mini) | تصنيف صوتي عام (AudioSet) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 9.6M · 10.9 MB | AudioSet mAP 49.0 (AudioSet eval (AS-2M training)) | GPL-3.0 / Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Chrome Prompt API with audio input (Gemini Nano)](#chrome-prompt-api-audio) <img src="../../site/icons/compass.svg" width="16" height="16" alt="مدمج في المتصفح" title="مدمج في المتصفح"> | تضمين صوت ونص (بلا تدريب مسبق) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | — | Browser API (W3C WebML CG draft) / Proprietary (Gemini Nano, not downloadable) <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [inaSpeechSegmenter](#ina-speech-segmenter) | تقسيم الكلام والموسيقى | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 3.2 MB | music F1 (frame-level) 67.8 (MIREX2015 + OpenBMAT + Seyerlehner (mean)) | MIT | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس |
| [PANNs CNN14](#panns-cnn14) | تصنيف صوتي عام (AudioSet) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 80.8M · 327 MB | music F1 (frame-level) 91.3 (MIREX2015 + OpenBMAT + Seyerlehner (mean)) | MIT / CC-BY-4.0 | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس |
| [EfficientAT mn04 / mn05](#efficientat-mn04) | تصنيف صوتي عام (AudioSet) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 0.98M | AudioSet mAP 43.2 (AudioSet eval) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [EfficientAT mn10](#efficientat-mn10) | تصنيف صوتي عام (AudioSet) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 4.88M | AudioSet mAP 47.1 (AudioSet eval) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Essentia models (voice/instrumental and others)](#essentia-models) | تقسيم الكلام والموسيقى | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | AGPL-3.0 / CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Opus encoder speech/music classifier](#opus-speech-music) | تقسيم الكلام والموسيقى | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | BSD-3-Clause | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [PANNs MobileNetV1 / V2](#panns-mobilenet) | تصنيف صوتي عام (AudioSet) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 4.8M · 23.6 MB | AudioSet mAP 38.9 (AudioSet eval) | MIT / CC-BY-4.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [pyannote segmentation-3.0](#pyannote-segmentation-3) | كشف وجود الكلام | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 1.5M · 5.9 MB | speech F1 89.7 (InaGVAD test (French TV and radio)) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [sherpa-onnx Zipformer audio tagging](#sherpa-zipformer-audio-tagging) | تصنيف صوتي عام (AudioSet) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 111 MB | — | Apache-2.0 / not stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [TVSM CRNN (speech and music activity)](#tvsm-crnn) | تقسيم الكلام والموسيقى | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 0.83M · 3.3 MB | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [inaVAMOS](#inavamos) | تقسيم الكلام والموسيقى | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 80 MB | music F1 (frame-level) 92.9 (MIREX2015 + OpenBMAT + Seyerlehner (mean)) | Pantagruel Research-only License <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [PretrainedSED frame_mn06 / frame_mn10](#pretrainedsed-mn06) | تصنيف صوتي عام (AudioSet) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 1.62M · 5.5 MB | Qur'an recitation + adhan chunks passed (not called music) 71 of 97 (73.2%) (EveryAyah Al-Fatiha (3 reciters) + 1 adhan, Naqi gate settings) | MIT | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [AST (Audio Spectrogram Transformer)](#ast) | تصنيف صوتي عام (AudioSet) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 87M · 51.4 MB | AudioSet mAP 45.9 (weight-averaged checkpoint) (AudioSet eval) | BSD-3-Clause | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [BEATs](#beats) | تصنيف صوتي عام (AudioSet) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 90M | AudioSet mAP 50.6 (ensemble) (AudioSet eval (AS-2M, no external data)) | MIT / not stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [CED-Base](#ced-base) | تصنيف صوتي عام (AudioSet) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 86M · 86.9 MB | AudioSet mAP 50.0 (AudioSet eval (AS-2M training)) | GPL-3.0 / Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Dasheng (base)](#dasheng-base) | تصنيف صوتي عام (AudioSet) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 86M · 342 MB | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [EfficientAT mn40 (and mn20 / mn30)](#efficientat-mn40) | تصنيف صوتي عام (AudioSet) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 68.4M | AudioSet mAP 48.7 (mn40_as_ext) (AudioSet eval) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [HTS-AT](#hts-at) | تصنيف صوتي عام (AudioSet) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 31M | AudioSet mAP 47.1 (ensemble 48.7) (AudioSet eval) | MIT / not stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [LAION CLAP](#laion-clap) | تضمين صوت ونص (بلا تدريب مسبق) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 34.3 MB | ESC-50 zero-shot accuracy about 90% (ESC-50) | CC0-1.0 / Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [MS-CLAP (Microsoft CLAP)](#ms-clap) | تضمين صوت ونص (بلا تدريب مسبق) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 690 MB | — | MIT / MS-PL <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [MTUCI MusicDetection (WavLM)](#mtuci-music-detection) | تقسيم الكلام والموسيقى | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 380 MB | EER 2.5–3% (authors' test set) | CC-BY-NC-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [PaSST](#passt) | تصنيف صوتي عام (AudioSet) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | AudioSet mAP 47.6 (passt_s_swa_p16_128_ap476) (AudioSet eval) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Whisper-AT](#whisper-at) | تصنيف صوتي عام (AudioSet) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | AudioSet mAP 42.1 (large-v1); tiny 36.5 (AudioSet eval) | BSD-2-Clause | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |

<sub>مولَّد من `data/models/` بواسطة `scripts/build.py`. <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> <img src="../../site/icons/compass.svg" width="16" height="16" alt="مدمج في المتصفح" title="مدمج في المتصفح"> <img src="../../site/icons/windows.svg" width="16" height="16" alt="ويندوز" title="ويندوز"> مدمج في Apple / أندرويد / المتصفح / ويندوز. <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> عملي · <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> يعمل مع قيود · <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> غير عملي · <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> غير معروف. الترخيص: <img src="../../site/icons/file-text.svg" width="16" height="16" alt="شروط خاصة" title="شروط خاصة"> شروط خاصة · <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> حقوق متروكة (copyleft) · <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> غير تجاري · <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> غير واضح · <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> مغلق.</sub>
<!-- END GENERATED: table -->

الأرقام مأخوذة من الورقة البحثية لكل نموذج أو بطاقته أو من مشاريعنا الشقيقة، على مجموعات بيانات وأجهزة مختلفة،
فقارن داخل المصدر الواحد لا بين الصفوف. مقارنتنا الموحّدة مخطط لها: انظر [قائمة الاختبار](../../docs/test-queue.ar.md).

## كيف تختار

**بحسب الجهاز**

- <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> **الهاتف: [YAMNet](#yamnet) أو [CED-Tiny](#ced-tiny).** YAMNet هو النموذج الوحيد هنا الذي استُخدم فعليًا في
  تطبيق شقيق: يشغّله نقي قبل الفصل على Android وApple وWindows، بنحو 3.6 ms للنافذة على Galaxy S23. ويغلّف مصنِّف
  الصوت في MediaPipe النموذج نفسه لـAndroid وiOS والويب. عدِّل قائمة فئاته قبل استعماله (القسم التالي). أما CED-Tiny
  فمرشّح: ملف ONNX حجمه 6.7 MB ودقته mAP 48.1 مقابل 30.6 لـYAMNet، وله نسخة int8 في sherpa-onnx. شيفرة تدريبه بترخيص
  GPL، لكن الأوزان وملف ONNX بترخيص Apache-2.0، فانشر ملف ONNX مع شيفرة تشغيل من عندك. وإن كنت تستطيع تصدير نموذج
  PyTorch بنفسك، فـ[EfficientAT mn04/mn05](#efficientat-mn04) (ترخيص MIT، نحو مليون معامل) خيار صغير قوي آخر. وعلى
  iPhone وMac لا يحتاج [SoundAnalysis](#apple-soundanalysis) إلى أي تنزيل، وليس فيه فئة Chant، لكن لم يقِسه أحد على
  التلاوة.
- <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> **المتصفح: YAMNet أو CED-Tiny.** YAMNet عبر `@mediapipe/tasks-audio`، وCED-Tiny عبر ONNX Runtime Web. ولتجربة
  الأوصاف النصية في المتصفح، فمُرمِّز الصوت المضغوط في LAION CLAP حجمه 34 MB. ويعمل Musicless حاليًا على شبكة CNN صغيرة
  مدرَّبة لهذه المهمة بعينها (الخلفيات الهادئة، والمقاطع القصيرة، وبودكاستات وخطب عربية حقيقية):
  [ieasybooks/musicless#64](https://github.com/ieasybooks/musicless/pull/64).
- <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> **معالج الحاسوب: [EfficientAT mn10](#efficientat-mn10) بوابةً، و[PANNs CNN14](#panns-cnn14) حَكَمًا.** دقة mn10
  تبلغ mAP 47.1 بـ4.9 مليون معامل (مرشّح). أما CNN14 فأكبر من أن يكون بوابة مباشرة، لكن نقي وMusicless كليهما
  يستعملانه خارج التشغيل الحي مرجعًا يحدّد ما يُعدّ موسيقى، ونسخته `DecisionLevelMax` تعطي توقيتًا لكل إطار. ولإيجاد المقاطع
  الطويلة التي فيها موسيقى فقط لكتمها، يعمل [inaSpeechSegmenter](#ina-speech-segmenter) على الملفات كاملة من سطر الأوامر.
  و[TVSM](#tvsm-crnn) يعطي نشاط الكلام ونشاط الموسيقى كلًّا على حدة، فهو حَكَم مستقل جيد.
- <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> **بطاقة رسوميات / Apple silicon: [CED-Base](#ced-base).** دقته mAP 50.0 مع ملف ONNX بترخيص Apache-2.0. ودقة BEATs
  وPaSST وAST قريبة منه، وBEATs وDasheng أساسان جيدان إن أردت تدريب طبقة تصنيف خاصة بك.
- <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> **الخادم: CED-Base، أو [Whisper-AT](#whisper-at) إن كنت تفرّغ النصوص أصلًا.** يضيف Whisper-AT وسوم الموسيقى إلى
  تفريغ Whisper بأقل من 1% حسابًا إضافيًا. ولـ[inaVAMOS](#inavamos) أفضل نتائج منشورة لكشف الموسيقى هنا، لكن ترخيصه
  بحثي فقط.

**مباشر أم بمعالجة مسبقة**

- **حجم النافذة يحدّد التأخير.** ينظر YAMNet إلى 0.96 ثانية، وCED وAST إلى ما يصل إلى 10 ثوانٍ، ويقرّر نقي لكل مقطع
  طوله 2.6 ثانية، وMusicless لكل نافذة طولها 11.9 ثانية. في التشغيل المباشر إما أن تؤخّر الصوت بمقدار نافذة مع زمن
  الاستدلال، وإما أن تقبل سماع أول كل مقطع موسيقي قبل أن يعمل الكتم أو الفاصل.
- **النوافذ القصيرة تلتقط المقاطع القصيرة، والطويلة أثبت.** للاستخدام المباشر شغّل مصنِّفًا صغيرًا على نوافذ ثانية واحدة
  بخطوة نصف ثانية، مع مُهلة نافذة أو اثنتين. وفي المعالجة المسبقة يعطي نموذج يعمل لكل إطار ([PretrainedSED](#pretrainedsed-mn06)
  كل 40 ms، وinaVAMOS كل 20 ms، وTVSM كل 0.19 ثانية) حدودًا أدق، ويمكنك تنعيم القرارات على الملف كله.
- **السرعة نادرًا ما تكون المشكلة.** كل نموذج من فئة الهاتف هنا يعمل في بضعة أجزاء من الألف من الثانية للنافذة، أما
  الفاصل الذي يليه فيكلّف 100 إلى 1000 ضعف.

**التلاوة والأذان والأناشيد**

تضع مصنِّفات AudioSet فئات Chant وMantra وSinging وChoir وA capella وMiddle Eastern music تحت الموسيقى أو بجوارها. وقد
قاس نقي أثر ذلك: بقائمة فئاته (كتلة الموسيقى مع الفئات 24–32: الغناء والجوقة وChant وMantra والدندنة…) وعتبة 0.15،
لم يُجِز YAMNet **أيًّا من 97** مقطعًا من تلاوة القرآن (العفاسي والحصري والمنشاوي) والأذان، وكانت الفئة الأعلى Chant
في 19 ملفًا من 22 ([اختبار بوابة نقي](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/gate-t0.md)).
وهذه الحلول من الأرخص إلى الأكثر جهدًا:

1. **عدِّل قائمة الفئات.** حذف Chant وMantra أجاز 37% من التلاوة دون أي تكلفة، ولم تتغير النتائج على مدوّنة فيديو
   إنجليزية. لكنه لا يحلّ مشكلة الأذان، إذ يسجّل فيه Music أيضًا 0.45. والأفضل أن تبني القرار على فئات **الآلات**
   (Musical instrument وPercussion وGuitar وPiano وDrum…) وتعامل الغناء والترتيل والكلام صوتًا بشريًا؛ ففاصل الأصوات
   يُبقي الأصوات البشرية على كل حال، فلا تحتاج البوابة إلا إلى إيجاد الآلات.
2. **استعمل نموذجًا بوسوم أدق.** PretrainedSED `frame_mn06`، المدرَّب على وسوم AudioSet لكل إطار، أجاز 73% من التلاوة
   نفسها.
3. **اضبط العتبات على محتواك.** خفّض نقي عتبته من 0.15 إلى 0.10 بعد أن فاته مقطعان فيهما موسيقى سجّلا 0.11–0.13،
   وأعلى درجة سجّلها مدخلٌ بلا موسيقى كانت 0.024. وأغلب التلاوة سجّلت أعلى من الاثنتين بكثير (Chant بين 0.8 و0.99 في آيات كثيرة)، فالعتبة وحدها
   لا تفصل التلاوة عن الموسيقى.
4. **جرّب الأوصاف النصية.** مع [LAION CLAP](#laion-clap) قارِن «تلاوة قرآن» و«غناء بلا آلات» بـ«غناء مع آلات موسيقية»
   و«كلام مع موسيقى خلفية». لم يُختبر هذا بعد، فقِسه قبل الاعتماد عليه.
5. **درِّب نموذجك.** درِّب طبقة صغيرة (يكفي غالبًا مصنِّف خطي) على تضمينات CED أو EfficientAT أو BEATs، ببيانات من التلاوة
   (EveryAyah) والأذان والأناشيد بلا معازف والأناشيد بالدف والأغاني والكلام. لا يوجد اليوم نموذج عام يميّز الترتيل من
   الغناء.

والأناشيد بالدف قرار مستقل: كل كاشف هنا سيعدّ الدف «موسيقى» لأنه آلة إيقاعية. بعض المستخدمين يقبله وبعضهم لا يقبله،
فاجعله خيارًا ظاهرًا في الإعدادات لا عتبة خفية.

**كلفة الخطأ.** إن أرسلت البوابة تلاوةً إلى الفاصل خطأً، عولجت التلاوة وتأثرت قليلًا لكنها تبقى. أما إن عدّت قاعدةُ
*الكتم* التلاوةَ أو الأذان موسيقى فستُسكتهما. لا تكتم أبدًا بناءً على درجة «Music» في AudioSet وحدها: اشترط أن يقرّ
كاشف الكلام بعدم وجود كلام، وأن تأتي الدرجة من فئات الآلات.

## حدود معروفة

- **الخلفية الهادئة تحت الكلام والمقاطع القصيرة هي الحالة الصعبة.** في نقي سجّل مقطعان من مدوّنة فيديو فيهما نحو ثانية من
  الموسيقى 0.11–0.13 فقط على YAMNet، أي تحت عتبة 0.15، فبقيا بلا فصل حتى خُفّضت العتبة إلى 0.10. أما خلفية هادئة
  أخفض من الكلام بـ 20 dB فسجّلت 0.000–0.018، ولا تلتقطها أي عتبة
  ([music-modes](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/music-modes.md)). وجرّب
  Musicless نموذج YAMNet وقواعد إشارية يدوية، فأخطأ كلاهما الخلفيات الهادئة والمقاطع القصيرة
  ([musicless#61](https://github.com/ieasybooks/musicless/pull/61)). وكثير من موسيقى البثّ الحقيقي يعزف تحت الكلام أو
  المؤثرات، وهناك تضعف المصنِّفات التي تحكم على المقطع كله.
- **كشف الكلام ليس كشفًا للموسيقى.** Silero وWebRTC VAD وTEN VAD وpyannote تجيب عن «هل يتكلم أحد؟»، وقد تعزف الموسيقى
  في الوقت نفسه، بل قد تجعل الآلاتُ أو الغناءُ كاشفَ الكلام يظن أن هناك كلامًا. استعمله حقَّ نقض قبل الكتم فقط.
- **مقسِّمات الكلام والموسيقى تختلف في معنى «الاثنين معًا».** يَسِم inaSpeechSegmenter الكلام فوق الموسيقى كلامًا (درجة F1
  للموسيقى عنده على OpenBMAT هي 45.4)، ولهذا رفضه Musicless. أما inaVAMOS وTVSM فيعطيان الكلام والموسيقى كلًّا على حدة.
- **الغناء موسيقى عند كل كاشف هنا، وصوت بشري عند كل فاصل أصوات.** الأغنية بالآلات تذهب إلى الفاصل، فيزيل الآلات ويُبقي
  الغناء. وإن أردت إزالة الغناء أيضًا فهذا نموذج آخر (انظر [إزالة الموسيقى](../01-music-removal/README.ar.md)).
- **الأرقام غير قابلة للمقارنة المباشرة.** مقياس mAP على AudioSet يقيس تصنيف 527 فئة صوتية، لا إيجاد الموسيقى تحت الكلام.
  والجدول المشترك الوحيد لكشف الموسيقى هنا (MIREX2015 وOpenBMAT وSeyerlehner) نشره مؤلفو inaVAMOS، ونموذجهم مدرَّب
  على أجزاء التدريب من مجموعات البيانات نفسها.
- **اختبارات المشاريع الشقيقة صغيرة.** اختبار بوابة نقي استعمل مدوّنة فيديو إنجليزية واحدة طولها 4.5 دقائق، و21 آية
  بأصوات ثلاثة قرّاء وأذانًا واحدًا، وهاتفًا واحدًا (Galaxy S23). ولا يوجد اختبار في أي مكان يغطي الدروس العربية ذات
  الخلفيات الموسيقية أو الأناشيد أو محتوى الأطفال.
- **التراخيص.** كل نماذج AudioSet مدرَّبة على مقاطع من YouTube. ترخيص inaVAMOS بحثي فقط، ونماذج Essentia وكاشف MTUCI
  غير تجارية، وشيفرة تدريب CED بترخيص GPL، وأوزان BEATs وHTS-AT بلا ترخيص معلن. انظر تفاصيل كل نموذج أدناه.

## تفاصيل النماذج

<!-- BEGIN GENERATED: details -->
<a id="yamnet"></a>

### YAMNet

تصنيف صوتي عام (AudioSet) · Google (Plakal, Ellis) · 2019 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا

مصنِّف AudioSet صغير وأوسعها دعمًا في بيئات التشغيل، ويستخدمه نقي بوابةً للموسيقى قبل الفصل على أندرويد وأجهزة Apple وويندوز. اختره بوابةً على الهاتف أو المتصفح، لكن عدِّل قائمة الفئات أولًا كي لا يعدّ التلاوة موسيقى.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 3.7M · 4.1 MB (MediaPipe TFLite 4.1 MB; Naqi's trimmed fp32 ONNX (scores only) is 16.1 MB; community fp16 ONNX 7.5 MB. Qualcomm AI Hub and STMicro publish device-optimised builds.) |
| المدخلات | 16 kHz mono, 0.96 s windows (0.48 s hop); 521 AudioSet classes |
| الصيغ | tensorflow, tflite, mediapipe, onnx, tfjs |
| الترخيص | Apache-2.0 — Trained on AudioSet (YouTube clips). MediaPipe wrapper is Apache-2.0 too. |
| روابط | [code](https://github.com/tensorflow/models/tree/master/research/audioset/yamnet) · [tflite](https://huggingface.co/litert-community/MediaPipe-AudioClassifier-YAMNet) · [onnx](https://huggingface.co/audiojs/yamnet) · [docs](https://developers.google.com/edge/mediapipe/solutions/audio/audio_classifier) |

**نتائج منشورة**

- music F1 (frame-level) 90.3 (MIREX2015 + OpenBMAT + Seyerlehner (mean)) — Music class with a tuned threshold; table published by the inaVAMOS authors · [المصدر](https://github.com/ina-foss/inaVAMOS)
- Qur'an recitation + adhan chunks passed (not called music) 0 of 97 (0%) (EveryAyah Al-Fatiha (3 reciters) + 1 adhan, Naqi gate settings) — Top class Chant on 19 of 22 files; without Chant/Mantra 36 of 97 (37.1%) pass · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/gate-t0.md)
- music recall 0.978 (4.5 min English vlog, PANNs judge (Naqi)) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/gate-t0.md)
- AudioSet mAP 30.6 (AudioSet eval) · [المصدر](https://github.com/tensorflow/models/tree/master/research/audioset/yamnet)

**السرعة**

- Galaxy S23, ONNX Runtime XNNPACK 4 threads: 3.6 ms per 0.975 s window (sustained p50) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/baseline-2026-10.md)
- M3 Mac, ONNX Runtime XNNPACK 4 threads: 1.5 ms per window (Core ML 1.1 ms, but 0.7–1.0 s compile) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/apple-port/spec-inference-apple.md)
- Pixel 6, CPU (MediaPipe): 12.3 ms per window · [المصدر](https://developers.google.com/edge/mediapipe/solutions/audio/audio_classifier)

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/core/src/main/kotlin/com/haithamassoli/naqi/audio/MusicGate.kt) (مستخدم فعليًا), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/naqi/Audio/MusicGate.swift) (مستخدم فعليًا), [Naqi (Windows)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/windows/scripts/stage-models.sh) (مستخدم فعليًا), [Musicless](https://github.com/ieasybooks/musicless/pull/61) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يصنّف تلاوة القرآن والأذان موسيقى: بقائمة فئات نقي (كتلة الموسيقى مع الغناء والجوقة وChant وMantra) لم يمرّ أي مقطع تلاوة. حذف Chant وMantra يُمرّر 37% لكنه لا يُمرّر الأذان (Music 0.45). وتفوته الخلفية الموسيقية الهادئة تحت الكلام: في نقي سجّلت خلفية أخفض من الكلام بـ 20 dB بين 0.000 و0.018، ومرّ مقطعان فيهما موسيقى (0.11–0.13) تحت العتبة القديمة 0.15، فخُفّضت إلى 0.10. ورفضه Musicless لأنه يفوّت الخلفيات الهادئة والمقاطع القصيرة. أدنى mAP بين المصنِّفات الحديثة.

<a id="apple-soundanalysis"></a>

### Apple SoundAnalysis built-in classifier

تصنيف صوتي عام (AudioSet) · Apple · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مصنِّف الأصوات المدمج في أجهزة Apple، مجاني على كل iPhone وMac. اختره بوابةً على iOS أو macOS دون تنزيل نموذج؛ ولا توجد فيه فئة Chant، فاختبر كيف يصنّف التلاوة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (Built into the OS (SNClassifierIdentifierVersion1).) |
| مدمج | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> Apple (iOS وiPadOS وmacOS) — داخل نظام التشغيل; iOS 15+, macOS 12+ |
| المدخلات | any sample rate; configurable window duration |
| الصيغ | api |
| الترخيص | Apple SDK terms <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Part of iOS 15+ / macOS 12+; nothing to download or redistribute. |
| روابط | [docs](https://developer.apple.com/documentation/soundanalysis) |

**نتائج منشورة**

- labels 303, incl. music, singing, choir_singing, humming, speech; no chant label · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/model-benchmark-plan.md)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يعمل على منصات Apple فقط (يُحسب Mac ضمن الحواسيب). لا توجد أرقام دقة منشورة. أدرجه نقي مرشّحًا ولم يقِسه في التطبيق.

<a id="ced-tiny"></a>

### CED-Tiny

تصنيف صوتي عام (AudioSet) · Dinkel et al. (Xiaomi) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مصنِّف محوِّل بـ5.5 مليون معامل، الأعلى mAP في فئة حجمه، ومعه ملف ONNX جاهز. اختره بوابةً على الهاتف أو المتصفح إن أردت دقة أعلى من YAMNet دون تصدير أي شيء بنفسك.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 5.5M · 6.7 MB (Official fp32 ONNX on Hugging Face; sherpa-onnx ships an int8 build with Android, iOS and desktop examples.) |
| المدخلات | 16 kHz mono, 64 mel bands, variable length (no padding to 10 s needed) |
| الصيغ | pytorch, onnx, safetensors |
| الترخيص | GPL-3.0 / Apache-2.0 — Training code is GPL-3.0; the Hugging Face weights and ONNX file are Apache-2.0, so running the ONNX with your own inference code avoids the GPL. Trained on AudioSet (YouTube clips). |
| روابط | [code](https://github.com/RicherMans/CED) · [weights](https://huggingface.co/mispeech/ced-tiny) · [paper](https://arxiv.org/abs/2308.11957) · [onnx](https://github.com/k2-fsa/sherpa-onnx/releases/tag/audio-tagging-models) |

**نتائج منشورة**

- AudioSet mAP 48.1 (AudioSet eval (AS-2M training)) · [المصدر](https://huggingface.co/mispeech/ced-tiny)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لم يُقَس بعد على هاتف ولا على التلاوة. يُخرج فئات AudioSet نفسها التي يُخرجها YAMNet، فمشكلة فئتَي Chant وSinging قائمة فيه أيضًا.

<a id="silero-vad"></a>

### Silero VAD

كشف وجود الكلام · Silero · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف الكلام المفتوح الصغير المعتاد، وله حزمة مستخدمة على نطاق واسع في المتصفح. اختره للإجابة عن «هل يتكلم أحد؟»، مثلًا لمنع قاعدة الكتم من كتم الكلام؛ وهو لا يكشف الموسيقى.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 2.2 MB (v6 ONNX 2.2 MB (a 16 kHz-only ONNX is 1.25 MB); JIT 2.2 MB.) |
| المدخلات | 8 or 16 kHz mono, 32 ms chunks (512 samples at 16 kHz) |
| الصيغ | pytorch, onnx |
| الترخيص | MIT |
| روابط | [code](https://github.com/snakers4/silero-vad) · [web](https://github.com/ricky0123/vad) |

**نتائج منشورة**

- speech F1 95.0 (InaGVAD test (French TV and radio)) · [المصدر](https://github.com/ina-foss/inaVAMOS)

**السرعة**

- 1 CPU thread: under 1 ms per 30+ ms chunk · [المصدر](https://github.com/snakers4/silero-vad)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ليس كاشفًا للموسيقى. قد ترفع الآلات والغناء احتمال الكلام عنده، فغياب الكلام لا يعني غياب الموسيقى، ووجود الكلام لا يعني غيابها.

<a id="ten-vad"></a>

### TEN VAD

كشف وجود الكلام · TEN framework (Agora) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف كلام صغير جدًا بزمن استجابة منخفض، وله نسخ لـAndroid وiOS وWASM. لا تختره إلا إن لم يكفِك زمن استجابة Silero وناسبتك شروط الترخيص.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 0.3 MB (WASM library 277 KB; native libraries up to about 731 KB.) |
| المدخلات | 16 kHz mono, 10 or 16 ms frames |
| الصيغ | cpp, wasm |
| الترخيص | Apache-2.0 with Agora conditions <img src="../../site/icons/file-text.svg" width="16" height="16" alt="شروط خاصة" title="شروط خاصة"> — Apache-2.0 plus extra terms: you may not deploy it in a way that competes with Agora's offerings. Read the LICENSE before shipping. |
| روابط | [code](https://github.com/TEN-framework/ten-vad) |

**السرعة**

- Intel Xeon, CPU: RTF 0.0086 (Silero 0.0127 on the same machine) · [المصدر](https://github.com/TEN-framework/ten-vad)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يكشف الكلام فقط لا الموسيقى. استبعده نقي بسبب شرط عدم المنافسة.

<a id="webrtc-vad"></a>

### WebRTC VAD

كشف وجود الكلام · Google (WebRTC project) · 2011 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

كاشف الكلام التقليدي من WebRTC، تكلفة تشغيله شبه معدومة. استخدمه خط أساس رخيصًا فقط؛ Silero وTEN VAD أدق منه.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — (A small GMM in C, no model file.) |
| المدخلات | 8–48 kHz mono, 10/20/30 ms frames |
| الصيغ | cpp |
| الترخيص | BSD-3-Clause — py-webrtcvad wrapper is MIT. |
| روابط | [code](https://webrtc.googlesource.com/src) · [docs](https://github.com/wiseman/py-webrtcvad) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ليس كاشفًا للموسيقى، ويميل إلى عدّ الموسيقى كلامًا.

<a id="ced-mini"></a>

### CED-Mini / CED-Small

تصنيف صوتي عام (AudioSet) · Dinkel et al. (Xiaomi) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

الأحجام المتوسطة من CED. اختر Mini بوابةً في المتصفح أو على الحاسوب إن فاتت Tiny أشياء كثيرة، وSmall قريب من Base بربع حجمه.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 9.6M · 10.9 MB (CED-Mini ONNX 10.9 MB. CED-Small: 22M params, ONNX 22.8 MB, mAP 49.6.) |
| المدخلات | 16 kHz mono, 64 mel bands, variable length |
| الصيغ | pytorch, onnx, safetensors |
| الترخيص | GPL-3.0 / Apache-2.0 — Weights and ONNX are Apache-2.0, so running the ONNX with your own inference code avoids the GPL; only the training code is GPL-3.0. |
| روابط | [code](https://github.com/RicherMans/CED) · [weights](https://huggingface.co/mispeech/ced-mini) · [paper](https://arxiv.org/abs/2308.11957) · [onnx](https://github.com/k2-fsa/sherpa-onnx/releases/tag/audio-tagging-models) |

**نتائج منشورة**

- AudioSet mAP 49.0 (AudioSet eval (AS-2M training)) · [المصدر](https://huggingface.co/mispeech/ced-mini)

<a id="chrome-prompt-api-audio"></a>

### Chrome Prompt API with audio input (Gemini Nano)

تضمين صوت ونص (بلا تدريب مسبق) · Google · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

يقبل Gemini Nano المدمج في Chrome الصوت أيضًا، ويذكر سجل Chrome Platform Status تصنيف الأحداث الصوتية من حالات استخدامه. يمكنك أن تسأل «هل يحتوي هذا المقطع على موسيقى أو غناء؟» عن مقطع قصير، دون تدريب مسبق، من صفحة أو إضافة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (Nothing to ship; Chrome downloads Gemini Nano once.) |
| مدمج | <img src="../../site/icons/compass.svg" width="16" height="16" alt="مدمج في المتصفح" title="مدمج في المتصفح"> مدمج في المتصفح — داخل المتصفح; Desktop Chrome 148+ with a GPU of more than 4 GB VRAM (audio input needs a GPU); 22 GB free disk |
| المدخلات | Text plus audio (AudioBuffer, ArrayBufferView, Blob) |
| الصيغ | api |
| الترخيص | Browser API (W3C WebML CG draft) / Proprietary (Gemini Nano, not downloadable) <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — The model is downloaded by Chrome on first use and shared across sites. |
| روابط | [docs](https://developer.chrome.com/docs/ai/prompt-api) · [demo](https://chrome.dev/web-ai-demos/mediarecorder-audio-prompt) · [web](https://chromestatus.com/feature/5134603979063296) · [code](https://github.com/webmachinelearning/prompt-api) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: نموذج لغوي عام لا مصنف صوتي: لا طوابع زمنية لكل إطار ولا درجات، ولا دقة منشورة لكشف الموسيقى. يحتاج إدخال الصوت إلى بطاقة رسوميات (لا بديل بالمعالج)، وفي Chrome لسطح المكتب فقط. وكل استدعاء بطيء مقارنة بمصنف مخصص مثل YAMNet، فهو أنسب رأيًا ثانيًا على مقاطع أشار إليها كاشف رخيص.

<a id="ina-speech-segmenter"></a>

### inaSpeechSegmenter

تقسيم الكلام والموسيقى · Doukhan et al. (INA, France) · 2018 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس

أسهل مقسِّم مفتوح للكلام والموسيقى والضجيج، ومعه أداة سطر أوامر للملفات كاملة. اختره خارج التشغيل الحي لإيجاد المقاطع الطويلة التي فيها موسيقى فقط فتكتمها، لا لكشف الموسيقى تحت الكلام.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 3.2 MB ('smn' engine (speech / music / noise). Gender models are a separate download.) |
| المدخلات | 16 kHz mono via ffmpeg; any media file |
| الصيغ | tensorflow, keras |
| الترخيص | MIT — Models ship inside the MIT package; trained on French TV and radio. |
| روابط | [code](https://github.com/ina-foss/inaSpeechSegmenter) |

**نتائج منشورة**

- music F1 (frame-level) 67.8 (MIREX2015 + OpenBMAT + Seyerlehner (mean)) — OpenBMAT 45.4: speech over music is labelled speech · [المصدر](https://github.com/ina-foss/inaVAMOS)
- speech F1 94.3 (InaGVAD test (French TV and radio)) · [المصدر](https://github.com/ina-foss/inaVAMOS)
- MIREX 2018 speech detection 1st place · [المصدر](https://github.com/ina-foss/inaSpeechSegmenter)

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/video-performance-plan-v2.md) (مُقاس), [Musicless](https://github.com/ieasybooks/musicless/pull/61) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: بحسب تصميمه، يُوسَم الكلام فوق الموسيقى كلامًا ويُوسَم الغناء موسيقى. لهذا رفضه Musicless، واستخدمه نقي فقط لقياس نسبة الموسيقى في الفيديو. يعمل على TensorFlow فقط بلا نسخة للهاتف.

<a id="panns-cnn14"></a>

### PANNs CNN14

تصنيف صوتي عام (AudioSet) · Kong et al. (University of Surrey, ByteDance) · 2020 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس

مصنِّف CNN كبير ودقيق يستخدمه نقي وMusicless خارج التشغيل الحي حَكَمًا مرجعيًا لسؤال «هل هذه موسيقى؟». اختره على الحاسوب لتوسيم البيانات أو لفحص بوابة أخرى، ونسخة DecisionLevelMax تعطي توقيتًا لكل إطار.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 80.8M · 327 MB (Cnn14 fp32 checkpoint. Variants: Cnn14_16k (mAP 43.8, 16 kHz input), Cnn14_DecisionLevelMax (frame-level output every 10 ms, mAP 38.5), Wavegram-Logmel-Cnn14 (43.9), ResNet38 (43.4).) |
| المدخلات | 32 kHz mono (16 kHz variant available), clip-level or 10 ms frames |
| الصيغ | pytorch |
| الترخيص | MIT / CC-BY-4.0 — Weights on Zenodo under CC BY 4.0; trained on AudioSet (YouTube clips). |
| روابط | [code](https://github.com/qiuqiangkong/audioset_tagging_cnn) · [weights](https://zenodo.org/records/3987831) · [paper](https://arxiv.org/abs/1912.10211) |

**نتائج منشورة**

- music F1 (frame-level) 91.3 (MIREX2015 + OpenBMAT + Seyerlehner (mean)) — Music class with a tuned threshold; table published by the inaVAMOS authors · [المصدر](https://github.com/ina-foss/inaVAMOS)
- AudioSet mAP 43.1 (AudioSet eval) · [المصدر](https://github.com/qiuqiangkong/audioset_tagging_cnn)

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/gate-t0.md) (مُقاس), [Musicless](https://github.com/ieasybooks/musicless/pull/64) (مُقاس)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: أكبر من أن يكون بوابة على الهاتف أو المتصفح (327 MB). ويُبقيه Musicless حَكَمًا خارج التشغيل الحي لا بوابة، لأن المصنِّف على مستوى المقطع لا يُعتمد عليه في الخلفيات الهادئة والمقاطع القصيرة تحت الكلام. وككل مصنِّفات AudioSet، توقَّع أن تُصنَّف التلاوة والأناشيد بلا معازف في فئة Chant أو Singing.

<a id="efficientat-mn04"></a>

### EfficientAT mn04 / mn05

تصنيف صوتي عام (AudioSet) · Schmid, Koutini, Widmer (JKU Linz) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أصغر مصنِّفات AudioSet المفيدة (نحو مليون معامل)، وبدقة mAP أعلى بكثير من YAMNet بسُدس حسابه. اختر أحدها بوابةً على الهاتف أو المتصفح إن استطعت تصديره بنفسك.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 0.98M (mn04: 0.98M params, 0.11 GMACs. mn05: 1.43M, 0.16 GMACs, mAP 44.3. Dynamic dymn04: 1.97M, 0.12 GMACs, mAP 45.0.) |
| المدخلات | 32 kHz mono, 128 mel bands, 10 ms hop |
| الصيغ | pytorch |
| الترخيص | MIT — Weights are release assets of the MIT repo; trained on AudioSet (YouTube clips) with knowledge distillation from transformer ensembles. |
| روابط | [code](https://github.com/fschmid56/EfficientAT) · [paper](https://arxiv.org/abs/2211.04772) |

**نتائج منشورة**

- AudioSet mAP 43.2 (AudioSet eval) · [المصدر](https://github.com/fschmid56/EfficientAT)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا توجد نسخة ONNX أو TFLite رسمية، ويجب إعادة كتابة حساب طيف mel بتردد 32 kHz على الجهاز. ويرث مشكلة فئات AudioSet نفسها مع التلاوة والأناشيد كما في YAMNet (لم تُختبر).

<a id="efficientat-mn10"></a>

### EfficientAT mn10

تصنيف صوتي عام (AudioSet) · Schmid, Koutini, Widmer (JKU Linz) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مصنِّف مبني على MobileNetV3 بدقة تقارب المحوّلات (mAP 47.1) بـ4.9 مليون معامل. اختره بوابةً على الحاسوب، أو على هاتف يحتمل أكثر قليلًا من mn04.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 4.88M (0.54 GMACs. Cheaper variants with a longer hop or fewer mels exist (e.g. hop 20 ms: 0.27 GMACs, mAP 45.6). Dynamic dymn10: 10.6M, 0.58 GMACs, mAP 47.7.) |
| المدخلات | 32 kHz mono, 128 mel bands, 10 ms hop |
| الصيغ | pytorch |
| الترخيص | MIT — Trained on AudioSet (YouTube clips). |
| روابط | [code](https://github.com/fschmid56/EfficientAT) · [paper](https://arxiv.org/abs/2211.04772) |

**نتائج منشورة**

- AudioSet mAP 47.1 (AudioSet eval) · [المصدر](https://github.com/fschmid56/EfficientAT)

**السرعة**

- M3 Mac, host CPU (frame-level mn10 from PretrainedSED): 12.4 ms per 2.6 s chunk — planning figure · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/model-benchmark-plan.md)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: متاح بصيغة PyTorch فقط، والتصدير وحساب طيف mel عليك. يُخرج نتيجة لكل مقطع، فلتحديد التوقيت شغّله على نوافذ قصيرة متداخلة أو استخدم نسخة PretrainedSED ذات المخرجات لكل إطار.

<a id="essentia-models"></a>

### Essentia models (voice/instrumental and others)

تقسيم الكلام والموسيقى · Music Technology Group, Universitat Pompeu Fabra · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مجموعة كبيرة من مصنِّفات الموسيقى من MTG؛ رأس voice_instrumental يجيب عن «هل فيه صوت بشري؟» لا «هل فيه موسيقى؟». اختره للبحث لا لتطبيق منشور، بسبب الترخيص.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — (Many small TensorFlow graphs: classifier heads (voice_instrumental, voice gender, danceability…) on top of embeddings such as Discogs-EffNet, MusiCNN, VGGish, YAMNet, MAEST.) |
| المدخلات | 16 kHz mono (most heads) |
| الصيغ | tensorflow, tfjs, onnx |
| الترخيص | AGPL-3.0 / CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — MTG model weights are CC BY-NC-SA 4.0; Essentia and essentia.js are AGPL-3.0. |
| روابط | [docs](https://essentia.upf.edu/models.html) · [code](https://github.com/MTG/essentia) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: دُرِّب غالبًا على مجموعات موسيقية، فسلوكه على الكلام والدروس والتلاوة غير معروف. ترخيصه غير تجاري ويشترط المشاركة بالمثل.

<a id="opus-speech-music"></a>

### Opus encoder speech/music classifier

تقسيم الكلام والموسيقى · Xiph.Org (Valin et al.) · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مشفِّر Opus يحسب أصلًا احتمال الموسيقى لكل إطار ليختار طريقة الترميز. استخدمه خط أساس شبه مجاني تقارن به البوابات الحقيقية.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — (A tiny neural network inside the Opus encoder.) |
| المدخلات | 48 kHz PCM fed to the Opus encoder; one value per frame |
| الصيغ | cpp |
| الترخيص | BSD-3-Clause — Part of libopus. The opus_sm tool that exposes the probability has no stated licence. |
| روابط | [code](https://github.com/xiph/opus) · [demo](https://people.xiph.org/~xiphmont/demo/opus/demo3.shtml) · [docs](https://github.com/jzombi/opus_sm) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: صُمِّم لاختيار طريقة الترميز لا لكشف الموسيقى تحت الكلام، ولا توجد له أرقام دقة منشورة. وتحتاج إلى تعديل المشفِّر أو تغليفه (كما يفعل opus_sm) لقراءة القيمة.

<a id="panns-mobilenet"></a>

### PANNs MobileNetV1 / V2

تصنيف صوتي عام (AudioSet) · Kong et al. (University of Surrey, ByteDance) · 2020 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نماذج PANNs صغيرة من عائلة CNN14 نفسها. تجاوزها غيرها: EfficientAT وCED يبلغان mAP أعلى بالحجم نفسه أو أصغر، فلا تخترها إلا إن كنت تستخدم شيفرة PANNs أصلًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 4.8M · 23.6 MB (MobileNetV1 (4.8M, 3.6 G multiply-adds); MobileNetV2 is 4.1M, 20.8 MB, mAP 38.3. Cnn10 (25 MB, mAP 38.0) is a similar-size plain CNN.) |
| المدخلات | 32 kHz mono, clip-level |
| الصيغ | pytorch |
| الترخيص | MIT / CC-BY-4.0 — Trained on AudioSet (YouTube clips). |
| روابط | [code](https://github.com/qiuqiangkong/audioset_tagging_cnn) · [weights](https://zenodo.org/records/3987831) · [paper](https://arxiv.org/abs/1912.10211) |

**نتائج منشورة**

- AudioSet mAP 38.9 (AudioSet eval) · [المصدر](https://github.com/qiuqiangkong/audioset_tagging_cnn)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: متاحة بصيغة PyTorch فقط، وعليك تصديرها إلى ONNX أو TFLite ونقل حساب طيف mel بتردد 32 kHz بنفسك.

<a id="pyannote-segmentation-3"></a>

### pyannote segmentation-3.0

كشف وجود الكلام · pyannote (Bredin et al.) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج لتقسيم المتكلمين يعطي أيضًا نشاط الكلام والكلام المتداخل. اختره فحصًا ثانيًا لـ«لا كلام هنا» قبل كتم مقطع، إن كنت تستخدم pyannote أصلًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 1.5M · 5.9 MB |
| المدخلات | 16 kHz mono, 10 s windows |
| الصيغ | pytorch, onnx |
| الترخيص | MIT — Hugging Face download is gated behind accepting the conditions. |
| روابط | [weights](https://huggingface.co/pyannote/segmentation-3.0) · [code](https://github.com/pyannote/pyannote-audio) · [onnx](https://github.com/k2-fsa/sherpa-onnx/releases/tag/speaker-segmentation-models) |

**نتائج منشورة**

- speech F1 89.7 (InaGVAD test (French TV and radio)) · [المصدر](https://github.com/ina-foss/inaVAMOS)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ليس كاشفًا للموسيقى. دقته (precision) أدنى من Silero على صوت البثّ في جدول INA.

<a id="sherpa-zipformer-audio-tagging"></a>

### sherpa-onnx Zipformer audio tagging

تصنيف صوتي عام (AudioSet) · k2-fsa (Next-gen Kaldi) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مصنِّف AudioSet مبني على Zipformer ومُعَدّ لـsherpa-onnx، مع أمثلة لـAndroid وWearOS. لا يستحق النظر إلا إن كان تطبيقك يستخدم sherpa-onnx للكلام أصلًا؛ وإلا فـCED-Tiny من صفحة الإصدار نفسها أصغر.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 111 MB (zipformer-small archive 111 MB (includes fp32 and int8); full zipformer archive 301 MB.) |
| المدخلات | 16 kHz mono |
| الصيغ | onnx |
| الترخيص | Apache-2.0 / not stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — sherpa-onnx is Apache-2.0; the release assets carry no separate licence. Trained on AudioSet. |
| روابط | [code](https://github.com/k2-fsa/sherpa-onnx) · [weights](https://github.com/k2-fsa/sherpa-onnx/releases/tag/audio-tagging-models) · [docs](https://k2-fsa.github.io/sherpa/onnx/audio-tagging/index.html) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا توجد قيمة mAP منشورة ولا ترخيص للأوزان.

<a id="tvsm-crnn"></a>

### TVSM CRNN (speech and music activity)

تقسيم الكلام والموسيقى · Hung et al. (Georgia Tech, Netflix) · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

شبكة CRNN صغيرة دُرِّبت على مزج تلفزيوني حقيقي، تُخرج نشاط الكلام ونشاط الموسيقى كلًّا على حدة، فالموسيقى تحت الحوار وسم أساسي فيها. اختره حَكَمًا مستقلًا خارج التشغيل الحي، أو لإيجاد المقاطع التي فيها موسيقى فقط لكتمها.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 0.83M · 3.3 MB (Inference .pt 3.3 MB; Lightning checkpoints 10.6 MB (cue-sheet and pseudo-label variants).) |
| المدخلات | mel spectrogram; speech and music activity every ~0.19 s |
| الصيغ | pytorch |
| الترخيص | Apache-2.0 — Checkpoints are in the Apache-2.0 repo (git-lfs); trained on the TVSM dataset (1,600 h of TV audio, Apache-2.0). |
| روابط | [code](https://github.com/biboamy/TVSM-dataset) · [paper](https://asmp-eurasipjournals.springeropen.com/articles/10.1186/s13636-022-00253-8) |

**السرعة**

- M3 Mac, CPU: about 100 ms per 2.6 s chunk — planning figure · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/model-benchmark-plan.md)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: شيفرة PyTorch Lightning من مستودع بحثي، بلا تصدير للهاتف. دُرِّب على تلفزيون ناطق بالإنجليزية، ولم تُختبر عليه التلاوة والأناشيد.

<a id="inavamos"></a>

### inaVAMOS

تقسيم الكلام والموسيقى · Pelloin, Bekkali, Dehak, Doukhan (INA, France) · 2026 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

خليفة inaSpeechSegmenter من INA (2026): كاشفان منفصلان للكلام والموسيقى كل 20 ms، فيُخرج كلامًا أو موسيقى أو كلامًا مع موسيقى. أفضل أرقام منشورة لكشف الموسيقى هنا؛ اختره للبحث والتوسيم خارج التشغيل الحي فقط.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 80 MB (About 80 MB for both detectors (shared music2vec CNN plus first transformer layer, with small MLP heads).) |
| المدخلات | 16 kHz mono; decisions every 20 ms, 30 s windows |
| الصيغ | pytorch, safetensors |
| الترخيص | Pantagruel Research-only License <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — Research and non-commercial use only; the licence also covers models distilled from its outputs. Music model trained on the train splits of MIREX2015, OpenBMAT and Seyerlehner. |
| روابط | [code](https://github.com/ina-foss/inaVAMOS) · [weights](https://huggingface.co/ina-foss/ssl-music-detection-music2vec) · [paper](https://lrec.elra.info/lrec2026-main-802) |

**نتائج منشورة**

- music F1 (frame-level) 92.9 (MIREX2015 + OpenBMAT + Seyerlehner (mean)) — OpenBMAT 89.9; its own test splits, scored by its authors · [المصدر](https://github.com/ina-foss/inaVAMOS)
- speech F1 97.1 (InaGVAD test (French TV and radio)) · [المصدر](https://github.com/ina-foss/inaVAMOS)

**السرعة**

- RTX 3080 Laptop GPU: 257× real time (speech + music) · [المصدر](https://github.com/ina-foss/inaVAMOS)
- laptop CPU (Core i9-11950H): about 30× real time · [المصدر](https://github.com/ina-foss/inaVAMOS)

**استُخدم في**: [Musicless](https://github.com/ieasybooks/musicless/pull/61) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ترخيصه بحثي فقط، ولهذا رفضه Musicless، ويقيّد أيضًا النماذج المدرَّبة على مخرجاته. كاشف الموسيقى فيه يستجيب للغناء كغيره، ولم تُختبر التلاوة. دُرِّب وقُيِّم على بيانات بثّ فرنسية وغربية.

<a id="pretrainedsed-mn06"></a>

### PretrainedSED frame_mn06 / frame_mn10

تصنيف صوتي عام (AudioSet) · Schmid et al. (JKU Linz) · 2024 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

نموذج صغير جدًا لكشف الأحداث الصوتية لكل إطار، دُرِّب على وسوم AudioSet الدقيقة زمنيًا، فيكشف الموسيقى تحت الحوار كل 40 ms. في اختبار نقي مرّر 73% من التلاوة بينما لم يمرّر YAMNet شيئًا؛ اختره إن كان يجب ألا تُمَسّ التلاوة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 1.62M · 5.5 MB (frame_mn06: 1.6M params; Naqi's ONNX export (CNN and head on a mel input) is 5.5 MB. frame_mn10: 3.8M. The same repo has frame-level BEATs, ATST-F and fPaSST checkpoints for offline use.) |
| المدخلات | 16 kHz mono mel spectrogram; 447 AudioSet-Strong classes every 40 ms |
| الصيغ | pytorch, onnx |
| الترخيص | MIT — Checkpoints are release assets of the MIT repo, no separate weights licence. Trained on AudioSet Strong (YouTube clips). |
| روابط | [code](https://github.com/fschmid56/PretrainedSED) · [paper](https://arxiv.org/abs/2409.09546) |

**نتائج منشورة**

- Qur'an recitation + adhan chunks passed (not called music) 71 of 97 (73.2%) (EveryAyah Al-Fatiha (3 reciters) + 1 adhan, Naqi gate settings) — YAMNet passes 0 of 97 on the same set · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/gate-t0.md)
- music recall 0.978 (4.5 min English vlog, PANNs judge (Naqi)) — but 66 of 116 chunks sent to separation vs 60 for YAMNet · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/gate-t0.md)

**السرعة**

- Mac host, ONNX Runtime CPU (idle): 8.8 ms per 2.6 s chunk (YAMNet 15.3 ms on the same host) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/fast-lane-results.md)

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/gate-t0.md) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لم يعتمده نقي: عند الاستدعاء نفسه أرسل إلى الفصل صوتًا أكثر بـ10% في مدوّنة فيديو إنجليزية (وعتبته ضُبطت على المقطع نفسه). تصديره إلى ONNX بمدخل الموجة يفشل بسبب STFT، فيجب حساب طيف mel خارج النموذج. وما زال يعامل 27% من التلاوة معاملة الموسيقى.

<a id="ast"></a>

### AST (Audio Spectrogram Transformer)

تصنيف صوتي عام (AudioSet) · Gong, Chung, Glass (MIT) · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أشهر مصنِّف محوِّل، ويعمل بسطر واحد عبر transformers.js. اختره لفحص دقيق في المتصفح مع WebGPU أو حَكَمًا خارج التشغيل الحي؛ وهو أبطأ من أن يكون بوابة مباشرة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 87M · 51.4 MB (transformers.js ONNX: q4f16 51.4 MB, uint8 90 MB, fp16 174 MB, fp32 347 MB. Params from the ViT-Base design (unverified).) |
| المدخلات | 16 kHz mono, 10.24 s clips, 128 mel bands |
| الصيغ | pytorch, safetensors, onnx, transformers-js |
| الترخيص | BSD-3-Clause — Trained on AudioSet (YouTube clips); initialised from ImageNet ViT weights. |
| روابط | [code](https://github.com/YuanGongND/ast) · [weights](https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593) · [onnx](https://huggingface.co/Xenova/ast-finetuned-audioset-10-10-0.4593) · [paper](https://arxiv.org/abs/2104.01778) |

**نتائج منشورة**

- AudioSet mAP 45.9 (weight-averaged checkpoint) (AudioSet eval) · [المصدر](https://github.com/YuanGongND/ast)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: مدخله ثابت بطول 10 ثوانٍ مع 1212 رقعة، فهو أثقل بأضعاف من CED بدقة مماثلة.

<a id="beats"></a>

### BEATs

تصنيف صوتي عام (AudioSet) · Chen et al. (Microsoft) · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مُرمِّز صوتي قوي مدرَّب ذاتيًا، يُستخدم كثيرًا مستخرِجًا للسمات قبل الضبط الدقيق. اختره على بطاقة الرسوميات إن أردت تدريب طبقة خاصة بك تميّز التلاوة من الموسيقى فوق سمات صوتية عامة جيدة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 90M (ViT-Base size (approximate). Pre-trained and AudioSet fine-tuned checkpoints for iter1–iter3+.) |
| المدخلات | 16 kHz mono, 128 mel bands |
| الصيغ | pytorch |
| الترخيص | MIT / not stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — The unilm repo is MIT; checkpoints are OneDrive downloads with no separate licence. Trained on AudioSet. |
| روابط | [code](https://github.com/microsoft/unilm/tree/master/beats) · [paper](https://arxiv.org/abs/2212.09058) |

**نتائج منشورة**

- AudioSet mAP 50.6 (ensemble) (AudioSet eval (AS-2M, no external data)) · [المصدر](https://arxiv.org/abs/2212.09058)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا ترخيص معلنًا للأوزان. ثقيل على المعالج. وتوجد نسخة من BEATs تُخرج نتائج لكل إطار، مدرَّبة على وسوم دقيقة زمنيًا، ضمن PretrainedSED.

<a id="ced-base"></a>

### CED-Base

تصنيف صوتي عام (AudioSet) · Dinkel et al. (Xiaomi) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أدق مصنِّف منفرد هنا مع ملف ONNX بترخيص متساهل. اختره للتوسيم خارج التشغيل الحي وحَكَمًا مرجعيًا على بطاقة رسوميات أو خادم، أو أساسًا لتدريب طبقة تميّز التلاوة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 86M · 86.9 MB (Official fp32 ONNX.) |
| المدخلات | 16 kHz mono, 64 mel bands, variable length |
| الصيغ | pytorch, onnx, safetensors |
| الترخيص | GPL-3.0 / Apache-2.0 — Weights and ONNX are Apache-2.0, so running the ONNX with your own inference code avoids the GPL; only the training code is GPL-3.0. |
| روابط | [code](https://github.com/RicherMans/CED) · [weights](https://huggingface.co/mispeech/ced-base) · [paper](https://arxiv.org/abs/2308.11957) · [demo](https://huggingface.co/spaces/mispeech/ced-base) |

**نتائج منشورة**

- AudioSet mAP 50.0 (AudioSet eval (AS-2M training)) · [المصدر](https://huggingface.co/mispeech/ced-base)

<a id="dasheng-base"></a>

### Dasheng (base)

تصنيف صوتي عام (AudioSet) · Dinkel et al. (Xiaomi) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مُرمِّز كبير مدرَّب ذاتيًا يجمع الكلام والموسيقى وأصوات البيئة في تمثيل واحد. اختره أساسًا لمصنِّف خاص بالكلام والموسيقى والتلاوة على بطاقة رسوميات أو خادم.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 86M · 342 MB (base safetensors (params from the ViT-Base design, unverified). Larger sizes go up to 1.2B.) |
| المدخلات | 16 kHz mono |
| الصيغ | pytorch, safetensors |
| الترخيص | Apache-2.0 — Self-supervised on 272k hours of mixed audio. |
| روابط | [code](https://github.com/RicherMans/Dasheng) · [weights](https://huggingface.co/mispeech/dasheng-base) · [paper](https://arxiv.org/abs/2406.06992) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: نُشر مُرمِّزًا فقط، فتحتاج إلى تدريب طبقة تصنيف فوقه أو إيجاد واحدة.

<a id="efficientat-mn40"></a>

### EfficientAT mn40 (and mn20 / mn30)

تصنيف صوتي عام (AudioSet) · Schmid, Koutini, Widmer (JKU Linz) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نماذج EfficientAT العريضة، للتوسيم خارج التشغيل الحي حين تهمّ الدقة أكثر من الحجم. اختر dymn20 أو mn40 معلِّمًا أو حَكَمًا رخيصًا على بطاقة الرسوميات.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 68.4M (mn40: 68.4M, 8.0 GMACs. mn20: 17.9M, 2.1 GMACs, mAP 47.8. mn30: 39.1M, mAP 48.2. dymn20: 40.0M, 2.2 GMACs, mAP 49.1. A 9-model ensemble reaches 49.8.) |
| المدخلات | 32 kHz mono, 128 mel bands |
| الصيغ | pytorch |
| الترخيص | MIT — Trained on AudioSet (YouTube clips). |
| روابط | [code](https://github.com/fschmid56/EfficientAT) · [paper](https://arxiv.org/abs/2211.04772) |

**نتائج منشورة**

- AudioSet mAP 48.7 (mn40_as_ext) (AudioSet eval) · [المصدر](https://github.com/fschmid56/EfficientAT)

<a id="hts-at"></a>

### HTS-AT

تصنيف صوتي عام (AudioSet) · Chen et al. (UC San Diego, ByteDance) · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

محوِّل صوتي بنمط Swin، تعطي طبقته الدلالية مواضع الأحداث لكل إطار. وهو المُرمِّز الصوتي داخل LAION CLAP؛ لا تختره مباشرة إلا إن احتجت إلى قدرته على تحديد المواضع.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 31M |
| المدخلات | 32 kHz mono, 10 s clips |
| الصيغ | pytorch |
| الترخيص | MIT / not stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — Repo is MIT; checkpoints are a Google Drive download with no separate licence. Trained on AudioSet. |
| روابط | [code](https://github.com/RetroCirce/HTS-Audio-Transformer) · [paper](https://arxiv.org/abs/2202.00874) |

**نتائج منشورة**

- AudioSet mAP 47.1 (ensemble 48.7) (AudioSet eval) · [المصدر](https://arxiv.org/abs/2202.00874)

<a id="laion-clap"></a>

### LAION CLAP

تضمين صوت ونص (بلا تدريب مسبق) · LAION (Wu, Chen et al.) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

يقيس تطابق الصوت مع أوصاف نصية، فتستطيع أن تسأل عن «تلاوة قرآن» أو «غناء بلا آلات» أو «غناء مع آلات» أو «كلام مع موسيقى خلفية» دون تدريب. اختره لتختبر هل تفصل الأوصاف النصية التلاوة والأناشيد عن الموسيقى قبل أن تدرّب أي شيء.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 34.3 MB (transformers.js quantised audio encoder 34 MB (fp16 60 MB); text prompts can be embedded once ahead of time. Full PyTorch model 615 MB; larger_clap_music_and_speech 776 MB.) |
| المدخلات | 48 kHz mono, 10 s |
| الصيغ | pytorch, onnx, transformers-js |
| الترخيص | CC0-1.0 / Apache-2.0 — Trained on LAION-Audio-630K and AudioSet-derived captions. |
| روابط | [code](https://github.com/LAION-AI/CLAP) · [weights](https://huggingface.co/laion/clap-htsat-unfused) · [onnx](https://huggingface.co/Xenova/clap-htsat-unfused) · [paper](https://arxiv.org/abs/2211.06687) |

**نتائج منشورة**

- ESC-50 zero-shot accuracy about 90% (ESC-50) · [المصدر](https://github.com/LAION-AI/CLAP)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لم يُختبر على التلاوة، ونتائجه بلا تدريب تتأثر بصياغة الوصف وتحتاج إلى عتبة تُضبط على بياناتك. وهو أثقل من المصنِّف للنافذة نفسها.

<a id="ms-clap"></a>

### MS-CLAP (Microsoft CLAP)

تضمين صوت ونص (بلا تدريب مسبق) · Elizalde et al. (Microsoft) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج Microsoft للصوت والنص، بديل لـLAION CLAP في الأوصاف النصية بلا تدريب. لا تختره إلا للتحقق من نتائج LAION CLAP خارج التشغيل الحي.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 690 MB (2023 weights 690 MB; 2022 weights 2.3 GB.) |
| الصيغ | pytorch |
| الترخيص | MIT / MS-PL <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — Weights under the Microsoft Public License (weak copyleft). The GitHub repo is archived. |
| روابط | [code](https://github.com/microsoft/CLAP) · [weights](https://huggingface.co/microsoft/msclap) · [paper](https://arxiv.org/abs/2309.05767) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: الأوزان بترخيص MS-PL والمستودع مؤرشف، واستبعده نقي بسبب الترخيص.

<a id="mtuci-music-detection"></a>

### MTUCI MusicDetection (WavLM)

تقسيم الكلام والموسيقى · lab260 / MTUCI (Borodin et al.) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مصنِّف ثنائي يجيب «هل في هذا المقطع موسيقى؟»، بُني لتنقية بيانات الكلام، وهو قريب من سؤال بوابة الموسيقى. اختره خارج التشغيل الحي على بطاقة رسوميات لفرز المقاطع كاملة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 380 MB (safetensors and ONNX, both about 380 MB; WavLM Base+ backbone.) |
| المدخلات | 16 kHz mono clip; one 'contains music' probability per file |
| الصيغ | pytorch, safetensors, onnx |
| الترخيص | CC-BY-NC-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — Fine-tuned from microsoft/wavlm-base-plus on Russian speech-dataset material. |
| روابط | [weights](https://huggingface.co/lab260/MusicDetection) · [code](https://github.com/lab260ru/balalaika) · [paper](https://arxiv.org/abs/2507.13563) |

**نتائج منشورة**

- EER 2.5–3% (authors' test set) · [المصدر](https://huggingface.co/lab260/MusicDetection)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يعمل على مستوى المقطع فقط بلا توقيت. ترخيصه غير تجاري. كبير قياسًا بمهمته. دُرِّب على مواد روسية، ولم تُختبر عليه التلاوة.

<a id="passt"></a>

### PaSST

تصنيف صوتي عام (AudioSet) · Koutini, Schlüter, Eghbal-zadeh, Widmer (JKU Linz) · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

محوِّل صوتي دُرِّب بأسلوب patchout، وهو المعلِّم الذي تعلّمت منه نماذج EfficientAT. اختره حَكَمًا أو معلِّمًا خارج التشغيل الحي؛ أما على الجهاز فتلاميذه من EfficientAT أفضل.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — (ViT-Base size; several stride variants.) |
| المدخلات | 32 kHz mono, 10 s clips, 128 mel bands |
| الصيغ | pytorch |
| الترخيص | Apache-2.0 — Weights are release assets of the Apache-2.0 repo; trained on AudioSet, initialised from ImageNet DeiT. |
| روابط | [code](https://github.com/kkoutini/PaSST) · [paper](https://arxiv.org/abs/2110.05069) |

**نتائج منشورة**

- AudioSet mAP 47.6 (passt_s_swa_p16_128_ap476) (AudioSet eval) · [المصدر](https://github.com/kkoutini/PaSST)

<a id="whisper-at"></a>

### Whisper-AT

تصنيف صوتي عام (AudioSet) · Gong et al. (MIT) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج Whisper مع طبقة لتصنيف الأصوات، فتمريرة واحدة تعطي النص المفرَّغ ووسوم الموسيقى معًا. اختره على الخادم إن كنت تفرّغ الدروس أو الخطب لعمل الترجمة النصية أصلًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — (Adds a 3.8M (tiny) to 40M (large) tagging head on top of a frozen Whisper model.) |
| المدخلات | 16 kHz mono; tags every 10 s by default (any multiple of 0.4 s) |
| الصيغ | pytorch |
| الترخيص | BSD-2-Clause — Sits on OpenAI Whisper (MIT). Tagging head trained on AudioSet. |
| روابط | [code](https://github.com/YuanGongND/whisper-at) · [paper](https://arxiv.org/abs/2307.03183) |

**نتائج منشورة**

- AudioSet mAP 42.1 (large-v1); tiny 36.5 (AudioSet eval) · [المصدر](https://github.com/YuanGongND/whisper-at)

**السرعة**

- any (relative): under 1% extra over Whisper transcription · [المصدر](https://arxiv.org/abs/2307.03183)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: دقته أدنى من المصنِّفات المتخصصة، ونافذة الوسوم واسعة. لا يستحق إلا إن كان Whisper يعمل أصلًا.
<!-- END GENERATED: details -->

</div>
