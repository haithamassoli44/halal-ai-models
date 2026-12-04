<p align="center"><b>English</b> · <a href="README.ar.md">العربية</a></p>

# <img src="../../site/icons/eye-off.svg" width="28" height="28" alt="Immodest / NSFW scene detection" title="Immodest / NSFW scene detection"> Immodest / NSFW scene detection

> Flag frames that should be covered entirely, or find exposed regions.

[← All categories](../../README.md) · [How to choose](../../docs/choosing.md) · [Device tiers](../../docs/device-tiers.md)

## What it is for

Many Muslims do not want to see nudity or sexual scenes, and many also want to avoid immodest scenes:
exposed awrah, tight or revealing clothing, and suggestive poses, dances or situations. This category collects
models that answer two questions about a video frame:

1. **Should the whole frame be covered?** A whole-image classifier gives a score per class, and the app covers
   the frame (blur or a solid panel) while the score stays above a threshold.
2. **Which parts of the frame are exposed?** A region detector or a clothing parser finds exposed body regions,
   either to cover only those or to feed a stricter rule.

**Standard "NSFW" is not the same standard.** Almost every model here was built for content moderation, where
the target is pornography and nudity. A beach scene, a low neckline or a dance in revealing clothes is "safe"
for most of them. A Muslim user usually wants a stricter threshold, and the models differ a lot in how much
they can give:

| What the model offers | Models |
|---|---|
| A separate mild class next to "porn" | GantMan / NSFWJS and viddexa (`sexy`), siglip2-explicit (`Enticing or Sensual`), Lucid (`suggestive`), TostAI (`questionable`) |
| Severity levels | Freepik (`neutral` / `low` / `medium` / `high`) |
| A binary model that is strict by design | AdamCodd (cleavage or "too much skin" counts as NSFW); OwenElliott (NSFW includes "highly suggestive") |
| Porn only | Yahoo open_nsfw, OpenNSFW2, Falconsai, Bumble, EraX, Apple SensitiveContentAnalysis |
| Exposed vs covered body regions | NudeNet v3 and the Pakaho YOLO26s detector: `BELLY`, `ARMPITS`, `FEET`, `BUTTOCKS`, `FEMALE_BREAST` and others, each `_EXPOSED` or `_COVERED`, plus `FACE_FEMALE` / `FACE_MALE` |
| Clothing vs bare skin, per pixel | SegFormer clothes (arms, legs, face vs upper clothes, skirt, pants, dress, scarf), Sapiens2 (torso, upper and lower arms and legs vs apparel), face parsing (hair, neck) |

**No open "modesty" classifier exists yet.** We found no public model trained on labels such as "awrah
exposed", "tight clothing" or "suggestive scene". The rows above are proxies. Building one is a gap worth
filling, for example by distilling from Freepik, a vision-language judge with a written policy, and a
clothing parser into a phone-sized student (see [How to choose](#how-to-choose)).

**What "good" means.** Judge a model on seconds of video, after smoothing, not on per-image accuracy:

- **Missed-scene rate**: seconds of must-cover content left visible. This is the safety number and it comes first.
- **False-cover rate**: seconds covered for no reason (sport, babies, paintings and statues, medical scenes,
  cartoons, women in hijab or abaya). A filter that covers too much gets switched off, so this number decides
  whether people keep using it.

Naqi's benchmark plan measures exactly this pair: "must-cover" interval recall at strictness 0, 40 and 100, and
over-cover seconds on hard negatives
([model-benchmark-plan.md](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/model-benchmark-plan.md)).

## Where it sits in a pipeline

```mermaid
flowchart LR
  F[Video frames] --> S[Sample about 5 fps]
  S --> C[Scene classifier<br/>whole frame, 224 px]
  C --> T[Per-class thresholds<br/>set by a strictness slider]
  T -->|unsure| V[Second stage<br/>bigger classifier or VLM judge]
  V --> T
  T --> H[Smoothing<br/>pre-roll and hold]
  H --> R[Cover the whole frame]
  P[Person boxes<br/>categories 05 and 06] --> D[Region detector or<br/>clothing parser on each person]
  D --> X[Exposed regions<br/>or skin ratio]
  X --> R2[Cover the region,<br/>or escalate to the whole frame]
```

**The scene gate is the core.** It runs on the whole frame and needs nothing else: no face or person
detection, no tracking. Naqi runs GantMan MobileNetV2 at 5 frames per second on every platform and covers
the whole frame while it fires. Going down to 2.5 fps saved no wall-clock time and left more content
uncovered (`video-performance-plan-v2.md`).

**Whole-frame cover with pre-roll.** A scene starts before the first sampled frame that crosses the threshold,
and scores flicker from frame to frame. Naqi's gate turns each firing into a covered interval from 0.5 s
before to 1.5 s after the firing frame
([NsfwGate.kt](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/core/src/main/kotlin/com/haithamassoli/naqi/analysis/NsfwGate.kt)).
The pre-roll is easy when a file is processed before it is watched. In live playback it only works if the
player is delayed by at least the pre-roll; otherwise the first frames of a scene are shown before the
classifier has seen them. A longer pre-roll or hold lowers the missed-scene rate and raises the false-cover
rate; tune both with the strictness setting, not separately per model.

**Region tools come after person detection.** A region detector or clothing parser works better on a person
crop from [person segmentation](../05-person-segmentation/README.md), kept stable by
[tracking](../06-tracking/README.md). Its output can cover a single region, or it can raise the scene score
(for example "an exposed belly was found, so cover the frame at this strictness"). MediaPipe's Selfie
Multiclass segmenter (in category 05) also separates body skin from clothes and is the cheapest skin signal
on a phone, though only for close-ups.

## Quick picks

Our current recommendation for each device. "Candidate" picks are educated guesses until we benchmark them.

<!-- BEGIN GENERATED: picks -->
| Device | Recommended |
|---|---|
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> Phone | [GantMan nsfw_model MobileNetV2 1.4-224](#gantman-mobilenetv2) |
| <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> Browser | [GantMan nsfw_model MobileNetV2 1.4-224](#gantman-mobilenetv2), [NSFWJS](#nsfwjs) |
| <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> Desktop CPU | [GantMan nsfw_model MobileNetV2 1.4-224](#gantman-mobilenetv2) |
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> GPU / Apple silicon | [Freepik nsfw_image_detector (EVA02-B)](#freepik-nsfw-eva02) |
| <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> Server GPU | [Freepik nsfw_image_detector (EVA02-B)](#freepik-nsfw-eva02), [ShieldGemma 2 (4B)](#shieldgemma-2) |
<!-- END GENERATED: picks -->

## By the lightest device each model runs well on

<!-- BEGIN GENERATED: by-tier -->
- <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> **Phone**: [GantMan nsfw_model MobileNetV2 1.4-224](#gantman-mobilenetv2), [NudeNet v3 detector (320n)](#nudenet-v3), [Android ContentSafetyManager (SafetyCore)](#android-content-safety) <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android">, [Apple Foundation Models image input (modesty check)](#apple-foundation-models-modesty) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)">, [Apple SensitiveContentAnalysis](#apple-sensitive-content-analysis) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)">, [Apple Vision image classifier (ClassifyImageRequest)](#apple-vision-classify-image) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)">, [ML Kit GenAI Prompt API as a modesty check (Gemini Nano)](#mlkit-genai-prompt-nsfw) <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android">, [ML Kit Image Labeling (base model)](#mlkit-image-labeling) <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"><img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)">, [MobileNetV4-Conv-S NSFW (taufiqdp)](#mobilenetv4-s-nsfw)
- <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> **Browser**: [Chrome Prompt API as a modesty check (Gemini Nano)](#chrome-prompt-api-nsfw) <img src="../../site/icons/compass.svg" width="16" height="16" alt="Browser built-in" title="Browser built-in">, [Lucid nsfw-4class](#lucid-nsfw-4class), [NSFWJS](#nsfwjs), [SegFormer-B0 clothes (mattmdjaga)](#segformer-b0-clothes)
- <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> **Desktop CPU**: [OwenElliott image-safety-classifier (SwiftFormer xs/s/m/l)](#owenelliott-image-safety-classifier), [Bumble Private Detector](#bumble-private-detector), [EraX-NSFW / EraX-Anti-NSFW (YOLO11 n/s/m)](#erax-nsfw), [face-parsing.PyTorch (BiSeNet, CelebAMask-HQ)](#face-parsing-bisenet), [Falconsai nsfw_image_detection (ViT-B/16)](#falconsai-nsfw-vit), [GantMan nsfw_model InceptionV3](#gantman-inceptionv3), [Marqo nsfw-image-detection-384 (ViT-Tiny)](#marqo-nsfw-384), [NudeNet v2 classifier and detector (legacy)](#nudenet-v2), [OpenNSFW2](#opennsfw2), [viddexa nsfw-detection-2 (nano / mini)](#viddexa-nsfw-detection-2), [Windows AI Image Description (ImageDescriptionGenerator)](#windows-image-description) <img src="../../site/icons/windows.svg" width="16" height="16" alt="Windows" title="Windows">, [Yahoo open_nsfw](#yahoo-open-nsfw), [YOLO26s NSFW body-region detector (Pakaho-q1)](#pakaho-yolo26s-nsfw)
- <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> **GPU / Apple silicon**: [NudeNet v3 detector (640m)](#nudenet-v3-640m), [AdamCodd vit-base-nsfw-detector](#adamcodd-vit-nsfw), [Freepik nsfw_image_detector (EVA02-B)](#freepik-nsfw-eva02), [giacomoarienti nsfw-classifier (ViT-B/16)](#giacomoarienti-nsfw-classifier), [LAION CLIP-based NSFW Detector](#laion-clip-nsfw), [LlavaGuard v1.2 0.5B-OV](#llavaguard-0-5b), [SCHP (Self-Correction Human Parsing)](#schp), [SegFormer-B2 clothes (mattmdjaga)](#segformer-b2-clothes), [siglip2-x256-explicit-content](#siglip2-explicit-content), [TostAI nsfw-image-detection-large (FocalNet)](#tostai-nsfw-large)
- <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> **Server GPU**: [LlavaGuard v1.2 7B-OV](#llavaguard-7b), [Sapiens2 body-part segmentation (0.4B–5B)](#sapiens2-seg), [ShieldGemma 2 (4B)](#shieldgemma-2), [VisionGuardrail 4B / 9B](#visionguardrail-4b)
<!-- END GENERATED: by-tier -->

## Comparison

<!-- BEGIN GENERATED: table -->
| Model | Type | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> | <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> | <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> | <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> | <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> | Size | Headline result | Licence | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| [GantMan nsfw_model MobileNetV2 1.4-224](#gantman-mobilenetv2) | Whole-image classifiers | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 5.1 MB | accuracy (self-reported) ~91.5 % (author's data; via Naqi) | MIT | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped |
| [NudeNet v3 detector (320n)](#nudenet-v3) | Region detectors | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 12.2 MB | accuracy 68.0 % (UnsafeBench, independent; via Naqi) | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured |
| [Android ContentSafetyManager (SafetyCore)](#android-content-safety) <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"> | Whole-image classifiers | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | — | Android platform API / Proprietary (provider app, e.g. SafetyCore) <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Apple Foundation Models image input (modesty check)](#apple-foundation-models-modesty) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> | Vision-language safety models | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | — | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Apple SensitiveContentAnalysis](#apple-sensitive-content-analysis) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> | Whole-image classifiers | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | — | — | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Apple Vision image classifier (ClassifyImageRequest)](#apple-vision-classify-image) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> | Whole-image classifiers | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | labels 1,303; includes swimsuit, sunbathing, bellydance, leotard, dancing, nightclub, shower, bath, wedding_dress; no bikini, lingerie, cleavage or kiss label (supportedIdentifiers, revision 2 (iOS 27 SDK)) | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [ML Kit GenAI Prompt API as a modesty check (Gemini Nano)](#mlkit-genai-prompt-nsfw) <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"> | Vision-language safety models | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | — | ML Kit GenAI terms / Proprietary (Gemini Nano, not downloadable) <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [ML Kit Image Labeling (base model)](#mlkit-image-labeling) <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"><img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> | Whole-image classifiers | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0.2 MB | — | ML Kit terms <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [MobileNetV4-Conv-S NSFW (taufiqdp)](#mobilenetv4-s-nsfw) | Whole-image classifiers | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 2.5M · 10 MB | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Chrome Prompt API as a modesty check (Gemini Nano)](#chrome-prompt-api-nsfw) <img src="../../site/icons/compass.svg" width="16" height="16" alt="Browser built-in" title="Browser built-in"> | Vision-language safety models | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | — | Browser API (W3C WebML CG draft) / Proprietary (Gemini Nano, not downloadable) <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Lucid nsfw-4class](#lucid-nsfw-4class) | Whole-image classifiers | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 5.6M · 22.5 MB | macro F1 (held-out val) 0.825 (suggestive class 0.731) (author's held-out split) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [NSFWJS](#nsfwjs) | Whole-image classifiers | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | 3.5 MB | accuracy (author's data) ~90 % (small), ~93 % (mid) (Infinite Red / GantMan test data) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [SegFormer-B0 clothes (mattmdjaga)](#segformer-b0-clothes) | Clothing / human parsing | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 4.4 MB | — | Apache-2.0 / MIT (card) <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [OwenElliott image-safety-classifier (SwiftFormer xs/s/m/l)](#owenelliott-image-safety-classifier) | Whole-image classifiers | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 3.5M · 13.1 MB | accuracy (self-reported, 3 classes) 97.76 % (xs) to 98.20 % (l) (author's own ~320k-image set) | MIT | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured |
| [Bumble Private Detector](#bumble-private-detector) | Whole-image classifiers | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [EraX-NSFW / EraX-Anti-NSFW (YOLO11 n/s/m)](#erax-nsfw) | Region detectors | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 5.5 MB | — | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [face-parsing.PyTorch (BiSeNet, CelebAMask-HQ)](#face-parsing-bisenet) | Clothing / human parsing | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | MIT / unclear <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Falconsai nsfw_image_detection (ViT-B/16)](#falconsai-nsfw-vit) | Whole-image classifiers | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 86M · 87 MB | accuracy 59.0 % (UnsafeBench, independent; via Naqi) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [GantMan nsfw_model InceptionV3](#gantman-inceptionv3) | Whole-image classifiers | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | accuracy (author's own data) 93 % (GantMan test data) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Marqo nsfw-image-detection-384 (ViT-Tiny)](#marqo-nsfw-384) | Whole-image classifiers | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 5.6M · 22.4 MB | accuracy (self-reported) 98.56 % (Marqo's own 20k test set) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [NudeNet v2 classifier and detector (legacy)](#nudenet-v2) | Region detectors | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 83 MB | — | AGPL-3.0 / unclear <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [OpenNSFW2](#opennsfw2) | Whole-image classifiers | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | MIT / BSD-2-Clause | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [viddexa nsfw-detection-2 (nano / mini)](#viddexa-nsfw-detection-2) | Whole-image classifiers | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 4M · 16.3 MB | F1 macro, 5 classes (nano) 93.0 % (sexy class 85.2 %) (LSPD test) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Windows AI Image Description (ImageDescriptionGenerator)](#windows-image-description) <img src="../../site/icons/windows.svg" width="16" height="16" alt="Windows" title="Windows"> | Vision-language safety models | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | — | Windows App SDK / Windows OS component <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Yahoo open_nsfw](#yahoo-open-nsfw) | Whole-image classifiers | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 23.8 MB | — | BSD-2-Clause | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [YOLO26s NSFW body-region detector (Pakaho-q1)](#pakaho-yolo26s-nsfw) | Region detectors | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 9.47M · 38.2 MB | mAP@50 (19 classes) 0.899 (BELLY_EXPOSED AP50 0.99, ARMPITS_EXPOSED 0.95) (author's 411-image held-out test set) | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [NudeNet v3 detector (640m)](#nudenet-v3-640m) | Region detectors | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 103.5 MB | BELLY_EXPOSED detections 9 (320n: 0) (Naqi 53 s test Short with an exposed-abdomen shot, threshold 0.2) | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured |
| [AdamCodd vit-base-nsfw-detector](#adamcodd-vit-nsfw) | Whole-image classifiers | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 86M · 88.5 MB | accuracy 69.0 % (UnsafeBench, independent; via Naqi) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Freepik nsfw_image_detector (EVA02-B)](#freepik-nsfw-eva02) | Whole-image classifiers | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 86M · 172.7 MB | accuracy on "low" severity NSFW 98.3 % (Falconsai 31.3 %, AdamCodd 89.7 %) (Freepik's benchmark) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [giacomoarienti nsfw-classifier (ViT-B/16)](#giacomoarienti-nsfw-classifier) | Whole-image classifiers | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 86M · 343 MB | accuracy (self-reported) 92.0 % (author's eval split) | CC-BY-NC-ND-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [LAION CLIP-based NSFW Detector](#laion-clip-nsfw) | Whole-image classifiers | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 1.1 MB | — | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [LlavaGuard v1.2 0.5B-OV](#llavaguard-0-5b) | Vision-language safety models | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 500M · 1787 MB | — | unclear <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [SCHP (Self-Correction Human Parsing)](#schp) | Clothing / human parsing | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | mIoU 59.36 (LIP val) | MIT / unclear <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [SegFormer-B2 clothes (mattmdjaga)](#segformer-b2-clothes) | Clothing / human parsing | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 110 MB | mIoU 0.69 (mean accuracy 0.80) (ATR eval split) | Apache-2.0 / NVIDIA SegFormer licence (non-commercial) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [siglip2-x256-explicit-content](#siglip2-explicit-content) | Whole-image classifiers | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 93M · 372 MB | F1, "Enticing or Sensual" class 0.928 (accuracy 91.4 % over 5 classes) (author's 26k-image test split) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [TostAI nsfw-image-detection-large (FocalNet)](#tostai-nsfw-large) | Whole-image classifiers | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 348.6 MB | — | CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [LlavaGuard v1.2 7B-OV](#llavaguard-7b) | Vision-language safety models | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 7000M · 16000 MB | — | unclear <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Sapiens2 body-part segmentation (0.4B–5B)](#sapiens2-seg) | Clothing / human parsing | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 398M · 1626 MB | — | Sapiens2 License <img src="../../site/icons/file-text.svg" width="16" height="16" alt="Custom terms" title="Custom terms"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [ShieldGemma 2 (4B)](#shieldgemma-2) | Vision-language safety models | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 4000M · 8600 MB | optimal F1, sexually explicit 88.6 (Gemma 3 4B: 82.5) (Google's internal benchmark) | Gemma Terms of Use <img src="../../site/icons/file-text.svg" width="16" height="16" alt="Custom terms" title="Custom terms"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [VisionGuardrail 4B / 9B](#visionguardrail-4b) | Vision-language safety models | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 4000M · 9079 MB | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |

<sub>Generated from `data/models/` by `scripts/build.py`. <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"> <img src="../../site/icons/compass.svg" width="16" height="16" alt="Browser built-in" title="Browser built-in"> <img src="../../site/icons/windows.svg" width="16" height="16" alt="Windows" title="Windows"> built into Apple / Android / the browser / Windows. <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> Practical · <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> Works with caveats · <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> Not practical · <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> Unknown. Licence: <img src="../../site/icons/file-text.svg" width="16" height="16" alt="Custom terms" title="Custom terms"> Custom terms · <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> Copyleft · <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> Non-commercial · <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> Unclear · <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> Proprietary.</sub>
<!-- END GENERATED: table -->

Numbers come from each model's paper, model card or from our sibling projects, on different datasets and devices,
so compare within a row's source, not across rows. Our own like-for-like benchmark is planned: see
[the test queue](../../docs/test-queue.md).

## How to choose

**Start with a scene classifier that has a mild class, and put the strictness in its thresholds.** Naqi
interpolates GantMan's per-class thresholds as the user moves a 0–100 strictness slider: `porn` from 0.75 down
to 0.10 and `sexy` from 0.90 down to 0.10, so the higher the strictness, the lower the `sexy` score needed to
cover a frame ([NsfwGate.kt](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/core/src/main/kotlin/com/haithamassoli/naqi/analysis/NsfwGate.kt)).
With Freepik the same idea is simpler: cover at `medium` and above by default, and at `low` and above for a
stricter user.

**By device**

| Device | Choose | Why |
|---|---|---|
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> Phone | **GantMan MobileNetV2 INT8** | The only option shipped and measured on a phone: 5.1 MB, about 6 ms per frame sustained on a Galaxy S23 (XNNPACK, 4 threads). On Apple devices Naqi runs the fp32 graph on Core ML instead (0.67 ms on an M3 Mac). Candidates to replace it, once measured: MobileNetV4-S NSFW (about 4x cheaper, no accuracy published), viddexa nano (published `sexy` F1), OwenElliott xs/s on iPhone through Core ML. |
| <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> Browser | **GantMan MobileNetV2 INT8** or **NSFWJS** | Naqi's web app runs the same INT8 ONNX in onnxruntime-web (WASM). NSFWJS wraps the same model family in a JavaScript API with WebGPU and WebGL. For a stricter second look at frames near the threshold, AdamCodd INT8 (88.5 MB, transformers.js) is the strict-by-design option. |
| <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> Desktop CPU | **GantMan MobileNetV2 INT8** | Fast enough for live video. For offline files, add a second stage (Marqo ViT-Tiny or AdamCodd) on the frames where GantMan is unsure. |
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> GPU / Apple silicon | **Freepik EVA02** (candidate) | Its four severity levels fit a strictness slider, and it has the best reported results on mild content of any open model. Use it for offline scans and as the teacher for a smaller model. |
| <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> Server GPU | **Freepik EVA02** + **ShieldGemma 2** (candidates) | Freepik on every sampled frame; ShieldGemma 2 (or LlavaGuard) as a judge on keyframes or flagged spans, with a written policy that describes what to cover. |

**By job**

- **Live** (a playing video, a screen, a call): one small classifier at 224 px, about 5 fps, smoothing, whole-frame
  cover. Do not lower the input size to go faster: in Naqi's test, 192 px agreed with the 224 px result only
  71.7 % of the time, against 91.1 % for INT8 at 224 px. Region detectors are too unstable to be the only
  defence in live video.
- **Offline** (cleaning a file before watching it): the same classifier plus pre-roll, a second stage on uncertain
  frames, and optionally a region detector or clothing parser on person crops. A VLM judge can review the few
  spans that remain uncertain.

**Region detectors.** NudeNet v3 has the most useful labels for awrah-style checks (belly, armpits, feet and
others, each exposed or covered), but we do not recommend it as a default. Naqi removed it from its Android app:
its `NOTICE` says the AGPL obligation blocked shipping, and its one job there, a per-face gender vote, was dropped
after `FACE_FEMALE` fired on men's portraits too. Naqi's benchmark plan also records that the Canadian Centre for
Child Protection reported on 2025-10-22 that the NudeNet image dataset contained about 680 known or suspected child
sexual abuse images ([NOTICE](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/NOTICE),
[model-benchmark-plan.md](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/model-benchmark-plan.md)).
Every open exposed-region detector we found (NudeNet, EraX, the Pakaho YOLO26s model) is an Ultralytics
fine-tune and therefore AGPL. If you need regions today, the Pakaho model is the one to compare with NudeNet;
otherwise a clothing parser is the licence-cleaner building block.

**Filling the modesty gap.** A practical route to the missing modesty classifier:

1. Write the policy first. Naqi's planned test set has three tiers: *must cover* (explicit), *cover at
   strictness* (swimwear, lingerie, revealing clothing) and *must not cover* (sport, ballet, babies, art,
   statues, surgery, cartoons, hijab and abaya), built from Open Images classes and UnsafeBench, with no NudeNet
   data and no LAION originals.
2. Pre-label frames with teachers: Freepik, a VLM judge (VisionGuardrail, LlavaGuard, ShieldGemma 2) given the
   written policy, and a clothing parser (SegFormer clothes or Sapiens2) for the share of visible skin.
3. Have people check the labels, then distill into a phone-sized student (MobileNetV4 or similar) and measure
   missed-scene and false-cover seconds against GantMan.

## Known limits

- **Self-reported accuracy does not survive independent tests.** Model cards claim about 98 %. On UnsafeBench
  (CCS 2025), as collected by Naqi, Falconsai scored 59.0 %, NudeNet 68.0 % and AdamCodd 69.0 %. Treat every
  "Headline result" above as the author's claim on the author's data.
- **Mild content is where models fail and disagree.** It is also the content a modesty filter cares about most.
  On Freepik's benchmark, Falconsai caught only 31 % of "low" severity images. Expect swimwear, sportswear,
  dance and tight clothing to be scored very differently by different models.
- **No model knows the rules of awrah.** What must be covered depends on whether the person is a man or a woman,
  and the classifiers are gender-blind: they score the scene, not the person. The one open detector with gendered
  labels is unreliable on gender (NudeNet's `FACE_FEMALE` fired at 0.65 or more on portraits of men in Naqi's test).
- **False covers are rarely measured.** GantMan's false-cover rate has never been measured, and Naqi's beach,
  gym, lingerie and cartoon test sets are still pending. The hard negatives Naqi plans to test are sport, ballet,
  babies, art and statues, surgery, cartoons, and women in hijab or abaya.
- **Region detectors miss and hallucinate.** In Naqi's Apple test, NudeNet 320n left an exposed-abdomen shot uncovered
  and found no exposed belly in the whole clip (640m found 9), and it reported an exposed breast on a camera and a
  hand. Small people in wide shots are the hardest case.
- **Clothing parsers were trained on fashion photos.** They expect one standing person. They label arms and legs,
  not whether a sleeve covers them well, and a hijab may be labelled as hair or a hat.
- **Cartoons and anime** need models with drawing classes (GantMan, viddexa, siglip2-explicit). Photo-only binary
  models misjudge them in both directions.
- **Per-frame scores flicker.** Without smoothing and pre-roll, the cover blinks and the first frames of a scene
  leak. The trade-off between missed-scene and false-cover seconds has to be tuned on real videos.
- **Training data.** Most models were trained on scraped web images that are not published. NudeNet's dataset is
  the subject of the C3P finding above. Several popular models are non-commercial (TostAI, giacomoarienti,
  SegFormer-B2 clothes), and every exposed-region detector is AGPL.
- **VLM judges are slow and untested on modesty policies.** They are far slower per image than a classifier, even on
  a GPU, and nobody we know has measured how well they follow a written modesty policy.

## Models in detail

<!-- BEGIN GENERATED: details -->
<a id="gantman-mobilenetv2"></a>

### GantMan nsfw_model MobileNetV2 1.4-224

Whole-image classifiers · GantMan (Gant Laborde) · 2020 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped

Five-class whole-frame classifier (drawings, hentai, neutral, porn, sexy) that Naqi ships on every platform as its scene gate. The separate "sexy" class makes it one of the few small models that can be tuned toward a stricter modesty threshold; choose it for live or on-device use.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 5.1 MB (Naqi's static INT8 ONNX (per-channel QDQ). The fp32 ONNX is 17.3 MB; the upstream release zip is about 100 MB.) |
| Input | 224x224 RGB, 0-1 scaling, no mean/std |
| Formats | keras, tensorflow, tfjs, onnx, coreml |
| Licence | MIT — LICENSE.md is MIT with a preamble about third-party material, so GitHub shows NOASSERTION. Naqi's NOTICE still lists it as unresolved; Naqi's benchmark plan reads LICENSE.md as MIT. Trained on 60+ GB of web images gathered with nsfw_data_scraper; the data is not distributed. |
| Links | [code](https://github.com/GantMan/nsfw_model) · [weights](https://github.com/GantMan/nsfw_model/releases/tag/1.2.0) |

**Reported results**

- accuracy (self-reported) ~91.5 % (author's data; via Naqi) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/model-benchmark-plan.md)
- INT8 recall of the fp32 covered timeline 99.2 % (643 s video, Galaxy S23 (INT8 covers 16.2 s more than fp32)) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/app/src/main/java/com/haithamassoli/naqi/ml/Models.kt)
- INT8 vs fp32 top-class agreement 96.1 % (360 real video frames) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/app/src/main/java/com/haithamassoli/naqi/ml/Models.kt)

**Speed**

- Galaxy S23, ONNX Runtime XNNPACK 4 threads, INT8 (p50 sustained): 6.0 ms/frame · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/baseline-2026-10.md)
- Galaxy S23, in app, INT8: 7.5 ms/frame (+3.2 ms pre/post) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/model-benchmark-plan.md)
- M3 Mac, Core ML NeuralNetwork, fp32 batch 1: 0.67 ms/frame · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/apple-port/spec-inference-apple.md)
- M3 Mac, ONNX Runtime CPU 4 threads, INT8: 2.3 ms/frame · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/apple-port/spec-inference-apple.md)

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Shipped), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Shipped), [Naqi (web)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Shipped), [Naqi (Windows)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Shipped), [Naqi (server)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Shipped)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Its false-cover rate has never been measured, and Naqi's beach, gym, lingerie and cartoon QA sets are still pending. Older 2020 model trained on scraped web images; lower input sizes (192 px and below) lose much of the accuracy, and fp16 on XNNPACK fails on Android.

<a id="nudenet-v3"></a>

### NudeNet v3 detector (320n)

Region detectors · notAI-tech · 2024 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured

Small YOLOv8 detector that boxes 18 body regions, each as EXPOSED or COVERED (breast, buttocks, belly, armpits, feet, genitals) plus female and male faces. It is the closest open model to awrah-style region checks; choose it for research and comparison, keeping its licence and data history in mind.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 12.2 MB (ONNX; the .pt is 6.2 MB) |
| Input | 320x320, letterboxed |
| Formats | onnx, pytorch, coreml |
| Licence | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — Ultralytics YOLOv8n fine-tune, so the weights are AGPL whatever a mirror says (deepghs/nudenet_onnx is tagged Apache-2.0). Naqi's benchmark plan records that C3P reported on 2025-10-22 that the NudeNet image dataset contained about 680 known or suspected child sexual abuse images, and treats NudeNet's training data as tainted. |
| Links | [code](https://github.com/notAI-tech/NudeNet) · [weights](https://github.com/notAI-tech/NudeNet/releases/tag/v3.4-weights) · [onnx](https://huggingface.co/deepghs/nudenet_onnx) |

**Reported results**

- accuracy 68.0 % (UnsafeBench, independent; via Naqi) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/video-performance-plan-v2.md)
- BELLY_EXPOSED detections 0 (640m: 9) (Naqi 53 s test Short with an exposed-abdomen shot, threshold 0.2) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)

**Speed**

- M3 Mac, Core ML FP16 (all compute units): 0.71 ms/frame median · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)
- M3 Mac, ONNX Runtime CPU 1 thread: 26.3 ms/frame median · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)
- Galaxy S23, ONNX Runtime XNNPACK (first smoke run): 76 ms · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/m0-spikes.md)

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Rejected), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Measured)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Naqi removed it from its Android app. Naqi's NOTICE says its AGPL obligation blocked shipping and that its only job there, a per-face gender vote, was dropped (FACE_FEMALE fired at 0.65 or more on portraits of men as well, m0-spikes.md). Its benchmark plan separately cites the C3P finding about the NudeNet dataset (see licence note). In Naqi's Apple test the 320 model missed an exposed-abdomen shot and reported an exposed breast on a camera and hand.

<a id="android-content-safety"></a>

### Android ContentSafetyManager (SafetyCore)

Whole-image classifiers · Google · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Android's answer to Apple's SensitiveContentAnalysis: requestContentClassification() asks the system content-safety provider (SafetyCore, the engine behind Google Messages' nudity warnings) to rate media as allowed, warning or blocked, on device. Choose it only as an optional extra signal on new Android builds.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (Nothing to ship) |
| Built in | <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"> Android — In the OS; Android 17 QPR2 (API 37.2) and a content-safety provider such as Android System SafetyCore |
| Input | A ClassifiableContent (MIME type plus Uri or file descriptor) |
| Formats | api |
| Licence | Android platform API / Proprietary (provider app, e.g. SafetyCore) <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — Part of the Android SDK; classification is done by whichever app holds the content-safety role. |
| Links | [docs](https://developer.android.com/reference/android/app/contentsafety/ContentSafetyManager) · [web](https://support.google.com/product-documentation/answer/16001929) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Returns TYPE_UNCLASSIFIED unless the user has turned content safety on (check isContentSafetyEnabled()), and the verdict follows the user's settings, not yours. Only Android 17 QPR2 (released to Pixels in November 2026) and later, so almost no installed base yet. Google does not document what it detects or which media types it accepts; in Messages it is a nudity warning, so expect nothing on clothed but immodest scenes. One verdict per item, no regions, no scores, no published accuracy.

<a id="apple-foundation-models-modesty"></a>

### Apple Foundation Models image input (modesty check)

Vision-language safety models · Apple · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The Apple Intelligence language model, which accepts images from iOS 27 and macOS 27. Ask it a fixed modesty question and force a yes/no answer with @Generable. The app downloads nothing, and when the built-in guardrails block an adult image, that refusal is itself a useful flag.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (Built into the OS. The system downloads the on-device model with Apple Intelligence: AFM 3 Core (3B) or, on newer devices, AFM 3 Core Advanced (20B sparse). The app ships nothing.) |
| Built in | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> Apple (iOS, iPadOS, macOS) — In the OS; iOS 27+, iPadOS 27+, macOS 27+; Apple Intelligence device (iPhone 15 Pro or later, iPad or Mac with M1 or later) |
| Input | CGImage, CIImage, CVPixelBuffer or image URL as an Attachment plus a text prompt; the framework rescales the image |
| Formats | api |
| Licence | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — Use is bound by Apple's acceptable-use requirements for the Foundation Models framework. |
| Links | [docs](https://developer.apple.com/documentation/foundationmodels/analyzing-images-with-multimodal-prompting) · [web](https://developer.apple.com/documentation/foundationmodels/improving-the-safety-of-generative-model-output) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Works only on Apple Intelligence devices, after the system has downloaded the model, and depends on language, region and free storage; older iPhones and Intel Macs get nothing. Apple publishes no accuracy or per-image latency for image input; expect a language-model call per image, far slower than a classifier, so sample frames. The guardrails, which aim to block 'adult materials', may throw guardrailViolation or refusal instead of answering; permissiveContentTransformations does not apply to @Generable output, so log refusals as a signal. Apple's guardrails were not tuned for modest dress, and the model changes with each OS update, so retest your prompts after updates.

<a id="apple-sensitive-content-analysis"></a>

### Apple SensitiveContentAnalysis

Whole-image classifiers · Apple · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Apple's on-device nudity check, free to call from an iOS or macOS app. Choose it only as an optional extra signal on Apple devices.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | — |
| Built in | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> Apple (iOS, iPadOS, macOS) — In the OS; iOS 17+, macOS 14+; app entitlement and the user's Sensitive Content Warning setting |
| Formats | api |
| Licence | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — Built into iOS and macOS; no model file to ship. |
| Links | [docs](https://developer.apple.com/documentation/sensitivecontentanalysis) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Returns a verdict only when the user has turned on Sensitive Content Warning or Communication Safety. Yes/no for nudity only, so it says nothing about immodest but clothed scenes. Apple platforms only.

<a id="apple-vision-classify-image"></a>

### Apple Vision image classifier (ClassifyImageRequest)

Whole-image classifiers · Apple · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Vision's general scene classifier, built into every Apple device, with 1,303 labels. A few of them (swimsuit, sunbathing, bellydance, leotard, nightclub) mark frames that deserve a closer look, so it can act as a free context gate in front of a real immodesty model.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (Built into the OS) |
| Built in | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> Apple (iOS, iPadOS, macOS) — In the OS; iOS 13+, macOS 10.15+ |
| Input | any image or pixel buffer; returns a confidence for every label in the taxonomy |
| Formats | api |
| Licence | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — Part of iOS, iPadOS and macOS; nothing to download or redistribute. |
| Links | [docs](https://developer.apple.com/documentation/vision/classifyimagerequest) · [web](https://developer.apple.com/documentation/vision/classifying-images-for-categorization-and-search) |

**Reported results**

- labels 1,303; includes swimsuit, sunbathing, bellydance, leotard, dancing, nightclub, shower, bath, wedding_dress; no bikini, lingerie, cleavage or kiss label (supportedIdentifiers, revision 2 (iOS 27 SDK)) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/model-benchmark-plan.md)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: A context signal, not a verdict: there are no labels for nudity, underwear, lingerie or a kiss, and no locations, so it cannot say who or what to cover. Apple publishes no per-label accuracy. Scores for small people in a wide shot are unknown, and the taxonomy can change between revisions. It also has music, musical_instrument, guitar and concert labels, which can serve as a weak visual hint of music.

<a id="mlkit-genai-prompt-nsfw"></a>

### ML Kit GenAI Prompt API as a modesty check (Gemini Nano)

Vision-language safety models · Google · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The same on-device Gemini Nano Prompt API, used with your own modesty rubric (for example 'are shoulders, thighs or midriff uncovered?') and a JSON schema for the answer. The only free way on Android to ask for a custom definition of immodest rather than plain nudity.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (Gemini Nano is managed by Android AICore and shared by all apps.) |
| Built in | <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"> Android — In the OS; Android 8+ (API 26) on an AICore device with Gemini Nano (Pixel 9/10/11, Galaxy S25/S26, other recent flagships) |
| Input | Up to 10 images plus a text prompt; about 4,000 tokens of context in total |
| Formats | api |
| Licence | ML Kit GenAI terms / Proprietary (Gemini Nano, not downloadable) <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — ML Kit GenAI API Additional Terms: 18+ only, no apps likely used by under-18s; you may not try to bypass the built-in safety features. |
| Links | [docs](https://developers.google.com/ml-kit/genai/prompt/android) · [code](https://github.com/googlesamples/mlkit/tree/master/android/genai) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Beta, listed devices only, foreground only (BACKGROUND_USE_BLOCKED), and per-app quotas, so it fits spot checks on a few key frames, not every frame of a video. Gemini Nano's safety layer may refuse or block explicit images instead of labelling them, so treat a refusal or error as 'cover'. Answers vary across Gemini Nano versions. Terms forbid apps likely to be used by under-18s. No published accuracy.

<a id="mlkit-image-labeling"></a>

### ML Kit Image Labeling (base model)

Whole-image classifiers · Google · 2018 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A free general image tagger with 400+ labels. Its label list includes Swimwear, Skin, Shorts, Leggings, Bathing, Swimming, Pool, Beach and Muscle, so it can act as a cheap first gate that sends frames on to a real NSFW model.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0.2 MB (Unbundled Play-services variant (play-services-mlkit-image-labeling): about 200 KB in the app. The bundled variant (com.google.mlkit:image-labeling) adds about 5.7 MB.) |
| Built in | <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"> Android · <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> Apple (iOS, iPadOS, macOS) — Google Play services; Android 6+ (API 23) with Google Play services; iOS bundles the model |
| Input | Any image or video frame |
| Formats | api |
| Licence | ML Kit terms <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — Closed SDK under Google's terms. |
| Links | [docs](https://developers.google.com/ml-kit/vision/image-labeling) · [web](https://developers.google.com/ml-kit/vision/image-labeling/label-map) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Not an NSFW model: there is no Bikini, Underwear, Brassiere, Lingerie or Nudity label, and no Woman or Man label either (only Person, Baby, Bride, Selfie). Swimwear and Skin will fire on beach and sports scenes, so use it to raise suspicion, never to clear a frame. No published accuracy. On Android the unbundled model is fetched by Play services on first use; the bundled variant (5.7 MB) avoids that wait.

<a id="mobilenetv4-s-nsfw"></a>

### MobileNetV4-Conv-S NSFW (taufiqdp)

Whole-image classifiers · taufiqdp · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A modern MobileNetV4-Small backbone fine-tuned for NSFW, about 4x cheaper than the GantMan gate. Choose it as the first candidate to replace GantMan on phones, once its accuracy is measured.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 2.5M · 10 MB (fp32 ONNX in the repo) |
| Input | 224x224 |
| Formats | pytorch, safetensors, onnx |
| Licence | Apache-2.0 — Empty model card: training data and classes are undocumented upstream. Naqi's plan reports the same five classes as GantMan. |
| Links | [weights](https://huggingface.co/taufiqdp/mobilenetv4_conv_small.e2400_r224_in1k_nsfw_classifier) |

**Speed**

- Mac host CPU, ONNX Runtime INT8: 1.7 ms/frame · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/model-benchmark-plan.md)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No accuracy has been published, and the model card is empty. Naqi notes it should be re-exported at opset 17 or higher for per-channel INT8.

<a id="chrome-prompt-api-nsfw"></a>

### Chrome Prompt API as a modesty check (Gemini Nano)

Vision-language safety models · Google · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The built-in Gemini Nano in desktop Chrome, prompted with your own modesty rubric and a JSON schema (responseConstraint). A natural fit for a filtering extension: no model to bundle, and it can read frames straight from <video> elements on the page.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (Nothing to ship; Chrome downloads Gemini Nano once.) |
| Built in | <img src="../../site/icons/compass.svg" width="16" height="16" alt="Browser built-in" title="Browser built-in"> Browser built-in — In the browser; Desktop Chrome 148+ on Windows 10/11, macOS 13+, Linux or Chromebook Plus; GPU with >4 GB VRAM or 16 GB RAM and 4 cores; 22 GB free disk |
| Input | Text plus images, including the current frame of a <video> element |
| Formats | api |
| Licence | Browser API (W3C WebML CG draft) / Proprietary (Gemini Nano, not downloadable) <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — The model is downloaded by Chrome on first use and shared across sites. |
| Links | [docs](https://developer.chrome.com/docs/ai/prompt-api) · [demo](https://chrome.dev/web-ai-demos/canvas-image-prompt/) · [code](https://github.com/webmachinelearning/prompt-api) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Desktop Chrome only, with a high hardware bar and a multi-GB first download. Too slow for every frame: use it on sampled or already-flagged frames. The model's safety tuning may refuse explicit images rather than label them, so treat a refusal as 'cover'. No published accuracy on modesty or nudity.

<a id="lucid-nsfw-4class"></a>

### Lucid nsfw-4class

Whole-image classifiers · darshan12222 (Lucid extension) · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Marqo's tiny ViT re-trained into four classes (explicit, gore, neutral, suggestive) for a browser extension that blurs social-media thumbnails. Choose it to try a "suggestive" class in the browser.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 5.6M · 22.5 MB (fp32 ONNX) |
| Input | 384x384 |
| Formats | onnx |
| Licence | Apache-2.0 — Fine-tuned from Marqo nsfw-image-detection-384 on about 5.6k images. |
| Links | [weights](https://huggingface.co/darshan12222/lucid-nsfw-4class) · [code](https://github.com/darshanbajgain/lucid) |

**Reported results**

- macro F1 (held-out val) 0.825 (suggestive class 0.731) (author's held-out split) · [source](https://huggingface.co/darshan12222/lucid-nsfw-4class)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Very new and almost unused; trained on only a few thousand images, and the suggestive class is its weakest (F1 0.73).

<a id="nsfwjs"></a>

### NSFWJS

Whole-image classifiers · Infinite Red · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A maintained JavaScript library that runs GantMan's five-class models (including "sexy") in the browser with WebGPU, WebGL or WASM. Choose it for a web page or extension when you want a ready API instead of wiring up ONNX Runtime yourself.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> |
| Size | 3.5 MB (bundled MobileNetV2 (about 2.6 MB if self-hosted); MobileNetV2Mid and InceptionV3 are larger) |
| Input | 224x224 (MobileNetV2) or 299x299 (InceptionV3) |
| Formats | tfjs |
| Licence | MIT — Ships GantMan's models converted to TensorFlow.js. |
| Links | [code](https://github.com/infinitered/nsfwjs) · [demo](https://nsfwjs.com) |

**Reported results**

- accuracy (author's data) ~90 % (small), ~93 % (mid) (Infinite Red / GantMan test data) · [source](https://github.com/infinitered/nsfwjs)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Same model family and the same blind spots as gantman-mobilenetv2; React Native use needs tfjs-react-native.

<a id="segformer-b0-clothes"></a>

### SegFormer-B0 clothes (mattmdjaga)

Clothing / human parsing · mattmdjaga · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The small sibling of SegFormer-B2 clothes, with the same clothing and body-part labels and a 4.4 MB quantized ONNX for the browser. Choose it to try exposed-skin estimation on phones or in an extension.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 4.4 MB (Xenova quantized ONNX (fp16 7.9 MB, fp32 15.2 MB)) |
| Input | RGB image |
| Formats | pytorch, safetensors, onnx, transformers-js |
| Licence | Apache-2.0 / MIT (card) <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — The card says MIT, but it starts from NVIDIA's SegFormer (MiT-b0) weights, which carry a non-commercial licence; the B2 sibling is tagged accordingly. Fine-tuned on ATR. |
| Links | [weights](https://huggingface.co/mattmdjaga/segformer_b0_clothes) · [onnx](https://huggingface.co/Xenova/segformer_b0_clothes) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No published accuracy; expect coarser masks than B2. Licence is ambiguous because of the NVIDIA base weights.

<a id="owenelliott-image-safety-classifier"></a>

### OwenElliott image-safety-classifier (SwiftFormer xs/s/m/l)

Whole-image classifiers · Owen Elliott · 2026 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured

Small three-class classifier (SFW, NSFW, NSFL/gore) whose NSFW class explicitly includes "highly suggestive" images. Choose it on Apple devices, where the Core ML port uses the Neural Engine, or when you also want a gore signal.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 3.5M · 13.1 MB (xs ONNX with preprocessing built in; s 6.1M / 23.7 MB, m 12.1M / 46.3 MB, l 28.5M) |
| Input | 224x224, 0-255 pixels (normalisation baked into the ONNX) |
| Formats | pytorch, safetensors, onnx, coreml |
| Licence | MIT — Base SwiftFormer weights are Apache-2.0. Fine-tuned on a proprietary set of about 320k scraped web images. |
| Links | [weights](https://huggingface.co/OwenElliott/image-safety-classifier-xs) · [coreml](https://huggingface.co/InspiratioNULL/image-safety-classifier-s-CoreML) |

**Reported results**

- accuracy (self-reported, 3 classes) 97.76 % (xs) to 98.20 % (l) (author's own ~320k-image set) · [source](https://huggingface.co/OwenElliott/image-safety-classifier-s)

**Speed**

- Mac host CPU, ONNX Runtime (xs): 9.38 ms/frame (0.78x the speed of the GantMan gate) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/video-performance-plan-v2.md)

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Measured)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: On a CPU (Naqi's Mac host test) it was 22 % slower than the 2020 GantMan model: only 84 of 362 graph nodes run on XNNPACK. Its 0.7 ms figure is on the iPhone Neural Engine. Accuracy is on the author's data only.

<a id="bumble-private-detector"></a>

### Bumble Private Detector

Whole-image classifiers · Bumble · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

EfficientNet-v2 classifier that Bumble built to blur unsolicited lewd photos in chat. Choose it only as an extra baseline; it was not built for film or video scenes.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | RGB image |
| Formats | tensorflow |
| Licence | Apache-2.0 — Trained on Bumble's internal dataset of lewd images. |
| Links | [code](https://github.com/bumble-tech/private-detector) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Binary lewd/not-lewd, tuned for explicit selfies; accuracy is only in a whitepaper. TensorFlow SavedModel only, so phone and browser use need your own conversion.

<a id="erax-nsfw"></a>

### EraX-NSFW / EraX-Anti-NSFW (YOLO11 n/s/m)

Region detectors · EraX AI · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

YOLO11 detectors for explicit regions and a whole-scene "make_love" class, with a mode that masks the entire image. Choose it only as an explicit-content backstop; it has no labels for immodest clothing.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 5.5 MB (YOLO11n .pt (s 19.2 MB, m 40.5 MB); V1.0 and Anti-NSFW V1.1 have the same sizes) |
| Input | 640x640 |
| Formats | pytorch |
| Licence | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — The card says Apache-2.0, but these are Ultralytics YOLO11 fine-tunes, which Ultralytics treats as AGPL. Trained on 40k private images collected from the internet. |
| Links | [weights](https://huggingface.co/erax-ai/EraX-Anti-NSFW-V1.1) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Explicit-only classes. Metrics are not published ("coming soon"). Shipped as Ultralytics .pt only, and the licence is effectively AGPL.

<a id="face-parsing-bisenet"></a>

### face-parsing.PyTorch (BiSeNet, CelebAMask-HQ)

Clothing / human parsing · zllrunning · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Face parser with 19 labels including hair, neck, hat and cloth. Choose it to test a hijab-style check on face crops: is hair or neck visible around the face?

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | 512x512 face crop |
| Formats | pytorch |
| Licence | MIT / unclear <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — Trained on CelebAMask-HQ, whose terms are non-commercial research (unverified). |
| Links | [code](https://github.com/zllrunning/face-parsing.PyTorch) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Trained on celebrity faces, with few or no head coverings, so a hijab may be mislabelled as hair or hat. Weight terms are unclear. Face crops only.

<a id="falconsai-nsfw-vit"></a>

### Falconsai nsfw_image_detection (ViT-B/16)

Whole-image classifiers · Falconsai · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The most downloaded NSFW classifier on Hugging Face: a binary normal/nsfw ViT. Worth testing as a familiar baseline, but not a good choice for a modesty filter because it lets most mild content through.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 86M · 87 MB (INT8 ONNX; fp32 is 343 MB and q4f16 about 50 MB) |
| Input | 224x224 |
| Formats | pytorch, safetensors, onnx, transformers-js |
| Licence | Apache-2.0 — Trained on about 80k images from an undisclosed proprietary set. |
| Links | [weights](https://huggingface.co/Falconsai/nsfw_image_detection) · [onnx](https://huggingface.co/onnx-community/nsfw_image_detection-ONNX) |

**Reported results**

- accuracy 59.0 % (UnsafeBench, independent; via Naqi) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/video-performance-plan-v2.md)
- recall, sexual images 40.7 % (UnsafeBench-Sexual; via Naqi) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/model-benchmark-plan.md)
- accuracy on "low" severity NSFW 31.3 % (Freepik's benchmark) · [source](https://huggingface.co/Freepik/nsfw_image_detector)
- eval accuracy (self-reported) 98.0 % (author's own set) · [source](https://huggingface.co/Falconsai/nsfw_image_detection)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Independent tests put it far below its self-reported 98 %. Naqi dropped it from its candidate list because of its 40.7 % recall on UnsafeBench-Sexual. Misses suggestive and swimwear content almost entirely.

<a id="gantman-inceptionv3"></a>

### GantMan nsfw_model InceptionV3

Whole-image classifiers · GantMan (Gant Laborde) · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The larger sibling of the GantMan MobileNetV2 model, with the same five classes including "sexy". Choose it only for offline use where a few points of accuracy matter more than speed.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | 299x299 RGB |
| Formats | keras, tensorflow, tfjs |
| Licence | MIT — Same LICENSE.md as the MobileNetV2 model (MIT with a third-party preamble; GitHub shows NOASSERTION). |
| Links | [code](https://github.com/GantMan/nsfw_model) |

**Reported results**

- accuracy (author's own data) 93 % (GantMan test data) · [source](https://github.com/GantMan/nsfw_model)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Several times the compute of the MobileNetV2 version for a small reported gain, measured only on the author's data.

<a id="marqo-nsfw-384"></a>

### Marqo nsfw-image-detection-384 (ViT-Tiny)

Whole-image classifiers · Marqo · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A binary NSFW classifier on a tiny ViT, about 20x smaller than the ViT-Base models with a similar self-reported score. Choose it as a light second-stage check on frames a faster gate flags.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 5.6M · 22.4 MB (fp32 safetensors; Naqi's Apple plan cites an fp16 Core ML port of about 11 MB) |
| Input | 384x384 |
| Formats | pytorch, safetensors, onnx, coreml |
| Licence | Apache-2.0 — Trained on a proprietary set of 220k images. |
| Links | [weights](https://huggingface.co/Marqo/nsfw-image-detection-384) · [onnx](https://huggingface.co/KanariKanaru/nsfw-image-detection-384-onnx) |

**Reported results**

- accuracy (self-reported) 98.56 % (Marqo's own 20k test set) · [source](https://huggingface.co/Marqo/nsfw-image-detection-384)

**Speed**

- Mac host CPU, ONNX Runtime INT8: 84 ms/frame · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/model-benchmark-plan.md)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: At 384 px it needs about 3.2 GMACs, 5.5x the shipped GantMan gate, so Naqi kept it as a second stage only. Binary output; accuracy is on Marqo's own data.

<a id="nudenet-v2"></a>

### NudeNet v2 classifier and detector (legacy)

Region detectors · notAI-tech · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The older NudeNet safe/unsafe classifier and part detector. Superseded by v3; listed only for completeness.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 83 MB (classifier ONNX/TFLite; the v2 detector checkpoints are about 146 MB) |
| Formats | tflite, onnx, tensorflow |
| Licence | AGPL-3.0 / unclear <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — The repository is AGPL-3.0 today; the 2019 release assets carry no separate licence. Same NudeNet dataset concern as v3. |
| Links | [code](https://github.com/notAI-tech/NudeNet) · [weights](https://github.com/notAI-tech/NudeNet/releases/tag/v0) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Larger and older than v3 with fewer useful labels, plus the same licence and training-data questions.

<a id="opennsfw2"></a>

### OpenNSFW2

Whole-image classifiers · bhky · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A maintained Keras 3 port of Yahoo open_nsfw with a helper that scores video frames. Choose it as an easy Python baseline for offline video scans, not as the main modesty filter.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | 224x224 |
| Formats | keras, tensorflow, pytorch, jax |
| Licence | MIT / BSD-2-Clause — Weights are a port of Yahoo open_nsfw (BSD-2-Clause). |
| Links | [code](https://github.com/bhky/opennsfw2) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Inherits open_nsfw's binary, porn-only taxonomy, so it misses most immodest but non-explicit content.

<a id="viddexa-nsfw-detection-2"></a>

### viddexa nsfw-detection-2 (nano / mini)

Whole-image classifiers · viddexa (Bozgan, Kırman, Akyön) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

EfficientNet classifiers with the same five classes as GantMan (normal, drawing, hentai, porn, sexy) and a published per-class score for "sexy". Choose nano as a phone-sized GantMan replacement candidate, mini where you can afford 70 MB.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 4M · 16.3 MB (nano (EfficientNet-B0) safetensors; mini is 17M params / 70.8 MB) |
| Input | 224x224 |
| Formats | pytorch, safetensors |
| Licence | Apache-2.0 — Evaluated on LSPD, a research dataset; Naqi rates the training data as needing review. |
| Links | [weights](https://huggingface.co/viddexa/nsfw-detection-2-nano) · [code](https://github.com/viddexa/moderators) |

**Reported results**

- F1 macro, 5 classes (nano) 93.0 % (sexy class 85.2 %) (LSPD test) · [source](https://huggingface.co/viddexa/nsfw-detection-2-nano)
- F1 macro (mini) 96.1 % (sexy class 90.9 %) (LSPD test) · [source](https://huggingface.co/viddexa/nsfw-detection-2-nano)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Scores are self-reported on LSPD. No ONNX or TFLite export is published, so you must convert it yourself. The card is inconsistent: one section says suggestive content is labelled safe, while the "sexy" class covers it.

<a id="windows-image-description"></a>

### Windows AI Image Description (ImageDescriptionGenerator)

Vision-language safety models · Microsoft · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The on-device captioner of Copilot+ PCs, open to Windows apps. Set the image filter (RacyContentLevel, AdultContentLevel) to a low level and an ImageBlockedByContentModeration status becomes a free racy-image flag; the caption text ('a woman in a swimsuit…') is a further hint for gender and dress.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (Built into the OS on Copilot+ PCs (Florence image encoder feeding Phi Silica)) |
| Built in | <img src="../../site/icons/windows.svg" width="16" height="16" alt="Windows" title="Windows"> Windows — In the OS; Windows 11 Copilot+ PC (NPU); Windows App SDK 1.7+; packaged app with the systemAIModels capability |
| Input | ImageBuffer; description kind Brief, Detailed, Diagram or Accessible; optional ContentFilterOptions |
| Formats | api |
| Licence | Windows App SDK / Windows OS component <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — The model is a Windows component on Copilot+ PCs; the app ships only the Windows App SDK. |
| Links | [docs](https://learn.microsoft.com/en-us/windows/ai/apis/image-description) · [web](https://learn.microsoft.com/en-us/windows/ai/apis/content-moderation) |

**Speed**

- Copilot+ PC NPU (Microsoft, 2025): about 4 s for a short description, about 7 s for a long one · [source](https://blogs.windows.com/windowsexperience/2025/04/25/enabling-multimodal-functionality-for-phi-silica/)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Copilot+ PCs with an NPU only, not available in China, and the app must be MSIX-packaged with the systemAIModels capability. You cannot ask your own question: only four fixed description kinds, tuned for English. Seconds per image, so sample frames. Microsoft does not define what its racy filter covers, and it was not built around modest-dress standards; captions can also be wrong, and Microsoft advises against using them where accuracy is critical. Phi Silica, the language model behind the captions, is being replaced by Aion Instruct from January 2027, so outputs may shift.

<a id="yahoo-open-nsfw"></a>

### Yahoo open_nsfw

Whole-image classifiers · Yahoo · 2016 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The 2016 reference NSFW scorer: one probability for pornographic content. Useful as a historical baseline; prefer OpenNSFW2 if you want this model in a modern runtime.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 23.8 MB (Caffe model (ResNet-50 thin)) |
| Input | 224x224 |
| Formats | caffe |
| Licence | BSD-2-Clause |
| Links | [code](https://github.com/yahoo/open_nsfw) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Binary and calibrated for pornography only: swimwear, lingerie and other immodest but non-explicit scenes score low. The repository is archived and the model ships only as Caffe.

<a id="pakaho-yolo26s-nsfw"></a>

### YOLO26s NSFW body-region detector (Pakaho-q1)

Region detectors · Pakaho-q1 · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A 2026 YOLO26s detector with NudeNet's 18 exposed/covered body-region labels plus HAND. Choose it as the region-detector candidate to compare against NudeNet.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 9.47M · 38.2 MB (v2 ONNX (the v2 .pt is 20.3 MB)) |
| Input | 640x640 (768/960 for small regions) |
| Formats | pytorch, onnx |
| Licence | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — Ultralytics YOLO26 fine-tune. Pre-trained on 84k auto-labelled images, then fine-tuned on 3.3k human-checked images; image sources are not documented. Uses NudeNet's label scheme as a reference. |
| Links | [weights](https://huggingface.co/Pakaho-q1/yolo26-nsfw-labels) |

**Reported results**

- mAP@50 (19 classes) 0.899 (BELLY_EXPOSED AP50 0.99, ARMPITS_EXPOSED 0.95) (author's 411-image held-out test set) · [source](https://huggingface.co/Pakaho-q1/yolo26-nsfw-labels)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: AGPL, and the card does not say how its 84k pre-training images were labelled. Scores come from a small test set of the author's; male-region classes are weak in v2. Naqi lists it among owner-gated region detectors that were never tested.

<a id="nudenet-v3-640m"></a>

### NudeNet v3 detector (640m)

Region detectors · notAI-tech · 2024 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured

The larger NudeNet v3 detector with the same 18 exposed/covered labels; it finds small regions in wide shots that 320n misses. Choose it for offline scans on a GPU or Apple silicon, subject to the same licence and data concerns.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 103.5 MB (ONNX; the .pt is 52 MB) |
| Input | 640x640, letterboxed |
| Formats | onnx, pytorch, coreml |
| Licence | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — Ultralytics YOLOv8m fine-tune (AGPL). Same training-data concern as nudenet-v3: Naqi's benchmark plan cites C3P's 2025-10-22 report of about 680 known or suspected child sexual abuse images in the NudeNet dataset. |
| Links | [code](https://github.com/notAI-tech/NudeNet) · [weights](https://github.com/notAI-tech/NudeNet/releases/tag/v3.4-weights) |

**Reported results**

- BELLY_EXPOSED detections 9 (320n: 0) (Naqi 53 s test Short with an exposed-abdomen shot, threshold 0.2) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)

**Speed**

- M3 Mac, Core ML (all compute units): 7.1 ms/frame median · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)
- M3 Mac, ONNX Runtime CPU 1 thread: 827 ms/frame median · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)

**Used in**: [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Measured)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Very slow on a plain CPU (about 0.8 s per frame on one M3 core); fine with Core ML or CUDA. Not shipped anywhere by Naqi.

<a id="adamcodd-vit-nsfw"></a>

### AdamCodd vit-base-nsfw-detector

Whole-image classifiers · AdamCodd · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A binary ViT that its author describes as restrictive by design: cleavage or a lot of exposed skin counts as NSFW. That bias is close to what a modesty filter wants, so choose it for offline scans or as a second opinion on frames a small gate is unsure about.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 86M · 88.5 MB (INT8 ONNX in the repo; fp32 344 MB, fp16 172 MB, q4f16 50 MB) |
| Input | 384x384 |
| Formats | pytorch, safetensors, onnx, transformers-js |
| Licence | Apache-2.0 |
| Links | [weights](https://huggingface.co/AdamCodd/vit-base-nsfw-detector) |

**Reported results**

- accuracy 69.0 % (UnsafeBench, independent; via Naqi) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/video-performance-plan-v2.md)
- accuracy on "low" severity NSFW 89.7 % (Freepik's benchmark) · [source](https://huggingface.co/Freepik/nsfw_image_detector)
- accuracy (self-reported) 96.5 % (AI-generated images 86 %) (author's eval set) · [source](https://huggingface.co/AdamCodd/vit-base-nsfw-detector)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: ViT-Base at 384 px is heavy for live video on phones and CPUs. One output only, so you cannot separate explicit from mildly immodest scenes; expect more false covers on sport and beach footage.

<a id="freepik-nsfw-eva02"></a>

### Freepik nsfw_image_detector (EVA02-B)

Whole-image classifiers · Freepik · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Four severity levels (neutral, low, medium, high) instead of a yes/no answer, and by far the best reported score on mild content. Choose it on a GPU for offline scans, for strictness settings a user can pick, and as a teacher to train a small phone model.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 86M · 172.7 MB (safetensors; community ONNX port exists) |
| Input | 448x448 |
| Formats | pytorch, safetensors, onnx |
| Licence | MIT — Trained on 100k synthetically labelled images. |
| Links | [weights](https://huggingface.co/Freepik/nsfw_image_detector) · [onnx](https://huggingface.co/sitatech/freepik_nsfw_detector_onnx) |

**Reported results**

- accuracy on "low" severity NSFW 98.3 % (Falconsai 31.3 %, AdamCodd 89.7 %) (Freepik's benchmark) · [source](https://huggingface.co/Freepik/nsfw_image_detector)
- F1 (independent) 81.1 (independent results (KidsNanny, UnsafeBench); best open model per Naqi) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/model-benchmark-plan.md)

**Speed**

- RTX 3090, BF16: 10 ms/image (tensor input), 28 ms (from PIL) · [source](https://huggingface.co/Freepik/nsfw_image_detector)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: EVA02-Base at 448 px is too heavy for live phone use. Its "low" level is Freepik's definition of mild NSFW, not a modesty standard; check where swimwear and tight clothing land before relying on it.

<a id="giacomoarienti-nsfw-classifier"></a>

### giacomoarienti nsfw-classifier (ViT-B/16)

Whole-image classifiers · giacomoarienti · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A popular ViT-B/16 classifier covering porn, hentai and sexy images. Listed because it is widely downloaded; pick a permissive model instead.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 86M · 343 MB (fp32 safetensors) |
| Input | 224x224 |
| Formats | pytorch, safetensors, onnx, transformers-js |
| Licence | CC-BY-NC-ND-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — Trained on deepghs/nsfw_detect. |
| Links | [weights](https://huggingface.co/giacomoarienti/nsfw-classifier) · [onnx](https://huggingface.co/onnx-community/nsfw-classifier-ONNX) |

**Reported results**

- accuracy (self-reported) 92.0 % (author's eval split) · [source](https://huggingface.co/giacomoarienti/nsfw-classifier)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: CC BY-NC-ND: no commercial use and no modified versions, so you cannot fine-tune and share it. Naqi lists it as licence-blocked.

<a id="laion-clip-nsfw"></a>

### LAION CLIP-based NSFW Detector

Whole-image classifiers · LAION (Christoph Schuhmann) · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A tiny head that turns a CLIP image embedding into an NSFW score. Choose it when your pipeline already computes CLIP embeddings, for example for zero-shot gender or scene labels, so the NSFW check is almost free.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 1.1 MB (Autokeras head for CLIP ViT-L/14 embeddings (B/32 head 0.2 MB, H/14 head 22 MB). The CLIP image encoder itself is hundreds of MB.) |
| Input | CLIP image embedding (768-d for ViT-L/14, 512-d for B/32) |
| Formats | keras, pytorch |
| Licence | MIT — license.md is MIT (GitHub shows NOASSERTION). The head was trained on CLIP embeddings of LAION web images; Naqi's test-set plan deliberately excludes LAION originals. |
| Links | [code](https://github.com/LAION-AI/CLIP-based-NSFW-Detector) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No published accuracy, binary output, built for filtering web-scale datasets rather than video. Running CLIP ViT-L/14 only for this is expensive.

<a id="llavaguard-0-5b"></a>

### LlavaGuard v1.2 0.5B-OV

Vision-language safety models · TU Darmstadt AIML · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A small vision-language safety judge that rates an image against an editable policy with categories such as O3 Sexual Content and O4 Nudity Content, and explains its rating. Choose it to experiment with a written modesty policy on a desktop GPU.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 500M · 1787 MB (safetensors) |
| Input | image + safety policy prompt |
| Formats | pytorch, safetensors |
| Licence | unclear <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — No explicit licence on the card; it says the model is mainly meant for research. Base is LLaVA-OneVision (Qwen2). |
| Links | [weights](https://huggingface.co/AIML-TUDA/LlavaGuard-v1.2-0.5B-OV) · [paper](https://arxiv.org/abs/2406.05113) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No numbers on the card, unclear licence, and a 0.5B model can follow a long custom policy poorly. Far too slow for every frame.

<a id="schp"></a>

### SCHP (Self-Correction Human Parsing)

Clothing / human parsing · Peike Li et al. (GoGoDuck912) · 2020 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A strong academic human parser (ResNet-101) with three label sets, including LIP's 20 classes with arms, legs, face and clothing items. Choose it offline to label data or check a smaller parser.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | RGB image (473x473 for LIP) |
| Formats | pytorch |
| Licence | MIT / unclear <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — Weights are trained on LIP, ATR and Pascal-Person-Part, whose terms are research-oriented (not verified here). |
| Links | [code](https://github.com/GoGoDuck912/Self-Correction-Human-Parsing) · [paper](https://arxiv.org/abs/1910.09777) |

**Reported results**

- mIoU 59.36 (LIP val) · [source](https://github.com/GoGoDuck912/Self-Correction-Human-Parsing)
- mIoU 82.29 (ATR) · [source](https://github.com/GoGoDuck912/Self-Correction-Human-Parsing)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Heavy and PyTorch-only, with unclear weight terms. Old (2019–2020) and tuned to academic benchmarks.

<a id="segformer-b2-clothes"></a>

### SegFormer-B2 clothes (mattmdjaga)

Clothing / human parsing · mattmdjaga · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Per-pixel human parsing with 18 labels: clothing (upper clothes, skirt, pants, dress, scarf, hat) and bare body parts (face, left/right arm, left/right leg). Choose it as a building block for an "exposed skin" score on a person crop.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 110 MB (fp32 ONNX in the repo) |
| Input | RGB image, any size (512 px works well) |
| Formats | pytorch, safetensors, onnx, transformers-js |
| Licence | Apache-2.0 / NVIDIA SegFormer licence (non-commercial) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — The card's licence is "other": SegFormer weights fall under NVIDIA's non-commercial licence. Fine-tuned on the ATR human-parsing dataset. |
| Links | [weights](https://huggingface.co/mattmdjaga/segformer_b2_clothes) · [code](https://github.com/mattmdjaga/segformer_b2_clothes) |

**Reported results**

- mIoU 0.69 (mean accuracy 0.80) (ATR eval split) · [source](https://huggingface.co/mattmdjaga/segformer_b2_clothes)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Non-commercial weights. Trained on fashion-style single-person images, so crowds, small people and unusual poses will suffer. It labels limbs, not whether they are covered by sleeves, so the modesty rule is up to you.

<a id="siglip2-explicit-content"></a>

### siglip2-x256-explicit-content

Whole-image classifiers · prithivMLmods · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

SigLIP2 fine-tuned into five classes, one of them "Enticing or Sensual", which is the closest label to immodest-but-not-explicit content. Choose it for offline GPU scans or as a labelling teacher.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 93M · 372 MB (fp32 safetensors (SigLIP2 B/16-256)) |
| Input | 256x256 |
| Formats | pytorch, safetensors |
| Licence | Apache-2.0 — Training data is not documented on the card. |
| Links | [weights](https://huggingface.co/prithivMLmods/siglip2-x256-explicit-content) |

**Reported results**

- F1, "Enticing or Sensual" class 0.928 (accuracy 91.4 % over 5 classes) (author's 26k-image test split) · [source](https://huggingface.co/prithivMLmods/siglip2-x256-explicit-content)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: 372 MB fp32 with no ONNX export on the card. Scores are the author's own; the label boundaries are not defined in detail.

<a id="tostai-nsfw-large"></a>

### TostAI nsfw-image-detection-large (FocalNet)

Whole-image classifiers · TostAI · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

FocalNet-base classifier with three levels (safe, questionable, unsafe). The middle level is interesting for modesty filtering, but the licence makes it a reference only.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 348.6 MB (FocalNet-base safetensors) |
| Formats | pytorch, safetensors |
| Licence | CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> |
| Links | [weights](https://huggingface.co/TostAI/nsfw-image-detection-large) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: CC BY-NC-SA, no published accuracy. Naqi lists it as licence-blocked.

<a id="llavaguard-7b"></a>

### LlavaGuard v1.2 7B-OV

Vision-language safety models · TU Darmstadt AIML · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The 7B LlavaGuard judge with the same editable policy and explanations as the 0.5B model, and better instruction following. Choose it on a server as an offline labeller or teacher for a modesty dataset.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 7000M · 16000 MB (bf16 safetensors (four shards)) |
| Input | image + safety policy prompt |
| Formats | pytorch, safetensors |
| Licence | unclear <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — No explicit licence on the card; it says the model is mainly meant for research. 13B and 34B v1.1 versions also exist. |
| Links | [weights](https://huggingface.co/AIML-TUDA/LlavaGuard-v1.2-7B-OV-hf) · [paper](https://arxiv.org/abs/2406.05113) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No published numbers and an unclear licence. Needs a large GPU.

<a id="sapiens2-seg"></a>

### Sapiens2 body-part segmentation (0.4B–5B)

Clothing / human parsing · Meta · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Meta's human-centric model with 29 per-pixel classes that separate clothing (apparel, upper and lower clothing) from visible body parts (torso, upper and lower arms and legs, face and neck, hands, feet). Choose it on a server as the most detailed way to measure how much of a person is uncovered, or to label training data.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 398M · 1626 MB (0.4B backbone, safetensors; 0.8B, 1B and 5B versions exist) |
| Input | 1024x768 |
| Formats | pytorch, safetensors |
| Licence | Sapiens2 License <img src="../../site/icons/file-text.svg" width="16" height="16" alt="Custom terms" title="Custom terms"> — Custom Meta licence: royalty-free use and redistribution, with a list of banned uses (for example surveillance); read it before shipping. |
| Links | [weights](https://huggingface.co/facebook/sapiens2-seg-0.4b) · [code](https://github.com/facebookresearch/sapiens2) · [paper](https://arxiv.org/abs/2604.21681) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Very heavy (1.26 TFLOPs for the 0.4B backbone at 1024x768). Too slow for live use, and the licence restricts some uses.

<a id="shieldgemma-2"></a>

### ShieldGemma 2 (4B)

Vision-language safety models · Google · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Google's image safety judge built on Gemma 3 4B, answering yes/no against a written policy (sexually explicit, dangerous, violence). Choose it on a server to double-check keyframes or flagged spans, and try a custom policy that describes immodest dress.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 4000M · 8600 MB (bf16 safetensors (two shards)) |
| Input | image + policy text |
| Formats | pytorch, safetensors |
| Licence | Gemma Terms of Use <img src="../../site/icons/file-text.svg" width="16" height="16" alt="Custom terms" title="Custom terms"> — Custom Gemma terms with a prohibited-use policy; commercial use is allowed. Gated download. |
| Links | [weights](https://huggingface.co/google/shieldgemma-2-4b-it) |

**Reported results**

- optimal F1, sexually explicit 88.6 (Gemma 3 4B: 82.5) (Google's internal benchmark) · [source](https://huggingface.co/google/shieldgemma-2-4b-it)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Far slower per image than a classifier, even on a GPU, so use it on a few frames, not every frame. Its built-in policy is about explicit content; whether a custom modesty policy works is untested.

<a id="visionguardrail-4b"></a>

### VisionGuardrail 4B / 9B

Vision-language safety models · prithivMLmods · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A Qwen3.5-based safe/unsafe image judge with an Apache licence and GGUF builds. Naqi's Apple plan notes that its strict prompt already flags cleavage, swimwear and lingerie, so choose it as an offline labeller for modesty data.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 4000M · 9079 MB (bf16 safetensors; GGUF quantizations exist for 4B and 9B) |
| Input | image + prompt |
| Formats | pytorch, safetensors, ggml |
| Licence | Apache-2.0 — Fine-tuned from Qwen3.5-4B on the ImageShield-Guardrail-Pro dataset. Marked experimental and for research and content-safety use. |
| Links | [weights](https://huggingface.co/prithivMLmods/VisionGuardrail-4B) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Experimental release with no published accuracy. Slow per image; use it on sampled frames or to build a training set, not live.
<!-- END GENERATED: details -->
