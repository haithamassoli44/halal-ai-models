<p align="center"><a href="built-in.md">English</a> · <b>العربية</b></p>

<div dir="rtl">

# النماذج المدمجة في كل منصة

بعض النماذج لا تحتاج إلى تنزيل ولا إلى تضمينها في تطبيقك. فـApple تضعها داخل iOS وmacOS، وGoogle تضعها داخل
أندرويد (AICore) أو توصلها عبر خدمات Google Play، وللمتصفح Chrome ولويندوز نماذجهما أيضًا. تجمع هذه الصفحة كل ما في
الفهرس منها حسب المنصة. وتظهر في جداول الفئات بعلامة: 🍎 Apple · 🤖 أندرويد · 🧭 المتصفح · 🪟 ويندوز.

وفي [الجدول التفاعلي](https://haithamassoli44.github.io/halal-ai-models/?lang=ar&platform=*) استخدم مرشّح **مدمج في**.

## لماذا تستخدمها

- **لا تنزيل.** يبقى التطبيق صغيرًا ويعمل من أول فتح.
- **سريعة على ذلك الجهاز.** تضبطها الشركة لشرائحها (المحرك العصبي في Apple، وTPU في Pixel، ووحدة NPU في أجهزة Copilot+).
- **مجانية**، وتحدّثها الشركة مع النظام.

## ما يجب الانتباه له

- **صندوق مغلق.** لا دقة منشورة، ولا بيانات تدريب معروفة، ولا تستطيع إصلاح خطئها. قِسها على مقاطعك قبل أن تعتمد
  عليها (في [أداة القياس](../bench/README.ar.md) مكان لكل منها).
- **تتغير بين إصدارات النظام.** وجد نقي أن المراجعة 4 من كاشف الوجوه في Apple Vision (iOS 27) أبطأ من المراجعة 3
  ووجدت وجوهًا أقل قليلًا. ثبّت المراجعة إن سمحت الواجهة بذلك.
- **منصة واحدة فقط.** تحتاج نموذجًا آخر في غيرها. فنقي يستخدم ML Kit على أندرويد، وApple Vision على أجهزة Apple،
  وYuNet على ويندوز والويب.
- **بعضها مقيّد.** بإعداد يفعّله المستخدم (Sensitive Content Analysis)، أو بإذن خاص من الشركة، أو بقائمة أجهزة
  (Gemini Nano وApple Intelligence وأجهزة Copilot+)، أو بالمنطقة أو اللغة.
- **شروط الاستخدام.** ترخيصها 🔒 مغلق: استدعاؤها مجاني لكنها ليست ملكك لتنسخها. وML Kit حزمة مغلقة، فالتطبيق
  الذي يستخدمها لا يُقبل في F-Droid.

## من أين يأتي النموذج

| المصدر | المعنى |
|---|---|
| داخل نظام التشغيل | جزء من iOS أو macOS أو ويندوز أو AICore في أندرويد. لا شيء منه في تطبيقك. |
| خدمات Google Play | خدمات Google Play تنزّل النموذج وتحدّثه، وفي تطبيقك عميل صغير فقط. لا يعمل على الهواتف التي بلا خدمات Google (مثل Huawei وبعض الأنظمة الصينية). |
| مضمَّن في حزمة المطوّر | حزمة مغلقة مجانية (ML Kit) تضع النموذج داخل تطبيقك. تعمل دون خدمات Google لكنها تضيف بضعة ميغابايت. |
| داخل المتصفح | يأتي مع Chrome أو Edge. غالبًا على الحاسوب فقط، وفي البداية خلف خيار تجريبي أو تجربة محدودة. |

## ما تغطيه كل منصة

<!-- BEGIN GENERATED: coverage -->
| الفئة | 🍎 Apple (iOS وiPadOS وmacOS) | 🤖 أندرويد | 🧭 مدمج في المتصفح | 🪟 ويندوز |
|---|---|---|---|---|
| 🎵 إزالة الموسيقى | [Apple AUAudioMix (system audio unit)](../categories/01-music-removal/README.ar.md#apple-auaudiomix), [Apple AUSoundIsolation (Voice Isolation)](../categories/01-music-removal/README.ar.md#apple-ausoundisolation) | — | — | — |
| 🔎 كشف الموسيقى | [Apple SoundAnalysis built-in classifier](../categories/02-music-detection/README.ar.md#apple-soundanalysis) | — | [Chrome Prompt API with audio input (Gemini Nano)](../categories/02-music-detection/README.ar.md#chrome-prompt-api-audio) | — |
| 🚻 التعرف على الذكر والأنثى (صورة) | [Apple Foundation Models image input (gender question)](../categories/03-gender-recognition/README.ar.md#apple-foundation-models-gender) | [ML Kit GenAI Image Description API](../categories/03-gender-recognition/README.ar.md#mlkit-genai-image-description), [ML Kit GenAI Prompt API (Gemini Nano on AICore)](../categories/03-gender-recognition/README.ar.md#mlkit-genai-prompt) | [Chrome Prompt API with image input (Gemini Nano)](../categories/03-gender-recognition/README.ar.md#chrome-prompt-api) | — |
| 🙂 كشف الوجوه (لحجبها) | [Apple Vision face detection](../categories/04-face-detection/README.ar.md#apple-vision-face), [Google ML Kit Face Detection](../categories/04-face-detection/README.ar.md#mlkit-face) | [Google ML Kit Face Detection](../categories/04-face-detection/README.ar.md#mlkit-face) | [Shape Detection API FaceDetector (browser)](../categories/04-face-detection/README.ar.md#shape-detection-face) | [Windows.Media.FaceAnalysis FaceDetector](../categories/04-face-detection/README.ar.md#windows-face-analysis) |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [Apple Vision human body pose (DetectHumanBodyPoseRequest)](../categories/05-person-segmentation/README.ar.md#apple-vision-body-pose), [Apple Vision human rectangles (VNDetectHumanRectanglesRequest)](../categories/05-person-segmentation/README.ar.md#apple-vision-human-rectangles), [Apple Vision person segmentation (VNGeneratePersonSegmentationRequest)](../categories/05-person-segmentation/README.ar.md#apple-vision-person-segmentation), [Apple Vision subject lifting (GenerateForegroundInstanceMaskRequest)](../categories/05-person-segmentation/README.ar.md#apple-vision-foreground-instance-mask), [ML Kit Pose Detection](../categories/05-person-segmentation/README.ar.md#mlkit-pose-detection), [ML Kit Selfie Segmentation](../categories/05-person-segmentation/README.ar.md#mlkit-selfie-segmentation), [Apple Vision person instance masks (VNGeneratePersonInstanceMaskRequest)](../categories/05-person-segmentation/README.ar.md#apple-vision-person-instance-mask), [Apple Vision tap-to-segment (GenerateIterativeSegmentationRequest)](../categories/05-person-segmentation/README.ar.md#apple-vision-iterative-segmentation) | [ML Kit Pose Detection](../categories/05-person-segmentation/README.ar.md#mlkit-pose-detection), [ML Kit Selfie Segmentation](../categories/05-person-segmentation/README.ar.md#mlkit-selfie-segmentation), [ML Kit Subject Segmentation](../categories/05-person-segmentation/README.ar.md#mlkit-subject-segmentation) | — | [Windows AI Image Foreground Extractor (ImageForegroundExtractor)](../categories/05-person-segmentation/README.ar.md#windows-image-foreground-extractor), [Windows AI Image Object Extractor (ImageObjectExtractor)](../categories/05-person-segmentation/README.ar.md#windows-image-object-extractor) |
| 🎯 التتبع (ثبات التغطية في الفيديو) | [ML Kit face tracking IDs (enableTracking)](../categories/06-tracking/README.ar.md#mlkit-face-tracking), [Apple Vision object tracking (VNTrackObjectRequest)](../categories/06-tracking/README.ar.md#apple-vision-track-object), [ML Kit Object Detection & Tracking (STREAM_MODE IDs)](../categories/06-tracking/README.ar.md#mlkit-object-tracking) | [ML Kit face tracking IDs (enableTracking)](../categories/06-tracking/README.ar.md#mlkit-face-tracking), [ML Kit Object Detection & Tracking (STREAM_MODE IDs)](../categories/06-tracking/README.ar.md#mlkit-object-tracking) | — | — |
| 🚫 كشف المشاهد غير المحتشمة | [Apple Foundation Models image input (modesty check)](../categories/07-nsfw/README.ar.md#apple-foundation-models-modesty), [Apple SensitiveContentAnalysis](../categories/07-nsfw/README.ar.md#apple-sensitive-content-analysis), [Apple Vision image classifier (ClassifyImageRequest)](../categories/07-nsfw/README.ar.md#apple-vision-classify-image), [ML Kit Image Labeling (base model)](../categories/07-nsfw/README.ar.md#mlkit-image-labeling) | [Android ContentSafetyManager (SafetyCore)](../categories/07-nsfw/README.ar.md#android-content-safety), [ML Kit GenAI Prompt API as a modesty check (Gemini Nano)](../categories/07-nsfw/README.ar.md#mlkit-genai-prompt-nsfw), [ML Kit Image Labeling (base model)](../categories/07-nsfw/README.ar.md#mlkit-image-labeling) | [Chrome Prompt API as a modesty check (Gemini Nano)](../categories/07-nsfw/README.ar.md#chrome-prompt-api-nsfw) | [Windows AI Image Description (ImageDescriptionGenerator)](../categories/07-nsfw/README.ar.md#windows-image-description) |
| 🗣️ جنس الصوت | [Apple Speech voice analytics (SFVoiceAnalytics pitch)](../categories/08-voice-gender/README.ar.md#apple-speech-voice-analytics) | — | — | — |
<!-- END GENERATED: coverage -->

## ما ليس مدمجًا

- **الجنس من الصورة: لا توجد واجهة مخصصة في أي منصة.** لا يمكنك إلا سؤال نموذج رؤية ولغة عام («رجل أم امرأة؟»):
  Foundation Models من Apple، أو Gemini Nano عبر ML Kit، أو Prompt API في Chrome. وقواعد الاستخدام عند Apple تمنع
  استنتاج الصفات الحساسة من البيانات الحيوية، ولذلك استبعده نقي. خطّط لتضمين نموذجك الخاص.
- **إزالة الموسيقى: في Apple فقط، ولا يناسب أيٌّ من الخيارين جيدًا.** AUSoundIsolation محسّن للكلام، وأضرّ بتلاوة
  القرآن في اختبار نقي. وAUAudioMix جديد ولم يُختبر. ولا شيء في أندرويد ولا ويندوز ولا المتصفح.
- **كشف الموسيقى:** في SoundAnalysis من Apple أصناف للموسيقى والغناء والكلام. وPrompt API في Chrome يستطيع سماع
  الصوت، لكن على حاسوب ببطاقة رسوميات فقط. ولا شيء في أندرويد ولا ويندوز.
- **المشاهد غير المحتشمة:** فحوص الأمان في النظام (Sensitive Content Analysis في Apple وContentSafetyManager في
  أندرويد) تبحث عن العري فقط، ولا تعمل إلا بعد أن يفعّلها المستخدم، ولا تعطي درجة. أما المشاهد غير المحتشمة مع وجود
  لباس فتحتاج سؤال نموذج رؤية ولغة أو مصنّفًا خاصًا بك.
- **جنس الصوت:** لا يوجد إلا قراءة لطبقة الصوت في Apple (تحليلات الصوت من التعرف على الكلام). ولا شيء في غيرها.
- **الوجوه والأجسام:** مغطاة جيدًا في Apple. وفي أندرويد كشف الوجوه من ML Kit، لكن كاشف الوضعية فيه يجد شخصًا واحدًا
  في الصورة، وتقطيع السيلفي مصمم لشخص واحد قريب من الكاميرا، فالزحام يحتاج كاشفك الخاص.
- **شروط Gemini Nano (ML Kit GenAI)** لمن عمره 18 فأكثر، وتمنع التطبيقات التي يُرجَّح أن يستخدمها الأطفال. تحقّق من
  ذلك قبل استخدامه في مرشّح عائلي.

## القائمة

<!-- BEGIN GENERATED: platforms -->
<a id="apple"></a>

### 🍎 Apple (iOS وiPadOS وmacOS) (22)

| الفئة | النموذج | مصدره | يتطلب | 📱 | 🌐 | 💻 | 🎮 | ☁️ | الحالة |
|---|---|---|---|---|---|---|---|---|---|
| 🎵 إزالة الموسيقى | [Apple AUAudioMix (system audio unit)](../categories/01-music-removal/README.ar.md#apple-auaudiomix) | داخل نظام التشغيل | iOS 26+, macOS 26+ | 🟡 | ❌ | 🟡 | 🟡 | ❌ | ⚪ مرشّح |
| 🎵 إزالة الموسيقى | [Apple AUSoundIsolation (Voice Isolation)](../categories/01-music-removal/README.ar.md#apple-ausoundisolation) | داخل نظام التشغيل | iOS 16+, macOS 13+ (HighQualityVoice: iOS 18+, macOS 15+) | ✅ | ❌ | ✅ | ✅ | ❌ | 🔴 مرفوض |
| 🔎 كشف الموسيقى | [Apple SoundAnalysis built-in classifier](../categories/02-music-detection/README.ar.md#apple-soundanalysis) | داخل نظام التشغيل | iOS 15+, macOS 12+ | ✅ | ❌ | 🟡 | ✅ | ❌ | ⚪ مرشّح |
| 🚻 التعرف على الذكر والأنثى (صورة) | [Apple Foundation Models image input (gender question)](../categories/03-gender-recognition/README.ar.md#apple-foundation-models-gender) | داخل نظام التشغيل | iOS 27+, iPadOS 27+, macOS 27+; Apple Intelligence device (iPhone 15 Pro or later, iPad or Mac with M1 or later) | 🟡 | ❌ | ❌ | 🟡 | ❌ | ⚪ مرشّح |
| 🙂 كشف الوجوه (لحجبها) | [Apple Vision face detection](../categories/04-face-detection/README.ar.md#apple-vision-face) | داخل نظام التشغيل | iOS 11+, macOS 10.13+ | ✅ | ❌ | 🟡 | ✅ | ❌ | 🟢 مستخدم فعليًا |
| 🙂 كشف الوجوه (لحجبها) | [Google ML Kit Face Detection](../categories/04-face-detection/README.ar.md#mlkit-face) | مضمَّن في حزمة المطوّر | Android 5+ or iOS; optional unbundled model via Google Play services | ✅ | ❌ | ❌ | ❌ | ❌ | 🟢 مستخدم فعليًا |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [Apple Vision human body pose (DetectHumanBodyPoseRequest)](../categories/05-person-segmentation/README.ar.md#apple-vision-body-pose) | داخل نظام التشغيل | iOS 14+, macOS 11+ (revision 2 with hands: iOS 18+, macOS 15+) | ✅ | ❌ | 🟡 | ✅ | ❌ | 🔵 مُقاس |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [Apple Vision human rectangles (VNDetectHumanRectanglesRequest)](../categories/05-person-segmentation/README.ar.md#apple-vision-human-rectangles) | داخل نظام التشغيل | iOS 13+, macOS 10.15+ (full body from iOS 15) | ✅ | ❌ | 🟡 | ✅ | ❌ | 🔵 مُقاس |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [Apple Vision person segmentation (VNGeneratePersonSegmentationRequest)](../categories/05-person-segmentation/README.ar.md#apple-vision-person-segmentation) | داخل نظام التشغيل | iOS 15+, macOS 12+ | ✅ | ❌ | 🟡 | ✅ | ❌ | 🔵 مُقاس |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [Apple Vision subject lifting (GenerateForegroundInstanceMaskRequest)](../categories/05-person-segmentation/README.ar.md#apple-vision-foreground-instance-mask) | داخل نظام التشغيل | iOS 17+, macOS 14+ | 🟡 | ❌ | 🟡 | 🟡 | ❌ | ⚪ مرشّح |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [ML Kit Pose Detection](../categories/05-person-segmentation/README.ar.md#mlkit-pose-detection) | مضمَّن في حزمة المطوّر | Android 6+ (API 23); iOS through the ML Kit pod | ✅ | ❌ | ❌ | ❌ | ❌ | ⚪ مرشّح |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [ML Kit Selfie Segmentation](../categories/05-person-segmentation/README.ar.md#mlkit-selfie-segmentation) | مضمَّن في حزمة المطوّر | Android 5+ or iOS | ✅ | ❌ | ❌ | ❌ | ❌ | ⚪ مرشّح |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [Apple Vision person instance masks (VNGeneratePersonInstanceMaskRequest)](../categories/05-person-segmentation/README.ar.md#apple-vision-person-instance-mask) | داخل نظام التشغيل | iOS 17+, macOS 14+ | 🟡 | ❌ | 🟡 | 🟡 | ❌ | 🔴 مرفوض |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [Apple Vision tap-to-segment (GenerateIterativeSegmentationRequest)](../categories/05-person-segmentation/README.ar.md#apple-vision-iterative-segmentation) | داخل نظام التشغيل | iOS 27+, macOS 27+; the OS downloads the model on first use | ❔ | ❌ | ❔ | ❔ | ❌ | ⚪ مرشّح |
| 🎯 التتبع (ثبات التغطية في الفيديو) | [ML Kit face tracking IDs (enableTracking)](../categories/06-tracking/README.ar.md#mlkit-face-tracking) | مضمَّن في حزمة المطوّر | Android 5+ or iOS | ✅ | ❌ | ❌ | ❌ | ❌ | 🟢 مستخدم فعليًا |
| 🎯 التتبع (ثبات التغطية في الفيديو) | [Apple Vision object tracking (VNTrackObjectRequest)](../categories/06-tracking/README.ar.md#apple-vision-track-object) | داخل نظام التشغيل | iOS 11+, macOS 10.13+ | ✅ | ❌ | 🟡 | ✅ | ❌ | ⚪ مرشّح |
| 🎯 التتبع (ثبات التغطية في الفيديو) | [ML Kit Object Detection & Tracking (STREAM_MODE IDs)](../categories/06-tracking/README.ar.md#mlkit-object-tracking) | مضمَّن في حزمة المطوّر | Android 6+ (API 23); iOS through the ML Kit pod | 🟡 | ❌ | ❌ | ❌ | ❌ | ⚪ مرشّح |
| 🚫 كشف المشاهد غير المحتشمة | [Apple Foundation Models image input (modesty check)](../categories/07-nsfw/README.ar.md#apple-foundation-models-modesty) | داخل نظام التشغيل | iOS 27+, iPadOS 27+, macOS 27+; Apple Intelligence device (iPhone 15 Pro or later, iPad or Mac with M1 or later) | 🟡 | ❌ | ❌ | 🟡 | ❌ | ⚪ مرشّح |
| 🚫 كشف المشاهد غير المحتشمة | [Apple SensitiveContentAnalysis](../categories/07-nsfw/README.ar.md#apple-sensitive-content-analysis) | داخل نظام التشغيل | iOS 17+, macOS 14+; app entitlement and the user's Sensitive Content Warning setting | 🟡 | ❌ | 🟡 | 🟡 | ❌ | ⚪ مرشّح |
| 🚫 كشف المشاهد غير المحتشمة | [Apple Vision image classifier (ClassifyImageRequest)](../categories/07-nsfw/README.ar.md#apple-vision-classify-image) | داخل نظام التشغيل | iOS 13+, macOS 10.15+ | ✅ | ❌ | 🟡 | ✅ | ❌ | ⚪ مرشّح |
| 🚫 كشف المشاهد غير المحتشمة | [ML Kit Image Labeling (base model)](../categories/07-nsfw/README.ar.md#mlkit-image-labeling) | خدمات Google Play | Android 6+ (API 23) with Google Play services; iOS bundles the model | ✅ | ❌ | ❌ | ❌ | ❌ | ⚪ مرشّح |
| 🗣️ جنس الصوت | [Apple Speech voice analytics (SFVoiceAnalytics pitch)](../categories/08-voice-gender/README.ar.md#apple-speech-voice-analytics) | داخل نظام التشغيل | iOS 14.5+, macOS 11.3+ (SFSpeechRecognitionMetadata); speech-recognition permission | 🟡 | ❌ | 🟡 | 🟡 | ❌ | ⚪ مرشّح |

<a id="android"></a>

### 🤖 أندرويد (11)

| الفئة | النموذج | مصدره | يتطلب | 📱 | 🌐 | 💻 | 🎮 | ☁️ | الحالة |
|---|---|---|---|---|---|---|---|---|---|
| 🚻 التعرف على الذكر والأنثى (صورة) | [ML Kit GenAI Image Description API](../categories/03-gender-recognition/README.ar.md#mlkit-genai-image-description) | داخل نظام التشغيل | Android 8+ (API 26) on an AICore device with Gemini Nano (Pixel 9/10/11, Galaxy S25/S26, other recent flagships) | 🟡 | ❌ | ❌ | ❌ | ❌ | ⚪ مرشّح |
| 🚻 التعرف على الذكر والأنثى (صورة) | [ML Kit GenAI Prompt API (Gemini Nano on AICore)](../categories/03-gender-recognition/README.ar.md#mlkit-genai-prompt) | داخل نظام التشغيل | Android 8+ (API 26) on an AICore device with Gemini Nano (Pixel 9/10/11, Galaxy S25/S26, other recent flagships) | 🟡 | ❌ | ❌ | ❌ | ❌ | ⚪ مرشّح |
| 🙂 كشف الوجوه (لحجبها) | [Google ML Kit Face Detection](../categories/04-face-detection/README.ar.md#mlkit-face) | مضمَّن في حزمة المطوّر | Android 5+ or iOS; optional unbundled model via Google Play services | ✅ | ❌ | ❌ | ❌ | ❌ | 🟢 مستخدم فعليًا |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [ML Kit Pose Detection](../categories/05-person-segmentation/README.ar.md#mlkit-pose-detection) | مضمَّن في حزمة المطوّر | Android 6+ (API 23); iOS through the ML Kit pod | ✅ | ❌ | ❌ | ❌ | ❌ | ⚪ مرشّح |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [ML Kit Selfie Segmentation](../categories/05-person-segmentation/README.ar.md#mlkit-selfie-segmentation) | مضمَّن في حزمة المطوّر | Android 5+ or iOS | ✅ | ❌ | ❌ | ❌ | ❌ | ⚪ مرشّح |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [ML Kit Subject Segmentation](../categories/05-person-segmentation/README.ar.md#mlkit-subject-segmentation) | خدمات Google Play | Android with Google Play services (beta) | 🟡 | ❌ | ❌ | ❌ | ❌ | ⚪ مرشّح |
| 🎯 التتبع (ثبات التغطية في الفيديو) | [ML Kit face tracking IDs (enableTracking)](../categories/06-tracking/README.ar.md#mlkit-face-tracking) | مضمَّن في حزمة المطوّر | Android 5+ or iOS | ✅ | ❌ | ❌ | ❌ | ❌ | 🟢 مستخدم فعليًا |
| 🎯 التتبع (ثبات التغطية في الفيديو) | [ML Kit Object Detection & Tracking (STREAM_MODE IDs)](../categories/06-tracking/README.ar.md#mlkit-object-tracking) | مضمَّن في حزمة المطوّر | Android 6+ (API 23); iOS through the ML Kit pod | 🟡 | ❌ | ❌ | ❌ | ❌ | ⚪ مرشّح |
| 🚫 كشف المشاهد غير المحتشمة | [Android ContentSafetyManager (SafetyCore)](../categories/07-nsfw/README.ar.md#android-content-safety) | داخل نظام التشغيل | Android 17 QPR2 (API 37.2) and a content-safety provider such as Android System SafetyCore | 🟡 | ❌ | ❌ | ❌ | ❌ | ⚪ مرشّح |
| 🚫 كشف المشاهد غير المحتشمة | [ML Kit GenAI Prompt API as a modesty check (Gemini Nano)](../categories/07-nsfw/README.ar.md#mlkit-genai-prompt-nsfw) | داخل نظام التشغيل | Android 8+ (API 26) on an AICore device with Gemini Nano (Pixel 9/10/11, Galaxy S25/S26, other recent flagships) | 🟡 | ❌ | ❌ | ❌ | ❌ | ⚪ مرشّح |
| 🚫 كشف المشاهد غير المحتشمة | [ML Kit Image Labeling (base model)](../categories/07-nsfw/README.ar.md#mlkit-image-labeling) | خدمات Google Play | Android 6+ (API 23) with Google Play services; iOS bundles the model | ✅ | ❌ | ❌ | ❌ | ❌ | ⚪ مرشّح |

<a id="web"></a>

### 🧭 مدمج في المتصفح (4)

| الفئة | النموذج | مصدره | يتطلب | 📱 | 🌐 | 💻 | 🎮 | ☁️ | الحالة |
|---|---|---|---|---|---|---|---|---|---|
| 🔎 كشف الموسيقى | [Chrome Prompt API with audio input (Gemini Nano)](../categories/02-music-detection/README.ar.md#chrome-prompt-api-audio) | داخل المتصفح | Desktop Chrome 148+ with a GPU of more than 4 GB VRAM (audio input needs a GPU); 22 GB free disk | ❌ | 🟡 | ❌ | 🟡 | ❌ | ⚪ مرشّح |
| 🚻 التعرف على الذكر والأنثى (صورة) | [Chrome Prompt API with image input (Gemini Nano)](../categories/03-gender-recognition/README.ar.md#chrome-prompt-api) | داخل المتصفح | Desktop Chrome 148+ on Windows 10/11, macOS 13+, Linux or Chromebook Plus; GPU with >4 GB VRAM or 16 GB RAM and 4 cores; 22 GB free disk | ❌ | 🟡 | 🟡 | 🟡 | ❌ | ⚪ مرشّح |
| 🙂 كشف الوجوه (لحجبها) | [Shape Detection API FaceDetector (browser)](../categories/04-face-detection/README.ar.md#shape-detection-face) | داخل المتصفح | Chrome behind an experimental flag; uses the OS face detector underneath | 🟡 | 🟡 | ❌ | ❌ | ❌ | ⚪ مرشّح |
| 🚫 كشف المشاهد غير المحتشمة | [Chrome Prompt API as a modesty check (Gemini Nano)](../categories/07-nsfw/README.ar.md#chrome-prompt-api-nsfw) | داخل المتصفح | Desktop Chrome 148+ on Windows 10/11, macOS 13+, Linux or Chromebook Plus; GPU with >4 GB VRAM or 16 GB RAM and 4 cores; 22 GB free disk | ❌ | 🟡 | 🟡 | 🟡 | ❌ | ⚪ مرشّح |

<a id="windows"></a>

### 🪟 ويندوز (4)

| الفئة | النموذج | مصدره | يتطلب | 📱 | 🌐 | 💻 | 🎮 | ☁️ | الحالة |
|---|---|---|---|---|---|---|---|---|---|
| 🙂 كشف الوجوه (لحجبها) | [Windows.Media.FaceAnalysis FaceDetector](../categories/04-face-detection/README.ar.md#windows-face-analysis) | داخل نظام التشغيل | Windows 10+ | ❌ | ❌ | ✅ | ✅ | ❌ | ⚪ مرشّح |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [Windows AI Image Foreground Extractor (ImageForegroundExtractor)](../categories/05-person-segmentation/README.ar.md#windows-image-foreground-extractor) | داخل نظام التشغيل | Windows 11 Copilot+ PC (NPU); Windows App SDK 2.0 experimental only; packaged app with the systemAIModels capability | ❌ | ❌ | 🟡 | ❌ | ❌ | ⚪ مرشّح |
| 🧍 كشف الأشخاص وتقطيعهم (لحجب الجسم) | [Windows AI Image Object Extractor (ImageObjectExtractor)](../categories/05-person-segmentation/README.ar.md#windows-image-object-extractor) | داخل نظام التشغيل | Windows 11 Copilot+ PC (NPU); Windows App SDK 1.7+; packaged app with the systemAIModels capability | ❌ | ❌ | 🟡 | ❌ | ❌ | ⚪ مرشّح |
| 🚫 كشف المشاهد غير المحتشمة | [Windows AI Image Description (ImageDescriptionGenerator)](../categories/07-nsfw/README.ar.md#windows-image-description) | داخل نظام التشغيل | Windows 11 Copilot+ PC (NPU); Windows App SDK 1.7+; packaged app with the systemAIModels capability | ❌ | ❌ | 🟡 | ❌ | ❌ | ⚪ مرشّح |
<!-- END GENERATED: platforms -->

</div>
