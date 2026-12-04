<p align="center"><a href="README.md">English</a> · <b>العربية</b></p>

<div dir="rtl">

# <img src="../../site/icons/users.svg" width="28" height="28" alt="التعرف على الذكر والأنثى (صورة)" title="التعرف على الذكر والأنثى (صورة)"> التعرف على الذكر والأنثى (صورة)

> تحديد ما إذا كان الشخص المكتشف امرأة أو رجلًا، من الوجه أو الجسم أو كليهما.

[→ كل الفئات](../../README.ar.md) · [كيف تختار](../../docs/choosing.ar.md) · [فئات الأجهزة](../../docs/device-tiers.ar.md)

## الغرض منه

يرغب كثير من المسلمين في مشاهدة درس أو نشرة أخبار أو مقطع عائلي دون أن يروا نساءً من غير محارمهم، وتفضّل بعض
النساء الأمر نفسه مع الرجال. تغطية الجميع حلٌّ ممكن (انظر [كشف الأشخاص وتقطيعهم](../05-person-segmentation/README.ar.md))،
لكنها كثيرًا ما تترك من المقطع ما لا يستحق المشاهدة. نموذج التعرف على الجنس يسمح للمرشِّح بأن يغطي **النساء وحدهن أو الرجال
وحدهم**: لكل شخص يجده الكاشف، يخمّن النموذج من المظهر هل يبدو امرأة أم رجلًا، ثم يعمل المرشِّح بناءً على هذا التخمين.

الخطآن الممكنان ليسا متساويين في الكلفة. في وضع «تغطية النساء»، إذا صُنِّفت امرأة رجلًا فستظهر، ويكون المرشِّح قد أخفق
في مهمته الوحيدة. أما إذا صُنِّف رجل امرأةً فسيُغطّى، ولا يكلّف ذلك إلا جزءًا من الصورة. لذلك فالنموذج «الجيد» هنا
**ليس** صاحب أعلى دقة، بل هو الذي:

- يُظهر **أقل عدد من النساء على أنهن رجال** (أو من الرجال على أنهم نساء في وضع «تغطية الرجال»)، مقيسًا لكل شخص ولكل
  مسار تتبّع، لا لكل صورة مقتطعة؛
- مقابل **ثمن معقول من التغطية الزائدة** يقبله المشاهد؛
- ويجيب بصدق «غير معروف» حين يتردد، فيحوّل المرشِّح هذه الإجابة إلى تغطية.

النموذج الذي دقته 95 % لكن معظم أخطائه في الاتجاه المكلف أسوأ من نموذج دقته 90 % يقول «غير معروف» عند الشك. ولهذا
نضع في الجداول أرقام اتجاه الخطأ («نساء ظهرن على أنهن رجال»، «نساء مكشوفات») أولًا حيث تتوفر.

التصنيف مجرد تخمين من المظهر يُستعمل لتقرير ما يُغطّى، ولا يقول شيئًا عن هوية الشخص. ولا يدعم هذا المستودع استعمال هذه
النماذج لتصنيف الناس أو فرزهم.

لا تُخرج Apple Vision ولا Google ML Kit ولا MediaPipe **أي تصنيف للجنس** أصلًا؛ فهي تكتشف الوجوه والأجسام فقط. وقد
أوقفت Azure خاصية الجنس عام 2023. ومن بين الواجهات السحابية الكبرى لم يبقَ إلا AWS Rekognition، وهي تتطلب رفع الوسائط
إلى السحابة. أما بقية النماذج هنا فتعمل على جهازك.

## موقعه في سلسلة المعالجة

```mermaid
flowchart LR
  A[إطار مفكوك] --> B[كاشف أشخاص<br/>+ كاشف وجوه]
  B --> C[متتبِّع<br/>رقم لكل شخص]
  C --> D[صور مقتطعة لكل مسار<br/>الجسم دائمًا، والوجه إن بلغ 80 بكسل]
  D --> E[نموذج الجسم أو الوجه والجسم]
  D --> F[نموذج الوجه]
  E --> G[تصويت المسار<br/>عدة عيّنات]
  F --> G
  G -->|امرأة / رجل| H{الوضع}
  G -->|غير معروف| I[تغطية]
  H -->|من الجنس المغطّى| I
  H -->|من الجنس الآخر بثقة| J[يبقى ظاهرًا]
```

- **قبله:** كاشف أشخاص (انظر [كشف الأشخاص وتقطيعهم](../05-person-segmentation/README.ar.md)) ومعه في العادة كاشف
  وجوه (انظر [كشف الوجوه](../04-face-detection/README.ar.md)) يجدان كل من في الإطار، ثم يعطي [المتتبِّع](../06-tracking/README.ar.md)
  كل شخص رقمًا يبقى معه عبر الإطارات. نموذج الجنس لا يقرر أبدًا *هل* في الإطار شخص، بل يقرر فقط نوع التغطية لشخص وُجد.
- **التصويت:** صنّف عدة صور مقتطعة للمسار نفسه واتخذ القرار مرة واحدة لكل مسار، لا لكل إطار. يسمح Naqi لكل مسار وجه
  بخمسة أصوات على الأكثر ويتجاهل الأصوات التي تقل ثقتها عن 60 %، ويشترط في وضع الجسم وفي تطبيق Apple صوتين متفقين قبل
  أن يحكم بأن المسار لامرأة أو لرجل. وفي القاعدة الصارمة لـ Mubah لا يُترك الشخص ظاهرًا إلا إذا كانت كل عيّنة منه «رجلًا»
  بثقة عالية. ولا ينبغي أن يكفي إطار واحد لكشف أحد.
- **الأصل:** كل شخص لم يُحسم أمره (لا وجه واضحًا، أو صغير جدًا، أو تعادل، أو ثقة منخفضة) يُغطّى. ويغطي Mubah صور
  الأجسام التي يقل ضلعها الأقصر عن 100 بكسل دون أن يسأل النموذج أصلًا.
- **بعده:** تُرسم التغطية على مستطيل الشخص أو حدوده، مع هامش إضافي، وتُبقى لحظة قصيرة حتى لا ترتجف. ويمكن لـ
  [بوابة المشاهد غير المحتشمة](../07-nsfw/README.ar.md) أن تغطي الإطار كله بغض النظر عن الجنس.

## الاختيارات السريعة

توصيتنا الحالية لكل جهاز. الاختيار المعلَّم بـ«مرشّح» تقدير مدروس إلى أن نختبره بأنفسنا.

<!-- BEGIN GENERATED: picks -->
| الجهاز | المقترح |
|---|---|
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> الهاتف | [InsightFace genderage (buffalo_l)](#insightface-genderage), [PaddleClas PULC person_attribute (PP-LCNet)](#pulc-person-attribute) |
| <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> المتصفح | [Sitr MobileNetV3-Large 128 (distilled face gender)](#sitr-mnv3l-128) |
| <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> معالج الحاسوب | [PaddleClas PULC person_attribute (PP-LCNet)](#pulc-person-attribute), [Sitr MobileNetV3-Large 128 (distilled face gender)](#sitr-mnv3l-128) |
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> بطاقة رسوميات / Apple silicon | [FairFace gender ViT-B/16 (dima806)](#fairface-vit-dima806), [SigLIP2 zero-shot on body crops (base-patch16-256)](#siglip2-zero-shot) |
| <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> خادم | [MiVOLO v2 (face + body)](#mivolo-v2), [SigLIP2 zero-shot on body crops (base-patch16-256)](#siglip2-zero-shot) |
<!-- END GENERATED: picks -->

## حسب أخف جهاز يعمل عليه النموذج جيدًا

<!-- BEGIN GENERATED: by-tier -->
- <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> **الهاتف**: [InsightFace genderage (buffalo_l)](#insightface-genderage), [Sitr MobileNetV3-Large 128 (distilled face gender)](#sitr-mnv3l-128), [Apple Foundation Models image input (gender question)](#apple-foundation-models-gender) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [face-gender-lcnet-050 (kunkunlin1221)](#face-gender-lcnet-050), [ML Kit GenAI Image Description API](#mlkit-genai-image-description) <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد">, [ML Kit GenAI Prompt API (Gemini Nano on AICore)](#mlkit-genai-prompt) <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد">, [PaddleClas PULC person_attribute (PP-LCNet)](#pulc-person-attribute), [YOLO-Wholebody34 male/female classes (PINTO)](#yolo-wholebody34-gender), [crangana/trained-gender (ResNet-50, FairFace)](#crangana-trained-gender), [MobileCLIP / MobileCLIP2 zero-shot (S0)](#mobileclip-zero-shot), [OpenVINO age-gender-recognition-retail-0013](#openvino-age-gender-retail-0013), [Sitr EdgeNeXt-XXS 160 (distilled face gender)](#sitr-edgenext-xxs-160), [Sitr MobileNetV3-Small 128 (distilled face gender)](#sitr-mnv3s-128), [SSR-Net gender](#ssr-net-gender)
- <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> **المتصفح**: [Chrome Prompt API with image input (Gemini Nano)](#chrome-prompt-api) <img src="../../site/icons/compass.svg" width="16" height="16" alt="مدمج في المتصفح" title="مدمج في المتصفح">, [face-api.js age_gender_model](#face-api-js-age-gender), [Human (vladmandic) face description models](#human-js-gender)
- <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> **معالج الحاسوب**: [Levi & Hassner gender_net (Caffe, Adience)](#levi-hassner-gender-net), [LFM2-VL 450M / 1.6B](#lfm2-vl-450m), [OpenVINO person-attributes-recognition-crossroad-0238](#openvino-person-attributes-0238), [SmolVLM 256M / 500M](#smolvlm-256m), [FairFace ResNet-34 (official)](#fairface-resnet34)
- <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> **بطاقة رسوميات / Apple silicon**: [FairFace gender ViT-B/16 (dima806)](#fairface-vit-dima806), [SigLIP2 zero-shot on body crops (base-patch16-256)](#siglip2-zero-shot), [Awiros person-attribute-recognition (ConvNeXt V2 Tiny)](#awiros-person-attribute), [CLIP / OpenCLIP zero-shot (ViT-B/32, ViT-L/14)](#openclip-zero-shot), [dima806/man_woman_face_image_detection (ViT-B/16)](#dima806-man-woman-face), [FastVLM 0.5B / 1.5B (Apple)](#fastvlm-0-5b), [Florence-2 (base / large)](#florence-2), [Gemma 4 E2B / E4B](#gemma-4-e2b), [inaFaceAnalyzer (ResNet-50 age + gender)](#inafaceanalyzer), [InternVL3.5-1B](#internvl3-5-1b), [Meta Perception Encoder (PE-Core) + linear probe](#pe-core-linear-probe), [MiVOLO v1 (mivolo_d1, 224)](#mivolo-v1), [Moondream 2](#moondream2), [NTQAI pedestrian_gender_recognition (BEiT-base)](#ntqai-pedestrian-gender), [PaliGemma 2 3B](#paligemma2-3b), [Qwen2.5-VL-3B](#qwen2-5-vl-3b), [Qwen3-VL-2B / 4B](#qwen3-vl-2b), [Qwen3.5-0.8B (multimodal)](#qwen3-5-0-8b), [Rethinking of PAR (strong baselines)](#rethinking-par), [syntheticbot/clip-face-attribute-classifier (CLIP ViT-L/14)](#syntheticbot-clip-face-attribute), [abhilash88/age-gender-prediction (ViT, UTKFace)](#abhilash88-age-gender), [DeepFace gender (VGG-Face)](#deepface-gender), [prithivMLmods Gender-Classifier-Mini (SigLIP2 fine-tune)](#prithivmlmods-gender-classifier-mini), [rizvandwiki/gender-classification (ViT, HuggingPics)](#rizvandwiki-gender-classification), [Sitr Create ML scene print + logistic regression](#sitr-createml-gender)
- <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> **خادم**: [AWS Rekognition DetectFaces (Gender)](#aws-rekognition-gender), [FaceScanPaliGemma_Gender (NYU Abu Dhabi)](#facescan-paligemma-gender), [LLaVA-NeXT-34B (reference VLM)](#llava-next-34b), [OpenPAR toolkit (PromptPAR, SequencePAR, LLM-PAR…)](#openpar), [MiVOLO v2 (face + body)](#mivolo-v2)
<!-- END GENERATED: by-tier -->

## المقارنة

<!-- BEGIN GENERATED: table -->
| النموذج | النوع | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> | <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> | <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> | <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> | <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> | الحجم | أبرز نتيجة | الترخيص | الحالة |
|---|---|---|---|---|---|---|---|---|---|---|
| [InsightFace genderage (buffalo_l)](#insightface-genderage) | من صورة الوجه | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 0.33M · 1.3 MB | female-track accuracy / women exposed (Women mode) 94.8 % (55/58) / 4.5 % (3/67) (Naqi vlog bench: 82 YuNet face tracks, mostly one woman, only 2 male tracks) | MIT / Non-commercial research only <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا |
| [Sitr MobileNetV3-Large 128 (distilled face gender)](#sitr-mnv3l-128) | من صورة الوجه | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 17 MB | women shown as men / men covered 1.2 % / 15.4 % (Commons); 2.3 % / 9.4 % (FairFace val) (232 Wikimedia Commons portraits (3-view rule); 10,919 FairFace val faces (2-view rule)) | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا |
| [Apple Foundation Models image input (gender question)](#apple-foundation-models-gender) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> | نماذج لغة ورؤية صغيرة | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | — | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [face-gender-lcnet-050 (kunkunlin1221)](#face-gender-lcnet-050) | من صورة الوجه | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 2.4 MB | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [ML Kit GenAI Image Description API](#mlkit-genai-image-description) <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> | نماذج لغة ورؤية صغيرة | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | — | ML Kit GenAI terms / Proprietary (Gemini Nano + task LoRA) <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [ML Kit GenAI Prompt API (Gemini Nano on AICore)](#mlkit-genai-prompt) <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> | نماذج لغة ورؤية صغيرة | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | — | ML Kit GenAI terms / Proprietary (Gemini Nano, not downloadable) <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [PaddleClas PULC person_attribute (PP-LCNet)](#pulc-person-attribute) | من صورة الجسم كاملًا | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 7.1 MB | mA over all 26 attributes 78.59 % (PA-100K) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [YOLO-Wholebody34 male/female classes (PINTO)](#yolo-wholebody34-gender) | من صورة الجسم كاملًا | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 2.4 MB | female AP / male AP T 0.717 / 0.768; S 0.887 / 0.894; N 0.430 / 0.593 (author's labels on COCO val) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [crangana/trained-gender (ResNet-50, FairFace)](#crangana-trained-gender) | من صورة الوجه | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 23.7 MB | accuracy / Unknown (P < 0.80) 89.5 % / 15.3 % (Sitr Commons set, 334 single-face images) | Apache-2.0 | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [MobileCLIP / MobileCLIP2 zero-shot (S0)](#mobileclip-zero-shot) | بلا تدريب مسبق (نمط CLIP) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | Apple custom licence (repo LICENSE) / Apple AMLR (research use) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [OpenVINO age-gender-recognition-retail-0013](#openvino-age-gender-retail-0013) | من صورة الوجه | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 2.138M · 8.6 MB | female-track accuracy / women exposed (Women mode) 62.0 % / 28.4 % (Naqi vlog bench, 82 face tracks (same set as InsightFace genderage: 94.8 % / 4.5 %)) | Apache-2.0 | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [Sitr EdgeNeXt-XXS 160 (distilled face gender)](#sitr-edgenext-xxs-160) | من صورة الوجه | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 4.8 MB | women shown as men / men covered 2.4 % / 15.4 % (Commons); 1.9 % / 8.4 % (FairFace val) (232 Commons portraits; 10,919 FairFace val faces) | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [Sitr MobileNetV3-Small 128 (distilled face gender)](#sitr-mnv3s-128) | من صورة الوجه | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 6.1 MB | women shown as men / men covered 1.2 % / 23.1 % (Commons); 2.1 % / 12.2 % (FairFace val) (232 Commons portraits; 10,919 FairFace val faces) | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [SSR-Net gender](#ssr-net-gender) | من صورة الوجه | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 0.16 MB | — | Apache-2.0 | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [Chrome Prompt API with image input (Gemini Nano)](#chrome-prompt-api) <img src="../../site/icons/compass.svg" width="16" height="16" alt="مدمج في المتصفح" title="مدمج في المتصفح"> | نماذج لغة ورؤية صغيرة | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | — | Browser API (W3C WebML CG draft) / Proprietary (Gemini Nano, not downloadable) <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [face-api.js age_gender_model](#face-api-js-age-gender) | من صورة الوجه | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 0.42 MB | accuracy (README) 95 % overall; 69 % at ages 0–3, 80 % at 4–8, 88 % at 9–18 (UTK, Chalearn, Wiki, CACD) | MIT / MIT (bundled) | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Human (vladmandic) face description models](#human-js-gender) | من صورة الوجه | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 6.7 MB | — | MIT / inherited from each original model <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [Levi & Hassner gender_net (Caffe, Adience)](#levi-hassner-gender-net) | من صورة الوجه | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 45.6 MB | accuracy (over-sample / single crop) 86.8 ± 1.4 % / 85.9 ± 1.4 % (Adience) | none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [LFM2-VL 450M / 1.6B](#lfm2-vl-450m) | نماذج لغة ورؤية صغيرة | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 450M | — | LFM Open License v1.0 <img src="../../site/icons/file-text.svg" width="16" height="16" alt="شروط خاصة" title="شروط خاصة"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [OpenVINO person-attributes-recognition-crossroad-0238](#openvino-person-attributes-0238) | من صورة الجسم كاملًا | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | 21.8M | is_male F1 0.80 (Intel internal) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [SmolVLM 256M / 500M](#smolvlm-256m) | نماذج لغة ورؤية صغيرة | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 256M | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [FairFace ResNet-34 (official)](#fairface-resnet34) | من صورة الوجه | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | gender accuracy 94.2–94.4 % (FairFace test) | none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [FairFace gender ViT-B/16 (dima806)](#fairface-vit-dima806) | من صورة الوجه | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 85.8M · 86 MB | accuracy / Unknown (P < 0.80), Sitr Commons faces 93.7 % / 3.6 % (Sitr Commons set, 334 single-face images (general, hijab, child, low-light, profile)) | Apache-2.0 | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا |
| [SigLIP2 zero-shot on body crops (base-patch16-256)](#siglip2-zero-shot) | بلا تدريب مسبق (نمط CLIP) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 375M | women/non-male shown / men passed (fail-safe gate, p_male > 0.85) 0 leaks / 100 % men passed (Mubah calibration set: 35 Wikimedia Commons portraits (16 male, 19 non-male); also 0 leaks on 96 px and 48 px JPEG-q30 copies) | Apache-2.0 | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا |
| [Awiros person-attribute-recognition (ConvNeXt V2 Tiny)](#awiros-person-attribute) | من صورة الجسم كاملًا | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 112 MB | gender accuracy 91.57 % (Awiros real-world CCTV benchmark, 35,831 person crops, indoor and night) | other / other (custom terms) <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [CLIP / OpenCLIP zero-shot (ViT-B/32, ViT-L/14)](#openclip-zero-shot) | بلا تدريب مسبق (نمط CLIP) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 151M | zero-shot gender accuracy, full face / eyes only 95.54 % / up to 85.29 % after threshold re-alignment (Adience frontal faces (full and periocular crops)) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [dima806/man_woman_face_image_detection (ViT-B/16)](#dima806-man-woman-face) | من صورة الوجه | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 85.8M · 343 MB | accuracy (model card) 98.71 % (author's own split, 102,124 images) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [FastVLM 0.5B / 1.5B (Apple)](#fastvlm-0-5b) | نماذج لغة ورؤية صغيرة | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 760M | — | Apple AMLR / Apple AMLR (research use) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Florence-2 (base / large)](#florence-2) | نماذج لغة ورؤية صغيرة | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 230M | — | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Gemma 4 E2B / E4B](#gemma-4-e2b) | نماذج لغة ورؤية صغيرة | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 5120M | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [inaFaceAnalyzer (ResNet-50 age + gender)](#inafaceanalyzer) | من صورة الوجه | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | MIT / shipped with the package (licence not stated separately; unverified) <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [InternVL3.5-1B](#internvl3-5-1b) | نماذج لغة ورؤية صغيرة | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 1060M | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Meta Perception Encoder (PE-Core) + linear probe](#pe-core-linear-probe) | بلا تدريب مسبق (نمط CLIP) | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | gender accuracy, frozen G14 + linear probe 96.00 % (Awiros real-world CCTV benchmark, 35,831 person crops, indoor and night) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [MiVOLO v1 (mivolo_d1, 224)](#mivolo-v1) | من الوجه والجسم معًا | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | gender accuracy, body only 96.48 % (IMDB-clean) | Apache-2.0 / none stated (Google Drive release) <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Moondream 2](#moondream2) | نماذج لغة ورؤية صغيرة | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 1930M | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [NTQAI pedestrian_gender_recognition (BEiT-base)](#ntqai-pedestrian-gender) | من صورة الجسم كاملًا | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 86.2M · 365.3 MB | accuracy 91.07 % (PETA eval) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [PaliGemma 2 3B](#paligemma2-3b) | نماذج لغة ورؤية صغيرة | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 3030M | — | Gemma Terms of Use <img src="../../site/icons/file-text.svg" width="16" height="16" alt="شروط خاصة" title="شروط خاصة"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Qwen2.5-VL-3B](#qwen2-5-vl-3b) | نماذج لغة ورؤية صغيرة | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 3750M | — | Qwen Research License <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Qwen3-VL-2B / 4B](#qwen3-vl-2b) | نماذج لغة ورؤية صغيرة | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 2130M | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Qwen3.5-0.8B (multimodal)](#qwen3-5-0-8b) | نماذج لغة ورؤية صغيرة | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 870M | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Rethinking of PAR (strong baselines)](#rethinking-par) | من صورة الجسم كاملًا | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [syntheticbot/clip-face-attribute-classifier (CLIP ViT-L/14)](#syntheticbot-clip-face-attribute) | من صورة الوجه | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 303M · 1210 MB | gender accuracy (model card) 96.38 % (FairFace) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [abhilash88/age-gender-prediction (ViT, UTKFace)](#abhilash88-age-gender) | من صورة الوجه | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 345 MB | gender accuracy (model card) 94.3 % (age MAE 4.5) (UTKFace) | Apache-2.0 | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [DeepFace gender (VGG-Face)](#deepface-gender) | من صورة الوجه | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 537 MB | accuracy / precision / recall (author's tutorial) 97.44 % / 96.29 % / 95.05 % (author's test split) | MIT / inherited from training data (IMDB-WIKI, academic only) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [prithivMLmods Gender-Classifier-Mini (SigLIP2 fine-tune)](#prithivmlmods-gender-classifier-mini) | من صورة الوجه | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 92.9M · 371.6 MB | accuracy (model card) 97.20 % (5,000 images of myvision/gender-classification) | Apache-2.0 | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [rizvandwiki/gender-classification (ViT, HuggingPics)](#rizvandwiki-gender-classification) | من صورة الوجه | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 85.8M · 49.7 MB | accuracy (model card) 92.44 % (HuggingPics web-scraped val set) | none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [Sitr Create ML scene print + logistic regression](#sitr-createml-gender) | من صورة الوجه | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | — | accuracy / Unknown (P < 0.80) 88.9 % / 17.7 % (Sitr Commons set, 334 single-face images) | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [AWS Rekognition DetectFaces (Gender)](#aws-rekognition-gender) | من صورة الوجه | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | — | average accuracy (third-party study) 79.49 % (arXiv 2305.03881 (worse on non-frontal faces)) | proprietary <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [FaceScanPaliGemma_Gender (NYU Abu Dhabi)](#facescan-paligemma-gender) | نماذج لغة ورؤية صغيرة | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 2920M · 5850 MB | accuracy / F1 95.8 % / 96 % (FairFace) | Gemma Terms of Use <img src="../../site/icons/file-text.svg" width="16" height="16" alt="شروط خاصة" title="شروط خاصة"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [LLaVA-NeXT-34B (reference VLM)](#llava-next-34b) | نماذج لغة ورؤية صغيرة | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 34000M | gender accuracy with the face hidden 97.82 % (NanoLAGENDA (faces hidden)) | Apache-2.0 / depends on the Yi-34B base model licence <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [OpenPAR toolkit (PromptPAR, SequencePAR, LLM-PAR…)](#openpar) | من صورة الجسم كاملًا | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | MIT / not stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [MiVOLO v2 (face + body)](#mivolo-v2) | من الوجه والجسم معًا | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 28.76M · 115 MB | gender accuracy with no face visible 95.61 % (NanoLAGENDA (faces hidden)) | Apache-2.0 / CC BY-NC 4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |

<sub>مولَّد من `data/models/` بواسطة `scripts/build.py`. <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> <img src="../../site/icons/compass.svg" width="16" height="16" alt="مدمج في المتصفح" title="مدمج في المتصفح"> <img src="../../site/icons/windows.svg" width="16" height="16" alt="ويندوز" title="ويندوز"> مدمج في Apple / أندرويد / المتصفح / ويندوز. <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> عملي · <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> يعمل مع قيود · <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> غير عملي · <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> غير معروف. الترخيص: <img src="../../site/icons/file-text.svg" width="16" height="16" alt="شروط خاصة" title="شروط خاصة"> شروط خاصة · <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> حقوق متروكة (copyleft) · <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> غير تجاري · <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> غير واضح · <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> مغلق.</sub>
<!-- END GENERATED: table -->

الأرقام مأخوذة من الورقة البحثية لكل نموذج أو بطاقته أو من مشاريعنا الشقيقة، على مجموعات بيانات وأجهزة مختلفة،
فقارن داخل المصدر الواحد لا بين الصفوف. مقارنتنا الموحّدة مخطط لها: انظر [قائمة الاختبار](../../docs/test-queue.ar.md).

## كيف تختار

**ابدأ بالجسم لا بالوجه.** في المحتوى الذي يرشّحه المسلمون أكثر من غيره، ترتدي نسبة كبيرة من النساء الحجاب، وبعضهن
النقاب، ويظهر كثير من الناس من الجانب أو من الخلف أو من بعيد. نموذج الوجه لا يقول شيئًا عن هؤلاء، فلا يملك وحده إلا أن
يغطيهم بوصفهم «غير معروفين». استعمل نموذجًا للجسم أو للوجه والجسم حيث أمكن، وأضف نموذج الوجه حين يظهر الوجه بوضوح، وصوّت
لكل مسار، واحتفظ بقاعدة **«غير معروف ← تغطية»**.

**البث المباشر (الشاشة، تبويب المتصفح، مكالمة الفيديو):** لكل إطار مهلة محددة، فيجب ألا يستغرق النموذج إلا أجزاءً قليلة
من الألف من الثانية.

| الجهاز | تصويت الوجه | تصويت الجسم | ملاحظات |
|---|---|---|---|
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> الهاتف | [InsightFace genderage](#insightface-genderage): مستخدم في كل تطبيقات Naqi، و0.43 ms للصورة على معالج Galaxy S23، وحجمه 1.3 MB | [PULC person_attribute](#pulc-person-attribute) (مرشّح، 7 MB، يُخرج اتجاه الشخص: ظهر/جانب/أمام) | أوزان genderage **غير تجارية**؛ لا بأس بها في استعمال غير تجاري كهذا، لكن نبّه عليها إن أعدت توزيعها. وقد يجمع [YOLO-Wholebody34](#yolo-wholebody34-gender) كشف الأشخاص وجنس الجسم في مرور واحد، ويحتاج إلى اختبار. |
| <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> المتصفح | [Sitr MobileNetV3-Large 128](#sitr-mnv3l-128): من 6 إلى 18 ms في WASM، وأظهر 1.2 % من النساء على أنهن رجال في صور حقيقية | لم يُقس شيء بعد | ترخيصه GPL-3.0. وبلا نموذج للجسم يبقى من لا يظهر وجهه مغطّى، وهذه هي النتيجة الآمنة. |
| <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> معالج الحاسوب | Sitr MobileNetV3-Large 128 | PULC person_attribute (مرشّح) | كالمتصفح؛ وONNX Runtime على المعالج المركزي لا يقل سرعة عن WASM. |

**المعالجة المسبقة (تنظيف ملف قبل مشاهدته):** الوقت أقل أهمية هنا، فاستعمل نماذج الجسم الأقوى.

| الجهاز | الاختيار | السبب |
|---|---|---|
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> بطاقة رسوميات / Apple silicon | [SigLIP2 بلا تدريب على صور الجسم](#siglip2-zero-shot) مع [FairFace ViT](#fairface-vit-dima806) للوجوه | كلاهما مستخدم فعليًا (Mubah وSitr) وبترخيص Apache-2.0. يعالج SigLIP2 نحو 29 صورة جسم في الثانية على M3، ويستغرق ViT نحو 6 ms للوجه على المحرك العصبي في M3. |
| <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> خادم | [MiVOLO v2](#mivolo-v2)، مع SigLIP2 صوتًا ثانيًا | 95.6 % مع إخفاء الوجوه، وهي أفضل نتيجة منشورة لنموذج متخصص يحكم من الجسم وحده. رفضه Naqi على iPhone (يفشل تحويله إلى Core ML ويستغرق نحو 80 ms للصورة على M3)، لكن هذه القيود لا تنطبق على الخادم. أوزانه بترخيص CC BY-NC 4.0. |

على الخادم يمكن لنموذج رؤية ولغة صغير ([Qwen3-VL-2B/4B](#qwen3-vl-2b) أو [Moondream 2](#moondream2)) أن يكون رأيًا ثالثًا
في المسارات القليلة التي تختلف فيها النماذج السريعة. اسأله «رجل أم امرأة أم غير واضح؟»، واعدّ «غير واضح» أو الرفض تغطيةً.

**التراخيص باختصار.** Apache أو MIT وآمنة للبناء عليها: FairFace ViT وSigLIP2 وPE-Core وCLIP/OpenCLIP وPULC
وYOLO-Wholebody34 ونموذج NTQAI للمشاة وface-api.js. وبترخيص GPL-3.0 (حقوق متروكة): نماذج Sitr المقطَّرة. وغير تجارية:
InsightFace genderage وMiVOLO وMobileCLIP وQwen2.5-VL-3B وFastVLM. وبلا ترخيص أو بترخيص غير واضح: FairFace ResNet-34
وrizvandwiki وRethinking-PAR والنماذج الموروثة في Human. وبيانات التدريب مهمة أيضًا: كثير من الأوزان «المتساهلة» دُرِّب
على مجموعات للبحث فقط (UTKFace وIMDB-WIKI وPA-100K وPETA)، وملاحظات الترخيص تذكر ذلك.

**إعدادات أهم من النموذج نفسه:**

- ضع حدًّا أدنى للثقة واترك الصور المترددة تمتنع عن التصويت. على صور Naqi، خفّض رفعُ الحد في genderage من 0.60 إلى 0.80
  نسبةَ النساء المكشوفات من 4.8 % إلى 1.7 %، مقابل امتناع 12 % من الصور.
- لا تثق بالوجوه الصغيرة. أصاب genderage في 76.9 % من الوجوه بين 40 و80 بكسل، مقابل 95.9 % فوق 80 بكسل، ولذلك لا يصوّت
  Naqi إلا على الوجوه التي تبلغ 80 بكسل.
- اشترط الاتفاق. صوتٌ خاطئ واحد ترك امرأة ظاهرة في وضع الجسم في Naqi، حتى أُضيف شرط الصوتين.
- قِس في الاتجاهين. اذكر «النساء الظاهرات» بجانب «الرجال المغطَّين» (والعكس في وضع الرجال)؛ فقد يتفوق نموذج في أحدهما
  على حساب الآخر، كما حدث مع MobileNetV3-Small في Sitr.

**اختيارات ما زالت مرشّحة:** لم يشغّل أي مشروع شقيق PULC person_attribute (للهاتف والمعالج)؛ اخترناه لأنه صغير ومتساهل
الترخيص ويعمل دون وجه. قِسه قبل الاعتماد عليه.

## حدود معروفة

- **المحجبات والمنتقبات أقل الفئات اختبارًا وأكثرها عرضة للخطأ.** الحجاب مع ظهور الوجه لا يمثّل في الغالب مشكلة لنماذج
  الوجه الجيدة (حقق نموذج FairFace ViT في Sitr نسبة 97.0 % على 134 وجهًا لمحجبات)، أما النقاب فلا يُبقي إلا العينين.
  وتقدير الجنس من العينين وحدهما صعب ويميل بقوة إلى «ذكر»: تنخفض دقة CLIP بلا تدريب من 95.5 % على الوجه الكامل إلى
  85 % في أحسن الأحوال على منطقة العينين، فتتعرض المنتقبة لأن تُصنَّف رجلًا. وكثيرًا ما تُخطئ كواشف الوجوه أيضًا الوجوه
  تحت النقاب. والحماية هنا في نماذج الجسم وفي الوضع الصارم.
- **لا توجد مجموعة قياس عامة للمحجبات والمنتقبات.** لم نجد إلا مجموعات داخلية صغيرة. مجموعة ENiqab-V2 (نحو 40 ألف
  وجه لمنتقبات) بلا تصنيف للجنس، ووسم الحجاب في مجموعة Commons لدى Sitr (134 وجهًا صالحًا) هو الاختبار الوحيد للمحجبات
  الذي له أرقام في هذا المستودع. ومجموعة صغيرة بموافقة أصحابها وترخيص مفتوح، فيها صور للحجاب والنقاب والعباءة والثوب،
  ومعها صور من الخلف وصور زحام، هي أكبر نقص في هذه الفئة.
- **الظهر والوجه الجانبي والأشخاص البعيدون والصغار في الصورة.** نماذج الوجه لا تراهم. تنخفض دقة genderage إلى 76.9 %
  على الوجوه بين 40 و80 بكسل، وبلغ ViT في Sitr نسبة 89 % على الوجوه الجانبية. ونماذج الجسم تساعد، لكن معظمها دُرِّب على
  مشاة في لقطات مراقبة (PA-100K وPETA)، لا على فيديو وسائل التواصل.
- **الأطفال.** كل النماذج أضعف مع الأطفال: face-api.js بنسبة 69 % من عمر 0 إلى 3 سنوات، ونموذج Sitr للمتصفح بين 81 و90 %،
  وتقول Intel إن نموذجها 0013 لا يصلح للأطفال أصلًا. قرّر ما يفعله مرشِّحك مع الأطفال، ولا تعتمد على التصنيف.
- **إشارات المظهر قد تضلّل.** تتركز الأخطاء على الرجال طوال الشعر الذين يُصنَّفون نساءً، وفي الاتجاه الآخر على النساء
  قصيرات الشعر أو المسنّات، والنساء المحجوبات جزئيًا خلف الأشياء، وصبي يلبس خوذة. واللباس يساعد نماذج الجسم، لكن أيًّا منها
  لم يرَ العباءة أو الثوب في تدريبه.
- **ما ليس وجهًا يصوّت أيضًا.** في Naqi كان 23 % من «الوجوه» التي مرّرها ML Kit أشياءً أخرى، وأعطى genderage كلبًا احتمال
  ذكر 1.00. فقد ينتج عن خطأ الكاشف صوتٌ خاطئ واثق، وهذا سبب إضافي للتصويت لكل مسار واشتراط الاتفاق.
- **الرسوم المتحركة والأنمي** غير موثوقة مع كل النماذج هنا، ويذكر ملف README في Mubah ذلك عن SigLIP2.
- **نماذج الرؤية واللغة قد ترفض.** في إحدى الدراسات رفض ChatGPT أكثر من 21 % من الصور، ورفض Gemini صور الأشخاص. اعدّ
  الرفض «غير معروف ← تغطية».
- **أرقامنا قليلة وغير قابلة للمقارنة.** أرقام Naqi لنموذج genderage مأخوذة من مقطع واحد فيه امرأة واحدة تقريبًا ومساران فقط لرجال، ومن مجموعة صور فيها 10 صور فقط لرجال، وضُبطت
  بوابة SigLIP2 في Mubah على 35 صورة، واستعمل Sitr ما بين 232 و334 وجهًا من Commons. ونتائج بطاقات النماذج مقيسة على
  بيانات مؤلفيها. فاعدّ كل رقم هنا مؤشرًا إلى أن يُجرى [القياس الموحّد](../../docs/test-queue.ar.md).

## تفاصيل النماذج

<!-- BEGIN GENERATED: details -->
<a id="insightface-genderage"></a>

### InsightFace genderage (buffalo_l)

من صورة الوجه · InsightFace (deepinsight) · 2021 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا

نموذج لجنس الوجه بحجم 1.3 MB يعمل في أقل من جزء من الألف من الثانية على الهاتف، ومستخدم في كل تطبيقات Naqi. اختره للتصويت على الوجوه مباشرةً في الأجهزة الضعيفة إذا قبلت ترخيصًا غير تجاري.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 0.33M · 1.3 MB (genderage.onnx (1,322,532 B), shipped as-is without quantization. Comes inside buffalo_l / buffalo_m / buffalo_s / antelopev2 packs (not buffalo_sc).) |
| المدخلات | 96×96 face crop, RGB 0–255 unscaled; output fc1 = [female logit, male logit, age/100]. Naqi crops a 1.5× square around the detector box, no landmarks. |
| الصيغ | onnx |
| الترخيص | MIT / Non-commercial research only <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — InsightFace states that all its models are for non-commercial research only. Trained on CelebA, which is itself non-commercial research data. Naqi records an owner 'waiver' in its NOTICE but its own plan says that waiver has no legal effect. |
| روابط | [code](https://github.com/deepinsight/insightface/tree/master/python-package) · [weights](https://github.com/deepinsight/insightface/tree/master/model_zoo) |

**نتائج منشورة**

- female-track accuracy / women exposed (Women mode) 94.8 % (55/58) / 4.5 % (3/67) (Naqi vlog bench: 82 YuNet face tracks, mostly one woman, only 2 male tracks) — confidence floor 0.60, faces ≥ 80 px; did not clear Naqi's own bar (needs more male data) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/gen-t0.md)
- balanced accuracy / women exposed at the shipped floor 0.60 92.0 % / 4.8 % (2.5 % abstain) (479 hand-labelled on-device ML Kit crops (357 female, only 10 male)) — at floor 0.80: 1.7 % women exposed, 12 % abstain · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/plan-censor-who.md)
- accuracy on 40–80 px faces vs 80–160 px 76.9 % vs 95.9 % (same Naqi crops, by face size) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/plan-censor-who.md)

**السرعة**

- Galaxy S23, CPU (ONNX Runtime XNNPACK, 4 threads), model only, p50: 0.43 ms per crop (4.87–5.01 ms in the app including crop fill) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/baseline-2026-10.md)
- M3 Mac, ONNX Runtime XNNPACK 4 threads / Core ML ANE: 0.26 ms / 0.29 ms per crop · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/apple-port/spec-inference-apple.md)

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مستخدم فعليًا), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/decision-ios.md) (مستخدم فعليًا), [Naqi (Windows)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/windows/README.md) (مستخدم فعليًا), [Naqi (web)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/web/src/vision/genderage.ts) (مستخدم فعليًا), [Naqi (server)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/server/naqi_analyze.py) (مستخدم فعليًا), [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يعتمد على الوجه وحده: لا يفيد مع الظهر أو النقاب أو الأشخاص البعيدين أو من لا يظهر وجهه بوضوح، ويضعف تحت 80 بكسل. ضعيف مع الأطفال والوجوه المحجوبة جزئيًا. ويصوّت حتى على ما ليس وجهًا (أعطى كلبًا احتمال ذكر 1.00)، فقد يُستثنى من التغطية خطأ من أخطاء الكاشف. لا يوجد قياس دقة منشور من مطوّريه. رفضه Sitr وMubah لأن أوزانه غير تجارية.

<a id="sitr-mnv3l-128"></a>

### Sitr MobileNetV3-Large 128 (distilled face gender)

من صورة الوجه · Sitr project · 2026 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا

نموذج Sitr الخاص لجنس الوجه بحجم 17 MB، مقطَّر من نموذج ViT الخاص بـ dima806 على FairFace كاملة، ومضبوط بحيث يندر أن تظهر امرأة على أنها رجل. اختره للمتصفح ولمعالج الحاسوب: سريع في WASM ولديه أفضل أرقام اتجاه الخطأ التي لدينا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 17 MB (fp32 ONNX (16,806,706 B). An int8 build is 4.7 MB but ran slower in ONNX Runtime Web WASM 1.31, so fp32 ships.) |
| المدخلات | 128×128 face crop (YuNet box, 1.4× square), RGB 0–255 normalised in the graph; output logits [woman, man], P(woman) = sigmoid(l0 − l1); below 0.80 either way = Unknown |
| الصيغ | onnx |
| الترخيص | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — Weights are Sitr's own and share its GPL-3.0 licence. Backbone timm mobilenetv3_large_100.ra_in1k (Apache-2.0); data FairFace 1.25 (CC BY 4.0); teacher dima806 ViT (Apache-2.0). |
| روابط | [code](https://github.com/haithamassoli/Sitr/tree/main/blur-extension) · [weights](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/models/classifier.onnx) · [docs](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/licenses/SOURCE-classifier.md) |

**نتائج منشورة**

- women shown as men / men covered 1.2 % / 15.4 % (Commons); 2.3 % / 9.4 % (FairFace val) (232 Wikimedia Commons portraits (3-view rule); 10,919 FairFace val faces (2-view rule)) · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)
- accuracy 95.7 % (Commons), 94.7 % (FairFace val) (same sets) · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)
- women shown, whole extension pipeline (hide women, strict) 1 of 299 (0.3 %); 42 of 67 men still shown (366 Commons photos, YOLOX-Nano + YuNet + this model) · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)

**السرعة**

- M3 Mac, Chrome for Testing 152, ONNX Runtime Web WASM, 1 thread / 4 threads: 18 ms / 6 ms per face · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)

**استُخدم في**: [Sitr (browser extension)](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md) (مستخدم فعليًا)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يعتمد على الوجه فقط، ودقته أقل مع الأطفال (81 إلى 90 %) والوجوه الجانبية والإطارات الضبابية. ثمن قلة التسريب أنه يغطي رجالًا كثيرين (15 % على مجموعة Commons). لم يُقس على هاتف قط. ترخيصه GPL-3.0، فلا يجوز تضمينه في برنامج مغلق. وكانت نسخة سابقة بدقة 224 بكسل لـ Core ML (sitr_mnv3، 8.5 MB، 0.8 ms على المحرك العصبي في M3) ناقصة التدريب: 78.1 % على Commons مع 42.5 % «غير معروف».

<a id="apple-foundation-models-gender"></a>

### Apple Foundation Models image input (gender question)

نماذج لغة ورؤية صغيرة · Apple · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

يقرأ نموذج اللغة في Apple Intelligence الصور منذ iOS 27، فيمكن تقنيًا أن تعرض عليه صورة شخص مقصوصة وتسأله «رجل أم امرأة؟» عبر تعداد @Generable، دون أي تنزيل. المشكلة في قواعد الاستخدام عند Apple لا في الواجهة نفسها، فاقرأها قبل أن تبني عليه.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (Built into the OS. The system downloads the on-device model with Apple Intelligence: AFM 3 Core (3B) or, on newer devices, AFM 3 Core Advanced (20B sparse). The app ships nothing.) |
| مدمج | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> Apple (iOS وiPadOS وmacOS) — داخل نظام التشغيل; iOS 27+, iPadOS 27+, macOS 27+; Apple Intelligence device (iPhone 15 Pro or later, iPad or Mac with M1 or later) |
| المدخلات | person crop as an Attachment (CGImage, CIImage, CVPixelBuffer or image URL) plus a text prompt |
| الصيغ | api |
| الترخيص | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Apple's acceptable-use requirements forbid classifying individuals from biometric data to infer sensitive attributes. |
| روابط | [docs](https://developer.apple.com/documentation/foundationmodels/analyzing-images-with-multimodal-prompting) · [web](https://developer.apple.com/apple-intelligence/acceptable-use-requirements-for-the-foundation-models-framework/) |

**استُخدم في**: [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/model-benchmark-plan.md) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: تمنع قواعد الاستخدام المقبول عند Apple استعمال الإطار لتصنيف الأفراد من بياناتهم الحيوية لاستنتاج سمات حساسة، ولهذا السبب استبعدته خطة Naqi لأجهزة Apple من مهمة تحديد الجنس؛ فتحقّق مع مراجعة App Store قبل النشر. وفوق ذلك: يعمل على أجهزة Apple Intelligence وحدها بعد تنزيل النموذج، مع قيود المنطقة واللغة، ولا دقة ولا زمن منشورين، وقد يرفض النموذج الأسئلة عن الأشخاص أو يتهرب منها. ويتغير مع كل تحديث للنظام.

<a id="face-gender-lcnet-050"></a>

### face-gender-lcnet-050 (kunkunlin1221)

من صورة الوجه · kunkunlin1221 (Hugging Face) · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج ONNX لجنس الوجه مبني على PP-LCNet بحجم 2.4 MB وترخيص متساهل. من النماذج القليلة بحجم يناسب الهاتف وترخيص نظيف؛ يحتاج إلى قياس منا لأن بطاقته لا تذكر شيئًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 2.4 MB (ONNX) |
| المدخلات | Face crop (size not documented) |
| الصيغ | onnx |
| الترخيص | Apache-2.0 — Empty model card: training data unknown. |
| روابط | [weights](https://huggingface.co/kunkunlin1221/face-gender-lcnet-050) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا دقة ولا وصف للبيانات ولا حجم للمدخلات في بطاقته. مدرج في خطة قياس Naqi لكنه لم يُشغَّل.

<a id="mlkit-genai-image-description"></a>

### ML Kit GenAI Image Description API

نماذج لغة ورؤية صغيرة · Google · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

واصف صور بتلقين ثابت على Gemini Nano يعيد جملة قصيرة لكل صورة (بأسلوب النص البديل). كثيرًا ما يذكر الوصف «امرأة» أو «رجل» فيمكن مطابقة الكلمات، لكن Prompt API على الأجهزة نفسها يعطيك تحكمًا أكبر بكثير.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (Uses Gemini Nano in AICore plus a small task adapter it downloads on first use.) |
| مدمج | <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> أندرويد — داخل نظام التشغيل; Android 8+ (API 26) on an AICore device with Gemini Nano (Pixel 9/10/11, Galaxy S25/S26, other recent flagships) |
| المدخلات | One bitmap; no prompt |
| الصيغ | api |
| الترخيص | ML Kit GenAI terms / Proprietary (Gemini Nano + task LoRA) <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — ML Kit GenAI API Additional Terms: 18+ only, no apps likely used by under-18s. |
| روابط | [docs](https://developers.google.com/ml-kit/genai/image-description/android) · [code](https://github.com/googlesamples/mlkit/tree/master/android/genai) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: تجريبي. لا يمكنك طرح سؤال، فقد يقول الوصف «شخص» فقط. وله قيود Prompt API نفسها: للأجهزة المذكورة فقط، وفي الواجهة فقط، مع حصص لكل تطبيق، وشروط تستبعد التطبيقات التي يُرجّح أن يستخدمها من هم دون 18 عامًا. الوصف بالإنجليزية، ولا دقة ولا سرعة منشورة.

<a id="mlkit-genai-prompt"></a>

### ML Kit GenAI Prompt API (Gemini Nano on AICore)

نماذج لغة ورؤية صغيرة · Google · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

تلقين مباشر لنموذج Gemini Nano الذي يشحنه أندرويد ضمن AICore، بمدخلات صورة ونص ومخرجات JSON منظمة. على الهواتف الرائدة المدعومة هو نموذج رؤية ولغة مجاني على الجهاز: اسأل «هل هذا الشخص رجل أم امرأة؟» عن قصاصة الشخص، دون أي نموذج داخل تطبيقك.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (Gemini Nano is managed and downloaded by Android AICore and shared by all apps; only the small genai-prompt library ships in the app.) |
| مدمج | <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> أندرويد — داخل نظام التشغيل; Android 8+ (API 26) on an AICore device with Gemini Nano (Pixel 9/10/11, Galaxy S25/S26, other recent flagships) |
| المدخلات | Up to 10 images plus a text prompt; about 4,000 tokens of context in total |
| الصيغ | api |
| الترخيص | ML Kit GenAI terms / Proprietary (Gemini Nano, not downloadable) <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — ML Kit GenAI API Additional Terms: 18+ only, and apps must not be directed at or likely used by under-18s. Generative AI Prohibited Use Policy applies. |
| روابط | [docs](https://developers.google.com/ml-kit/genai/prompt/android) · [code](https://github.com/googlesamples/mlkit/tree/master/android/genai) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: تجريبي (beta). يعمل فقط على الأجهزة التي تذكرها Google (أغلبها هواتف رائدة من 2024 فما بعد)، ويختلف إصدار Gemini Nano (2 أو 3 أو 4) بين الأجهزة فتختلف الإجابات؛ فلا بد من التحقق من دعم الصور وجودتها على كل جهاز مستهدف. يعمل في الواجهة فقط: قد تفشل الاستدعاءات من الخلفية، ومنها الخدمة الأمامية مع إخفاء الواجهة، بالخطأ BACKGROUND_USE_BLOCKED، وهذا يمنع معالجة الفيديو الطويلة في الخلفية. وحصص الاستخدام لكل تطبيق (BUSY وPER_APP_BATTERY_USE_QUOTA_EXCEEDED) تحدّ من عدد الإطارات الممكن إرسالها. لا يعمل على الأجهزة ذات محمّل الإقلاع المفتوح. وتمنع الشروط التطبيقات التي يُرجّح أن يستخدمها من هم دون 18 عامًا، وهذا مهم لمرشحات العائلة. وقد ترفض فلاتر الأمان أسئلة الجنس أو تتهرب منها؛ ولا توجد دقة ولا سرعة منشورة.

<a id="pulc-person-attribute"></a>

### PaddleClas PULC person_attribute (PP-LCNet)

من صورة الجسم كاملًا · Baidu PaddlePaddle · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج لسمات الشخص كاملًا بحجم 7 MB يُخرج سمة «أنثى» مع اتجاه الشخص (ظهر/جانب/أمام)، فيعمل حين يكون الوجه مخفيًا. مرشّحنا للتصويت من الجسم على الهاتف ومعالج الحاسوب؛ ويجب قياسه أولًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 7.1 MB (PPLCNet_x1_0 distilled. Variants: MobileNetV3_small_x0_35 1.7 MB, SwinT 111 MB, Res2Net200 293 MB.) |
| المدخلات | Pedestrian (whole person) crop, 256×192; 26 attributes incl. Female, orientation Front/Side/Back, hat, skirt/dress |
| الصيغ | paddle, onnx |
| الترخيص | Apache-2.0 — Trained on PA-100K, a research-only pedestrian dataset. |
| روابط | [code](https://github.com/PaddlePaddle/PaddleClas) · [docs](https://github.com/PaddlePaddle/PaddleClas/blob/release/2.5/docs/en/PULC/PULC_person_attribute_en.md) |

**نتائج منشورة**

- mA over all 26 attributes 78.59 % (PA-100K) — the Female attribute alone is not reported · [المصدر](https://github.com/PaddlePaddle/PaddleClas/blob/release/2.5/docs/en/PULC/PULC_person_attribute_en.md)

**السرعة**

- Intel Xeon CPU (PaddleClas docs): 2.01 ms per crop · [المصدر](https://github.com/PaddlePaddle/PaddleClas/blob/release/2.5/docs/en/PULC/PULC_person_attribute_en.md)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: دُرِّب على صور مشاة بأسلوب كاميرات المراقبة من الصين، لا على الحجاب أو العباءة أو الثوب، ولا على إطارات فيديو من وسائل التواصل. لا توجد دقة منشورة لسمة «أنثى» وحدها. يحتاج إلى Paddle2ONNX للخروج من بيئة Paddle. مدرج في خطة Naqi ولم يُشغَّل.

<a id="yolo-wholebody34-gender"></a>

### YOLO-Wholebody34 male/female classes (PINTO)

من صورة الجسم كاملًا · Katsuya Hyodo (PINTO0309) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

فئتا «ذكر» و«أنثى» في كاشف الجسم الكامل من PINTO، الذي يصنّف كل جسم يكشفه من مظهره كله (وفيه فئة للأطفال أيضًا). قد يدمج كشف الأشخاص وتصنيف الجنس في مرور واحد؛ والكاشف نفسه موصوف في فئة تقطيع الأشخاص.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 2.4 MB (N variant; T, S, C and E are larger (sizes not listed)) |
| المدخلات | Whole frame; one detector returns body, adult/child, male/female, face, head and more (34 classes) |
| الصيغ | onnx |
| الترخيص | MIT — README says MIT; it is trained with a YOLOv9 fork, so check the upstream training-code licence. Labels are the author's own on COCO images. |
| روابط | [code](https://github.com/PINTO0309/PINTO_model_zoo/tree/main/471_YOLO-Wholebody34) |

**نتائج منشورة**

- female AP / male AP T 0.717 / 0.768; S 0.887 / 0.894; N 0.430 / 0.593 (author's labels on COCO val) · [المصدر](https://github.com/PINTO0309/PINTO_model_zoo/tree/main/471_YOLO-Wholebody34)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: دقة الإناث أقل من دقة الذكور في كل النسخ، وهذا عكس ما يحتاجه مرشّح يغطي النساء؛ ونسخة N بدقة 0.43 أضعف من أن تُعتمد. ودقة الكشف ليست هي نسبة «النساء الظاهرات»، فيلزمه اختبارنا لاتجاه الخطأ. مدرج في خطة Naqi ولم يُشغَّل.

<a id="crangana-trained-gender"></a>

### crangana/trained-gender (ResNet-50, FairFace)

من صورة الوجه · crangana (Hugging Face) · 2023 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

أصغر نموذج لجنس الوجه بترخيص متساهل جاهز لمكتبة transformers.js (‏23.7 MB بدقة int8). سهل الإضافة إلى صفحة ويب، لكنه أقل دقة بوضوح من نموذج ViT المدرَّب على FairFace.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 23.7 MB (onnx-community int8/uint8 ONNX; fp16 47 MB; original 94.4 MB) |
| المدخلات | 224×224 face crop |
| الصيغ | pytorch, onnx, transformers-js, coreml |
| الترخيص | Apache-2.0 — Trained on FairFace (padding 0.25), CC BY 4.0; base microsoft/resnet-50. |
| روابط | [weights](https://huggingface.co/crangana/trained-gender) · [onnx](https://huggingface.co/onnx-community/trained-gender-ONNX) |

**نتائج منشورة**

- accuracy / Unknown (P < 0.80) 89.5 % / 15.3 % (Sitr Commons set, 334 single-face images) — profile 78.4 %, child 84.1 %; Unknown 27.5 % on children and 34.6 % in low light · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md)
- accuracy (model card) 89.86 % (FairFace val) · [المصدر](https://huggingface.co/crangana/trained-gender)

**السرعة**

- M3 Mac, Core ML fp16, all compute units (preliminary, noisy): 2.6–4.1 ms per crop · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md)

**استُخدم في**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: رفضه Sitr بسبب الجودة: دقة 89.5 % وكثير من إجابات «غير معروف»، وأسوأ أداء مع الأطفال والإضاءة الضعيفة والوجوه الجانبية.

<a id="mobileclip-zero-shot"></a>

### MobileCLIP / MobileCLIP2 zero-shot (S0)

بلا تدريب مسبق (نمط CLIP) · Apple · 2025 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

أسرع مُرمِّز من نمط CLIP للهواتف، ببرج صور من 11 مليون معامل. تقنيًا أفضل خيار بلا تدريب على الهاتف، لكن ترخيصه للبحث فقط.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — (MobileCLIP2-S0: 11.4M image encoder + 63.4M text encoder; S1–S4, B and L are larger) |
| المدخلات | Image or person crop with text prompts |
| الصيغ | pytorch, onnx, transformers-js |
| الترخيص | Apple custom licence (repo LICENSE) / Apple AMLR (research use) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — Apple's Machine Learning Research licence allows research use only. |
| روابط | [code](https://github.com/apple/ml-mobileclip) · [weights](https://huggingface.co/apple/MobileCLIP2-S0) · [onnx](https://huggingface.co/Xenova/mobileclip_s0) |

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/perf-plan-v4.md) (مرفوض), [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md) (مرفوض), [Mubah](https://github.com/haithamassoli/mubah/blob/main/docs/decisions.md) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: رفضه Sitr وMubah لأن ترخيصه للبحث فقط. ورفض Naqi التصنيف بلا تدريب من نمط CLIP على Android لأن طبقات المحوِّلات تعمل ببطء على معالجات ARM، وبسبب التحيّز الموثَّق. لا توجد أرقام منشورة عن الجنس.

<a id="openvino-age-gender-retail-0013"></a>

### OpenVINO age-gender-recognition-retail-0013

من صورة الوجه · Intel (Open Model Zoo) · 2018 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

نموذج صغير للعمر والجنس من Intel بترخيص Apache، صُمّم لكاميرات المتاجر. يبدو مثاليًا على الورق، لكنه فشل فشلًا كبيرًا على فيديو حقيقي لامرأة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 2.138M · 8.6 MB (Naqi's ONNX (opset 12) conversion: fp32 8,555,017 B; dynamic int8 2.2 MB (slower on CPU)) |
| المدخلات | 62×62 BGR face crop; adults 18–75; yaw/pitch within ±45° |
| الصيغ | openvino, onnx |
| الترخيص | Apache-2.0 — Training data undisclosed (Intel internal). Open Model Zoo is in maintenance mode. |
| روابط | [docs](https://github.com/openvinotoolkit/open_model_zoo/blob/master/models/intel/age-gender-recognition-retail-0013/README.md) |

**نتائج منشورة**

- female-track accuracy / women exposed (Women mode) 62.0 % / 28.4 % (Naqi vlog bench, 82 face tracks (same set as InsightFace genderage: 94.8 % / 4.5 %)) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/gen-t0.md)
- gender accuracy (Intel) 95.80 % (age MAE 6.99) (Intel internal set, about 20k subjects) · [المصدر](https://github.com/openvinotoolkit/open_model_zoo/blob/master/models/intel/age-gender-recognition-retail-0013/README.md)

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/gen-t0.md) (مرفوض), [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: رفضه Naqi: أظهر 28 % من النساء في وضع «النساء»، وصوّتت 11 من 12 صورة ليست وجوهًا على أنها ذكر. وتقول Intel إنه لا يصلح للأطفال. ورفضه Sitr أيضًا لأن بيانات تدريبه غير معلنة.

<a id="sitr-edgenext-xxs-160"></a>

### Sitr EdgeNeXt-XXS 160 (distilled face gender)

من صورة الوجه · Sitr project · 2026 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

أصغر نماذج الوجه المقطَّرة في Sitr وأفضلها على FairFace، لكنه في صور الويب الحقيقية أظهر من النساء على أنهن رجال ضعفَ ما أظهره النموذج المعتمد. درس في أن التفوق في مقياس عام قد يخفي الخطأ الذي يهمنا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 4.8 MB (fp32 ONNX) |
| المدخلات | 160×160 face crop |
| الصيغ | onnx |
| الترخيص | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — Trained like sitr-mnv3l-128 on FairFace (CC BY 4.0) with the dima806 ViT as teacher. Weights were not shipped. |
| روابط | [docs](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md) |

**نتائج منشورة**

- women shown as men / men covered 2.4 % / 15.4 % (Commons); 1.9 % / 8.4 % (FairFace val) (232 Commons portraits; 10,919 FairFace val faces) · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)
- accuracy 93.5 % (Commons), 95.1 % (FairFace val) (same sets) · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)

**السرعة**

- M3 Mac, Chrome, ONNX Runtime Web WASM, 1 thread: 20 ms per face · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)

**استُخدم في**: [Sitr (browser extension)](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: مرفوض: أظهر 2.4 % من النساء على أنهن رجال في صور Commons، أي ضعف نموذج MobileNetV3-Large المعتمد، مع أن أرقامه على FairFace كانت أفضل قليلًا.

<a id="sitr-mnv3s-128"></a>

### Sitr MobileNetV3-Small 128 (distilled face gender)

من صورة الوجه · Sitr project · 2026 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

شقيق أصغر لنموذج الوجه المعتمد في Sitr. آمن بالقدر نفسه في عدم إظهار النساء، لكنه يغطي رجالًا أكثر بكثير؛ لا يستحق إلا حيث يهم كل جزء من الألف من الثانية.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 6.1 MB (fp32 ONNX; int8 1.9 MB, but int8 fell to 53 % accuracy.) |
| المدخلات | 128×128 face crop, same pipeline as sitr-mnv3l-128 |
| الصيغ | onnx |
| الترخيص | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — Trained like sitr-mnv3l-128 (timm Apache-2.0 backbone, FairFace CC BY 4.0, dima806 ViT teacher). Weights were not shipped. |
| روابط | [docs](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md) |

**نتائج منشورة**

- women shown as men / men covered 1.2 % / 23.1 % (Commons); 2.1 % / 12.2 % (FairFace val) (232 Commons portraits; 10,919 FairFace val faces) · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)
- accuracy 94.0 % (Commons), 94.0 % (FairFace val) (same sets) · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)

**السرعة**

- M3 Mac, Chrome, ONNX Runtime Web WASM, 1 thread: 6 ms per face · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)

**استُخدم في**: [Sitr (browser extension)](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: رفضه Sitr لأنه غطّى 23 % من الرجال في صور الويب الحقيقية، مقابل 15 % للنموذج الأكبر بسرعة قريبة عند تشغيل WASM بأربعة خيوط.

<a id="ssr-net-gender"></a>

### SSR-Net gender

من صورة الوجه · Tsun-Yi Yang et al. · 2018 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

شبكة صغيرة جدًا للعمر والجنس بدقة 64 بكسل. لا تفيد إلا خطَّ أساسٍ في أصغر حجم ممكن.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 0.16 MB (158 KB TF.js port inside vladmandic/human) |
| المدخلات | 64×64 face crop |
| الصيغ | keras, tfjs |
| الترخيص | Apache-2.0 — Trained on IMDB / WIKI / Morph2, which are academic-only or need an application. |
| روابط | [code](https://github.com/shamangary/SSR-Net) |

**استُخدم في**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ينبّه المؤلف إلى أن نموذج الجنس مفرط التخصيص (overfitted) «وغير عملي»، وأن النماذج المدرَّبة مسبقًا ليست مخصصة لصور العالم الحقيقي. ورفضه Sitr بسبب ترخيص بيانات التدريب.

<a id="chrome-prompt-api"></a>

### Chrome Prompt API with image input (Gemini Nano)

نماذج لغة ورؤية صغيرة · Google · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

LanguageModel.create({expectedInputs: [{type: 'image'}]}) تمنح صفحة الويب أو الإضافة نموذج رؤية ولغة مجانيًا على الجهاز في Chrome لسطح المكتب. يمكنك تمرير الإطار الحالي لعنصر <video> وطلب جنس الشخص المقتطع مع قيد إجابة بصيغة JSON (responseConstraint).

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (Nothing to ship; Chrome downloads Gemini Nano once (several GB, see chrome://on-device-internals).) |
| مدمج | <img src="../../site/icons/compass.svg" width="16" height="16" alt="مدمج في المتصفح" title="مدمج في المتصفح"> مدمج في المتصفح — داخل المتصفح; Desktop Chrome 148+ on Windows 10/11, macOS 13+, Linux or Chromebook Plus; GPU with >4 GB VRAM or 16 GB RAM and 4 cores; 22 GB free disk |
| المدخلات | Text plus images (Blob, canvas, ImageBitmap, VideoFrame, the current frame of a <video>, ...) |
| الصيغ | api |
| الترخيص | Browser API (W3C WebML CG draft) / Proprietary (Gemini Nano, not downloadable) <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — The model is downloaded by Chrome on first use and shared across sites. |
| روابط | [docs](https://developer.chrome.com/docs/ai/prompt-api) · [demo](https://chrome.dev/web-ai-demos/canvas-image-prompt/) · [code](https://github.com/webmachinelearning/prompt-api) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لسطح المكتب فقط: لا يعمل في Chrome على أندرويد أو iOS، وواجهة Prompt API في Edge (نموذج Aion Instruct) نصية فقط. ومتطلبات العتاد (ذاكرة رسوميات أكثر من 4 غيغابايت، أو 16 غيغابايت ذاكرة مع المعالج، و22 غيغابايت مساحة فارغة) تستبعد كثيرًا من الحواسيب المحمولة، وأول استخدام ينتظر تنزيلًا بعدة غيغابايتات عبر اتصال غير محدود. لا يعمل في Web Workers. والاستدلال مع الصور بطيء بحسب ملاحظة Google نفسها، فخذ عينات من الإطارات لا كل إطار. لغات التلقين: en وja وes وde وfr. لا دقة ولا سرعة ولا نسبة رفض منشورة لأسئلة الجنس.

<a id="face-api-js-age-gender"></a>

### face-api.js age_gender_model

من صورة الوجه · Vincent Mühler (justadudewhohacks) · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج TensorFlow.js للعمر والجنس بحجم 0.4 MB مع كواشف للوجه في المكتبة نفسها. مرشّح أولي رخيص لكل وجه في صفحات الويب؛ استعمله مع الوضع الصارم.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 0.42 MB (429,708 B) |
| المدخلات | Face crop, about 112×112 (unverified) |
| الصيغ | tfjs |
| الترخيص | MIT / MIT (bundled) — Weights ship in the MIT repo; training data is not documented. The upstream repo is unmaintained (last npm release 2020) and the @vladmandic/face-api fork is archived. |
| روابط | [code](https://github.com/justadudewhohacks/face-api.js) |

**نتائج منشورة**

- accuracy (README) 95 % overall; 69 % at ages 0–3, 80 % at 4–8, 88 % at 9–18 (UTK, Chalearn, Wiki, CACD) · [المصدر](https://github.com/justadudewhohacks/face-api.js)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ضعيف جدًا مع الأطفال (69 % من عمر 0 إلى 3 سنوات). لم يعد يُصان.

<a id="human-js-gender"></a>

### Human (vladmandic) face description models

من صورة الوجه · Vladimir Mandic · 2025 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

حزمة متكاملة للمتصفح (الإصدار 3.3.6) فيها كشف الوجه وعدة رؤوس لتصنيف الجنس وتقدير وضعية الجسم، وتعمل عبر WebGPU أو WebGL أو WASM. أسرع طريق لتجربة جنس الوجه في صفحة ويب.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 6.7 MB (FaceRes (default, age + gender + descriptor, 224 px); FaceRes-deep 13.9 MB; GEAR 1.5 MB; SSR-Net gender 158 KB; Oarriaga gender 198 KB) |
| المدخلات | Face crop from Human's own detector |
| الصيغ | tfjs |
| الترخيص | MIT / inherited from each original model <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — Models were not re-trained, so each inherits its source's licence and bias. The gender and SSR-Net heads were trained on IMDB-WIKI (academic only). |
| روابط | [code](https://github.com/vladmandic/human) · [docs](https://github.com/vladmandic/human/wiki/Models) |

**استُخدم في**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا توجد دقة منشورة. رفض Sitr رأسَي gender وgender-ssrnet-imdb بسبب بيانات IMDB-WIKI، ولم يُختبر FaceRes ولا GEAR.

<a id="levi-hassner-gender-net"></a>

### Levi & Hassner gender_net (Caffe, Adience)

من صورة الوجه · Gil Levi, Tal Hassner · 2015 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

خط الأساس الكلاسيكي من عام 2015 الذي تحمّله دروس OpenCV عبر cv2.dnn. لا تستعمله إلا حدًّا أدنى تقارن به النماذج الأحدث.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 45.6 MB (gender_net.caffemodel) |
| المدخلات | 227×227 crop from a 256 px face |
| الصيغ | caffe |
| الترخيص | none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — No licence in the release; trained on Adience (research use). |
| روابط | [paper](https://www.cv-foundation.org/openaccess/content_cvpr_workshops_2015/W08/papers/Levi_Age_and_Gender_2015_CVPR_paper.pdf) · [docs](https://talhassner.github.io/home/publication/2015_CVPR) |

**نتائج منشورة**

- accuracy (over-sample / single crop) 86.8 ± 1.4 % / 85.9 ± 1.4 % (Adience) · [المصدر](https://www.cv-foundation.org/openaccess/content_cvpr_workshops_2015/W08/papers/Levi_Age_and_Gender_2015_CVPR_paper.pdf)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: تذكر الورقة أن معظم الأخطاء سببها الضبابية والدقة المنخفضة والحجب والرضّع وصغار الأطفال. قديم وبلا ترخيص.

<a id="lfm2-vl-450m"></a>

### LFM2-VL 450M / 1.6B

نماذج لغة ورؤية صغيرة · Liquid AI · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج رؤية ولغة صغير مصمم للهواتف والحواسيب المحمولة. مدقق آخر على الجهاز يستحق التجربة، بترخيص خاص.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 450M (450M; 1.6B (1.58B) also exists) |
| المدخلات | Image + question |
| الصيغ | safetensors, ggml |
| الترخيص | LFM Open License v1.0 <img src="../../site/icons/file-text.svg" width="16" height="16" alt="شروط خاصة" title="شروط خاصة"> — Free use below a company revenue threshold (unverified wording); read the terms. |
| روابط | [weights](https://huggingface.co/LiquidAI/LFM2-VL-450M) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا أرقام منشورة عن الجنس على المحجبات أو صور الظهر أو الفيديو. وقد ترفض النماذج المضبوطة للأمان سؤال «ما جنس هذا الشخص؟» أو تتهرب منه، فقِس نسبة الرفض مع الدقة.

<a id="openvino-person-attributes-0238"></a>

### OpenVINO person-attributes-recognition-crossroad-0238

من صورة الجسم كاملًا · Intel (Open Model Zoo) · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج من Intel لسمات الأشخاص بترخيص متساهل، فيه مخرج is_male. خفيف على المعالج المركزي، لكن مقياس F1 المنشور للجنس ضعيف.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> |
| الحجم | 21.8M |
| المدخلات | 160×80 BGR person crop; standing people, under 20 % occlusion, at least 80 px wide; outputs is_male, has_bag, has_hat, has_longhair… |
| الصيغ | openvino |
| الترخيص | Apache-2.0 |
| روابط | [docs](https://github.com/openvinotoolkit/open_model_zoo/blob/master/models/intel/person-attributes-recognition-crossroad-0238/README.md) |

**نتائج منشورة**

- is_male F1 0.80 (Intel internal) · [المصدر](https://github.com/openvinotoolkit/open_model_zoo/blob/master/models/intel/person-attributes-recognition-crossroad-0238/README.md)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: قيمة F1 البالغة 0.80 لـ is_male أقل بكثير مما يحتاجه المرشِّح. وكانت تجربة Naqi مع نموذج الوجه من Intel (0013) سيئة على الفيديو الحقيقي. ومستودع Open Model Zoo في وضع الصيانة فقط.

<a id="smolvlm-256m"></a>

### SmolVLM 256M / 500M

نماذج لغة ورؤية صغيرة · Hugging Face · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أرخص نموذج رؤية ولغة متاح، صغير بما يكفي للمتصفح. الأرجح أنه أضعف من أن يحكم حكمًا دقيقًا كالجنس على صورة صغيرة، لكن اختباره لحسم ذلك رخيص.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 256M (256M; 500M (0.51B) and SmolVLM2-2.2B also exist. ONNX files are in the repo.) |
| المدخلات | Image + question |
| الصيغ | safetensors, onnx, transformers-js |
| الترخيص | Apache-2.0 |
| روابط | [weights](https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا أرقام منشورة عن الجنس على المحجبات أو صور الظهر أو الفيديو. وقد ترفض النماذج المضبوطة للأمان سؤال «ما جنس هذا الشخص؟» أو تتهرب منه، فقِس نسبة الرفض مع الدقة.

<a id="fairface-resnet34"></a>

### FairFace ResNet-34 (official)

من صورة الوجه · Kimmo Kärkkäinen, Jungseock Joo (UCLA) · 2021 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

النموذج المرجعي من ورقة FairFace، مدرَّب على وجوه متوازنة الأعراق ومختبر على عدة مجموعات بيانات. خط أساس بحثي جيد، لكن الكود بلا ترخيص.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | 224×224 dlib-aligned face, padding 0.25 |
| الصيغ | pytorch |
| الترخيص | none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — The repo has no licence (all rights reserved by default). The FairFace dataset itself is CC BY 4.0. |
| روابط | [code](https://github.com/dchen236/FairFace) · [paper](https://arxiv.org/abs/1908.04913) |

**نتائج منشورة**

- gender accuracy 94.2–94.4 % (FairFace test) — cross-dataset: UTKFace 94.0 %, LFWA+ 92.0–93.0 %, CelebA 98.1 % · [المصدر](https://arxiv.org/abs/1908.04913)

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/plan-censor-who.md) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: استبعده Naqi قبل اختباره لأن نموذجًا بحجم 90 MB تقريبًا يتجاوز ميزانية الإطار على الهاتف بخمسة أضعاف. ويحتاج إلى وجه أمامي يستطيع dlib كشفه.

<a id="fairface-vit-dima806"></a>

### FairFace gender ViT-B/16 (dima806)

من صورة الوجه · dima806 (Hugging Face) · 2024 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا

نموذج ViT بترخيص متساهل مدرَّب على FairFace، مستخدم في Sitr لنظام macOS بصيغة Core ML int8 بحجم 86 MB وبنحو 6 ms للوجه على المحرك العصبي. أفضل مصنف وجوه قيس على صور المحجبات؛ اختره على Apple silicon أو بطاقة رسوميات.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 85.8M · 86 MB (Sitr's Core ML int8-weight build is 86.2 MB (fp16 171.7 MB, fp32 safetensors 343 MB). onnx-community ONNX: int8 87.3 MB, q4f16 49.7 MB.) |
| المدخلات | 224×224 face crop (Sitr: largest face box, 1.4× square), RGB; output [P(woman), P(man)] |
| الصيغ | safetensors, onnx, transformers-js, coreml |
| الترخيص | Apache-2.0 — Trained on FairFace (CC BY 4.0, race-balanced); base google/vit-base-patch16-224-in21k is Apache-2.0. |
| روابط | [weights](https://huggingface.co/dima806/fairface_gender_image_detection) · [onnx](https://huggingface.co/onnx-community/fairface_gender_image_detection-ONNX) · [docs](https://github.com/haithamassoli/Sitr/blob/main/Models/dist/SOURCE.md) |

**نتائج منشورة**

- accuracy / Unknown (P < 0.80), Sitr Commons faces 93.7 % / 3.6 % (Sitr Commons set, 334 single-face images (general, hijab, child, low-light, profile)) — per tag: hijab 97.0 %, child 92.8 %, profile 89.2 %, low-light 88.5 % · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md)
- misclassification among confident answers (shipped app pipeline) 5.6 % (14/252) (sitr-bench on Commons faces, 488 labelled) — 13 of 14 errors had P ≥ 0.90, so a higher threshold does not help; Sitr's own target is ≤ 2 % · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/docs/bench.md)
- women shown as men / men covered (browser test, 3-view rule) 2.4 % / 4.6 % (Commons); 3.1 % / 6.9 % (FairFace val) (232 Commons portraits; 10,919 FairFace val faces) · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)
- accuracy (model card) 93.42 % (female recall 0.905, male recall 0.960) (FairFace, author's 10k split) · [المصدر](https://huggingface.co/dima806/fairface_gender_image_detection)

**السرعة**

- M3 Mac, Core ML int8, CPU + Neural Engine, p50 / p95: 5.74 / 6.98 ms per crop · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md)
- M3 Mac, Chrome, ONNX Runtime Web WASM, 1 / 4 threads (int8 ONNX): 970–1700 ms / 370–415 ms per face · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)

**استُخدم في**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/Models/dist/SOURCE.md) (مستخدم فعليًا), [Sitr (browser extension)](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يخطئ في نحو امرأة من كل عشر بحسب بطاقته (استدعاء الإناث 0.905)، وأخطاؤه واثقة. يعتمد على الوجه فقط. بطيء جدًا في المتصفح عبر WASM (0.4 إلى 1.7 ثانية للوجه)، لذا استبدلت به إضافة Sitr نموذج MobileNetV3 مقطَّرًا. وجزء من الرسم الحسابي int8 يعود إلى المعالج المركزي على Apple silicon.

<a id="siglip2-zero-shot"></a>

### SigLIP2 zero-shot on body crops (base-patch16-256)

بلا تدريب مسبق (نمط CLIP) · Google DeepMind · 2025 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا

مُرمِّز عام للصور والنصوص بترخيص Apache، يُسأل «رجل أم لا؟» على صورة الشخص كاملًا، فيعمل مع الظهر والوجوه المخفية. مستخدم في Mubah بوابةً آمنة عند الشك؛ واختيارنا على Apple silicon وبطاقات الرسوميات والخوادم.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 375M (image + text towers; the image tower is about 93M. Text prompts are embedded once, so only the image tower runs per crop. Larger so400m and giant variants exist.) |
| المدخلات | Person (body) crop, 256 px; 12 prompts: 3 male ('a photo of a man', 'a man', 'an adult man') vs 9 non-male (woman, girl, boy, child, elderly woman, person seen from behind…) |
| الصيغ | pytorch, safetensors, onnx, transformers-js |
| الترخيص | Apache-2.0 — Pre-trained on Google's WebLI web data, which is not published. |
| روابط | [weights](https://huggingface.co/google/siglip2-base-patch16-256) · [onnx](https://huggingface.co/onnx-community/siglip2-base-patch16-256-ONNX) · [paper](https://arxiv.org/abs/2502.14786) · [docs](https://github.com/haithamassoli/mubah/blob/main/docs/spikes/notes.md) |

**نتائج منشورة**

- women/non-male shown / men passed (fail-safe gate, p_male > 0.85) 0 leaks / 100 % men passed (Mubah calibration set: 35 Wikimedia Commons portraits (16 male, 19 non-male); also 0 leaks on 96 px and 48 px JPEG-q30 copies) — a tiny set; women-only mode threshold is uncalibrated · [المصدر](https://github.com/haithamassoli/mubah/blob/main/docs/spikes/notes.md)
- unblurred-woman frames (release bar, Balanced preset) 0 (Mubah eval clips (3 synthetic, 2 real NASA clips judged frame by frame)) · [المصدر](https://github.com/haithamassoli/mubah/blob/main/eval/README.md)

**السرعة**

- M3 Mac, PyTorch MPS fp32, batch 8 (noisy under thermal load): about 29 crops/s · [المصدر](https://github.com/haithamassoli/mubah/blob/main/docs/spikes/notes.md)

**استُخدم في**: [Mubah](https://github.com/haithamassoli/mubah/blob/main/docs/decisions.md) (مستخدم فعليًا)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ضُبطت عتبته على 35 صورة فقط، فنسبة التسريب في الواقع غير معروفة. وهو يغطي أيضًا، عن قصد، الرجال الذين يولّون ظهورهم. غير موثوق مع الرسوم المتحركة. ضُبطت العتبة بدقة fp32، فأعد فحصها قبل الانتقال إلى fp16. وتذكر خطة Naqi أيضًا رأس تصنيف خطيًا فوق SigLIP2 B/32 (يُقدَّر بـ 21 ms بدقة int8 على معالج الحاسوب)، ولم يُبنَ.

<a id="awiros-person-attribute"></a>

### Awiros person-attribute-recognition (ConvNeXt V2 Tiny)

من صورة الجسم كاملًا · Awiros · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج لسمات الجسم قيس على صور حقيقية صعبة من كاميرات المراقبة، منها مشاهد ليلية. فائدته الكبرى في مجموعة قياسه، التي تُظهر أن مُرمِّزًا عامًا مع رأس تصنيف بسيط يتفوق عليه.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 112 MB (ONNX) |
| المدخلات | Person crop from CCTV; 17 attributes including gender |
| الصيغ | onnx |
| الترخيص | other / other (custom terms) <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — The model card licence is 'other'; read the terms before use. The 35,831-crop benchmark is gated. |
| روابط | [weights](https://huggingface.co/Awiros/person-attribute-recognition) |

**نتائج منشورة**

- gender accuracy 91.57 % (Awiros real-world CCTV benchmark, 35,831 person crops, indoor and night) — same benchmark: a frozen PE-Core-G14 linear probe reached 96.00 % · [المصدر](https://huggingface.co/Awiros/person-attribute-recognition)

<a id="openclip-zero-shot"></a>

### CLIP / OpenCLIP zero-shot (ViT-B/32, ViT-L/14)

بلا تدريب مسبق (نمط CLIP) · OpenAI; LAION / OpenCLIP · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

المُرمِّز الأصلي للصور والنصوص، يصلح مصنِّفًا «امرأة أم رجل» بلا تدريب، وله نسخة جاهزة لمكتبة transformers.js. خط أساس لعائلة التصنيف بلا تدريب؛ والأفضل SigLIP2 أو PE-Core في العمل الجديد.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 151M (ViT-B/32, image + text; ViT-L/14 is larger) |
| المدخلات | Image or person crop with text prompts such as 'a photo of a woman' / 'a photo of a man' |
| الصيغ | pytorch, onnx, transformers-js |
| الترخيص | MIT — Trained on web-scraped image-text pairs (OpenAI WIT, LAION-2B), with documented gender disparities. |
| روابط | [code](https://github.com/mlfoundations/open_clip) · [weights](https://huggingface.co/laion/CLIP-ViT-B-32-laion2B-s34B-b79K) · [onnx](https://huggingface.co/Xenova/clip-vit-base-patch32) · [paper](https://arxiv.org/abs/2103.00020) |

**نتائج منشورة**

- zero-shot gender accuracy, full face / eyes only 95.54 % / up to 85.29 % after threshold re-alignment (Adience frontal faces (full and periocular crops)) — eyes-only predictions are strongly biased toward 'male', i.e. niqab-wearing women risk being labelled men · [المصدر](https://arxiv.org/abs/2610.06102)
- linear-probe gender accuracy above 95 % for every race group (FairFace) · [المصدر](https://arxiv.org/abs/2103.00020)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يميل بقوة إلى «ذكر» حين لا تظهر إلا العينان، وهذا أسوأ خطأ مع المنتقبات. ولم تجعل زيادة بيانات OpenCLIP تنبؤات الجنس أعدل. اضبط العتبة لكل نوع من المحتوى واستعمل مجموعة من العبارات. وقد استبعد Naqi هذا النوع على Android بسبب السرعة على معالجات ARM والتحيّز، دون أن يقيسه.

<a id="dima806-man-woman-face"></a>

### dima806/man_woman_face_image_detection (ViT-B/16)

من صورة الوجه · dima806 (Hugging Face) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

شقيق لنموذج FairFace ViT مدرَّب على بيانات غير موثَّقة. لا يستحق إلا المقارنة به؛ فرقمه المرتفع مقيس على بياناته هو.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 85.8M · 343 MB (fp32 safetensors; no official ONNX) |
| المدخلات | 224×224 face crop |
| الصيغ | safetensors |
| الترخيص | Apache-2.0 — Training data provenance is not stated. |
| روابط | [weights](https://huggingface.co/dima806/man_woman_face_image_detection) |

**نتائج منشورة**

- accuracy (model card) 98.71 % (author's own split, 102,124 images) · [المصدر](https://huggingface.co/dima806/man_woman_face_image_detection)

<a id="fastvlm-0-5b"></a>

### FastVLM 0.5B / 1.5B (Apple)

نماذج لغة ورؤية صغيرة · Apple · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج رؤية ولغة من Apple مضبوط لترميز الصور بسرعة على iPhone وMac، ويدعم MLX. ترخيصه للبحث فقط.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 760M |
| المدخلات | Image + question |
| الصيغ | pytorch, mlx, tflite |
| الترخيص | Apple AMLR / Apple AMLR (research use) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> |
| روابط | [weights](https://huggingface.co/apple/FastVLM-0.5B) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا أرقام منشورة عن الجنس على المحجبات أو صور الظهر أو الفيديو. وقد ترفض النماذج المضبوطة للأمان سؤال «ما جنس هذا الشخص؟» أو تتهرب منه، فقِس نسبة الرفض مع الدقة.

<a id="florence-2"></a>

### Florence-2 (base / large)

نماذج لغة ورؤية صغيرة · Microsoft · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج رؤية صغير بترخيص MIT يصف الصور ويربط العبارات بمستطيلات فيها. لا يجيب عن الأسئلة، لكن وصفًا مثل «امرأة ترتدي حجابًا» مع تحديد موضعها يصلح رأيًا ثانيًا في المعالجة المسبقة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 230M (base 0.23B; large 0.78B) |
| المدخلات | Image + task token (caption, detailed caption, phrase grounding); no free-form questions |
| الصيغ | pytorch, onnx, transformers-js |
| الترخيص | MIT |
| روابط | [weights](https://huggingface.co/microsoft/Florence-2-base) · [onnx](https://huggingface.co/onnx-community/Florence-2-base-ft) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يجب استخراج الجنس من نص الوصف، وهذا هشّ. لا أرقام منشورة عن الجنس على المحجبات أو صور الظهر أو الفيديو. وقد ترفض النماذج المضبوطة للأمان سؤال «ما جنس هذا الشخص؟» أو تتهرب منه، فقِس نسبة الرفض مع الدقة.

<a id="gemma-4-e2b"></a>

### Gemma 4 E2B / E4B

نماذج لغة ورؤية صغيرة · Google · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج Google متعدد الوسائط المصمم للأجهزة، صار بترخيص Apache، وله نسخة لمكتبة transformers.js. مدقق مرشّح للهواتف والمتصفحات في المعالجة المسبقة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 5120M (E2B, including embeddings (about 2B effective)) |
| المدخلات | Image + question |
| الصيغ | safetensors, onnx, transformers-js |
| الترخيص | Apache-2.0 — Its predecessor Gemma 3n E2B used the Gemma licence. |
| روابط | [weights](https://huggingface.co/google/gemma-4-E2B-it) · [onnx](https://huggingface.co/onnx-community/gemma-4-E2B-it-ONNX) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا أرقام منشورة عن الجنس على المحجبات أو صور الظهر أو الفيديو. وقد ترفض النماذج المضبوطة للأمان سؤال «ما جنس هذا الشخص؟» أو تتهرب منه، فقِس نسبة الرفض مع الدقة.

<a id="inafaceanalyzer"></a>

### inaFaceAnalyzer (ResNet-50 age + gender)

من صورة الوجه · INA (French National Audiovisual Institute) · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أداة لتحليل جنس الوجوه صُمّمت لدراسة أرشيف التلفزيون، فيها سلسلة معالجة كاملة للفيديو مع تتبّع. تصميم مرجعي مفيد لمعالجة الفيديو مسبقًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — (ResNet-50 backbone) |
| المدخلات | Face crops from video, with face tracking |
| الصيغ | keras, onnx |
| الترخيص | MIT / shipped with the package (licence not stated separately; unverified) <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> |
| روابط | [code](https://github.com/ina-foss/inaFaceAnalyzer) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يدّعي ملف README نتائج منافسة مع تحيّز أقل، لكننا لم نتحقق من الأرقام.

<a id="internvl3-5-1b"></a>

### InternVL3.5-1B

نماذج لغة ورؤية صغيرة · Shanghai AI Lab (OpenGVLab) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج رؤية ولغة بمليار معامل وترخيص Apache. بديل لـ Moondream وQwen3-VL في التدقيق على الحاسوب.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 1060M |
| المدخلات | Image + question |
| الصيغ | pytorch, safetensors |
| الترخيص | Apache-2.0 |
| روابط | [weights](https://huggingface.co/OpenGVLab/InternVL3_5-1B) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا أرقام منشورة عن الجنس على المحجبات أو صور الظهر أو الفيديو. وقد ترفض النماذج المضبوطة للأمان سؤال «ما جنس هذا الشخص؟» أو تتهرب منه، فقِس نسبة الرفض مع الدقة.

<a id="pe-core-linear-probe"></a>

### Meta Perception Encoder (PE-Core) + linear probe

بلا تدريب مسبق (نمط CLIP) · Meta FAIR · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

عائلة مُرمِّزات صور بترخيص Apache (من T16 إلى G14)، تبلغ ميزاتها المجمّدة 96 % دقة في الجنس على صور أجسام صعبة برأس خطي فقط. أقوى دليل على أن المُرمِّز مع رأس بسيط يعمل دون وجوه.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | Person crop; a small linear head trained on frozen image features (or zero-shot with text prompts) |
| الصيغ | pytorch |
| الترخيص | Apache-2.0 |
| روابط | [code](https://github.com/facebookresearch/perception_models) · [weights](https://huggingface.co/facebook/PE-Core-B16-224) · [docs](https://huggingface.co/facebook/PE-Core-G14-448) |

**نتائج منشورة**

- gender accuracy, frozen G14 + linear probe 96.00 % (Awiros real-world CCTV benchmark, 35,831 person crops, indoor and night) · [المصدر](https://huggingface.co/Awiros/person-attribute-recognition)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: نسبة 96 % للنموذج الضخم G14؛ أما النسخ الصغيرة T16 وS16 وB16 فلا أرقام لها في الجنس، وتحتاج إلى رأس واختبار منا. ويجب تدريب الرأس، والأفضل على أجسام LAGENDA (ترخيص CC BY 2.0) مع أمثلة لمحجبات.

<a id="mivolo-v1"></a>

### MiVOLO v1 (mivolo_d1, 224)

من الوجه والجسم معًا · Layer Team, SaluteDevices (Kuprashevich, Tolstykh) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

النسخة الأولى من MiVOLO بدقة 224 بكسل، أخف من الثانية ومنشورة مع نتائج للجسم وحده. جرّبها حيث تكون الثانية بطيئة؛ أما MiVOLO-Next فلم تُنشر أوزانه بعد.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | 224×224 face and body crops |
| الصيغ | pytorch |
| الترخيص | Apache-2.0 / none stated (Google Drive release) <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — Treat the weights as non-commercial like v2. Trained on LAGENDA (CC BY 2.0) and IMDB-clean (academic). |
| روابط | [code](https://github.com/WildChlamydia/MiVOLO) · [paper](https://arxiv.org/abs/2307.04616) |

**نتائج منشورة**

- gender accuracy, body only 96.48 % (IMDB-clean) — face + body 99.46 %; LAGENDA 97.36 %; FairFace 95.73 % · [المصدر](https://github.com/WildChlamydia/MiVOLO)

<a id="moondream2"></a>

### Moondream 2

نماذج لغة ورؤية صغيرة · Vikhyat Korrapati (M87 Labs) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج رؤية ولغة بحجم 1.9 مليار معامل وترخيص Apache، يجيب عن الأسئلة ويستطيع الإشارة إلى الأشياء وكشفها. مدقق رخيص على الحاسوب للمسارات التي تتردد فيها النماذج السريعة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 1930M |
| المدخلات | Image + question; also has point and detect skills |
| الصيغ | pytorch, safetensors, ggml |
| الترخيص | Apache-2.0 — Moondream 3 preview (9.27B MoE) uses a custom licence. |
| روابط | [weights](https://huggingface.co/vikhyatk/moondream2) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا أرقام منشورة عن الجنس على المحجبات أو صور الظهر أو الفيديو. وقد ترفض النماذج المضبوطة للأمان سؤال «ما جنس هذا الشخص؟» أو تتهرب منه، فقِس نسبة الرفض مع الدقة.

<a id="ntqai-pedestrian-gender"></a>

### NTQAI pedestrian_gender_recognition (BEiT-base)

من صورة الجسم كاملًا · NTQ AI · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مصنف لجنس الجسم كاملًا بترخيص متساهل وملف ONNX جاهز، مدرَّب على مشاة بعيدين عن الكاميرا. تصويت جيد من الجسم للمعالجة المسبقة على الحاسوب.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 86.2M · 365.3 MB (model.onnx fp32 (safetensors 346.8 MB); int8 quantization should bring it near 90 MB (not done)) |
| المدخلات | 224×224 pedestrian crop |
| الصيغ | safetensors, onnx |
| الترخيص | Apache-2.0 — Trained on PETA, a research-only pedestrian dataset. A companion age model exists (NTQAI/pedestrian_age_recognition). |
| روابط | [weights](https://huggingface.co/NTQAI/pedestrian_gender_recognition) |

**نتائج منشورة**

- accuracy 91.07 % (PETA eval) · [المصدر](https://huggingface.co/NTQAI/pedestrian_gender_recognition)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: بيانات PETA لقطات مراقبة، بلا محجبات ولا فيديو من وسائل التواصل. وحجم 365 MB ثقيل على المتصفح ما لم يُضغط.

<a id="paligemma2-3b"></a>

### PaliGemma 2 3B

نماذج لغة ورؤية صغيرة · Google · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج أساسي للرؤية واللغة بحجم 3 مليارات معامل مُعدّ للضبط الدقيق. يُظهر ضبطه الدقيق FaceScan قدرته في الجنس؛ استعمله أساسًا لضبط دقيق على صور الجسم، لا كما هو.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 3030M |
| المدخلات | 224 px image + text prompt |
| الصيغ | pytorch, safetensors |
| الترخيص | Gemma Terms of Use <img src="../../site/icons/file-text.svg" width="16" height="16" alt="شروط خاصة" title="شروط خاصة"> — Custom Gemma terms with a prohibited-use policy; read them before redistribution. |
| روابط | [weights](https://huggingface.co/google/paligemma2-3b-pt-224) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا أرقام منشورة عن الجنس على المحجبات أو صور الظهر أو الفيديو. وقد ترفض النماذج المضبوطة للأمان سؤال «ما جنس هذا الشخص؟» أو تتهرب منه، فقِس نسبة الرفض مع الدقة.

<a id="qwen2-5-vl-3b"></a>

### Qwen2.5-VL-3B

نماذج لغة ورؤية صغيرة · Alibaba Qwen · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج رؤية ولغة صغير وقادر على تحديد المواضع، لكن نسخة 3B بترخيص للبحث فقط. استعمل Qwen3-VL-2B أو 4B (ترخيص Apache) بدلًا منه.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 3750M |
| المدخلات | Image + question; can return boxes |
| الصيغ | pytorch, safetensors, ggml, mlx |
| الترخيص | Qwen Research License <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> |
| روابط | [weights](https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا أرقام منشورة عن الجنس على المحجبات أو صور الظهر أو الفيديو. وقد ترفض النماذج المضبوطة للأمان سؤال «ما جنس هذا الشخص؟» أو تتهرب منه، فقِس نسبة الرفض مع الدقة.

<a id="qwen3-vl-2b"></a>

### Qwen3-VL-2B / 4B

نماذج لغة ورؤية صغيرة · Alibaba Qwen · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج رؤية ولغة بترخيص Apache وقدرة قوية على تحديد المواضع، يمكن سؤاله: «هل الشخص في المستطيل رجل أم امرأة أم غير واضح؟». مدقق جيد على بطاقة الرسوميات للمسارات المترددة في المعالجة المسبقة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 2130M (2B; the 4B is 4.44B) |
| المدخلات | Image or video + question; can return boxes |
| الصيغ | pytorch, safetensors, ggml, mlx |
| الترخيص | Apache-2.0 |
| روابط | [weights](https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا أرقام منشورة عن الجنس على المحجبات أو صور الظهر أو الفيديو. وقد ترفض النماذج المضبوطة للأمان سؤال «ما جنس هذا الشخص؟» أو تتهرب منه، فقِس نسبة الرفض مع الدقة.

<a id="qwen3-5-0-8b"></a>

### Qwen3.5-0.8B (multimodal)

نماذج لغة ورؤية صغيرة · Alibaba Qwen · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج متعدد الوسائط أصلًا بأقل من مليار معامل وترخيص Apache، وله نسخة ONNX لمكتبة transformers.js. أصغر نموذج رؤية ولغة يستحق الاختبار رأيًا ثانيًا على الجهاز.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 870M (0.8B; 2B (2.27B) and 4B sizes exist) |
| المدخلات | Image + question |
| الصيغ | safetensors, onnx, transformers-js, ggml |
| الترخيص | Apache-2.0 |
| روابط | [weights](https://huggingface.co/Qwen/Qwen3.5-0.8B) · [onnx](https://huggingface.co/onnx-community/Qwen3.5-0.8B-ONNX) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا أرقام منشورة عن الجنس على المحجبات أو صور الظهر أو الفيديو. وقد ترفض النماذج المضبوطة للأمان سؤال «ما جنس هذا الشخص؟» أو تتهرب منه، فقِس نسبة الرفض مع الدقة.

<a id="rethinking-par"></a>

### Rethinking of PAR (strong baselines)

من صورة الجسم كاملًا · Jian Jia et al. (valencebond) · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

خط الأساس البحثي المعتاد للتعرف على سمات المشاة، ومنها سمة «أنثى». مفيد لتدريب رأس خاص بنا لجنس الجسم، لا للاستخدام المباشر في تطبيق.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | Pedestrian crop, about 256×192 (unverified); ResNet-50 or ViT backbones |
| الصيغ | pytorch |
| الترخيص | none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — No licence in the repo; weights on Google Drive; trained on PA-100K / RAP / PETA (research only). |
| روابط | [code](https://github.com/valencebond/Rethinking_of_PAR) · [paper](https://arxiv.org/abs/2107.03576) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: بلا ترخيص، فلا يجوز إعادة توزيع الأوزان. ولا يذكر إلا متوسط الدقة على كل السمات، لا دقة سمة «أنثى».

<a id="syntheticbot-clip-face-attribute"></a>

### syntheticbot/clip-face-attribute-classifier (CLIP ViT-L/14)

من صورة الوجه · syntheticbot (Hugging Face) · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

ضبط دقيق كبير لنموذج CLIP ViT-L/14 حقق أعلى نتيجة لجنس الوجه على FairFace بين النماذج المتساهلة الترخيص التي وجدناها. يصلح معلّمًا أو مرجعًا للمعالجة المسبقة، لا للاستعمال المباشر.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 303M · 1210 MB (safetensors) |
| المدخلات | 224×224 face crop |
| الصيغ | safetensors |
| الترخيص | Apache-2.0 — Fine-tuned from OpenAI CLIP ViT-L/14 (MIT) on FairFace (CC BY 4.0). |
| روابط | [weights](https://huggingface.co/syntheticbot/clip-face-attribute-classifier) |

**نتائج منشورة**

- gender accuracy (model card) 96.38 % (FairFace) · [المصدر](https://huggingface.co/syntheticbot/clip-face-attribute-classifier)

<a id="abhilash88-age-gender"></a>

### abhilash88/age-gender-prediction (ViT, UTKFace)

من صورة الوجه · abhilash88 (Hugging Face) · 2025 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

نموذج ViT يتنبأ بالعمر والجنس، وله نسخة لمكتبة transformers.js. تغطي UTKFace الأطفال وكبار السن، لكن ترخيص البيانات يجعل الاعتماد على الأوزان صعبًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 345 MB (fp32 ONNX (347 MB safetensors)) |
| المدخلات | 224×224 face crop |
| الصيغ | pytorch, onnx, transformers-js |
| الترخيص | Apache-2.0 — Trained on UTKFace, which is licensed for non-commercial research only, so the Apache-2.0 label on the weights is doubtful. |
| روابط | [weights](https://huggingface.co/abhilash88/age-gender-prediction) · [onnx](https://huggingface.co/onnx-community/age-gender-prediction-ONNX) |

**نتائج منشورة**

- gender accuracy (model card) 94.3 % (age MAE 4.5) (UTKFace) · [المصدر](https://huggingface.co/abhilash88/age-gender-prediction)

**استُخدم في**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: رفضه Sitr لأن UTKFace غير تجارية. كبير بالنسبة إلى نموذج وجه (345 MB).

<a id="deepface-gender"></a>

### DeepFace gender (VGG-Face)

من صورة الوجه · Sefik Ilkin Serengil · 2020 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

غلاف Python مريح يجمع كشف الوجه ومحاذاته ورأس تصنيف للجنس مبنيًا على VGG-Face. مفيد للتجارب السريعة على الحاسوب، وثقيل جدًا لغير ذلك.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 537 MB (gender_model_weights.h5; .onnx and .pth copies exist) |
| المدخلات | 224×224 face crop; DeepFace can call many detectors (RetinaFace, MediaPipe, YuNet, YOLO…) |
| الصيغ | keras, onnx, pytorch |
| الترخيص | MIT / inherited from training data (IMDB-WIKI, academic only) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — The README says model licences are inherited from their sources; IMDB-WIKI is for academic research only. |
| روابط | [code](https://github.com/serengil/deepface) · [weights](https://github.com/serengil/deepface_models/releases) |

**نتائج منشورة**

- accuracy / precision / recall (author's tutorial) 97.44 % / 96.29 % / 95.05 % (author's test split) · [المصدر](https://github.com/serengil/deepface)

**استُخدم في**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: قديم (VGG-16 بحجم 537 MB) ومدرَّب على بيانات للبحث الأكاديمي فقط. رفض Sitr مشتقات VGG-Face بسبب الترخيص.

<a id="prithivmlmods-gender-classifier-mini"></a>

### prithivMLmods Gender-Classifier-Mini (SigLIP2 fine-tune)

من صورة الوجه · prithivMLmods (Hugging Face) · 2025 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

برج الصور من SigLIP2-base مع رأس تصنيف للجنس بعد ضبط دقيق. يدل على أن ميزات SigLIP2 تحمل الجنس جيدًا؛ والأنفع أن ندرّب رأسًا خاصًا بنا على صور الجسم.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 92.9M · 371.6 MB (fp32 safetensors (SigLIP2-base vision tower + head). The sibling Realistic-Gender-Classification is the same size (97.06 % on 3,200 portraits).) |
| المدخلات | 224×224 image |
| الصيغ | safetensors |
| الترخيص | Apache-2.0 — Training data (myvision/gender-classification; 'realistic portraits' for the sibling model) could not be verified by Sitr. |
| روابط | [weights](https://huggingface.co/prithivMLmods/Gender-Classifier-Mini) · [docs](https://huggingface.co/prithivMLmods/Realistic-Gender-Classification) |

**نتائج منشورة**

- accuracy (model card) 97.20 % (5,000 images of myvision/gender-classification) · [المصدر](https://huggingface.co/prithivMLmods/Gender-Classifier-Mini)

**استُخدم في**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: رفض Sitr نموذجَي prithivMLmods كليهما: حجم 372 MB ستة أضعاف حدّه البالغ 60 MB، وبيانات التدريب لا يمكن التحقق منها. دُرِّبا على صور شخصية، فلم يُختبرا على صور الجسم الكامل وإطارات الفيديو.

<a id="rizvandwiki-gender-classification"></a>

### rizvandwiki/gender-classification (ViT, HuggingPics)

من صورة الوجه · rizvandwiki (Hugging Face) · 2022 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

أكثر نماذج الجنس تنزيلًا على Hugging Face، وله نسخ جاهزة بصيغتي ONNX وTFLite. تجنّبه خيارًا افتراضيًا: لا ترخيص له، وبيانات تدريبه مجهولة جُمعت من الويب.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 85.8M · 49.7 MB (onnx-community q4f16 ONNX; fp32 343 MB; TFLite fp16 port of the -2 model 171.8 MB) |
| المدخلات | 224×224 image |
| الصيغ | safetensors, onnx, transformers-js, tflite |
| الترخيص | none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — No licence on the model card; trained on images scraped from web search (HuggingPics). The TFLite port is of gender-classification-2 (99.11 % on its own small val set). |
| روابط | [weights](https://huggingface.co/rizvandwiki/gender-classification) · [onnx](https://huggingface.co/onnx-community/gender-classification-ONNX) · [tflite](https://huggingface.co/SynthAIzer/gender-classification-tflite) |

**نتائج منشورة**

- accuracy (model card) 92.44 % (HuggingPics web-scraped val set) · [المصدر](https://huggingface.co/rizvandwiki/gender-classification)

**استُخدم في**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: رفضه Sitr لأسباب تتعلق بالترخيص والبيانات. ورقمه مقيس على مجموعة تحقق جُمعت بالطريقة نفسها.

<a id="sitr-createml-gender"></a>

### Sitr Create ML scene print + logistic regression

من صورة الوجه · Sitr project · 2026 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

مصنف محلي الصنع لأجهزة Apple فقط، بُني بأداة Create ML فوق ميزات الصور المدمجة في النظام. حجمه صغير جدًا، لكنه أضعف بوضوح من شبكة مدرَّبة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | — (6.8 KB head plus the feature extractor built into the OS) |
| المدخلات | 360×360 face crop, Apple platforms only |
| الصيغ | coreml |
| الترخيص | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — A 6.8 KB logistic-regression head of Sitr's own on top of Apple's built-in Vision feature print, which ships with macOS/iOS and cannot be taken elsewhere. Trained on FairFace 1.25 (CC BY 4.0). |
| روابط | [docs](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md) |

**نتائج منشورة**

- accuracy / Unknown (P < 0.80) 88.9 % / 17.7 % (Sitr Commons set, 334 single-face images) — profile 73.0 %, child 82.6 %, hijab 94.8 %; FairFace 762 faces 87.3 % · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md)

**السرعة**

- M3 Mac, Core ML, CPU + Neural Engine (preliminary, noisy): 6.1–6.2 ms per crop · [المصدر](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md)

**استُخدم في**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: رفضه Sitr: دقة 88.9 % مع 17.7 % «غير معروف»، و73 % فقط على الوجوه الجانبية. لا يعمل إلا حيث يوجد مستخرج الميزات من Apple.

<a id="aws-rekognition-gender"></a>

### AWS Rekognition DetectFaces (Gender)

من صورة الوجه · Amazon Web Services · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

آخر واجهة سحابية كبيرة ما زالت تعيد تصنيفًا للجنس (أوقفت Azure خدمتها عام 2023). مرجع مغلق فقط؛ فرفع الوسائط الخاصة يناقض فكرة المرشِّح العامل على الجهاز.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> |
| الحجم | — |
| المدخلات | Any image; returns Male/Female with a 0–100 confidence per detected face |
| الصيغ | api |
| الترخيص | proprietary <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Paid cloud API: every image leaves the device. |
| روابط | [docs](https://docs.aws.amazon.com/rekognition/latest/APIReference/API_Gender.html) |

**نتائج منشورة**

- average accuracy (third-party study) 79.49 % (arXiv 2305.03881 (worse on non-frontal faces)) — unverified · [المصدر](https://arxiv.org/pdf/2305.03881)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: تقول AWS إن التصنيف يعكس المظهر فقط، وتوصي بعتبة 99 % في الاستخدامات الحساسة، وتعرض وثائقها رجلًا طويل الشعر صُنِّف أنثى. يعتمد على الوجه فقط.

<a id="facescan-paligemma-gender"></a>

### FaceScanPaliGemma_Gender (NYU Abu Dhabi)

نماذج لغة ورؤية صغيرة · NYUAD ComNets · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج PaliGemma مضبوط للإجابة عن جنس الوجه، من جامعة في الخليج. دقيق على FairFace، لكنه نموذج بثلاثة مليارات معامل لمهمة يؤديها نموذج CNN بحجم 17 MB بدقة قريبة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 2920M · 5850 MB (bf16 safetensors) |
| المدخلات | 224 px face image + prompt |
| الصيغ | safetensors |
| الترخيص | Gemma Terms of Use <img src="../../site/icons/file-text.svg" width="16" height="16" alt="شروط خاصة" title="شروط خاصة"> — Gemma terms; the card says research purposes. |
| روابط | [weights](https://huggingface.co/NYUAD-ComNets/FaceScanPaliGemma_Gender) |

**نتائج منشورة**

- accuracy / F1 95.8 % / 96 % (FairFace) · [المصدر](https://huggingface.co/NYUAD-ComNets/FaceScanPaliGemma_Gender)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يعتمد على الوجه فقط، فيشارك نماذج الوجه نقاط عماها. لا أرقام منشورة عن الجنس على المحجبات أو صور الظهر أو الفيديو. وقد ترفض النماذج المضبوطة للأمان سؤال «ما جنس هذا الشخص؟» أو تتهرب منه، فقِس نسبة الرفض مع الدقة.

<a id="llava-next-34b"></a>

### LLaVA-NeXT-34B (reference VLM)

نماذج لغة ورؤية صغيرة · LLaVA team · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج رؤية ولغة مفتوح وكبير، حكم على الجنس في دراسة عام 2024 أفضل من أي نموذج متخصص حين أُخفيت الوجوه. دليل على أن سياق الجسم كله يكفي؛ يصلح مدققًا أو أداة توسيم على الخادم فقط.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 34000M |
| المدخلات | Image + question |
| الصيغ | pytorch |
| الترخيص | Apache-2.0 / depends on the Yi-34B base model licence <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — unverified; check the base model terms |
| روابط | [weights](https://huggingface.co/liuhaotian/llava-v1.6-34b) · [paper](https://arxiv.org/abs/2403.02302) |

**نتائج منشورة**

- gender accuracy with the face hidden 97.82 % (NanoLAGENDA (faces hidden)) — same study: fine-tuned ShareGPT4V-13B 98.10 %, GPT-4o 96.92 %, MiVOLO v2 95.61 %; ChatGPT refused over 21 % of images and Gemini refused images of people · [المصدر](https://arxiv.org/abs/2403.02302)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: تركزت الأخطاء في تلك الدراسة على الرجال طوال الشعر. يعمل على خادم فقط. لا أرقام منشورة عن الجنس على المحجبات أو صور الظهر أو الفيديو. وقد ترفض النماذج المضبوطة للأمان سؤال «ما جنس هذا الشخص؟» أو تتهرب منه، فقِس نسبة الرفض مع الدقة.

<a id="openpar"></a>

### OpenPAR toolkit (PromptPAR, SequencePAR, LLM-PAR…)

من صورة الجسم كاملًا · Event-AHU (Xiao Wang et al.) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مجموعة أدوات بحثية فيها أحدث طرق التعرف على سمات المشاة، وكثير منها مبني على CLIP. تستحق النظر للأفكار، وهي أثقل وأقل وضوحًا في الترخيص من أن تُستخدم في تطبيق.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | Pedestrian crop, 224 px; mostly CLIP ViT-L/14 backbones |
| الصيغ | pytorch |
| الترخيص | MIT / not stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — Checkpoints are partly on BaiduDrive/Dropbox without a stated licence; trained on research-only PAR datasets. |
| روابط | [code](https://github.com/Event-AHU/OpenPAR) |

<a id="mivolo-v2"></a>

### MiVOLO v2 (face + body)

من الوجه والجسم معًا · Layer Team, SaluteDevices (Kuprashevich, Tolstykh) · 2024 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

أقوى نموذج مفتوح يحكم من الجسم حين لا يظهر الوجه (95.6 % مع إخفاء الوجوه). اختيارنا لخوادم بطاقات الرسوميات، إن قبلت أوزانًا غير تجارية.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 28.76M · 115 MB (fp32 safetensors; fp16 supported) |
| المدخلات | 384×384 face crop and body crop stacked as 6 channels; either may be missing (body only works) |
| الصيغ | pytorch, safetensors |
| الترخيص | Apache-2.0 / CC BY-NC 4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — The matching person + face detector (yolov8x_person_face, 136.7 MB) is AGPL-3.0. A community ONNX (Sam-Apostel/mivolo-v2-age-onnx) exports the age head only and its Apache-2.0 tag conflicts with upstream. |
| روابط | [code](https://github.com/WildChlamydia/MiVOLO) · [weights](https://huggingface.co/iitolstykh/mivolo_v2) · [paper](https://arxiv.org/abs/2403.02302) |

**نتائج منشورة**

- gender accuracy with no face visible 95.61 % (NanoLAGENDA (faces hidden)) · [المصدر](https://arxiv.org/abs/2403.02302)
- gender accuracy, face + body 97.99 % (LAGENDA), 97.5 % (FairFace), 97.39 % (Adience) (LAGENDA / FairFace / Adience) — LAGENDA and Adience (face) from the GitHub README; FairFace from the 2024 paper (arXiv 2403.02302). The Hugging Face card lists only Adience, 97.3 %. · [المصدر](https://github.com/WildChlamydia/MiVOLO)

**السرعة**

- M3 Mac, PyTorch fp32 on MPS (col2im falls back to CPU), warm median: 80.42 ms per crop; a whole Short took 37.44 s vs 0.29 s for InsightFace genderage · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)

**استُخدم في**: [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/decision-ios.md) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: رفضه Naqi لأجهزة iPhone: يفشل تحويله إلى Core ML (بسبب col2im)، وكان على M3 أبطأ من genderage بنحو 130 مرة للفيديو الواحد. ويقول مطوّروه إن ONNX ضعيف مع الدفعات وإن التحويل إلى TensorRT أو OpenVINO غير ممكن. نقاط ضعفه المعروفة: الاعتماد على طول الشعر، والأطفال، والصور الصغيرة. ولم يُقس بعد على المحجبات أو المنتقبات.
<!-- END GENERATED: details -->

</div>
