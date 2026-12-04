<p align="center"><a href="README.md">English</a> · <b>العربية</b></p>

<div dir="rtl">

# <img src="../../site/icons/music.svg" width="28" height="28" alt="إزالة الموسيقى" title="إزالة الموسيقى"> إزالة الموسيقى

> إبقاء الكلام (والأصوات البشرية) وحذف الآلات الموسيقية.

[→ كل الفئات](../../README.ar.md) · [كيف تختار](../../docs/choosing.ar.md) · [فئات الأجهزة](../../docs/device-tiers.ar.md)

## الغرض منه

يتجنّب كثير من المسلمين سماع المعازف، لكنهم يريدون مع ذلك مشاهدة الدروس والأفلام الوثائقية والأخبار
والرسوم المتحركة والمدوّنات المرئية والبودكاست التي تصاحبها موسيقى. تفكّك إزالة الموسيقى الصوتَ إلى مكوّناته،
فتُبقي الصوت البشري وتحذف الآلات، ليبقى المقطع صالحًا للمشاهدة دون موسيقى.

النتيجة الجيدة تجمع ثلاثة أمور:

- **كلام طبيعي كامل:** لا كلمات ناقصة، ولا صوت مكتوم كأنه تحت الماء، ولا نقرات عند حدود المقاطع.
- **آلات تختفي عن السمع،** بما فيها الموسيقى الخافتة *تحت* الكلام. هنا تتسرّب الموسيقى في معظم النماذج، لأن الصوت
  البشري يفتح «قناع» النموذج فيمرّ معه ما تحته.
- **تلاوة القرآن والأذان تمرّان سليمتين.** يعامل الفاصلُ التلاوةَ صوتًا بشريًا، وهذا ما نريده. ويأتي الخطر من
  الأدوات المحيطة به كما سيأتي.

**الكلام والغناء.** كل نموذج تحت «فصل الصوت البشري عن الموسيقى» يُبقي الصوت البشري *كله*، والغناء منه. تبقى
الأناشيد والقطع المؤدّاة بلا آلات، وتبقى كذلك كلمات الأغاني العادية، فتخرج الأغنية غناءً بلا موسيقى. هذا
اختيار مقصود في مشروعنا الشقيق «نقي»، وقاعدته: «احذف الآلات، وأبقِ الكلام والغناء والترتيل والتلاوة». فإن أردت
حذف الأغاني أيضًا فأنت تحتاج **فاصلًا للحوار** (Bandit v2 وبقية نماذج «الحوار والموسيقى والمؤثرات» أدناه).
تحاول هذه النماذج وضع الكلام في مسار، والموسيقى كلها بما فيها الغناء في مسار آخر. هي الأقرب إلى هذا الهدف، لكنها
أقل اختبارًا بكثير، ولا سيما على العربية.

## موقعه في سلسلة المعالجة

</div>

```text
فيديو ─► فك ترميز الصوت (44.1 kHz ستيريو) ─► تقسيمه إلى مقاطع
            │
            ├─► كاشف موسيقى (بوابة اختيارية لكل مقطع) ── لا موسيقى ─► يبقى الصوت الأصلي كما هو
            │                                        └─ موسيقى ──► الفاصل ─► إبقاء مسار الأصوات
            │                                                               (أو مسار الحوار)
            └──────────────────────────────────────────────────────────────┐
                                   وصل المقاطع بتلاشٍ متداخل ◄─ مطابقة الارتفاع ◄─┘
                                              │
                                              ▼
                             إعادة دمجه مع الفيديو الأصلي كما هو
```

<div dir="rtl">

- **قبل الفصل:** فك الترميز، وفي الغالب **بوابة لكشف الموسيقى** (انظر [كشف الموسيقى](../02-music-detection/README.ar.md)).
  تشغّل البوابة مصنّفًا خفيفًا مثل YAMNet على كل مقطع، ولا ترسل إلى الفاصل إلا المقاطع التي فيها موسيقى. تخطّت في
  نقي نحو نصف مقاطع مدوّنة مرئية، فاختصرت زمن المهمة إلى النصف تقريبًا على Galaxy S23. وتُبقي كذلك الأجزاء
  الكلامية الخالصة مطابقة للأصل تمامًا، لأنها لا تمرّ بالفاصل أصلًا.
- **الفاصل** يعمل على مقاطع ثابتة الطول: 2.6 ثانية في نسخة htdemucs للهاتف في نقي، ونوافذ من 11.9 ثانية لـ Spleeter
  في Musicless. وتتداخل المقاطع أو تُوصل بتلاشٍ متدرّج حتى لا تُسمع نقرات عند حدودها. ثم تختار المسارات التي
  تُبقيها:
  - **الأصوات وحدها.** هذا ما تعتمده كل المشاريع الشقيقة، ويفقد المؤثرات والأجواء المحيطة.
  - **الأصوات مع `other`.** يحفظ المؤثرات، لكن مسار `other` في htdemucs يضم أيضًا الغيتار والبيانو والوتريات
    والمُركِّبات، فتبقى معظم الموسيقى مسموعة. وبسبب هذا التسرّب لا يعتمده أحد.
  - **مسار الحوار.** تضع فواصل الحوار المؤثرات في مسار مستقل، وهي الطريقة النظيفة الوحيدة لإبقاء الكلام والمؤثرات
    معًا.
- **بعد الفصل:** مطابقة ارتفاع الصوت، والتلاشي المتداخل بين المقاطع، ثم إعادة دمج الصوت مع الفيديو الأصلي.

**المعالجة المسبقة والتشغيل الحي.** *المعالجة المسبقة* تنظيف الملف قبل مشاهدته. هكذا يعمل نقي ومُباح، ولا بأس
أن يستغرق النموذج دقائق. أما *التشغيل الحي* فتنظيف الصوت أثناء التشغيل: يفعل ذلك Musicless في المتصفح بـ Spleeter،
ويبثّ ستر htdemucs من برنامج مساعد على الماك ويصل أول صوت بعد نحو 3 ثوانٍ. كل الفواصل القوية تعمل بالمقاطع وتنظر
إلى ما بعد اللحظة الحالية، فـ«الحي» عمليًا يعني أن تسبق المعالجةُ التشغيلَ بمخزون من بضع ثوانٍ. أما الفواصل
المصمَّمة للبث بتأخير ضئيل حقًا (HS-TasNet وBand-SCNet) فما زالت بحثية، بلا أوزان صالحة وبجودة أدنى بكثير.
ومحسّنات الكلام التي تعمل في الزمن الحقيقي (DeepFilterNet وRNNoise وGTCRN وعزل الصوت في Apple) تعامل الموسيقى
ضجيجًا، وقد رُفضت لإزالة الموسيقى.

## الاختيارات السريعة

توصيتنا الحالية لكل جهاز. الاختيار المعلَّم بـ«مرشّح» تقدير مدروس إلى أن نختبره بأنفسنا.

<!-- BEGIN GENERATED: picks -->
| الجهاز | المقترح |
|---|---|
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> الهاتف | [HT-Demucs v4](#htdemucs), [Spleeter 2-stem (also 4- and 5-stem)](#spleeter-2stems) |
| <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> المتصفح | [Spleeter 2-stem (also 4- and 5-stem)](#spleeter-2stems) |
| <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> معالج الحاسوب | [HT-Demucs v4](#htdemucs) |
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> بطاقة رسوميات / Apple silicon | [HT-Demucs v4](#htdemucs), [Mel-Band RoFormer (Kim vocals)](#mel-band-roformer-kim) |
| <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> خادم | [Bandit v2 (DnR v3, multilingual)](#bandit-v2), [Mel-Band RoFormer (Kim vocals)](#mel-band-roformer-kim) |
<!-- END GENERATED: picks -->

## حسب أخف جهاز يعمل عليه النموذج جيدًا

<!-- BEGIN GENERATED: by-tier -->
- <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> **الهاتف**: [Spleeter 2-stem (also 4- and 5-stem)](#spleeter-2stems), [Apple AUAudioMix (system audio unit)](#apple-auaudiomix) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [DeepFilterNet 2 / 3](#deepfilternet), [RNNoise](#rnnoise), [Apple AUSoundIsolation (Voice Isolation)](#apple-ausoundisolation) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)">, [GTCRN](#gtcrn)
- <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> **المتصفح**: [Musicless website model (band-split GRU)](#musicless-website-model)
- <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> **معالج الحاسوب**: [HT-Demucs v4](#htdemucs), [SCNet (small / base)](#scnet), [UVR MDX-Net 3_9662 (and 9482, 1_9703, 2_9682)](#uvr-mdx-net-3-9662), [HT-Demucs v4 six-stem (htdemucs_6s)](#htdemucs-6s), [Open-Unmix umxhq / umx](#open-unmix-umxhq), [Open-Unmix umxl](#open-unmix-umxl), [UVR MDX-Net Inst HQ 1-5 (and Inst Main)](#uvr-mdx-net-inst-hq), [UVR MDX-Net Kim Vocal 2 (and Kim Vocal 1)](#uvr-mdx-net-kim-vocal-2), [UVR MDX-Net Voc_FT](#uvr-mdx-net-voc-ft)
- <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> **بطاقة رسوميات / Apple silicon**: [BS-RoFormer viperx 1297 (and 1296)](#bs-roformer-viperx-1297), [DTTNet (vocals)](#dttnet), [Mel-Band RoFormer (Kim vocals)](#mel-band-roformer-kim), [Apollo (audio restoration, not a separator)](#apollo), [AudioSep (Separate Anything You Describe)](#audiosep), [Band-Split RNN (BSRNN)](#bsrnn), [BandIt (DnR v2)](#bandit), [BandIt Plus (DnR, ZFTurbo MSST)](#bandit-plus-dnr), [Bandit v2 (DnR v3, multilingual)](#bandit-v2), [Banquet (query-bandit)](#banquet), [becruily Mel-Band / BS-RoFormer models (vocals, deux, karaoke, 124-band duality)](#mel-roformer-becruily), [BS-RoFormer anvuew (ft1)](#bs-roformer-anvuew), [Facebook Denoiser (dns48 / dns64 / master64)](#facebook-denoiser), [Gabox Mel-Band RoFormer models (Vocals FV1-FV7, Inst v1-v10, small_inst)](#mel-roformer-gabox), [Kim Mel-Band RoFormer fine-tunes by unwa (FT, Big Beta, InstVoc Duality, BS HyperACE…)](#mel-roformer-unwa), [MDX23C-8KFFT-InstVoc HQ](#mdx23c), [Mini-BS-RoFormer V2 (46.8M)](#mini-bs-roformer-v2), [MRX (Cocktail Fork)](#mrx-cocktail-fork), [SCNet large / XL / XL IHF](#scnet-xl), [Demucs MDX models (mdx, mdx_extra, mdx_q, mdx_extra_q)](#demucs-mdx-extra), [HT-Demucs v4 fine-tuned (htdemucs_ft)](#htdemucs-ft), [Hybrid Demucs v3 (hdemucs_mmi)](#hdemucs-mmi)
- <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> **خادم**: [MVSEP DnR v3 models (SCNet Large, Mel-Band, ensemble)](#mvsep-dnr-v3), [MVSEP hosted separation (ensembles, BS-RoFormer 124-band, SubRoformer…)](#mvsep-hosted), [SAM Audio (small / base / large)](#sam-audio)
- <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> **غير معروف (لا أوزان منشورة أو لا تقارير بعد)**: [Band-SCNet (streaming)](#band-scnet), [HS-TasNet (real-time, low latency)](#hs-tasnet)
<!-- END GENERATED: by-tier -->

## المقارنة

<!-- BEGIN GENERATED: table -->
| النموذج | النوع | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> | <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> | <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> | <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> | <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> | الحجم | أبرز نتيجة | الترخيص | الحالة |
|---|---|---|---|---|---|---|---|---|---|---|
| [Spleeter 2-stem (also 4- and 5-stem)](#spleeter-2stems) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 19.6M · 39 MB | speech SI-SDR vs htdemucs -4.85 dB (SIR -4.06 dB) (Naqi, 8 speech-over-music mixes at -5 to +10 dB (speech SI-SDR)) | MIT / MIT (released with the MIT repo) | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا |
| [Apple AUAudioMix (system audio unit)](#apple-auaudiomix) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> | فصل الحوار عن الموسيقى والمؤثرات | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | — | proprietary OS API / proprietary, built into the OS <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [DeepFilterNet 2 / 3](#deepfilternet) | تحسين الكلام وإزالة الضجيج | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | MIT OR Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [RNNoise](#rnnoise) | تحسين الكلام وإزالة الضجيج | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | PESQ 2.29 (VCTK-DEMAND (as reported in the GTCRN comparison)) | BSD-3-Clause | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Apple AUSoundIsolation (Voice Isolation)](#apple-ausoundisolation) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> | تحسين الكلام وإزالة الضجيج | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | 0 MB | SI-SDR on English / recitation / singing mixes 8.28 / 5.60 / 6.51 dB (htdemucs 15.00 / 14.03 / 14.01 dB) (Naqi Apple reference controls (speech SI-SDR)) | proprietary OS API / proprietary, built into the OS <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [GTCRN](#gtcrn) | تحسين الكلام وإزالة الضجيج | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 0.048M · 0.54 MB | speech SI-SDR, music 0 dB under speech 5.96 dB mean (htdemucs 8.87 dB) (Naqi, 96 speech-over-music mixes (speech SI-SDR)) | MIT | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [Musicless website model (band-split GRU)](#musicless-website-model) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 12.0M · 49.6 MB | music removed alone / under loud / under quiet speech 57 / 16.5 / 11.2 dB (Spleeter 40 / 12.7 / 6.2 dB) (Musicless, English and Arabic voice-over and a recitation over 4 music tracks) | MIT (website) / not stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا |
| [HT-Demucs v4](#htdemucs) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 42M · 88 MB | vocals SDR 8.18 dB (instrumental 14.49 dB) (MVSEP Multisong (uSDR, private 100-song set)) | MIT / research only (maintainer statement) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا |
| [SCNet (small / base)](#scnet) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 10.1M · 42 MB | vocals SDR 10.25 dB (instrumental 16.56 dB) (MVSEP Multisong (uSDR, private 100-song set)) | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس |
| [UVR MDX-Net 3_9662 (and 9482, 1_9703, 2_9682)](#uvr-mdx-net-3-9662) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 7.4M · 30 MB | speech SI-SDR vs htdemucs +1.80 dB (SIR +2.46 dB) (Naqi, 8 speech-over-music mixes at -5 to +10 dB (speech SI-SDR)) | MIT (UVR GUI) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس |
| [HT-Demucs v4 six-stem (htdemucs_6s)](#htdemucs-6s) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 53 MB | vocals SDR 8.17 dB (instrumental 14.48 dB) (MVSEP Multisong (uSDR, private 100-song set)) | MIT / research only (maintainer statement) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Open-Unmix umxhq / umx](#open-unmix-umxhq) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | vocals SDR (median of frames, median of tracks) 6.25 dB (umx 6.32 dB) (MUSDB18 test (README)) | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Open-Unmix umxl](#open-unmix-umxl) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | vocals SDR (median of frames, median of tracks) 7.21 dB (MUSDB18 test (README)) | MIT / CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [UVR MDX-Net Inst HQ 1-5 (and Inst Main)](#uvr-mdx-net-inst-hq) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 33 MB | vocals SDR (as the residual) 9.71 dB for Inst HQ 4 (instrumental 16.01 dB) (MVSEP Multisong (uSDR, private 100-song set)) | MIT (UVR GUI) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [UVR MDX-Net Kim Vocal 2 (and Kim Vocal 1)](#uvr-mdx-net-kim-vocal-2) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 67 MB | vocals SDR 9.60 dB (Kim Vocal 1 9.48 dB) (MVSEP Multisong (uSDR, private 100-song set)) | MIT (UVR GUI) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [UVR MDX-Net Voc_FT](#uvr-mdx-net-voc-ft) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 33 MB | vocals SDR 9.64 dB (instrumental 15.95 dB) (MVSEP Multisong (uSDR, private 100-song set)) | MIT (UVR GUI) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [BS-RoFormer viperx 1297 (and 1296)](#bs-roformer-viperx-1297) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 639 MB | vocals SDR 10.87 dB (instrumental 17.17 dB) (MVSEP Multisong (uSDR, private 100-song set)) | MIT (lucidrains BS-RoFormer, ZFTurbo MSST) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس |
| [DTTNet (vocals)](#dttnet) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 5.0M · 20 MB | vocals cSDR 10.12 dB (MUSDB18-HQ test (cSDR, paper)) | Apache-2.0 / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس |
| [Mel-Band RoFormer (Kim vocals)](#mel-band-roformer-kim) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 913 MB | vocals SDR 11.01 dB (instrumental 17.32 dB) (MVSEP Multisong (uSDR, private 100-song set)) | MIT (lucidrains / ZFTurbo implementations) / MIT (Hugging Face model card) | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس |
| [Apollo (audio restoration, not a separator)](#apollo) | تحسين الكلام وإزالة الضجيج | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 63.5 MB | — | CC-BY-SA-4.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [AudioSep (Separate Anything You Describe)](#audiosep) | فصل حسب وصف نصي أو استعلام | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | SDRi 10.51 dB (MUSIC); 7.74 dB (AudioSet) (AudioSep paper benchmarks) | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Band-Split RNN (BSRNN)](#bsrnn) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | vocals SDR 10.01 dB (MUSDB18-HQ test (paper)) | AGPL-3.0 (replication) / AGPL-3.0 (replication repo) <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [BandIt (DnR v2)](#bandit) | فصل الحوار عن الموسيقى والمؤثرات | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 25.7M · 310 MB | — | Apache-2.0 / CC-BY-NC-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [BandIt Plus (DnR, ZFTurbo MSST)](#bandit-plus-dnr) | فصل الحوار عن الموسيقى والمؤثرات | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | speech / music / effects SDR 15.64 / 9.18 / 9.69 dB (DnR v2 test (MSST pretrained list; not comparable with DnR v3)) | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Bandit v2 (DnR v3, multilingual)](#bandit-v2) | فصل الحوار عن الموسيقى والمؤثرات | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 447 MB | dialogue / music / effects SNR (median) 15.8 / 10.3 / 10.0 dB (multi model) (DnR v3 test, multi variant (paper, Table IV)) | Apache-2.0 / CC-BY-SA-4.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Banquet (query-bandit)](#banquet) | فصل حسب وصف نصي أو استعلام | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 552 MB | — | MIT / CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [becruily Mel-Band / BS-RoFormer models (vocals, deux, karaoke, 124-band duality)](#mel-roformer-becruily) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | vocals SDR 12.25 dB (BS-RoFormer 124-band duality; instrumental 18.47 dB); MelBand deux 11.35 dB (MVSEP Multisong (uSDR, private 100-song set)) | MIT (ZFTurbo MSST) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [BS-RoFormer anvuew (ft1)](#bs-roformer-anvuew) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 51M · 205 MB | — | MIT (ZFTurbo MSST) / GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Facebook Denoiser (dns48 / dns64 / master64)](#facebook-denoiser) | تحسين الكلام وإزالة الضجيج | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | CC-BY-NC-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Gabox Mel-Band RoFormer models (Vocals FV1-FV7, Inst v1-v10, small_inst)](#mel-roformer-gabox) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 203 MB | instrumental SDR 16.63 dB, vocals 10.32 dB (Inst v7) (MVSEP Multisong (uSDR, private 100-song set)) | MIT (ZFTurbo MSST) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Kim Mel-Band RoFormer fine-tunes by unwa (FT, Big Beta, InstVoc Duality, BS HyperACE…)](#mel-roformer-unwa) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 913 MB | vocals SDR 11.39 dB (BS HyperACE v2); Big Beta 5e 10.59 dB (MVSEP Multisong (uSDR, private 100-song set)) | MIT (ZFTurbo MSST) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [MDX23C-8KFFT-InstVoc HQ](#mdx23c) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 448 MB | vocals SDR 10.36 dB (instrumental 16.66 dB) for 8K FFT v2 (MVSEP Multisong (uSDR, private 100-song set)) | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Mini-BS-RoFormer V2 (46.8M)](#mini-bs-roformer-v2) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 46.8M · 94 MB | vocals SDR 10.86 dB (mean of 4 stems 10.03 dB) (MUSDB18-HQ validation (model card)) | CC-BY-NC-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [MRX (Cocktail Fork)](#mrx-cocktail-fork) | فصل الحوار عن الموسيقى والمؤثرات | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | speech / music / effects SI-SDR 12.5 / 4.2 / 5.7 dB (DnR test (paper)) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [SCNet large / XL / XL IHF](#scnet-xl) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 41.2M | vocals SDR 11.11 dB (XL IHF); XL 10.96 dB (MVSEP Multisong (uSDR, private 100-song set)) | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Demucs MDX models (mdx, mdx_extra, mdx_q, mdx_extra_q)](#demucs-mdx-extra) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | — | MIT / research only (maintainer statement) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [HT-Demucs v4 fine-tuned (htdemucs_ft)](#htdemucs-ft) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 168M · 324 MB | vocals SDR 8.33 dB (instrumental 14.63 dB) (MVSEP Multisong (uSDR, private 100-song set)) | MIT / research only (maintainer statement) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [Hybrid Demucs v3 (hdemucs_mmi)](#hdemucs-mmi) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 160 MB | SDR vs htdemucs -0.45 dB (published comparison, as cited by Naqi) | MIT / research only (maintainer statement) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض |
| [MVSEP DnR v3 models (SCNet Large, Mel-Band, ensemble)](#mvsep-dnr-v3) | فصل الحوار عن الموسيقى والمؤثرات | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | speech / music / effects SDR 12.81 / 10.15 / 11.67 dB (ensemble); SCNet Large speech 12.59 dB (DnR v3 test (MVSEP leaderboard)) | proprietary service / not released <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [MVSEP hosted separation (ensembles, BS-RoFormer 124-band, SubRoformer…)](#mvsep-hosted) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | — | vocals SDR 12.48 dB (instrumental 18.79 dB), MVSep Ensemble 2026.11.20; single BS-RoFormer 124-band model 12.33 dB (MVSEP Multisong (uSDR, private 100-song set)) | proprietary service / mostly not released <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [SAM Audio (small / base / large)](#sam-audio) | فصل حسب وصف نصي أو استعلام | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> | 4860 MB | subjective score, speech / music (large) 4.03 / 4.22 (SAM Audio paper, subjective evaluation) | SAM License / SAM License (gated) <img src="../../site/icons/file-text.svg" width="16" height="16" alt="شروط خاصة" title="شروط خاصة"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [Band-SCNet (streaming)](#band-scnet) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | — | SDR, mean of 4 stems 7.79 dB at 92 ms latency (MUSDB18-HQ test (paper)) | none found <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |
| [HS-TasNet (real-time, low latency)](#hs-tasnet) | فصل الصوت البشري عن الموسيقى | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> | — | SDR, mean of 4 stems 4.65 dB (5.55 dB with extra data) at 23 ms latency (MUSDB18-HQ test (paper)) | MIT (community implementation) / none released <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح |

<sub>مولَّد من `data/models/` بواسطة `scripts/build.py`. <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> <img src="../../site/icons/android.svg" width="16" height="16" alt="أندرويد" title="أندرويد"> <img src="../../site/icons/compass.svg" width="16" height="16" alt="مدمج في المتصفح" title="مدمج في المتصفح"> <img src="../../site/icons/windows.svg" width="16" height="16" alt="ويندوز" title="ويندوز"> مدمج في Apple / أندرويد / المتصفح / ويندوز. <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> عملي · <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> يعمل مع قيود · <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> غير عملي · <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> غير معروف. الترخيص: <img src="../../site/icons/file-text.svg" width="16" height="16" alt="شروط خاصة" title="شروط خاصة"> شروط خاصة · <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> حقوق متروكة (copyleft) · <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> غير تجاري · <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> غير واضح · <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> مغلق.</sub>
<!-- END GENERATED: table -->

الأرقام مأخوذة من الورقة البحثية لكل نموذج أو بطاقته أو من مشاريعنا الشقيقة، على مجموعات بيانات وأجهزة مختلفة،
فقارن داخل المصدر الواحد لا بين الصفوف. مقارنتنا الموحّدة مخطط لها: انظر [قائمة الاختبار](../../docs/test-queue.ar.md).

## كيف تختار

**حسب الجهاز** (جدول «الاختيارات السريعة» أعلاه يسرد الاختيارات):

- <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> **الهاتف، بمعالجة مسبقة: htdemucs.** هو ما يستخدمه نقي على أندرويد وiOS: نسخة ONNX بمقاطع 2.6 ثانية وأوزان
  fp16، بحجم نحو 88 MB. يعالج على Galaxy S23 الثانية الواحدة من الصوت في 0.6 إلى 1.1 ثانية تقريبًا، ويحتاج نحو
  1.2 GB من الذاكرة، فعالج الملف أولًا ولا تجرّبه حيًا.
  - **للسرعة: Spleeter بمسارين.** هو الوضع «السريع» في نقي: 39 MB، ونحو 23 ms لكل ثانية صوت على S23، ومدوّنة مرئية
    مدتها 4.5 دقائق في نحو 25 ثانية. لكنه يخسر نحو 5 dB من جودة الكلام ويحذف موسيقى أقل (أقل بنحو 4 dB على خلفية عالية في اختبار نقي).
  - **أفضل مرشّح لم يُجرَّب في منتج بعد: UVR MDX-Net 3_9662.** سجّل جودة كلام أعلى من htdemucs بنحو 0.6 من كلفته
    الحسابية على S23، لكنه يُبقي من الغناء والموسيقى المتبقية أكثر.
  - نماذج RoFormer لا تناسب الهواتف: تعطّل S23 أثناء تحميل نموذج حجمه 645 MB.
- <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> **المتصفح: Spleeter بمسارين** على ONNX Runtime Web (WASM بخيط واحد). يستخدمه Musicless على Chrome وFirefox
  وSafari في الحاسوب، وعلى Safari في iPhone، وعلى Firefox وBrave وVivaldi في أندرويد. يعمل أسرع من التشغيل بنحو 5
  مرات على نواة واحدة في حاسوب محمول. وإن أمكنك اشتراط WebGPU فلـ htdemucs نسخ WebGPU عاملة بحجم 126 MB.
- <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> **معالج الحاسوب: htdemucs.** يستخدمه تطبيق نقي على ويندوز، ويعمل بمعامل زمن حقيقي 0.17 على معالج M3. نماذج
  MDX-Net بصيغة ONNX (Kim Vocal 2 وVoc_FT) أصغر، لكنها تركت في اختبارات نقي على Apple صوت آلات أعلى بنحو 40 dB
  على مقطع آلات فقط.
- <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> **بطاقة رسوميات / Apple silicon:** **htdemucs** هو الخيار السهل، ويشغّله ستر ومُباح أسرع من الزمن الحقيقي بنحو 5 مرات
  على M3. ولأفضل جودة كلام اختر **Mel-Band RoFormer (Kim)**: سجّل كلامًا أنقى من htdemucs بنحو 6 dB في خلائط
  نقي، وبطاقته مرخّصة بـ MIT. يعمل بارتياح على بطاقات NVIDIA، لكنه أبطأ من الزمن الحقيقي على M3 عبر MPS.
- <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> **الخادم: Mel-Band RoFormer (Kim)** لفصل الأصوات. و**Bandit v2** اختيار *مرشّح* للأفلام والمسلسلات حين يجب حذف
  الأغاني أيضًا: أبقِ مسار الحوار، أو الحوار مع المؤثرات. واختبره أولًا على العربية والأناشيد والتلاوة.

**حسب المهمة:**

| المهمة | ابدأ بـ | السبب |
|---|---|---|
| درس أو بودكاست أو مدوّنة مرئية بموسيقى خلفية | htdemucs مع بوابة موسيقى | نظيف على الكلام، والبوابة توفّر الوقت وتترك الأجزاء الكلامية الخالصة كما هي |
| مشاهدة حية في المتصفح | Spleeter بمسارين | الفاصل الوحيد المجرَّب في المتصفحات، بما فيها متصفحات الهواتف |
| أفضل جودة بمعالجة مسبقة وبطاقة رسوميات | Mel-Band RoFormer (Kim) أو BS-RoFormer viperx | أنقى كلام في اختبارات نقي |
| أفلام أو رسوم متحركة فيها أغانٍ | Bandit v2 (مسار الحوار)، أو فاصل أصوات إن قبلت بقاء الأغاني | فواصل الأصوات تُبقي الأغاني غناءً بلا موسيقى |
| أناشيد بالدف أو بآلات أخرى | أي فاصل أصوات | يبقى الصوت وتُحذف الآلات. أما الإيقاع الصوتي (beatbox) فيُعدّ صوتًا بشريًا ويبقى |

**التراخيص.** شيفرة Demucs مرخّصة بـ MIT، لكن مطوّرها يقول إن **الأوزان المدرّبة للأغراض العلمية فقط**
([المسألة ‎#327](https://github.com/facebookresearch/demucs/issues/327))، فاختياراتنا لـ htdemucs تفترض استخدامًا غير
تجاري كهذا الدليل. ومعظم النماذج المجتمعية (UVR وviperx وunwa وbecruily وGabox) لا تذكر أي ترخيص. أما الخيارات ذات
التراخيص المتساهلة فهي: Mel-Band RoFormer الخاص بـ Kim (بطاقته MIT)، وSpleeter، وMRX، وDeepFilterNet، وGTCRN،
وRNNoise. وكثير من النماذج مدرّب على MUSDB18، وترخيصها للبحث غير التجاري فقط.

## حدود معروفة

- **الغناء يبقى.** لا يستطيع أي فاصل أصوات أن يميّز الغناء من الكلام، ويقبل نقي ذلك عن قصد. وفواصل الحوار مدرّبة على
  بيانات تندر فيها الأغاني أو تخلو من الأصوات، فلا يمكن التنبؤ بالمسار الذي تضع فيه الغناء. وعمل «Facing the
  Music» (2024) هو الوحيد الذي وجدناه يفرد للغناء مسارًا خاصًا، ولم تُنشر أوزانه.
- **الموسيقى الخافتة تحت الكلام هي الأكثر تسرّبًا.** يترك Spleeter نحو ‎-7 dB من موسيقى تقع أخفض من الصوت بـ 20 dB.
  والبوابة التي تفوتها موسيقى خافتة تتركها كاملة: أعطت بوابة YAMNet في نقي موسيقى من هذا النوع درجة بين 0.000
  و0.018 فتخطّتها، فلم يُخفَض منها إلا 6 dB بدل 13. ولا توجد عتبة تلتقط موسيقى بدرجة منخفضة إلى هذا الحد.
- **«الأصوات + other» يسرّب الموسيقى.** حفظ المؤثرات عبر مسار `other` في htdemucs يعيد الآلات اللحنية.
- **البوابات تخطئ مع التلاوة.** يصنّف YAMNet تلاوة القرآن والأذان «ترتيلًا» (Chant) أو «موسيقى»، فأرسل في اختبار نقي
  كل مقاطع التلاوة إلى الفاصل. هذا لا يضر الصوت لأن الفاصل يحفظ التلاوة صوتًا بشريًا (غيّر htdemucs التلاوة النقية
  بـ ‎-0.03 dB فقط)، لكنه يستهلك وقتًا. والخطأ المعاكس أسوأ: بوابة أو محسّن كلام يعامل التلاوة ضجيجًا، فقد خفض
  عزل الصوت في Apple التلاوة بنحو 2.7 dB. انظر [كشف الموسيقى](../02-music-detection/README.ar.md) لاختيار البوابة.
- **محسّنات الكلام ليست أدوات لإزالة الموسيقى.** ترك GTCRN 29 ثانية من الموسيقى في مدوّنة مرئية مدتها 4.5 دقائق،
  مقابل 5.9 ثانية لـ htdemucs. وهذه النماذج تحذف المؤثرات الصوتية أيضًا.
- **التشوّهات:** يقطع Spleeter كل ما فوق 11 kHz تقريبًا فيبهت الصوت. وتُخرج نماذج MDX-Net إشارة خافتة من صمت تام.
  ويمحو نموذج موقع Musicless أحيانًا الصوتَ مع التوزيع الموسيقي الكامل.
- **الأرقام ليست على مقياس واحد.** «MUSDB18-HQ» مقياس الأوراق البحثية (cSDR على 50 أغنية عامة، وبعض النماذج رأت قسم
  الاختبار). و«MVSEP Multisong» مجموعة خاصة من 100 أغنية (uSDR)، وهي جيدة لترتيب النماذج المجتمعية. و«SI-SDR
  للكلام في نقي» مقيس على خلائط صناعية من كلام فوق موسيقى، وهو الأقرب إلى هدفنا لكنه يغطي مقاطع قليلة. فلا تقارن
  إلا داخل مجموعة البيانات الواحدة.
- **أدلة الأجهزة محدودة.** الهاتف الوحيد الذي قيس عليه هو Galaxy S23 (هاتف رائد)، وأرقام Apple من ماك بمعالج M3 لا من
  iPhone، وأرقام المتصفح من حواسيب مكتبية. توقّع أن يكون الهاتف المتوسط أبطأ.
- **العربية شبه غائبة عن الاختبارات.** معظم بيانات الجودة إنجليزية. وDnR v3، مجموعة بيانات الحوار متعددة اللغات، لا
  تضم من العربية إلا نحو 4 ساعات بصوت رجل واحد. ولم يقِس أحد دقة التعرّف على الكلام العربي (WER) بعد الفصل.

## تفاصيل النماذج

<!-- BEGIN GENERATED: details -->
<a id="spleeter-2stems"></a>

### Spleeter 2-stem (also 4- and 5-stem)

فصل الصوت البشري عن الموسيقى · Deezer (Hennequin et al.) · 2019 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا

فاصل Deezer المبني على شبكات U-Net، وهو أخف خيار مجرَّب: يستخدمه Musicless داخل المتصفح، بما فيه متصفحات أندرويد وSafari على iPhone، ويستخدمه نقي في وضعه «السريع» وفي تطبيق الويب. اختره للتشغيل الحي وللمتصفحات وللهواتف الضعيفة، حيث يكون htdemucs بطيئًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 19.6M · 39 MB (Two 9.8M-param U-Nets (vocals and accompaniment). Musicless merges them into one mask graph with fp16 storage: 39.4 MB. sherpa-onnx also ships fp32, fp16 (2 x 19 MB) and int8 builds. The 4- and 5-stem models add drums, bass and piano and give nothing extra for music removal.) |
| المدخلات | 44.1 kHz stereo magnitude spectrogram, 11.9 s windows (n_fft 4096); only bins up to about 11 kHz |
| الصيغ | tensorflow, onnx, tflite, coreml |
| الترخيص | MIT / MIT (released with the MIT repo) — The pretrained models are release assets of the MIT-licensed deezer/spleeter repo, with no separate weights notice. Musicless and Naqi ship them under that MIT licence. The ONNX export comes from sherpa-onnx (Apache-2.0). Trained on Deezer's internal catalogue. |
| روابط | [code](https://github.com/deezer/spleeter) · [paper](https://doi.org/10.21105/joss.02154) · [onnx](https://k2-fsa.github.io/sherpa/onnx/source-separation/models.html) · [web](https://github.com/ieasybooks/musicless) |

**نتائج منشورة**

- speech SI-SDR vs htdemucs -4.85 dB (SIR -4.06 dB) (Naqi, 8 speech-over-music mixes at -5 to +10 dB (speech SI-SDR)) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)
- vocal SDR, median 6.1 dB; voice wiped in 4% of clips (MUSDB18, 144 seven-second clips with voice (Musicless)) · [المصدر](https://github.com/ieasybooks/musicless/pull/73)
- vocals SDR (4-stem model, with Wiener filter) 6.86 dB (MUSDB18 test (Spleeter paper)) · [المصدر](https://github.com/deezer/spleeter/wiki/Separation-Performances)
- speech SDR / music left under speech, music 20 dB below 21.67 dB / -7.08 dB (medians) (Musicless, FLEURS speech over 10 held-out tracks) · [المصدر](https://github.com/ieasybooks/musicless/pull/79)
- loud / quiet music bed left under speech -18.3 / -13.8 dB (htdemucs -22.3 / -13.4 dB) (Naqi 140 s fixture) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/music-modes.md)

**السرعة**

- Galaxy S23, ORT CPU EP 6 threads, screen on: 23 ms per second of audio (about 29x cheaper than htdemucs); 0.38 GB peak · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)
- Galaxy S23, whole music-only job: 4:29 vlog in 24.4-25.1 s (htdemucs 125.5-271.9 s) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/music-modes.md)
- Apple M3, Chrome, ONNX Runtime Web WASM, 1 thread: about 0.7 s of model time per 11.9 s window; about 12-15x real time per chunk · [المصدر](https://github.com/ieasybooks/musicless/pull/68)
- Intel i5-8500 (busy), Chrome WASM: 1.3 s per 11.9 s window · [المصدر](https://github.com/ieasybooks/musicless/pull/52)
- Rockchip RK3588 (4x Cortex-A76), sherpa-onnx fp16: RTF 0.127 at 4 threads, 0.258 at 1 thread · [المصدر](https://k2-fsa.github.io/sherpa/onnx/source-separation/models.html)

**استُخدم في**: [Musicless](https://github.com/ieasybooks/musicless) (مستخدم فعليًا), [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مستخدم فعليًا), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مستخدم فعليًا), [Naqi (web)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مستخدم فعليًا)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يخسر نحو 5 dB من جودة الكلام مقارنة بـ htdemucs، ويحذف موسيقى أقل (أقل بنحو 4 dB على خلفية عالية في اختبار نقي)، وأكثر ما يتسرّب الموسيقى تحت الكلام لأن الصوت يفتح القناع. تبدو الأصوات أقل صفاءً قليلًا، ويُحذف كل ما فوق 11 kHz تقريبًا. ويُبقي الغناء. رفض Musicless نسخة INT8 QDQ (أبطأ في WASM وأسوأ جودة بكثير)، والنسخة الأحادية، وأوزان القناع الأخرى، ونافذة 256 إطارًا، وتشغيله عبر WebGPU (أسرع بـ 4.98 ضعف لكن مع أخطاء عند التنقل في الفيديو)، وأبقى تخزين الأوزان بدقة int8 خيارًا مفتوحًا. وهناك نموذج «طالب» مقطَّر بشبكة U-Net واحدة أسرع بنحو الضعف، لكنه بحثي ولم تُنشر أوزانه.

<a id="apple-auaudiomix"></a>

### Apple AUAudioMix (system audio unit)

فصل الحوار عن الموسيقى والمؤثرات · Apple · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

فاصل «Audio Mix» من Apple الذي يعمل على الجهاز (أنماط Cinematic وStudio وIn-Frame في تطبيق الصور)، ومتاح كوحدة صوتية تُخرج مسار الواجهة ومسار الخلفية مع مقدار لإعادة المزج. خيار لا يحتاج أي تنزيل، يستحق الاختبار على iPhone والماك.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (Built into the OS.) |
| مدمج | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> Apple (iOS وiPadOS وmacOS) — داخل نظام التشغيل; iOS 26+, macOS 26+ |
| المدخلات | system audio unit; may need spatial-capture metadata |
| الصيغ | api |
| الترخيص | proprietary OS API / proprietary, built into the OS <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Ships in iOS 26 and macOS 26 as kAudioUnitSubType_AUAudioMix. There is nothing to download or redistribute. |
| روابط | [docs](https://developer.apple.com/documentation/audiotoolbox) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يأخذ خاصية SpatialAudioMixMetadata، وقد لا يعمل إلا على تسجيلات iPhone التي تحمل بيانات التقاط مكاني. لم يختبره أحد نعرفه على مقاطع فيديو عادية. وهو خاص بأجهزة Apple، ولا توثيق لجودته.

<a id="deepfilternet"></a>

### DeepFilterNet 2 / 3

تحسين الكلام وإزالة الضجيج · Schröter et al. (FAU Erlangen) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

محسّن كلام يعمل في الزمن الحقيقي على كامل النطاق (48 kHz)، بشيفرة وأوزان مرخّصة بتساهل، ومتاح كبرنامج Rust وإضافة LADSPA ومكتبة Python. جرّبه لإزالة الضجيج من الكلام حيًا، فهو ليس أداة لإزالة الموسيقى.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | 48 kHz mono, streaming |
| الصيغ | pytorch, onnx, cpp |
| الترخيص | MIT OR Apache-2.0 — The README says all code and model weights in the repo are dual-licensed MIT or Apache-2.0. Trained on speech and noise datasets, not music. |
| روابط | [code](https://github.com/Rikorose/DeepFilterNet) · [paper](https://arxiv.org/abs/2305.08227) · [onnx](https://huggingface.co/kimtos-labs/denoiser-dfn3) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: مدرّب على اعتبار كل ما ليس كلامًا ضجيجًا، فيحذف المؤثرات الصوتية أيضًا، وسلوكه مع الموسيقى والغناء غير مدروس، وقد رفض نقي هذا النوع من النماذج لإزالة الموسيقى. ونسخ ONNX المجتمعية تُبقي تحويل STFT خارج الشبكة.

<a id="rnnoise"></a>

### RNNoise

تحسين الكلام وإزالة الضجيج · Jean-Marc Valin (Xiph.Org / Mozilla) · 2017 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مُخمِد ضجيج صغير جدًا مكتوب بلغة C يعمل في كل مكان، بما في ذلك WASM، وحُدّثت نماذجه في 2024. لا تستخدمه إلا مع الضجيج الثابت في الخلفية، فهو ليس أداة لإزالة الموسيقى.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | 48 kHz mono, 10 ms frames |
| الصيغ | cpp, wasm |
| الترخيص | BSD-3-Clause |
| روابط | [code](https://github.com/xiph/rnnoise) · [paper](https://arxiv.org/abs/1709.08243) |

**نتائج منشورة**

- PESQ 2.29 (VCTK-DEMAND (as reported in the GTCRN comparison)) · [المصدر](https://github.com/Xiaobin-Rong/gtcrn)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: أضعف ما يكون مع الموسيقى ومع الأصوات غير الثابتة عمومًا.

<a id="apple-ausoundisolation"></a>

### Apple AUSoundIsolation (Voice Isolation)

تحسين الكلام وإزالة الضجيج · Apple · 2022 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

عزل الصوت المدمج في أنظمة Apple (المحرك نفسه وراء ميزة عزل الصوت في المكالمات وفي Final Cut Pro)، بوضعَي Voice وHighQualityVoice ونسبة مزج قابلة للضبط. سريع ولا يحتاج تنزيلًا، لكنه محسّن كلام وليس فاصلًا للموسيقى.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> |
| الحجم | 0 MB (Built into the OS.) |
| مدمج | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS وiPadOS وmacOS)" title="Apple (iOS وiPadOS وmacOS)"> Apple (iOS وiPadOS وmacOS) — داخل نظام التشغيل; iOS 16+, macOS 13+ (HighQualityVoice: iOS 18+, macOS 15+) |
| المدخلات | system audio unit, real time |
| الصيغ | api |
| الترخيص | proprietary OS API / proprietary, built into the OS <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — Built into iOS 16+ and macOS 13+; the HighQualityVoice mode needs iOS 18 or macOS 15. |
| روابط | [docs](https://developer.apple.com/documentation/audiotoolbox/kaudiounitsubtype_ausoundisolation) |

**نتائج منشورة**

- SI-SDR on English / recitation / singing mixes 8.28 / 5.60 / 6.51 dB (htdemucs 15.00 / 14.03 / 14.01 dB) (Naqi Apple reference controls (speech SI-SDR)) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)
- level change on recitation / singing about -2.7 / -2.3 dB (Naqi Apple reference controls) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)

**السرعة**

- Apple M3, offline render, HighQualityVoice: RTF 0.027, about 100 MB peak memory · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)

**استُخدم في**: [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: رفضه نقي لأنه أضرّ بالغناء وبتلاوة القرآن (خفض التلاوة بنحو 2.7 dB)، وسجّل نحو نصف SI-SDR الخاص بـ htdemucs. أما وضع الميكروفون «عزل الصوت» في مركز التحكم فميزة منفصلة للميكروفون المباشر فقط: يستطيع التطبيق قراءة اختيار المستخدم (AVCaptureDevice.preferredMicrophoneMode) ولا يستطيع تطبيقه على الملفات.

<a id="gtcrn"></a>

### GTCRN

تحسين الكلام وإزالة الضجيج · Rong et al. · 2024 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

محسّن كلام فائق الخفة (48 ألف معامل) يعمل بالبث. جرّبه نقي وضعًا «سريعًا لإزالة الموسيقى» ثم رفضه، فلا تفكّر فيه إلا لإزالة الضجيج من الكلام حيًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 0.048M · 0.54 MB (48.2K params, 33 MMACs per second of audio; 536 KB ONNX (gtcrn_simple.onnx).) |
| المدخلات | 16 kHz mono, streaming |
| الصيغ | pytorch, onnx |
| الترخيص | MIT — Weights are in the MIT repo; sherpa-onnx (Apache-2.0) ships an ONNX build. |
| روابط | [code](https://github.com/Xiaobin-Rong/gtcrn) · [onnx](https://github.com/k2-fsa/sherpa-onnx/releases/tag/speech-enhancement-models) |

**نتائج منشورة**

- speech SI-SDR, music 0 dB under speech 5.96 dB mean (htdemucs 8.87 dB) (Naqi, 96 speech-over-music mixes (speech SI-SDR)) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-t0.md)
- music left in a 4.5-minute vlog 29.25 s (htdemucs 5.85 s) (Naqi vlog, YAMNet as judge) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-t0.md)
- PESQ 2.87 (VCTK-DEMAND (paper)) · [المصدر](https://github.com/Xiaobin-Rong/gtcrn)

**السرعة**

- Mac arm64, ORT CPU: 36 ms per second of audio (0.09x htdemucs) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-t0.md)
- Intel i5-12400, streaming: RTF 0.07 · [المصدر](https://github.com/Xiaobin-Rong/gtcrn)

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ترك 29 ثانية من الموسيقى في مقطع مدته 4.5 دقائق، أي خمسة أضعاف ما تركه htdemucs، وخفّض جودة الكلام. ويعمل بتردد 16 kHz فقط.

<a id="musicless-website-model"></a>

### Musicless website model (band-split GRU)

فصل الصوت البشري عن الموسيقى · ieasybooks (Musicless) · 2026 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا

النموذج الذي تعمل به أداة الملفات الصوتية في موقع Musicless، ويحفظ الكلام والتلاوة والإنشاد بلا آلات مع بقايا موسيقى قليلة جدًا ونطاق ترددات كامل. اختره لملفات يغلب عليها الكلام داخل المتصفح، لا للأغاني.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 12.0M · 49.6 MB (47.3 MiB fp32 ONNX: 12 GRU layers over band-split full-band complex spectra.) |
| المدخلات | 44.1 kHz stereo complex STFT (all 2049 bins), 11.9 s windows |
| الصيغ | onnx |
| الترخيص | MIT (website) / not stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — The website code is MIT. The weights are downloaded from files.ieasybooks.com with a pinned hash, but the repo does not document their origin, training data or licence. |
| روابط | [code](https://github.com/ieasybooks/musicless/tree/main/landing) · [web](https://musicless.ieasybooks.com) · [docs](https://github.com/ieasybooks/musicless/blob/main/landing/README.md) |

**نتائج منشورة**

- music removed alone / under loud / under quiet speech 57 / 16.5 / 11.2 dB (Spleeter 40 / 12.7 / 6.2 dB) (Musicless, English and Arabic voice-over and a recitation over 4 music tracks) · [المصدر](https://github.com/ieasybooks/musicless/pull/52)
- vocal SDR, median 0.0 dB; the voice was wiped in 65% of clips (Spleeter 4%) (MUSDB18, 144 seven-second clips with voice (Musicless)) · [المصدر](https://github.com/ieasybooks/musicless/pull/73)

**السرعة**

- Intel i5-8500 (busy), Chrome WASM, 1 thread: 4.2 s per 11.9 s window (Spleeter 1.3 s) · [المصدر](https://github.com/ieasybooks/musicless/pull/52)
- mid-range desktop, ORT Web WASM, 1 thread: about 4 s per 11.9 s window, about 3x Spleeter's CPU time; a 10-minute file takes a few minutes · [المصدر](https://github.com/ieasybooks/musicless/blob/main/landing/README.md)

**استُخدم في**: [Musicless](https://github.com/ieasybooks/musicless) (مستخدم فعليًا)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: حين يعزف توزيع موسيقي كامل تحت الصوت يمحو غالبًا النافذة كلها بما فيها الصوت (65% من مقاطع MUSDB)، وقد يحذف أحيانًا كلامًا عاديًا. وهو أبطأ من Spleeter بنحو ثلاث مرات. ومصدره وترخيصه غير موثّقين. ويقترح Musicless في طلب دمج مفتوح (#78) الرجوع إلى Spleeter عند حدوث ذلك.

<a id="htdemucs"></a>

### HT-Demucs v4

فصل الصوت البشري عن الموسيقى · Meta AI (Rouard, Massa, Défossez) · 2022 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="مستخدم فعليًا" title="مستخدم فعليًا"> مستخدم فعليًا

فاصل Meta الهجين المبني على المحوّلات، وهو النموذج الأساسي في مشاريعنا الشقيقة: يستخدمه نقي على أندرويد وiOS وويندوز وخادمه، ويستخدمه ستر ومُباح على الماك. اختره إن أردت جودة مجرَّبة تعمل بمعالجة مسبقة على الهاتف وبسهولة على أي حاسوب.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 42M · 88 MB (Naqi's ONNX export (2.6 s segment, fp16 weights, fp32 maths) is 87.9 MB. Other sizes: the PyTorch checkpoint is about 80 MB, the demucs.cpp ggml f16 file is 81 MB, the fp32 ONNX is 173 MB, and the mixed-precision WebGPU build is 126 MB.) |
| المدخلات | 44.1 kHz stereo; trained on 7.8 s segments (Naqi ships a 2.6 s re-export to fit phone RAM) |
| الصيغ | pytorch, onnx, coreml, ggml, cpp |
| الترخيص | MIT / research only (maintainer statement) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — The repo and README say only that Demucs is MIT. They carry no separate weights notice. In issue #327 (https://github.com/facebookresearch/demucs/issues/327) the maintainer wrote that 'the model weights are not covered by the MIT license, and are provided only for scientific purposes'. Some sibling-project notices that list the weights as MIT are wrong on this point. Training data: MUSDB18-HQ, which is licensed for non-commercial research only, plus 800 undisclosed extra songs. The upstream repo was archived on 2025-01-01. |
| روابط | [code](https://github.com/facebookresearch/demucs) · [paper](https://arxiv.org/abs/2211.08553) · [weights](https://huggingface.co/adefossez/HTDemucs) · [onnx](https://github.com/sevagh/demucs.onnx) · [web](https://huggingface.co/monteslu/htdemucs-web-onnx) |

**نتائج منشورة**

- vocals SDR 8.18 dB (instrumental 14.49 dB) (MVSEP Multisong (uSDR, private 100-song set)) · [المصدر](https://mvsep.com/en/algorithms)
- SDR, mean of 4 stems 9.00 dB (MUSDB18-HQ test (cSDR, paper)) · [المصدر](https://github.com/facebookresearch/demucs)
- speech SI-SDR, music 0 dB under speech 8.87 dB mean (Naqi, 96 speech-over-music mixes (speech SI-SDR)) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-t0.md)
- SI-SDR on English / recitation / singing mixes 15.00 / 14.03 / 14.01 dB; clean singing kept at 38.08 dB (Naqi Apple reference controls (speech SI-SDR)) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)
- instruments-only clip, output vs input level -58.98 dB (Naqi Apple reference controls) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)
- music left in a 4.5-minute vlog 5.85 s (87.75 s before separation) (Naqi vlog, YAMNet as judge) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-t0.md)

**السرعة**

- Galaxy S23, ORT CPU EP 6 threads, screen on: 673 ms per second of audio (2.6 s segment); 1.21 GB peak RSS · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)
- Galaxy S23, whole music-only job, YAMNet gate on: 4:29 vlog in 125.5 s (271.9 s with no gate) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/music-modes.md)
- Apple M3, ORT CPU 4 threads: RTF 0.17 (54 s clip in 9.4 s), about 1.6 GiB peak · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/apple-baseline-2026-10-02.md)
- Apple M3, ORT Core ML EP (CPU+GPU), cached: RTF 0.07, about 2.5 GiB peak; first compile 26 s · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/apple-baseline-2026-10-02.md)
- Apple M3, PyTorch MPS: about 5.2x real time (25 s clip in 5.7 s, warm) · [المصدر](https://github.com/haithamassoli/mubah/blob/main/docs/spikes/notes.md)
- AMD RX 7600, WebGPU in the browser (126 MB build): about 8x real time paced, 22x back to back · [المصدر](https://huggingface.co/monteslu/htdemucs-web-onnx)

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مستخدم فعليًا), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مستخدم فعليًا), [Naqi (Windows)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مستخدم فعليًا), [Naqi (server)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مستخدم فعليًا), [Sitr (macOS)](https://github.com/haithamassoli/Sitr) (مستخدم فعليًا), [Mubah](https://github.com/haithamassoli/mubah) (مستخدم فعليًا), [Musicless](https://github.com/ieasybooks/musicless) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يُبقي الغناء لأنه جزء من مسار الأصوات. وإبقاء «الأصوات + other» للحفاظ على المؤثرات الصوتية يُمرّر معظم الموسيقى اللحنية، لذا تُبقي كل المشاريع الشقيقة مسار الأصوات وحده. أوزانه للبحث العلمي فقط. يحتاج على Galaxy S23 نحو 1.2 GB من الذاكرة، ومن 0.6 إلى 1.1 ثانية من المعالجة لكل ثانية صوت، أي قريبًا من الزمن الحقيقي، فاستخدمه لمعالجة الملفات مسبقًا لا للتشغيل الحي. ويُفسد XNNPACK بدقة fp16 وتكميم الالتفافات إلى INT8 فرعَه الطيفي. واستبدل Musicless خادمَ htdemucs المحلي بـ Spleeter داخل المتصفح لأن الخادم كان يحتاج برنامجًا مساعدًا بلغة Python وبطاقة رسوميات على جهاز المستخدم.

<a id="scnet"></a>

### SCNet (small / base)

فصل الصوت البشري عن الموسيقى · Tong et al. · 2024 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس

نموذج يقسّم الطيف إلى نطاقات، بعشرة ملايين معامل، يبلغ 9.0 dB على MUSDB مثل htdemucs دون الأغاني الإضافية الثمانمئة التي دُرّب عليها htdemucs، وبنحو نصف كلفته على المعالج بحسب الورقة. هو أفضل نموذج مفتوح من حيث الجودة مقابل الحساب، ووصفته اختبارات نقي على Apple بأنه أقوى مرشّح تالٍ.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 10.1M · 42 MB (The official small checkpoint is 42.4 MB (.th); the community SCNet-tran ONNX is about 42 MB.) |
| المدخلات | 44.1 kHz stereo, 11 s segments (Naqi's ONNX uses 2.75 s) |
| الصيغ | pytorch, onnx |
| الترخيص | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — The official checkpoint is a Google Drive link in the MIT repo, with no separate weights licence. The README says it was trained on MUSDB only, which is licensed for non-commercial research. Naqi's Android test used a community 'SCNet-tran' checkpoint (model_scnet_tran_sdr_8.9272). |
| روابط | [code](https://github.com/starrytong/SCNet) · [paper](https://arxiv.org/abs/2401.13276) · [onnx](https://huggingface.co/t4t2k1m/yt-precount-scnet-tran-onnx) |

**نتائج منشورة**

- vocals SDR 10.25 dB (instrumental 16.56 dB) (MVSEP Multisong (uSDR, private 100-song set)) · [المصدر](https://mvsep.com/en/algorithms)
- vocals SDR / mean of 4 stems 9.89 / 9.00 dB (MUSDB18-HQ test (cSDR, paper, no extra data)) · [المصدر](https://arxiv.org/abs/2401.13276)
- speech SI-SDR vs htdemucs +3.35 dB (SIR +1.55 dB) (Naqi, 8 speech-over-music mixes at -5 to +10 dB (speech SI-SDR)) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)
- SI-SDR on English / recitation mixes; instruments-only clip level 15.54 / 15.17 dB; -47.85 dB (Naqi Apple reference controls) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)

**السرعة**

- Intel Xeon Platinum 8372HC, 1 thread (paper): RTF 0.669 vs 1.38 for HT Demucs (48%) · [المصدر](https://arxiv.org/abs/2401.13276)
- Galaxy S23, ORT CPU EP 6 threads, screen on: 1,261 ms per second of audio with overlap 2 (630 ms with no overlap); 1.32 GB peak · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)
- Apple M3, PyTorch MPS: RTF 0.096 (separator only) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مُقاس), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مُقاس)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: فشل تصديره إلى Core ML لعدم دعم view_as_complex، فلا توجد له نسخة iOS بعد. وكلّف على S23 مع التداخل 1.9 ضعف htdemucs. ويُبقي الغناء. وأوزانه مدرّبة على MUSDB وحدها وبلا ترخيص.

<a id="uvr-mdx-net-3-9662"></a>

### UVR MDX-Net 3_9662 (and 9482, 1_9703, 2_9682)

فصل الصوت البشري عن الموسيقى · UVR team (KUIELab MDX-Net architecture) · 2022 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس

أصغر نماذج الأصوات في عائلة MDX-Net (30 MB و7.4 مليون معامل)، وهو أسرع من htdemucs بنحو 1.6 مرة على Galaxy S23 وأفضل منه في جودة الكلام. اختره أول نموذج تجرّبه على الهاتف بعد htdemucs، فنقي لم يُجرِ عليه اختبار استماع بعد.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 7.4M · 30 MB (29.7 MB ONNX fp32. 9482 is a 30 MB twin; its Core ML fp16 port is about 15 MB.) |
| المدخلات | 44.1 kHz stereo spectrogram, 5.92 s windows (n_fft 6144, STFT outside the graph) |
| الصيغ | onnx, coreml |
| الترخيص | MIT (UVR GUI) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — TRvlvr/model_repo has no licence file; the UVR authors ask for credit. The training data is not disclosed. |
| روابط | [code](https://github.com/Anjok07/ultimatevocalremovergui) · [weights](https://github.com/TRvlvr/model_repo/releases/tag/all_public_uvr_models) · [paper](https://arxiv.org/abs/2111.12203) · [onnx](https://k2-fsa.github.io/sherpa/onnx/source-separation/models.html) · [coreml](https://huggingface.co/gyoom/UVR-MDX-CoreML) |

**نتائج منشورة**

- speech SI-SDR vs htdemucs +1.80 dB (SIR +2.46 dB) (Naqi, 8 speech-over-music mixes at -5 to +10 dB (speech SI-SDR)) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)
- music left in a 4.5-minute vlog 32.2 s (htdemucs 5.85 s), mostly singing (Naqi vlog, YAMNet as judge) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-t0.md)
- singing kept (projection fraction, mean) 0.456 (htdemucs 0.347) (Naqi, 48 sung mixes) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-t0.md)

**السرعة**

- Galaxy S23, ORT CPU EP 6 threads, screen on: 418 ms per second of audio (htdemucs 673); 0.79 GB peak RSS · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)
- Apple M3, ORT CPU, full 191 s song: 37.5 s, the same as htdemucs, with about 18% less memory · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-EnBXjdgQ9X0.md)

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مُقاس)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: أخفق بفارق ضئيل في معيار نقي: أسوأ من htdemucs بـ 0.59 dB حين تكون الموسيقى خافتة (الكلام أعلى بـ 10 dB)، وترك موسيقى متبقية أكثر بـ 5.5 ضعف في مقطع حقيقي، معظمها غناء. ولم تتنبأ قياسات الماك بأدائه على الهاتف: كلّف هناك 2.6 ضعف htdemucs، وعلى S23 كلّف بين 0.4 و0.6 ضعف فقط. ورُفض النموذج الشقيق 9482.

<a id="htdemucs-6s"></a>

### HT-Demucs v4 six-stem (htdemucs_6s)

فصل الصوت البشري عن الموسيقى · Meta AI · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نسخة من htdemucs فيها مساران إضافيان للغيتار والبيانو، ويقول مطوّروه إن مسار البيانو لا يعمل جيدًا. لا يضيف شيئًا على htdemucs في إزالة الموسيقى، فلا تختره إلا إن كنت تحتاج المسارات الستة أصلًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 53 MB (53 MB as ggml f16 (demucs.cpp); 258 MB as fp32 ONNX.) |
| المدخلات | 44.1 kHz stereo, 7.8 s segments |
| الصيغ | pytorch, onnx, ggml, cpp |
| الترخيص | MIT / research only (maintainer statement) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — The same terms as htdemucs (demucs issue #327). Trained on MUSDB18-HQ plus extra songs. |
| روابط | [code](https://github.com/facebookresearch/demucs) · [paper](https://arxiv.org/abs/2211.08553) · [web](https://huggingface.co/kramp/htdemucs-6s-webgpu-onnx) |

**نتائج منشورة**

- vocals SDR 8.17 dB (instrumental 14.48 dB) (MVSEP Multisong (uSDR, private 100-song set)) · [المصدر](https://mvsep.com/en/algorithms)

<a id="open-unmix-umxhq"></a>

### Open-Unmix umxhq / umx

فصل الصوت البشري عن الموسيقى · Inria / Sony · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نماذج Open-Unmix المدرّبة على MUSDB وحدها، وأوزانها الجاهزة نقطة مقارنة ضعيفة. اعتمد طريقة تدريبها لا أوزانها إن أردت بناء نموذج حي خاص بك، إذ يذكر مطوّروها أنه يمكن تدريب نسخة أحادية الاتجاه للبث.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | 44.1 kHz stereo magnitude spectrogram |
| الصيغ | pytorch |
| الترخيص | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — No separate weights licence is stated (only umxl is marked non-commercial). Trained on MUSDB18-HQ (umxhq) or MUSDB18 (umx), which are licensed for non-commercial research. |
| روابط | [code](https://github.com/sigsep/open-unmix-pytorch) · [paper](https://doi.org/10.21105/joss.01667) |

**نتائج منشورة**

- vocals SDR (median of frames, median of tracks) 6.25 dB (umx 6.32 dB) (MUSDB18 test (README)) · [المصدر](https://github.com/sigsep/open-unmix-pytorch)

<a id="open-unmix-umxl"></a>

### Open-Unmix umxl

فصل الصوت البشري عن الموسيقى · Inria / Sony (Stöter, Uhlich, Liutkus, Mitsufuji) · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

النموذج المرجعي المفتوح الكلاسيكي: نموذج طيفي خفيف بطبقات BiLSTM يعمل بسهولة على المعالج، وسبق تشغيله في أداة فصل تعمل بـ WASM. لا تختره إلا نقطةً للمقارنة، فالنماذج الأحدث أنقى بكثير.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | 44.1 kHz stereo magnitude spectrogram |
| الصيغ | pytorch |
| الترخيص | MIT / CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — The README says the umxl weights are 'only licensed for non-commercial use (CC BY-NC-SA 4.0)'. Trained on a private dataset of compressed stems. |
| روابط | [code](https://github.com/sigsep/open-unmix-pytorch) · [paper](https://doi.org/10.21105/joss.01667) |

**نتائج منشورة**

- vocals SDR (median of frames, median of tracks) 7.21 dB (MUSDB18 test (README)) · [المصدر](https://github.com/sigsep/open-unmix-pytorch)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: طبقات LSTM ثنائية الاتجاه فيه لا تسمح بالبث أو التشغيل الحي. وأوزانه غير تجارية (NC-SA)، ولهذا أسقطه نقي.

<a id="uvr-mdx-net-inst-hq"></a>

### UVR MDX-Net Inst HQ 1-5 (and Inst Main)

فصل الصوت البشري عن الموسيقى · UVR team · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نماذج MDX-Net مدرّبة على استخراج الموسيقى نفسها، ويُحسب الصوت البشري بطرحها من المزيج، وهي صغيرة وسريعة مثل Voc_FT. جرّب أحدها فقط إن تركت نماذج MDX الموجّهة للأصوات موسيقى أكثر من اللازم.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 33 MB (Inst_HQ_3 as Core ML fp16 is about 33 MB. As ONNX, HQ 1-3 are 66.8 MB, HQ 4-5 are 59 MB and Inst_Main is 53 MB.) |
| المدخلات | 44.1 kHz stereo spectrogram (STFT outside the graph) |
| الصيغ | onnx, coreml |
| الترخيص | MIT (UVR GUI) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — TRvlvr/model_repo has no licence file. The training data is not disclosed. |
| روابط | [code](https://github.com/Anjok07/ultimatevocalremovergui) · [weights](https://github.com/TRvlvr/model_repo/releases/tag/all_public_uvr_models) · [coreml](https://huggingface.co/gyoom/UVR-MDX-CoreML) |

**نتائج منشورة**

- vocals SDR (as the residual) 9.71 dB for Inst HQ 4 (instrumental 16.01 dB) (MVSEP Multisong (uSDR, private 100-song set)) · [المصدر](https://mvsep.com/en/algorithms)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: عند الاعتماد على الطرح يبقى مع الصوت كل ما يفوت النموذج، كذيول الصدى والضجيج والمؤثرات.

<a id="uvr-mdx-net-kim-vocal-2"></a>

### UVR MDX-Net Kim Vocal 2 (and Kim Vocal 1)

فصل الصوت البشري عن الموسيقى · Kimberley Jensen (UVR community) · 2023 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

نموذج أصوات من عائلة MDX-Net بحجم 67 MB، كان المفضّل في مجتمع فصل الصوت قبل ظهور RoFormer. جودة الكلام فيه قريبة من htdemucs بثلث الحجم، لكنه يترك من صوت الآلات أكثر بكثير.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 67 MB (66.8 MB fp32 ONNX for Kim Vocal 2; Kim Vocal 1 is the same size.) |
| المدخلات | 44.1 kHz stereo spectrogram, about 5.9 s windows (STFT outside the graph) |
| الصيغ | onnx |
| الترخيص | MIT (UVR GUI) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — TRvlvr/model_repo, which hosts the checkpoints, has no licence file. The training data is not disclosed. |
| روابط | [code](https://github.com/Anjok07/ultimatevocalremovergui) · [weights](https://github.com/TRvlvr/model_repo/releases/tag/all_public_uvr_models) · [paper](https://arxiv.org/abs/2111.12203) |

**نتائج منشورة**

- vocals SDR 9.60 dB (Kim Vocal 1 9.48 dB) (MVSEP Multisong (uSDR, private 100-song set)) · [المصدر](https://mvsep.com/en/algorithms)
- SI-SDR on English / recitation mixes 14.97 / 15.15 dB (Naqi Apple reference controls (speech SI-SDR)) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)
- instruments-only clip, output vs input level -19.75 dB (htdemucs -58.98 dB) (Naqi Apple reference controls) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)

**السرعة**

- Apple M3, ONNX Runtime CPU (Python): RTF 0.63-0.68 · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)

**استُخدم في**: [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: رفضته اختبارات نقي على أجهزة Apple: ترك على مقطع آلات فقط صوتًا أعلى بنحو 39 dB مما يتركه htdemucs.

<a id="uvr-mdx-net-voc-ft"></a>

### UVR MDX-Net Voc_FT

فصل الصوت البشري عن الموسيقى · UVR team (Anjok07, aufr33) · 2023 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

نموذج الأصوات المضبوط بدقة من فريق UVR على معمارية MDX-Net، وله أوضح طريق للتشغيل على الهاتف بين الفواصل القوية (نسختان جاهزتان لـ Core ML وTFLite)، ويعمل على المحرك العصبي في أجهزة Apple أسرع من الزمن الحقيقي بنحو 30 مرة. رفضه نقي لما يتركه من موسيقى، فلا تفكّر فيه إلا حين تهمّك سرعة المحرك العصبي أكثر من نقاء الإزالة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 33 MB (Core ML fp16 mlpackage 33 MB; ONNX fp32 66.8 MB; TFLite fp32 66.8 MB.) |
| المدخلات | 44.1 kHz stereo spectrogram, about 5.9 s windows (n_fft 7680, STFT outside the graph) |
| الصيغ | onnx, coreml, tflite |
| الترخيص | MIT (UVR GUI) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — TRvlvr/model_repo has no licence file. The Core ML and TFLite ports are tagged MIT by their porters, but that does not license the original weights. The training data is not disclosed. |
| روابط | [code](https://github.com/Anjok07/ultimatevocalremovergui) · [weights](https://github.com/TRvlvr/model_repo/releases/tag/all_public_uvr_models) · [coreml](https://huggingface.co/gyoom/UVR-MDX-CoreML) · [tflite](https://huggingface.co/skytrix/kirexa-mdx-tflite) |

**نتائج منشورة**

- vocals SDR 9.64 dB (instrumental 15.95 dB) (MVSEP Multisong (uSDR, private 100-song set)) · [المصدر](https://mvsep.com/en/algorithms)
- SI-SDR on English / recitation / singing mixes 14.95 / 15.13 / 13.75 dB (Naqi Apple reference controls (speech SI-SDR)) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)
- instruments-only clip, output vs input level -19.44 dB (htdemucs -58.98 dB) (Naqi Apple reference controls) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)

**السرعة**

- Apple M3, native Core ML fp16 on the Neural Engine (ALL): separator RTF 0.035, about 80 ms per window, 237 MiB peak · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/apple-baseline-mdx-stage-2026-10-02.md)
- Mac arm64, ORT CPU EP 6 threads: 375 ms per second of audio, 2.46x slower than htdemucs on the same host · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/perf-plan-v4.md)

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مرفوض), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: رفضه نقي مرتين: على أندرويد كان أبطأ من htdemucs بـ 2.46 ضعف على المعالج، وعلى أجهزة Apple ترك من صوت الآلات أعلى بنحو 40 dB على مقطع آلات فقط، ويُخرج إشارة خافتة (‎-73.5 dBFS) من صمت تام.

<a id="bs-roformer-viperx-1297"></a>

### BS-RoFormer viperx 1297 (and 1296)

فصل الصوت البشري عن الموسيقى · viperx (community), on ByteDance's BS-RoFormer architecture · 2024 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس

نموذج الأصوات BS-RoFormer الذي درّبه viperx، وهو الذي جعل عائلة RoFormer معيار المجتمع، وأنقى النماذج كلامًا في اختبار نقي للكلام فوق الموسيقى. اختره على بطاقة رسوميات حين تكون الجودة أهم شيء وتقبل أن ترخيص أوزانه غير واضح.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 639 MB (About 610 MiB .ckpt (Naqi measured 645 MB loaded). Community ONNX exports keep the STFT outside the graph.) |
| المدخلات | 44.1 kHz stereo, about 8 s chunks |
| الصيغ | pytorch, onnx |
| الترخيص | MIT (lucidrains BS-RoFormer, ZFTurbo MSST) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — The checkpoints model_bs_roformer_ep_317_sdr_12.9755 (1297) and ep_368_sdr_12.9628 (1296) are hosted in TRvlvr/model_repo with no licence. The training data is not disclosed. The '12.97' in the file name is the author's own validation score, not a public benchmark. |
| روابط | [code](https://github.com/ZFTurbo/Music-Source-Separation-Training) · [weights](https://github.com/TRvlvr/model_repo/releases/tag/all_public_uvr_models) · [paper](https://arxiv.org/abs/2309.02612) |

**نتائج منشورة**

- vocals SDR 10.87 dB (instrumental 17.17 dB) (MVSEP Multisong (uSDR, private 100-song set)) · [المصدر](https://mvsep.com/en/algorithms)
- speech SI-SDR vs htdemucs +6.93 dB (SIR +12.07 dB), the best of all models Naqi ran (Naqi, 8 speech-over-music mixes at -5 to +10 dB (speech SI-SDR)) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)

**السرعة**

- Mac arm64, ONNX Runtime CPU: 201.7 s per 10 s mix (about 94x htdemucs) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)
- Galaxy S23: not measured: the phone crashed while loading the 645 MB model · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مُقاس)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ثقيل جدًا على الهواتف والمتصفحات والمعالجات المركزية. وصف نقي نماذج RoFormer بأنها سقف الجودة ومعلّم صالح لتقطير نماذج أصغر، فهي «على الهاتف ستعالج فيلمًا في أيام». ويُبقي الغناء ككل فواصل الأصوات.

<a id="dttnet"></a>

### DTTNet (vocals)

فصل الصوت البشري عن الموسيقى · Chen, Vekkot, Shukla (Imperial College London) · 2024 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس

نموذج صغير جدًا للأصوات فقط (5 ملايين معامل و20 MB)، يكاد يضاهي RoFormer في حجب الموسيقى ضمن خلائط نقي. اختره لتجربة نموذج أصوات صغير عالي الجودة، لكن بعد تقليل تداخل النوافذ، فهو سبب بطئه.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 5.0M · 20 MB (4.96M params; 20 MB as Naqi's ONNX (dttnet_vocals_spec.onnx).) |
| المدخلات | 44.1 kHz stereo spectrogram |
| الصيغ | pytorch, onnx |
| الترخيص | Apache-2.0 / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — The repo is Apache-2.0, with no separate weights licence. Trained on MUSDB18-HQ only, which is licensed for non-commercial research. |
| روابط | [code](https://github.com/junyuchen-cjy/DTTNet-Pytorch) · [paper](https://arxiv.org/abs/2309.08684) |

**نتائج منشورة**

- vocals cSDR 10.12 dB (MUSDB18-HQ test (cSDR, paper)) · [المصدر](https://arxiv.org/abs/2309.08684)
- speech SI-SDR vs htdemucs +3.05 dB (SIR +6.25 dB) (Naqi, 8 speech-over-music mixes at -5 to +10 dB (speech SI-SDR)) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)

**السرعة**

- Galaxy S23, ORT CPU EP 6 threads, screen on: 3,056 ms per second of audio with overlap 4 (1,019 ms at 0.25 overlap); 1.55 GB peak · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)
- Mac arm64, ORT CPU: 31.8 s per 10 s mix with overlap 4 · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مُقاس)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: كلّف على S23 بالتداخل الافتراضي 4.5 ضعف htdemucs، ولم يختبر نقي جودته بتداخل 0.25. وأوزانه مدرّبة على MUSDB وحدها وبلا ترخيص.

<a id="mel-band-roformer-kim"></a>

### Mel-Band RoFormer (Kim vocals)

فصل الصوت البشري عن الموسيقى · Kimberley Jensen, on ByteDance's Mel-Band RoFormer architecture · 2024 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="مُقاس" title="مُقاس"> مُقاس

أكثر نماذج الأصوات المفتوحة انتشارًا، وأساس معظم النسخ المضبوطة في المجتمع، والنموذج الوحيد من الفئة العليا الذي تحمل بطاقته ترخيص MIT. أعطى أفضل جودة كلام في خلائط نقي بالإنجليزية والتلاوة والغناء، وهو اختيارنا على بطاقة رسوميات NVIDIA أو على خادم.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 913 MB (913 MB PyTorch .ckpt. A community ONNX (fp16 weights, fp32 compute) is about 464 MB, and an Apple bundle with fixed 8 s chunks is about 470 MB.) |
| المدخلات | 44.1 kHz stereo, 8 s chunks |
| الصيغ | pytorch, onnx, coreml |
| الترخيص | MIT (lucidrains / ZFTurbo implementations) / MIT (Hugging Face model card) — The Hugging Face card is tagged MIT. The GitHub inference repo has no licence file. One unverified search snippet claimed CC BY-NC-SA metadata; the primary card says MIT. The training data is not disclosed. |
| روابط | [code](https://github.com/KimberleyJensen/Mel-Band-Roformer-Vocal-Model) · [weights](https://huggingface.co/KimberleyJSN/melbandroformer) · [paper](https://arxiv.org/abs/2310.01809) · [onnx](https://huggingface.co/audiojs/mel-roformer) · [coreml](https://huggingface.co/mlboydaisuke/MelBandRoformer-Vocal-CoreAI) |

**نتائج منشورة**

- vocals SDR 11.01 dB (instrumental 17.32 dB) (MVSEP Multisong (uSDR, private 100-song set)) · [المصدر](https://mvsep.com/en/algorithms)
- speech SI-SDR vs htdemucs +6.12 dB (SIR +11.33 dB) (Naqi, 8 speech-over-music mixes at -5 to +10 dB (speech SI-SDR)) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)
- SI-SDR on English / recitation / singing mixes 17.02 / 16.01 / 14.98 dB (best of all models tested) (Naqi Apple reference controls (speech SI-SDR)) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)
- instruments-only clip, output vs input level -43.36 dB (htdemucs -58.98 dB) (Naqi Apple reference controls) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)

**السرعة**

- Apple M3, PyTorch MPS: RTF 1.33-1.40 (slower than real time) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)
- Mac arm64, ONNX Runtime CPU: 81.8 s per 10 s mix (about 38x htdemucs) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مُقاس), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مُقاس)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: بطيء على Apple silicon (أبطأ من الزمن الحقيقي على M3 عبر MPS)، وغير عملي على المعالج المركزي. يترك من صوت الآلات أكثر مما يتركه htdemucs على مقطع آلات فقط (‎-43 مقابل ‎-59 dB)، فاختبره على الموسيقى الخافتة تحت الكلام. ويُبقي الغناء.

<a id="apollo"></a>

### Apollo (audio restoration, not a separator)

تحسين الكلام وإزالة الضجيج · Kai Li et al. (Tsinghua University) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج يرمّم الصوت المتضرّر من الضغط الفاقد للبيانات. لا يزيل الموسيقى، بل يُستخدم بعد الفصل لإصلاح التشوهات في الصوت البشري المتبقي.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 63.5 MB (63.5 MB pytorch_model.bin.) |
| المدخلات | 44.1 kHz music or vocals (chunked) |
| الصيغ | pytorch |
| الترخيص | CC-BY-SA-4.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — The repo LICENSE and the Hugging Face tag are both CC BY-SA 4.0 (share-alike). |
| روابط | [code](https://github.com/JusperLee/Apollo) · [weights](https://huggingface.co/JusperLee/Apollo) · [paper](https://arxiv.org/abs/2409.08514) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: رفضه نقي لأنه لمهمة أخرى. ولم يختبر أحد نعرفه ترميم مسار صوتي بعد فصله.

<a id="audiosep"></a>

### AudioSep (Separate Anything You Describe)

فصل حسب وصف نصي أو استعلام · Liu et al. (University of Surrey / ByteDance) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

فاصل عام يُوجَّه بوصف نصي، وهو بديل مفتوح وأخف من SAM Audio لتجارب بأوصاف مثل «كلام» أو «موسيقى».

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | 32 kHz mono audio plus a text query |
| الصيغ | pytorch |
| الترخيص | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — The repo is MIT; the Hugging Face weights carry no licence tag. |
| روابط | [code](https://github.com/Audio-AGI/AudioSep) · [weights](https://huggingface.co/Audio-AGI/AudioSep) · [paper](https://arxiv.org/abs/2308.05037) |

**نتائج منشورة**

- SDRi 10.51 dB (MUSIC); 7.74 dB (AudioSet) (AudioSep paper benchmarks) · [المصدر](https://github.com/Audio-AGI/AudioSep)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: يعمل بتردد 32 kHz وقناة واحدة، ولم نختبر جودته على الكلام فوق الموسيقى. وأسقطه نقي من خطته.

<a id="bsrnn"></a>

### Band-Split RNN (BSRNN)

فصل الصوت البشري عن الموسيقى · Luo & Yu (Tencent); replication by Magron et al. · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

النموذج التكراري ذو النطاقات المقسّمة الذي انبثق منه BS-RoFormer وBandIt. لا تختره إلا للبحث، فقد تجاوزته نماذج RoFormer، والأوزان القابلة للاستخدام بترخيص AGPL.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | 44.1 kHz stereo |
| الصيغ | pytorch |
| الترخيص | AGPL-3.0 (replication) / AGPL-3.0 (replication repo) <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — The original paper released no weights. The pretrained models come from the AGPL-3.0 replication; amanteur/BandSplitRNN-PyTorch has no licence. Trained on MUSDB18-HQ (non-commercial research). |
| روابط | [paper](https://arxiv.org/abs/2209.15174) · [code](https://github.com/magronp/bsrnn) |

**نتائج منشورة**

- vocals SDR 10.01 dB (MUSDB18-HQ test (paper)) — from a secondary listing, not re-checked in the paper · [المصدر](https://arxiv.org/abs/2209.15174)

<a id="bandit"></a>

### BandIt (DnR v2)

فصل الحوار عن الموسيقى والمؤثرات · Watcharasupat, Wu, Kumar, Orife, Lerch (Georgia Tech / Netflix) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أول نسخة من فاصل BandIt للحوار والموسيقى والمؤثرات، ومدرّبة على الإنجليزية فقط. حلّ محلها Bandit v2 بتدريب متعدد اللغات وترخيص أقل تقييدًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 25.7M · 310 MB (25.7M-82.6M params depending on the band layout; checkpoints are 310-776 MB.) |
| المدخلات | 44.1 kHz |
| الصيغ | pytorch |
| الترخيص | Apache-2.0 / CC-BY-NC-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — The Zenodo weights are CC BY-NC 4.0. Trained on DnR v2: English LibriSpeech speech, FMA music and FSD50K effects. |
| روابط | [code](https://github.com/kwatcharasupat/bandit) · [weights](https://zenodo.org/records/10160698) · [paper](https://arxiv.org/abs/2309.02539) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: رفض نقي هذه العائلة بناءً على التحليل: نحو 364 GFLOPs مقابل 85 لـ Hybrid Demucs، أي أبطأ بنحو 3.7 ضعف على المعالج. ويُذكر أنه يتعثر مع الحوار بغير الإنجليزية. وأوزانه غير تجارية.

<a id="bandit-plus-dnr"></a>

### BandIt Plus (DnR, ZFTurbo MSST)

فصل الحوار عن الموسيقى والمؤثرات · ZFTurbo · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نسخة ZFTurbo المحسّنة من BandIt لفصل الحوار والموسيقى والمؤثرات، ضمن أداة MSST الشائعة. بديل سهل التشغيل عن Bandit v2 للمحتوى الإنجليزي.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | 44.1 kHz |
| الصيغ | pytorch |
| الترخيص | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — Checkpoint model_bandit_plus_dnr_sdr_11.47.chpt from MSST release v.1.0.3, with no weights licence. Trained on DnR v2 (LibriSpeech, FMA, FSD50K). |
| روابط | [code](https://github.com/ZFTurbo/Music-Source-Separation-Training) · [weights](https://github.com/ZFTurbo/Music-Source-Separation-Training/blob/main/docs/pretrained_models.md) |

**نتائج منشورة**

- speech / music / effects SDR 15.64 / 9.18 / 9.69 dB (DnR v2 test (MSST pretrained list; not comparable with DnR v3)) · [المصدر](https://github.com/ZFTurbo/Music-Source-Separation-Training/blob/main/docs/pretrained_models.md)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: مدرّب على DnR v2 الإنجليزية، وفيها موسيقى (FMA) تتضمن أغاني، فيميل الغناء إلى مسار الموسيقى. هذا جيد لحذف الأغاني، لكنه لم يُختبر على الأناشيد والتلاوة.

<a id="bandit-v2"></a>

### Bandit v2 (DnR v3, multilingual)

فصل الحوار عن الموسيقى والمؤثرات · Watcharasupat, Wu, Orife (Netflix / Georgia Tech) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

فاصل سينمائي يقسم الصوت إلى حوار وموسيقى ومؤثرات، وهو أقرب نموذج مفتوح إلى «أبقِ الكلام والمؤثرات واحذف الموسيقى» بما فيها الأغاني. هو اختيارنا على الخادم للأفلام والمسلسلات، مرشّحًا يجب اختباره أولًا.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 447 MB (446.7 MB per checkpoint. There are language-specific checkpoints (eng, fra, deu, spa, cmn, fao) and one 'multi' checkpoint.) |
| المدخلات | 48 kHz mono |
| الصيغ | pytorch |
| الترخيص | Apache-2.0 / CC-BY-SA-4.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — The Zenodo weights are CC BY-SA 4.0 (share-alike). Trained on DnR v3: speech from 30+ languages, music and sound effects. |
| روابط | [code](https://github.com/kwatcharasupat/bandit-v2) · [weights](https://zenodo.org/records/12701995) · [paper](https://arxiv.org/abs/2407.07275) |

**نتائج منشورة**

- dialogue / music / effects SNR (median) 15.8 / 10.3 / 10.0 dB (multi model) (DnR v3 test, multi variant (paper, Table IV)) · [المصدر](https://arxiv.org/abs/2407.07275)
- speech / music / effects SDR 12.29 / 9.06 / 10.82 dB (DnR v3 test (MVSEP leaderboard)) · [المصدر](https://mvsep.com/algorithms/64)

**السرعة**

- Intel Xeon CPU (cited in Naqi's plan): RTF 1.34 · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/model-benchmark-plan.md)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: العربية قليلة في DnR v3: نحو أربع ساعات من اللهجة الشامية بصوت رجل واحد. ويحذف DnR v3 الأصوات البشرية من مسار الموسيقى، فالأغنية المغنّاة خارج ما تدرّب عليه النموذج، وقد يقع الغناء في أي من المسارين. اختبره على الأناشيد والأغاني وتلاوة القرآن قبل الاعتماد عليه. ويعمل على قناة واحدة (mono) فقط.

<a id="banquet"></a>

### Banquet (query-bandit)

فصل حسب وصف نصي أو استعلام · Watcharasupat & Lerch (Georgia Tech) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

فاصل بمفكّك واحد لا يرتبط بمسارات محددة، يُوجَّه بمثال صوتي للمسار المطلوب، ويُذكر أنه يقترب من htdemucs_6s في المسارات المعيارية. خيار بحثي لا اختيار عملي.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 552 MB (552-645 MB per checkpoint.) |
| المدخلات | 44.1 kHz stereo plus a query clip of the wanted stem |
| الصيغ | pytorch |
| الترخيص | MIT / CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — The Zenodo weights are CC BY-NC-SA 4.0. |
| روابط | [code](https://github.com/kwatcharasupat/query-bandit) · [weights](https://zenodo.org/records/13694558) · [paper](https://arxiv.org/abs/2406.18747) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: رفض نقي عائلة BandIt/Banquet بسبب الكلفة والترخيص، وأوزانه غير تجارية.

<a id="mel-roformer-becruily"></a>

### becruily Mel-Band / BS-RoFormer models (vocals, deux, karaoke, 124-band duality)

فصل الصوت البشري عن الموسيقى · becruily (community) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نماذج RoFormer من المجتمع تقع قرب قمة ترتيب Multisong بين النماذج القابلة للتنزيل. جرّبها على بطاقة رسوميات إن لم يكن نموذج Kim نقيًا بما يكفي.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — (The karaoke checkpoint is about 1.7 GB; the other sizes are not published.) |
| المدخلات | 44.1 kHz stereo |
| الصيغ | pytorch |
| الترخيص | MIT (ZFTurbo MSST) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — The becruily Hugging Face repos carry no licence tag. The training data is not disclosed. |
| روابط | [weights](https://huggingface.co/becruily/mel-band-roformer-karaoke) · [code](https://github.com/ZFTurbo/Music-Source-Separation-Training) |

**نتائج منشورة**

- vocals SDR 12.25 dB (BS-RoFormer 124-band duality; instrumental 18.47 dB); MelBand deux 11.35 dB (MVSEP Multisong (uSDR, private 100-song set)) · [المصدر](https://mvsep.com/en/algorithms)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: نماذج الكاريوكي تفصل الصوت الرئيسي عن أصوات الخلفية، ولا تزيل الموسيقى أفضل من غيرها. ولا يوجد ترخيص معلن للأوزان.

<a id="bs-roformer-anvuew"></a>

### BS-RoFormer anvuew (ft1)

فصل الصوت البشري عن الموسيقى · anvuew (community) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج BS-RoFormer متوسط الحجم من المجتمع (نحو 205 MB) بترخيص «حقوق متروكة» معلن. مرشّح إن أردت جودة RoFormer بأوزان مرخّصة صراحةً وتنزيلًا أصغر من نموذج Kim.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 51M · 205 MB (Figures from Naqi's plan for bs_roformer_ft1_anvuew_sdr_12.55.ckpt; 21.8 s window.) |
| المدخلات | 44.1 kHz stereo, 21.8 s window |
| الصيغ | pytorch, onnx |
| الترخيص | MIT (ZFTurbo MSST) / GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="حقوق متروكة (copyleft)" title="حقوق متروكة (copyleft)"> — The Hugging Face model card declares GPL-3.0 for the weights. The training data is not disclosed. |
| روابط | [weights](https://huggingface.co/anvuew/BS-RoFormer) · [code](https://github.com/ZFTurbo/Music-Source-Separation-Training) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: خطط نقي لتجربته لكنه لم يستطع تصديره على الماك لثقله. لا توجد له نتيجة منشورة على مجموعة اختبار معيارية، والرقم 12.55 في اسم الملف نتيجة تحقق خاصة بالمؤلف.

<a id="facebook-denoiser"></a>

### Facebook Denoiser (dns48 / dns64 / master64)

تحسين الكلام وإزالة الضجيج · Meta AI (Défossez et al.) · 2020 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

محسّن كلام سببي يعمل على الموجة الصوتية من Meta. هو نقطة مقارنة بحثية لإزالة الضجيج حيًا، لكن النماذج الأحدث ذات التراخيص المتساهلة (DeepFilterNet وGTCRN) أخف منه.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | 16 kHz mono, causal |
| الصيغ | pytorch |
| الترخيص | CC-BY-NC-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — The whole repo is CC BY-NC 4.0 and was archived in 2023. |
| روابط | [code](https://github.com/facebookresearch/denoiser) · [paper](https://arxiv.org/abs/2006.12847) |

**السرعة**

- quad-core Intel i5 CPU: RTF 0.6-1.2 · [المصدر](https://github.com/facebookresearch/denoiser)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: ترخيصه غير تجاري، ويعمل بتردد 16 kHz فقط، ولم يُدرَّب على الموسيقى.

<a id="mel-roformer-gabox"></a>

### Gabox Mel-Band RoFormer models (Vocals FV1-FV7, Inst v1-v10, small_inst)

فصل الصوت البشري عن الموسيقى · GaboxR67 (community) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مجموعة كبيرة من نماذج Mel-Band RoFormer المضبوطة للأصوات وللموسيقى، من إعداد أحد أفراد المجتمع. نسخها التي يقارب حجمها 200 MB هي الوحيدة من عائلة RoFormer الصغيرة بما يكفي لتستحق تجربة على معالج حاسوب.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 203 MB (The small_inst and BS-RoFormer variants are 193-195 MiB, the smallest RoFormers seen. The usual Mel-Band checkpoints are about 913 MB.) |
| المدخلات | 44.1 kHz stereo |
| الصيغ | pytorch |
| الترخيص | MIT (ZFTurbo MSST) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — The GaboxR67 Hugging Face repo carries no licence tag. The training data is not disclosed. |
| روابط | [weights](https://huggingface.co/GaboxR67/MelBandRoformers) · [code](https://github.com/ZFTurbo/Music-Source-Separation-Training) |

**نتائج منشورة**

- instrumental SDR 16.63 dB, vocals 10.32 dB (Inst v7) (MVSEP Multisong (uSDR, private 100-song set)) · [المصدر](https://mvsep.com/en/algorithms)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: نسخ كثيرة متقاربة وتوثيقها قليل، ولا يوجد ترخيص معلن للأوزان.

<a id="mel-roformer-unwa"></a>

### Kim Mel-Band RoFormer fine-tunes by unwa (FT, Big Beta, InstVoc Duality, BS HyperACE…)

فصل الصوت البشري عن الموسيقى · pcunwa (community) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

مجموعة من النسخ المضبوطة بدقة من Mel-Band RoFormer الخاص بـ Kim، أعدّها مستخدم من المجتمع: بعضها مضبوط على «الامتلاء» (يحفظ نَفَس الصوت أكثر) وبعضها على «عدم التسرّب» (يترك من الآلات أقل). لإزالة الموسيقى فضّل نسخ عدم التسرّب أو النسخ الموجّهة للأصوات.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 913 MB (About 913 MB per Mel-Band checkpoint (Kim-FT size). The family spans FT, FT2, FT2 bleedless and FT3, Big Beta 4/5e/6/6X, InstVoc Duality v1/v2, Inst v1/v1e/v1e+/v2, and the BS-RoFormer Revive, Resurrection and HyperACE models.) |
| المدخلات | 44.1 kHz stereo |
| الصيغ | pytorch |
| الترخيص | MIT (ZFTurbo MSST) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — The pcunwa Hugging Face repos carry no licence tag. They are fine-tunes of Kim's MIT-tagged checkpoint, on undisclosed data. |
| روابط | [weights](https://huggingface.co/pcunwa/Kim-Mel-Band-Roformer-FT) · [code](https://github.com/ZFTurbo/Music-Source-Separation-Training) · [paper](https://arxiv.org/abs/2310.01809) |

**نتائج منشورة**

- vocals SDR 11.39 dB (BS HyperACE v2); Big Beta 5e 10.59 dB (MVSEP Multisong (uSDR, private 100-song set)) · [المصدر](https://mvsep.com/en/algorithms)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: نسخ «الامتلاء» تحفظ من الصوت أكثر، لكنها تُبقي أيضًا قدرًا أكبر من تسرّب الآلات. ولا يوجد ترخيص معلن للأوزان.

<a id="mdx23c"></a>

### MDX23C-8KFFT-InstVoc HQ

فصل الصوت البشري عن الموسيقى · UVR team, on ZFTurbo's MDX23C (TFC-TDF-UNet v3) architecture · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج التفافي كبير (TFC-TDF-UNet v3) لفصل الأصوات عن الموسيقى، تقع جودته بين MDX-Net وRoFormer. اختره على بطاقة رسوميات إن أردت نموذجًا بلا طبقات انتباه وأصواتًا أنقى من htdemucs.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 448 MB (448 MB PyTorch .ckpt (InstVoc HQ and HQ_2). No ONNX build found.) |
| المدخلات | 44.1 kHz stereo, 8K FFT |
| الصيغ | pytorch |
| الترخيص | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — The weights are hosted in TRvlvr/model_repo, which has no licence file. The training data is not disclosed. ZFTurbo's own MDX23C vocal checkpoint (Multisong vocals 10.17 dB) is in the MSST pretrained list, also with no weights licence. |
| روابط | [code](https://github.com/ZFTurbo/Music-Source-Separation-Training) · [weights](https://github.com/TRvlvr/model_repo/releases/tag/all_public_uvr_models) · [paper](https://arxiv.org/abs/2306.09382) |

**نتائج منشورة**

- vocals SDR 10.36 dB (instrumental 16.66 dB) for 8K FFT v2 (MVSEP Multisong (uSDR, private 100-song set)) · [المصدر](https://mvsep.com/en/algorithms)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: حجمه 448 MB، وهو كبير جدًا على الهواتف والمتصفحات، ولهذا أسقطه نقي من خطته للهاتف.

<a id="mini-bs-roformer-v2"></a>

### Mini-BS-RoFormer V2 (46.8M)

فصل الصوت البشري عن الموسيقى · HiDolen (community) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نموذج BS-RoFormer صغير (94 MB) بجودة أصوات قوية، وهو أقرب نماذج RoFormer إلى العمل على معالج الحاسوب. اختره لتجربة جودة من فئة RoFormer دون بطاقة رسوميات.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 46.8M · 94 MB (94 MB safetensors.) |
| المدخلات | 44.1 kHz stereo |
| الصيغ | pytorch, safetensors |
| الترخيص | CC-BY-NC-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — The whole Hugging Face repo is tagged CC BY-NC 4.0. |
| روابط | [weights](https://huggingface.co/HiDolen/Mini-BS-RoFormer-V2-46.8M) |

**نتائج منشورة**

- vocals SDR 10.86 dB (mean of 4 stems 10.03 dB) (MUSDB18-HQ validation (model card)) · [المصدر](https://huggingface.co/HiDolen/Mini-BS-RoFormer-V2-46.8M)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: النتيجة مقيسة على قسم التحقق من MUSDB18-HQ لا على قسم الاختبار، فلا تُقارن بأرقام الأوراق البحثية. يحتاج نحو 8.3 TFLOPs لكل 30 ثانية من الصوت، أي أضعاف htdemucs. وترخيصه غير تجاري.

<a id="mrx-cocktail-fork"></a>

### MRX (Cocktail Fork)

فصل الحوار عن الموسيقى والمؤثرات · MERL (Petermann, Wichern, Wang, Le Roux) · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أخف فاصل سينمائي للحوار والموسيقى والمؤثرات بأوزان منشورة، والوحيد بترخيص متساهل. اختره لتجربة فصل الحوار على المعالج.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | 44.1 kHz |
| الصيغ | pytorch |
| الترخيص | MIT — The repo, including its 4 checkpoints, is MIT. Trained on DnR (English LibriSpeech, FMA music, FSD50K effects). |
| روابط | [code](https://github.com/merlresearch/cocktail-fork-separation) · [paper](https://arxiv.org/abs/2110.09958) |

**نتائج منشورة**

- speech / music / effects SI-SDR 12.5 / 4.2 / 5.7 dB (DnR test (paper)) · [المصدر](https://github.com/merlresearch/cocktail-fork-separation)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: مسار الموسيقى فيه ضعيف (4.2 dB SI-SDR)، وسجّل ‎-2.49 dB على صوت أفلام حقيقية في تحدي CDX'23 كما يذكر نقي. ومدرّب على الإنجليزية فقط.

<a id="scnet-xl"></a>

### SCNet large / XL / XL IHF

فصل الصوت البشري عن الموسيقى · Tong et al. (large); MVSEP / ZFTurbo (XL); becruily (XL IHF) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نسخ أكبر من SCNet تصل إلى جودة RoFormer في الأصوات بجزء صغير من حجمها. هي مرشّح جيد لبطاقات الرسوميات والحواسيب، يقع بين htdemucs ونماذج RoFormer.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 41.2M (41.2M is SCNet-large; the XL size is not published.) |
| المدخلات | 44.1 kHz stereo |
| الصيغ | pytorch, onnx |
| الترخيص | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — SCNet-large is a Google Drive link in the MIT repo. The XL checkpoints come through MVSEP and MSST. No weights licence is stated, and the training data is MUSDB18-HQ or undisclosed. |
| روابط | [code](https://github.com/starrytong/SCNet) · [paper](https://arxiv.org/abs/2401.13276) · [weights](https://github.com/ZFTurbo/Music-Source-Separation-Training/blob/main/docs/pretrained_models.md) |

**نتائج منشورة**

- vocals SDR 11.11 dB (XL IHF); XL 10.96 dB (MVSEP Multisong (uSDR, private 100-song set)) · [المصدر](https://mvsep.com/en/algorithms)
- vocals SDR / mean of 4 stems 10.86 / 9.69 dB (SCNet-large) (MUSDB18-HQ test (cSDR, paper, no extra data)) · [المصدر](https://arxiv.org/abs/2401.13276)

<a id="demucs-mdx-extra"></a>

### Demucs MDX models (mdx, mdx_extra, mdx_q, mdx_extra_q)

فصل الصوت البشري عن الموسيقى · Meta AI · 2021 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

نماذج Demucs من تحدي فصل الموسيقى لعام 2021: فاز mdx بالمسار A، والنسخ المنتهية بـ _q مكمّمة وأصغر حجمًا. هي نماذج قديمة الآن، وhtdemucs أفضل منها.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | 44.1 kHz stereo |
| الصيغ | pytorch |
| الترخيص | MIT / research only (maintainer statement) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — The same terms as htdemucs (demucs issue #327). mdx_extra was trained with extra data that includes the MUSDB18 test set, so its MUSDB scores are not a fair test. |
| روابط | [code](https://github.com/facebookresearch/demucs) · [paper](https://arxiv.org/abs/2111.03600) |

**استُخدم في**: [Musicless](https://github.com/ieasybooks/musicless) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: أزالها nomusic، سلف Musicless، في يونيو 2026 لأنها «أبطأ (أو أصغر فقط)، وليست أفضل». ويحتاج mdx_extra_q أيضًا إلى مكتبة diffq الإضافية.

<a id="htdemucs-ft"></a>

### HT-Demucs v4 fine-tuned (htdemucs_ft)

فصل الصوت البشري عن الموسيقى · Meta AI · 2022 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

أربعة نماذج htdemucs مضبوطة بدقة، نموذج لكل مسار، يصفها مطوّروها بأنها أفضل قليلًا وأبطأ بنحو أربع مرات. لإزالة الموسيقى جرّب نموذج الأصوات وحده منه، فكلفته مثل htdemucs واحد.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 168M · 324 MB (A bag of 4 fine-tuned specialists of about 42M params each, one per stem, at 81 MB each as ggml f16. Keeping vocals only needs just the vocals specialist (about 81 MB), at the cost of one htdemucs. The fp32 ONNX bag is 1.26 GB.) |
| المدخلات | 44.1 kHz stereo, 7.8 s segments |
| الصيغ | pytorch, onnx, ggml, cpp |
| الترخيص | MIT / research only (maintainer statement) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — The same terms as htdemucs: in demucs issue #327 the maintainer says the weights are 'provided only for scientific purposes'. Trained on MUSDB18-HQ (non-commercial research licence) plus 800 extra songs. |
| روابط | [code](https://github.com/facebookresearch/demucs) · [paper](https://arxiv.org/abs/2211.08553) · [weights](https://huggingface.co/adefossez/HTDemucs-ft) · [onnx](https://huggingface.co/StemSplitio/htdemucs-ft-vocals-onnx) |

**نتائج منشورة**

- vocals SDR 8.33 dB (instrumental 14.63 dB) (MVSEP Multisong (uSDR, private 100-song set)) · [المصدر](https://mvsep.com/en/algorithms)

**السرعة**

- Apple M4 Pro, ONNX Runtime CPU, full bag: RTF 0.49 (single htdemucs 0.20) · [المصدر](https://pypi.org/project/demucs-onnx/)
- Apple M4 Pro, PyTorch MPS, full bag: RTF 0.07 · [المصدر](https://pypi.org/project/demucs-onnx/)

**استُخدم في**: [Mubah](https://github.com/haithamassoli/mubah) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: رفضه مُباح بناءً على التحليل دون تجربة استماع مقارنة: أبطأ بنحو أربع مرات ويحتاج تنزيلًا إضافيًا بحجم 1.2 GB دون فائدة تؤثر في القرار. وأدرج نقي نموذج الأصوات منه مرشّحًا لكنه لم يختبره. وفي مقياس MVSEP Multisong لا يتفوق على htdemucs إلا بـ 0.15 dB في الأصوات.

<a id="hdemucs-mmi"></a>

### Hybrid Demucs v3 (hdemucs_mmi)

فصل الصوت البشري عن الموسيقى · Meta AI · 2021 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="مرفوض" title="مرفوض"> مرفوض

الجيل السابق من Demucs (الإصدار 3) بعد إعادة تدريبه ببيانات إضافية. حلّ htdemucs محله، فلا سبب يُذكر لاختياره اليوم.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 160 MB (About 160 MB as ggml f16 (demucs.cpp).) |
| المدخلات | 44.1 kHz stereo |
| الصيغ | pytorch, ggml, cpp |
| الترخيص | MIT / research only (maintainer statement) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="غير تجاري" title="غير تجاري"> — The same terms as htdemucs (demucs issue #327). Retrained on MUSDB18-HQ plus 800 songs. |
| روابط | [code](https://github.com/facebookresearch/demucs) · [paper](https://arxiv.org/abs/2111.03600) |

**نتائج منشورة**

- SDR vs htdemucs -0.45 dB (published comparison, as cited by Naqi) · [المصدر](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/perf-plan-v4.md)

**استُخدم في**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (مرفوض)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: رفضه نقي بناءً على التحليل: الاستغناء عن المحوّل يمنح تسريعًا أقصاه 1.5 ضعف مقابل خسارة 0.45 dB من SDR، وطبقة BiLSTM فيه تعمل تسلسليًا على معالج الهاتف.

<a id="mvsep-dnr-v3"></a>

### MVSEP DnR v3 models (SCNet Large, Mel-Band, ensemble)

فصل الحوار عن الموسيقى والمؤثرات · MVSEP team · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

أعلى نتائج منشورة في فصل الحوار على DnR v3، كخدمة مستضافة. استخدمها مرجعًا للجودة في فصل الحوار.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | uploaded audio files |
| الصيغ | api |
| الترخيص | proprietary service / not released <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — A hosted service: your audio is uploaded to a third party. |
| روابط | [web](https://mvsep.com/algorithms/64) |

**نتائج منشورة**

- speech / music / effects SDR 12.81 / 10.15 / 11.67 dB (ensemble); SCNet Large speech 12.59 dB (DnR v3 test (MVSEP leaderboard)) · [المصدر](https://mvsep.com/algorithms/64)

<a id="mvsep-hosted"></a>

### MVSEP hosted separation (ensembles, BS-RoFormer 124-band, SubRoformer…)

فصل الصوت البشري عن الموسيقى · ZFTurbo and the MVSEP team · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

سقف الجودة الحالي في فصل الأصوات، كخدمة مستضافة على الإنترنت. استخدمها مرجعًا للحكم على النماذج المحلية، أو لملفات منفردة لا تمانع رفعها.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | — |
| المدخلات | uploaded audio files |
| الصيغ | api |
| الترخيص | proprietary service / mostly not released <img src="../../site/icons/lock.svg" width="16" height="16" alt="مغلق" title="مغلق"> — A web service with an API. Your audio is uploaded to a third party. Some of the team's architectures and checkpoints are published separately through ZFTurbo's MIT-licensed Music-Source-Separation-Training. |
| روابط | [web](https://mvsep.com) · [docs](https://mvsep.com/en/algorithms) |

**نتائج منشورة**

- vocals SDR 12.48 dB (instrumental 18.79 dB), MVSep Ensemble 2026.11.20; single BS-RoFormer 124-band model 12.33 dB (MVSEP Multisong (uSDR, private 100-song set)) · [المصدر](https://mvsep.com/quality_checker/multisong_leaderboard?sort=vocals)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا يمكن تشغيلها على جهازك، وتُرسل صوتك خارجه. ومجموعة Multisong خاصة، فلا يمكن التحقق من نتائجها بشكل مستقل.

<a id="sam-audio"></a>

### SAM Audio (small / base / large)

فصل حسب وصف نصي أو استعلام · Meta AI · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

فاصل Meta القابل للتلقين: تصف بالنص الصوت الذي تريد إبقاءه أو حذفه، فيمكنه نظريًا عزل «الكلام» أو حتى «الغناء» بحسب الوصف. تجربة على مستوى الخادم للحالات التي لا تعبّر عنها فواصل المسارات.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="غير عملي" title="غير عملي"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="يعمل مع قيود" title="يعمل مع قيود"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="عملي" title="عملي"> |
| الحجم | 4860 MB (Checkpoints: small 4.86 GB, base 7.37 GB, large 14.17 GB (plus -tv variants and a sam-audio-judge model).) |
| المدخلات | audio plus a prompt: text ('man speaking'), a visual click, or a time span |
| الصيغ | pytorch |
| الترخيص | SAM License / SAM License (gated) <img src="../../site/icons/file-text.svg" width="16" height="16" alt="شروط خاصة" title="شروط خاصة"> — A custom Meta licence (not OSI): royalty-free, and it allows use, redistribution and derivatives, including commercial use. It adds trade-control and military-use restrictions, and downloads are gated behind manual approval. |
| روابط | [code](https://github.com/facebookresearch/sam-audio) · [weights](https://huggingface.co/facebook/sam-audio-large) · [paper](https://arxiv.org/abs/2512.18099) |

**نتائج منشورة**

- subjective score, speech / music (large) 4.03 / 4.22 (SAM Audio paper, subjective evaluation) · [المصدر](https://arxiv.org/abs/2512.18099)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: أحجام النماذج بين 4.9 و14 GB، وتحتاج بطاقة رسوميات كبيرة وPython 3.11 أو أحدث وCUDA. لم يختبره أحد نعرفه على التلاوة أو الأناشيد أو الكلام العربي. والتنزيل يحتاج موافقة مسبقة.

<a id="band-scnet"></a>

### Band-SCNet (streaming)

فصل الصوت البشري عن الموسيقى · Yang et al. · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

نسخة صغيرة من SCNet تعمل بالبث (Interspeech 2025)، تقلّص الفجوة بين الفصل الحي والفصل المسبق. يستحق المتابعة، فسيناسب الكتم الحي إن نُشرت أوزانه.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> |
| الحجم | — |
| المدخلات | 44.1 kHz, streaming |
| الترخيص | none found <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> |
| روابط | [paper](https://www.isca-archive.org/interspeech_2025/yang25d_interspeech.html) |

**نتائج منشورة**

- SDR, mean of 4 stems 7.79 dB at 92 ms latency (MUSDB18-HQ test (paper)) — from a secondary summary, not re-checked in the paper · [المصدر](https://www.isca-archive.org/interspeech_2025/yang25d_interspeech.html)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لم نجد له شيفرة أو أوزانًا منشورة.

<a id="hs-tasnet"></a>

### HS-TasNet (real-time, low latency)

فصل الصوت البشري عن الموسيقى · L-Acoustics (Venkatesh et al.) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="مرشّح" title="مرشّح"> مرشّح

فاصل هجين سببي (لا ينظر إلى المستقبل) صُمّم للاستخدام الحي بتأخير يقارب 23 ms. اعتمد طريقته (أو تصميم RT-STT المشابه، 2025) إن كنت تحتاج إزالة الموسيقى حيًا فعلًا، كما في مكالمة.

| | |
|---|---|
| يعمل على | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="الهاتف" title="الهاتف"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="المتصفح" title="المتصفح"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="معالج الحاسوب" title="معالج الحاسوب"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="بطاقة رسوميات / Apple silicon" title="بطاقة رسوميات / Apple silicon"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="خادم" title="خادم"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="غير معروف" title="غير معروف"> |
| الحجم | — |
| المدخلات | 44.1 kHz stereo, streaming |
| الصيغ | pytorch |
| الترخيص | MIT (community implementation) / none released <img src="../../site/icons/file-question.svg" width="16" height="16" alt="غير واضح" title="غير واضح"> — The paper released no weights. The lucidrains implementation is MIT but you have to train it yourself. |
| روابط | [paper](https://arxiv.org/abs/2402.17701) · [code](https://github.com/lucidrains/hs-tasnet) |

**نتائج منشورة**

- SDR, mean of 4 stems 4.65 dB (5.55 dB with extra data) at 23 ms latency (MUSDB18-HQ test (paper)) · [المصدر](https://arxiv.org/abs/2402.17701)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="تنبيهات" title="تنبيهات"> **تنبيهات**: لا توجد أوزان مدرّبة جاهزة، وجودته أدنى بكثير من النماذج غير الحية (نحو نصف SDR الخاص بـ htdemucs). وأسقطه نقي لعدم وجود أوزان.
<!-- END GENERATED: details -->

</div>
