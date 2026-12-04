<p align="center"><b>English</b> · <a href="README.ar.md">العربية</a></p>

# <img src="../../site/icons/users.svg" width="28" height="28" alt="Gender recognition (image)" title="Gender recognition (image)"> Gender recognition (image)

> Decide whether a detected person is a woman or a man, from the face, the body, or both.

[← All categories](../../README.md) · [How to choose](../../docs/choosing.md) · [Device tiers](../../docs/device-tiers.md)

## What it is for

Many Muslims want to watch a lecture, the news or a family video without seeing women who are not their mahram, and
some women prefer the same for men. Covering everyone works (see
[person segmentation](../05-person-segmentation/README.md)), but it often leaves little worth watching. A gender model
lets a filter cover **only women, or only men**: for each person a detector finds, it guesses from appearance whether
that person looks like a woman or a man, and the filter acts on the guess.

The two possible errors do not cost the same. In "cover women" mode, a woman labelled as a man is shown, and the
filter has failed at its one job. A man labelled as a woman is covered, which only costs some picture. So "good" here
does **not** mean high accuracy. It means:

- **few women shown as men** (or men shown as women in "cover men" mode), measured per person and per track, not per
  crop;
- at a **price in wrongly covered people** the viewer can live with;
- and an honest **"unknown"** answer that the filter turns into a cover.

A model that is 95 % accurate but sends most of its errors the costly way is worse than a 90 % model that says
"unknown" when unsure. Where we have them, the tables put directional numbers ("women shown as men", "women exposed")
first.

The label is only a guess about appearance, used to decide what to cover. It says nothing about who a person is, and
this repo does not support using these models to label or sort people.

Apple Vision, Google ML Kit and MediaPipe return **no gender output** at all; they only find faces and bodies. Azure
retired its gender attribute in 2023. Among the big cloud APIs only AWS Rekognition still returns one, and it needs the
media to be uploaded. Everything else here runs on your own device.

## Where it sits in a pipeline

```mermaid
flowchart LR
  A[Decoded frame] --> B[Person detector<br/>+ face detector]
  B --> C[Tracker<br/>one ID per person]
  C --> D[Crops per track<br/>body always, face if ≥ 80 px]
  D --> E[Body or face+body model]
  D --> F[Face model]
  E --> G[Track vote<br/>several samples]
  F --> G
  G -->|woman / man| H{Mode}
  G -->|unknown| I[Cover]
  H -->|matches the covered sex| I
  H -->|other sex, confidently| J[Leave visible]
```

- **Before:** a person detector (see [person segmentation](../05-person-segmentation/README.md)) and usually a face
  detector (see [face detection](../04-face-detection/README.md)) find everyone, and a
  [tracker](../06-tracking/README.md) gives each person an ID that lasts across frames. The gender model never decides
  *whether* someone is in the frame, only which kind of cover a found person gets.
- **The vote:** classify several crops of the same track and decide once per track, not per frame. Naqi lets each face
  track cast up to 5 votes and ignores votes below 60 % confidence; its body mode and Apple app also need 2 agreeing
  votes before they call a track a woman or a man. Mubah's strict rule spares a person only if every sampled crop was confidently male. A single frame should
  never be enough to uncover someone.
- **The default:** a person with no decision (no usable face, too small, a tie, low confidence) is covered. Mubah covers
  body crops under 100 px without asking the model at all.
- **After:** the cover is drawn on the person's box or mask, padded and held for a short time so it does not flicker.
  A separate [immodest-scene gate](../07-nsfw/README.md) can still cover whole frames regardless of gender.

## Quick picks

Our current recommendation for each device. "Candidate" picks are educated guesses until we benchmark them.

<!-- BEGIN GENERATED: picks -->
| Device | Recommended |
|---|---|
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> Phone | [InsightFace genderage (buffalo_l)](#insightface-genderage), [PaddleClas PULC person_attribute (PP-LCNet)](#pulc-person-attribute) |
| <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> Browser | [Sitr MobileNetV3-Large 128 (distilled face gender)](#sitr-mnv3l-128) |
| <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> Desktop CPU | [PaddleClas PULC person_attribute (PP-LCNet)](#pulc-person-attribute), [Sitr MobileNetV3-Large 128 (distilled face gender)](#sitr-mnv3l-128) |
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> GPU / Apple silicon | [FairFace gender ViT-B/16 (dima806)](#fairface-vit-dima806), [SigLIP2 zero-shot on body crops (base-patch16-256)](#siglip2-zero-shot) |
| <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> Server GPU | [MiVOLO v2 (face + body)](#mivolo-v2), [SigLIP2 zero-shot on body crops (base-patch16-256)](#siglip2-zero-shot) |
<!-- END GENERATED: picks -->

## By the lightest device each model runs well on

<!-- BEGIN GENERATED: by-tier -->
- <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> **Phone**: [InsightFace genderage (buffalo_l)](#insightface-genderage), [Sitr MobileNetV3-Large 128 (distilled face gender)](#sitr-mnv3l-128), [Apple Foundation Models image input (gender question)](#apple-foundation-models-gender) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)">, [face-gender-lcnet-050 (kunkunlin1221)](#face-gender-lcnet-050), [ML Kit GenAI Image Description API](#mlkit-genai-image-description) <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android">, [ML Kit GenAI Prompt API (Gemini Nano on AICore)](#mlkit-genai-prompt) <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android">, [PaddleClas PULC person_attribute (PP-LCNet)](#pulc-person-attribute), [YOLO-Wholebody34 male/female classes (PINTO)](#yolo-wholebody34-gender), [crangana/trained-gender (ResNet-50, FairFace)](#crangana-trained-gender), [MobileCLIP / MobileCLIP2 zero-shot (S0)](#mobileclip-zero-shot), [OpenVINO age-gender-recognition-retail-0013](#openvino-age-gender-retail-0013), [Sitr EdgeNeXt-XXS 160 (distilled face gender)](#sitr-edgenext-xxs-160), [Sitr MobileNetV3-Small 128 (distilled face gender)](#sitr-mnv3s-128), [SSR-Net gender](#ssr-net-gender)
- <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> **Browser**: [Chrome Prompt API with image input (Gemini Nano)](#chrome-prompt-api) <img src="../../site/icons/compass.svg" width="16" height="16" alt="Browser built-in" title="Browser built-in">, [face-api.js age_gender_model](#face-api-js-age-gender), [Human (vladmandic) face description models](#human-js-gender)
- <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> **Desktop CPU**: [Levi & Hassner gender_net (Caffe, Adience)](#levi-hassner-gender-net), [LFM2-VL 450M / 1.6B](#lfm2-vl-450m), [OpenVINO person-attributes-recognition-crossroad-0238](#openvino-person-attributes-0238), [SmolVLM 256M / 500M](#smolvlm-256m), [FairFace ResNet-34 (official)](#fairface-resnet34)
- <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> **GPU / Apple silicon**: [FairFace gender ViT-B/16 (dima806)](#fairface-vit-dima806), [SigLIP2 zero-shot on body crops (base-patch16-256)](#siglip2-zero-shot), [Awiros person-attribute-recognition (ConvNeXt V2 Tiny)](#awiros-person-attribute), [CLIP / OpenCLIP zero-shot (ViT-B/32, ViT-L/14)](#openclip-zero-shot), [dima806/man_woman_face_image_detection (ViT-B/16)](#dima806-man-woman-face), [FastVLM 0.5B / 1.5B (Apple)](#fastvlm-0-5b), [Florence-2 (base / large)](#florence-2), [Gemma 4 E2B / E4B](#gemma-4-e2b), [inaFaceAnalyzer (ResNet-50 age + gender)](#inafaceanalyzer), [InternVL3.5-1B](#internvl3-5-1b), [Meta Perception Encoder (PE-Core) + linear probe](#pe-core-linear-probe), [MiVOLO v1 (mivolo_d1, 224)](#mivolo-v1), [Moondream 2](#moondream2), [NTQAI pedestrian_gender_recognition (BEiT-base)](#ntqai-pedestrian-gender), [PaliGemma 2 3B](#paligemma2-3b), [Qwen2.5-VL-3B](#qwen2-5-vl-3b), [Qwen3-VL-2B / 4B](#qwen3-vl-2b), [Qwen3.5-0.8B (multimodal)](#qwen3-5-0-8b), [Rethinking of PAR (strong baselines)](#rethinking-par), [syntheticbot/clip-face-attribute-classifier (CLIP ViT-L/14)](#syntheticbot-clip-face-attribute), [abhilash88/age-gender-prediction (ViT, UTKFace)](#abhilash88-age-gender), [DeepFace gender (VGG-Face)](#deepface-gender), [prithivMLmods Gender-Classifier-Mini (SigLIP2 fine-tune)](#prithivmlmods-gender-classifier-mini), [rizvandwiki/gender-classification (ViT, HuggingPics)](#rizvandwiki-gender-classification), [Sitr Create ML scene print + logistic regression](#sitr-createml-gender)
- <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> **Server GPU**: [AWS Rekognition DetectFaces (Gender)](#aws-rekognition-gender), [FaceScanPaliGemma_Gender (NYU Abu Dhabi)](#facescan-paligemma-gender), [LLaVA-NeXT-34B (reference VLM)](#llava-next-34b), [OpenPAR toolkit (PromptPAR, SequencePAR, LLM-PAR…)](#openpar), [MiVOLO v2 (face + body)](#mivolo-v2)
<!-- END GENERATED: by-tier -->

## Comparison

<!-- BEGIN GENERATED: table -->
| Model | Type | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> | <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> | <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> | <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> | <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> | Size | Headline result | Licence | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| [InsightFace genderage (buffalo_l)](#insightface-genderage) | From a face crop | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 0.33M · 1.3 MB | female-track accuracy / women exposed (Women mode) 94.8 % (55/58) / 4.5 % (3/67) (Naqi vlog bench: 82 YuNet face tracks, mostly one woman, only 2 male tracks) | MIT / Non-commercial research only <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped |
| [Sitr MobileNetV3-Large 128 (distilled face gender)](#sitr-mnv3l-128) | From a face crop | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 17 MB | women shown as men / men covered 1.2 % / 15.4 % (Commons); 2.3 % / 9.4 % (FairFace val) (232 Wikimedia Commons portraits (3-view rule); 10,919 FairFace val faces (2-view rule)) | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped |
| [Apple Foundation Models image input (gender question)](#apple-foundation-models-gender) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> | Small vision-language models | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | — | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [face-gender-lcnet-050 (kunkunlin1221)](#face-gender-lcnet-050) | From a face crop | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 2.4 MB | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [ML Kit GenAI Image Description API](#mlkit-genai-image-description) <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"> | Small vision-language models | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | — | ML Kit GenAI terms / Proprietary (Gemini Nano + task LoRA) <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [ML Kit GenAI Prompt API (Gemini Nano on AICore)](#mlkit-genai-prompt) <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"> | Small vision-language models | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | — | ML Kit GenAI terms / Proprietary (Gemini Nano, not downloadable) <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [PaddleClas PULC person_attribute (PP-LCNet)](#pulc-person-attribute) | From the body / person crop | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 7.1 MB | mA over all 26 attributes 78.59 % (PA-100K) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [YOLO-Wholebody34 male/female classes (PINTO)](#yolo-wholebody34-gender) | From the body / person crop | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 2.4 MB | female AP / male AP T 0.717 / 0.768; S 0.887 / 0.894; N 0.430 / 0.593 (author's labels on COCO val) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [crangana/trained-gender (ResNet-50, FairFace)](#crangana-trained-gender) | From a face crop | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 23.7 MB | accuracy / Unknown (P < 0.80) 89.5 % / 15.3 % (Sitr Commons set, 334 single-face images) | Apache-2.0 | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [MobileCLIP / MobileCLIP2 zero-shot (S0)](#mobileclip-zero-shot) | Zero-shot (CLIP-style) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | Apple custom licence (repo LICENSE) / Apple AMLR (research use) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [OpenVINO age-gender-recognition-retail-0013](#openvino-age-gender-retail-0013) | From a face crop | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 2.138M · 8.6 MB | female-track accuracy / women exposed (Women mode) 62.0 % / 28.4 % (Naqi vlog bench, 82 face tracks (same set as InsightFace genderage: 94.8 % / 4.5 %)) | Apache-2.0 | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [Sitr EdgeNeXt-XXS 160 (distilled face gender)](#sitr-edgenext-xxs-160) | From a face crop | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 4.8 MB | women shown as men / men covered 2.4 % / 15.4 % (Commons); 1.9 % / 8.4 % (FairFace val) (232 Commons portraits; 10,919 FairFace val faces) | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [Sitr MobileNetV3-Small 128 (distilled face gender)](#sitr-mnv3s-128) | From a face crop | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 6.1 MB | women shown as men / men covered 1.2 % / 23.1 % (Commons); 2.1 % / 12.2 % (FairFace val) (232 Commons portraits; 10,919 FairFace val faces) | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [SSR-Net gender](#ssr-net-gender) | From a face crop | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 0.16 MB | — | Apache-2.0 | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [Chrome Prompt API with image input (Gemini Nano)](#chrome-prompt-api) <img src="../../site/icons/compass.svg" width="16" height="16" alt="Browser built-in" title="Browser built-in"> | Small vision-language models | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | — | Browser API (W3C WebML CG draft) / Proprietary (Gemini Nano, not downloadable) <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [face-api.js age_gender_model](#face-api-js-age-gender) | From a face crop | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 0.42 MB | accuracy (README) 95 % overall; 69 % at ages 0–3, 80 % at 4–8, 88 % at 9–18 (UTK, Chalearn, Wiki, CACD) | MIT / MIT (bundled) | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Human (vladmandic) face description models](#human-js-gender) | From a face crop | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 6.7 MB | — | MIT / inherited from each original model <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [Levi & Hassner gender_net (Caffe, Adience)](#levi-hassner-gender-net) | From a face crop | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 45.6 MB | accuracy (over-sample / single crop) 86.8 ± 1.4 % / 85.9 ± 1.4 % (Adience) | none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [LFM2-VL 450M / 1.6B](#lfm2-vl-450m) | Small vision-language models | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 450M | — | LFM Open License v1.0 <img src="../../site/icons/file-text.svg" width="16" height="16" alt="Custom terms" title="Custom terms"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [OpenVINO person-attributes-recognition-crossroad-0238](#openvino-person-attributes-0238) | From the body / person crop | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | 21.8M | is_male F1 0.80 (Intel internal) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [SmolVLM 256M / 500M](#smolvlm-256m) | Small vision-language models | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 256M | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [FairFace ResNet-34 (official)](#fairface-resnet34) | From a face crop | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | gender accuracy 94.2–94.4 % (FairFace test) | none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [FairFace gender ViT-B/16 (dima806)](#fairface-vit-dima806) | From a face crop | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 85.8M · 86 MB | accuracy / Unknown (P < 0.80), Sitr Commons faces 93.7 % / 3.6 % (Sitr Commons set, 334 single-face images (general, hijab, child, low-light, profile)) | Apache-2.0 | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped |
| [SigLIP2 zero-shot on body crops (base-patch16-256)](#siglip2-zero-shot) | Zero-shot (CLIP-style) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 375M | women/non-male shown / men passed (fail-safe gate, p_male > 0.85) 0 leaks / 100 % men passed (Mubah calibration set: 35 Wikimedia Commons portraits (16 male, 19 non-male); also 0 leaks on 96 px and 48 px JPEG-q30 copies) | Apache-2.0 | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped |
| [Awiros person-attribute-recognition (ConvNeXt V2 Tiny)](#awiros-person-attribute) | From the body / person crop | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 112 MB | gender accuracy 91.57 % (Awiros real-world CCTV benchmark, 35,831 person crops, indoor and night) | other / other (custom terms) <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [CLIP / OpenCLIP zero-shot (ViT-B/32, ViT-L/14)](#openclip-zero-shot) | Zero-shot (CLIP-style) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 151M | zero-shot gender accuracy, full face / eyes only 95.54 % / up to 85.29 % after threshold re-alignment (Adience frontal faces (full and periocular crops)) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [dima806/man_woman_face_image_detection (ViT-B/16)](#dima806-man-woman-face) | From a face crop | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 85.8M · 343 MB | accuracy (model card) 98.71 % (author's own split, 102,124 images) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [FastVLM 0.5B / 1.5B (Apple)](#fastvlm-0-5b) | Small vision-language models | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 760M | — | Apple AMLR / Apple AMLR (research use) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Florence-2 (base / large)](#florence-2) | Small vision-language models | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 230M | — | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Gemma 4 E2B / E4B](#gemma-4-e2b) | Small vision-language models | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 5120M | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [inaFaceAnalyzer (ResNet-50 age + gender)](#inafaceanalyzer) | From a face crop | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | MIT / shipped with the package (licence not stated separately; unverified) <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [InternVL3.5-1B](#internvl3-5-1b) | Small vision-language models | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 1060M | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Meta Perception Encoder (PE-Core) + linear probe](#pe-core-linear-probe) | Zero-shot (CLIP-style) | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | gender accuracy, frozen G14 + linear probe 96.00 % (Awiros real-world CCTV benchmark, 35,831 person crops, indoor and night) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [MiVOLO v1 (mivolo_d1, 224)](#mivolo-v1) | Face and body together | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | gender accuracy, body only 96.48 % (IMDB-clean) | Apache-2.0 / none stated (Google Drive release) <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Moondream 2](#moondream2) | Small vision-language models | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 1930M | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [NTQAI pedestrian_gender_recognition (BEiT-base)](#ntqai-pedestrian-gender) | From the body / person crop | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 86.2M · 365.3 MB | accuracy 91.07 % (PETA eval) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [PaliGemma 2 3B](#paligemma2-3b) | Small vision-language models | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 3030M | — | Gemma Terms of Use <img src="../../site/icons/file-text.svg" width="16" height="16" alt="Custom terms" title="Custom terms"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Qwen2.5-VL-3B](#qwen2-5-vl-3b) | Small vision-language models | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 3750M | — | Qwen Research License <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Qwen3-VL-2B / 4B](#qwen3-vl-2b) | Small vision-language models | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 2130M | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Qwen3.5-0.8B (multimodal)](#qwen3-5-0-8b) | Small vision-language models | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 870M | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Rethinking of PAR (strong baselines)](#rethinking-par) | From the body / person crop | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [syntheticbot/clip-face-attribute-classifier (CLIP ViT-L/14)](#syntheticbot-clip-face-attribute) | From a face crop | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 303M · 1210 MB | gender accuracy (model card) 96.38 % (FairFace) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [abhilash88/age-gender-prediction (ViT, UTKFace)](#abhilash88-age-gender) | From a face crop | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 345 MB | gender accuracy (model card) 94.3 % (age MAE 4.5) (UTKFace) | Apache-2.0 | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [DeepFace gender (VGG-Face)](#deepface-gender) | From a face crop | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 537 MB | accuracy / precision / recall (author's tutorial) 97.44 % / 96.29 % / 95.05 % (author's test split) | MIT / inherited from training data (IMDB-WIKI, academic only) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [prithivMLmods Gender-Classifier-Mini (SigLIP2 fine-tune)](#prithivmlmods-gender-classifier-mini) | From a face crop | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 92.9M · 371.6 MB | accuracy (model card) 97.20 % (5,000 images of myvision/gender-classification) | Apache-2.0 | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [rizvandwiki/gender-classification (ViT, HuggingPics)](#rizvandwiki-gender-classification) | From a face crop | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 85.8M · 49.7 MB | accuracy (model card) 92.44 % (HuggingPics web-scraped val set) | none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [Sitr Create ML scene print + logistic regression](#sitr-createml-gender) | From a face crop | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | — | accuracy / Unknown (P < 0.80) 88.9 % / 17.7 % (Sitr Commons set, 334 single-face images) | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [AWS Rekognition DetectFaces (Gender)](#aws-rekognition-gender) | From a face crop | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | — | average accuracy (third-party study) 79.49 % (arXiv 2305.03881 (worse on non-frontal faces)) | proprietary <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [FaceScanPaliGemma_Gender (NYU Abu Dhabi)](#facescan-paligemma-gender) | Small vision-language models | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 2920M · 5850 MB | accuracy / F1 95.8 % / 96 % (FairFace) | Gemma Terms of Use <img src="../../site/icons/file-text.svg" width="16" height="16" alt="Custom terms" title="Custom terms"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [LLaVA-NeXT-34B (reference VLM)](#llava-next-34b) | Small vision-language models | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 34000M | gender accuracy with the face hidden 97.82 % (NanoLAGENDA (faces hidden)) | Apache-2.0 / depends on the Yi-34B base model licence <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [OpenPAR toolkit (PromptPAR, SequencePAR, LLM-PAR…)](#openpar) | From the body / person crop | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | MIT / not stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [MiVOLO v2 (face + body)](#mivolo-v2) | Face and body together | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 28.76M · 115 MB | gender accuracy with no face visible 95.61 % (NanoLAGENDA (faces hidden)) | Apache-2.0 / CC BY-NC 4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |

<sub>Generated from `data/models/` by `scripts/build.py`. <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"> <img src="../../site/icons/compass.svg" width="16" height="16" alt="Browser built-in" title="Browser built-in"> <img src="../../site/icons/windows.svg" width="16" height="16" alt="Windows" title="Windows"> built into Apple / Android / the browser / Windows. <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> Practical · <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> Works with caveats · <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> Not practical · <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> Unknown. Licence: <img src="../../site/icons/file-text.svg" width="16" height="16" alt="Custom terms" title="Custom terms"> Custom terms · <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> Copyleft · <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> Non-commercial · <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> Unclear · <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> Proprietary.</sub>
<!-- END GENERATED: table -->

Numbers come from each model's paper, model card or from our sibling projects, on different datasets and devices,
so compare within a row's source, not across rows. Our own like-for-like benchmark is planned: see
[the test queue](../../docs/test-queue.md).

## How to choose

**Start from the body, not the face.** In the content Muslims filter most, a large share of women wear hijab, some wear
niqab, and many people are seen from the side, from behind or from far away. A face model has nothing to say about
those people, so on its own it can only ever cover them as "unknown". Use a body or face+body model where you can, add a
face model when a face is clearly visible, vote per track, and keep **unknown → cover**.

**Live (screen, browser tab, video call):** every frame has a deadline, so models must take a few milliseconds.

| Device | Face vote | Body vote | Notes |
|---|---|---|---|
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> Phone | [InsightFace genderage](#insightface-genderage): shipped in every Naqi app, 0.43 ms per crop on a Galaxy S23 CPU, 1.3 MB | [PULC person_attribute](#pulc-person-attribute) (candidate, 7 MB, has a Back/Side/Front output) | genderage weights are **non-commercial**; fine for this non-commercial use, flag it if you redistribute. [YOLO-Wholebody34](#yolo-wholebody34-gender) could do detection and body gender in one pass and needs testing. |
| <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> Browser | [Sitr MobileNetV3-Large 128](#sitr-mnv3l-128): 6–18 ms in WASM, 1.2 % of women shown as men on real photos | none measured yet | GPL-3.0. Without a body model, people with no usable face stay covered, which is the safe outcome. |
| <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> Desktop CPU | Sitr MobileNetV3-Large 128 | PULC person_attribute (candidate) | Same as browser; ONNX Runtime on a CPU is at least as fast as WASM. |

**Offline (cleaning a file before watching it):** time matters less, so use the stronger body models.

| Device | Pick | Why |
|---|---|---|
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> GPU / Apple silicon | [SigLIP2 zero-shot on body crops](#siglip2-zero-shot) + [FairFace ViT](#fairface-vit-dima806) for faces | Both shipped (Mubah, Sitr) and Apache-2.0. SigLIP2 runs about 29 body crops/s on an M3; the ViT about 6 ms per face on the M3 Neural Engine. |
| <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> Server GPU | [MiVOLO v2](#mivolo-v2), with SigLIP2 as a second vote | 95.6 % with faces hidden, the best published body-only number for a dedicated model. Naqi rejected it on iPhone (Core ML export fails, about 80 ms per crop on an M3) but those limits do not apply to a server. Weights are CC BY-NC 4.0. |

On a server, a small VLM ([Qwen3-VL-2B/4B](#qwen3-vl-2b), [Moondream 2](#moondream2)) can act as a third opinion on the
few tracks the fast models disagree about. Ask "man, woman or unclear?" and treat "unclear" or a refusal as cover.

**Licences in short.** Apache/MIT and safe to build on: the FairFace ViT, SigLIP2, PE-Core, CLIP/OpenCLIP, PULC,
YOLO-Wholebody34, NTQAI pedestrian, face-api.js. GPL-3.0 (copyleft): Sitr's own distilled models. Non-commercial:
InsightFace genderage, MiVOLO, MobileCLIP, Qwen2.5-VL-3B, FastVLM. Unclear or none: FairFace ResNet-34, rizvandwiki,
Rethinking-PAR, Human's inherited models. Training data matters too: many "permissive" weights were trained on
research-only sets (UTKFace, IMDB-WIKI, PA-100K, PETA); the licence notes say which.

**Settings that matter more than the model:**

- Use a confidence floor and let low-confidence crops abstain. On Naqi's crops, raising genderage's floor from 0.60 to
  0.80 cut women exposed from 4.8 % to 1.7 %, at 12 % abstentions.
- Do not trust small faces. genderage was right 76.9 % of the time on 40–80 px faces against 95.9 % above 80 px, so
  Naqi only votes on faces of at least 80 px.
- Require agreement. One wrong vote spared a woman in Naqi's body mode until a 2-vote minimum was added.
- Measure in both directions. Report "women shown" next to "men covered" (and the reverse for men mode); a model can
  win on one by losing on the other, as Sitr's MobileNetV3-Small did.

**Picks that are still candidates:** PULC person_attribute (phone, CPU) has not been run by any sibling project; it is
picked because it is small, permissive and works without a face. Measure it before relying on it.

## Known limits

- **Veiled women are the least tested and the most at risk.** Hijab with the face visible is mostly fine for good face
  models (Sitr's FairFace ViT got 97.0 % on 134 hijab faces), but niqab leaves only the eyes. Eyes-only gender
  estimation is hard and leans strongly towards "male": zero-shot CLIP falls from 95.5 % on full faces to at best 85 %
  on the eye region, so a niqab-wearing woman risks being labelled a man. Face detectors also often miss faces under
  niqab. Body models and strict mode are the protection here.
- **No public benchmark for veiled people exists.** We found only small in-house sets. ENiqab-V2 (40k niqab faces) has
  no gender labels; Sitr's Commons hijab tag (134 usable faces) is the only veiled test with numbers in this repo. A
  small, consented, openly licensed set of hijab, niqab, abaya and thobe images, including back views and crowds, is
  the biggest gap in this category.
- **Back views, profiles, far and small people.** Face models cannot see them. genderage drops to 76.9 % on 40–80 px
  faces; Sitr's ViT reached 89 % on profiles. Body models help but were trained mostly on surveillance pedestrians
  (PA-100K, PETA), not on social-media video.
- **Children.** Every model is weaker on children: face-api.js 69 % at ages 0–3, Sitr's browser model 81–90 %, and
  Intel says its 0013 model is not for children at all. Decide what your filter should do for children and do not rely
  on the label.
- **Appearance cues mislead.** Errors cluster on long-haired men labelled as women, and the other way on short-haired
  or older women, women partly hidden behind objects, and a boy in a helmet. Clothing helps body models, but none of
  them saw abayas or thobes in training.
- **Non-faces get votes.** In Naqi, 23 % of the "faces" ML Kit passed on were objects, and genderage gave a dog
  p(male) = 1.00. A detector false positive can produce a confident wrong vote, which is one more reason to vote per
  track and require agreement.
- **Cartoons and anime** are unreliable for every model here; Mubah's README says so for SigLIP2.
- **VLMs may refuse.** In one study ChatGPT refused over 21 % of images and Gemini refused images of people. Count a
  refusal as "unknown → cover".
- **Our numbers are small and not comparable.** Naqi's genderage numbers come from one vlog with essentially one woman
  and 2 male tracks, and a crop set with only 10 male crops; Mubah's SigLIP2 gate was calibrated on 35 images; Sitr used 232–334 Commons faces. Model-card scores are on
  the authors' own splits. Treat every number here as a hint until the [like-for-like benchmark](../../docs/test-queue.md)
  runs.

## Models in detail

<!-- BEGIN GENERATED: details -->
<a id="insightface-genderage"></a>

### InsightFace genderage (buffalo_l)

From a face crop · InsightFace (deepinsight) · 2021 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped

A 1.3 MB face-gender model that runs in under a millisecond on a phone and is shipped in every Naqi app. Choose it for live face voting on weak devices if a non-commercial licence is acceptable.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 0.33M · 1.3 MB (genderage.onnx (1,322,532 B), shipped as-is without quantization. Comes inside buffalo_l / buffalo_m / buffalo_s / antelopev2 packs (not buffalo_sc).) |
| Input | 96×96 face crop, RGB 0–255 unscaled; output fc1 = [female logit, male logit, age/100]. Naqi crops a 1.5× square around the detector box, no landmarks. |
| Formats | onnx |
| Licence | MIT / Non-commercial research only <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — InsightFace states that all its models are for non-commercial research only. Trained on CelebA, which is itself non-commercial research data. Naqi records an owner 'waiver' in its NOTICE but its own plan says that waiver has no legal effect. |
| Links | [code](https://github.com/deepinsight/insightface/tree/master/python-package) · [weights](https://github.com/deepinsight/insightface/tree/master/model_zoo) |

**Reported results**

- female-track accuracy / women exposed (Women mode) 94.8 % (55/58) / 4.5 % (3/67) (Naqi vlog bench: 82 YuNet face tracks, mostly one woman, only 2 male tracks) — confidence floor 0.60, faces ≥ 80 px; did not clear Naqi's own bar (needs more male data) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/gen-t0.md)
- balanced accuracy / women exposed at the shipped floor 0.60 92.0 % / 4.8 % (2.5 % abstain) (479 hand-labelled on-device ML Kit crops (357 female, only 10 male)) — at floor 0.80: 1.7 % women exposed, 12 % abstain · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/plan-censor-who.md)
- accuracy on 40–80 px faces vs 80–160 px 76.9 % vs 95.9 % (same Naqi crops, by face size) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/plan-censor-who.md)

**Speed**

- Galaxy S23, CPU (ONNX Runtime XNNPACK, 4 threads), model only, p50: 0.43 ms per crop (4.87–5.01 ms in the app including crop fill) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/baseline-2026-10.md)
- M3 Mac, ONNX Runtime XNNPACK 4 threads / Core ML ANE: 0.26 ms / 0.29 ms per crop · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/apple-port/spec-inference-apple.md)

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Shipped), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/decision-ios.md) (Shipped), [Naqi (Windows)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/windows/README.md) (Shipped), [Naqi (web)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/web/src/vision/genderage.ts) (Shipped), [Naqi (server)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/server/naqi_analyze.py) (Shipped), [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Face only: it has nothing to say about back views, niqab, far people or anyone without a clear face, and it gets worse below 80 px. Weak on children and partial faces. It votes on non-faces too (a dog scored p(male) = 1.00), so a detector false positive can spare a crop. No published accuracy from the authors. Sitr and Mubah rejected it for its non-commercial weights.

<a id="sitr-mnv3l-128"></a>

### Sitr MobileNetV3-Large 128 (distilled face gender)

From a face crop · Sitr project · 2026 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped

Sitr's own 17 MB face-gender model, distilled from the dima806 ViT on all of FairFace and tuned so that a woman is rarely shown as a man. Choose it for browsers and plain CPUs: it is fast in WASM and has the best directional error numbers we have.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 17 MB (fp32 ONNX (16,806,706 B). An int8 build is 4.7 MB but ran slower in ONNX Runtime Web WASM 1.31, so fp32 ships.) |
| Input | 128×128 face crop (YuNet box, 1.4× square), RGB 0–255 normalised in the graph; output logits [woman, man], P(woman) = sigmoid(l0 − l1); below 0.80 either way = Unknown |
| Formats | onnx |
| Licence | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — Weights are Sitr's own and share its GPL-3.0 licence. Backbone timm mobilenetv3_large_100.ra_in1k (Apache-2.0); data FairFace 1.25 (CC BY 4.0); teacher dima806 ViT (Apache-2.0). |
| Links | [code](https://github.com/haithamassoli/Sitr/tree/main/blur-extension) · [weights](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/models/classifier.onnx) · [docs](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/licenses/SOURCE-classifier.md) |

**Reported results**

- women shown as men / men covered 1.2 % / 15.4 % (Commons); 2.3 % / 9.4 % (FairFace val) (232 Wikimedia Commons portraits (3-view rule); 10,919 FairFace val faces (2-view rule)) · [source](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)
- accuracy 95.7 % (Commons), 94.7 % (FairFace val) (same sets) · [source](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)
- women shown, whole extension pipeline (hide women, strict) 1 of 299 (0.3 %); 42 of 67 men still shown (366 Commons photos, YOLOX-Nano + YuNet + this model) · [source](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)

**Speed**

- M3 Mac, Chrome for Testing 152, ONNX Runtime Web WASM, 1 thread / 4 threads: 18 ms / 6 ms per face · [source](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)

**Used in**: [Sitr (browser extension)](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md) (Shipped)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Face only, with lower accuracy on children (81–90 %), profiles and blurry frames. It pays for few leaks by covering many men (15 % on Commons). Never measured on a phone. GPL-3.0, so embedding it in closed software is not allowed. An earlier 224 px Core ML fine-tune (sitr_mnv3, 8.5 MB, 0.8 ms on the M3 Neural Engine) was under-trained: 78.1 % on Commons with 42.5 % Unknown.

<a id="apple-foundation-models-gender"></a>

### Apple Foundation Models image input (gender question)

Small vision-language models · Apple · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The Apple Intelligence language model reads images from iOS 27, so technically you can show it a person crop and ask 'man or woman?' with a @Generable enum, with nothing to download. Apple's usage rules are the problem, not the API: read them before you build on it.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (Built into the OS. The system downloads the on-device model with Apple Intelligence: AFM 3 Core (3B) or, on newer devices, AFM 3 Core Advanced (20B sparse). The app ships nothing.) |
| Built in | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> Apple (iOS, iPadOS, macOS) — In the OS; iOS 27+, iPadOS 27+, macOS 27+; Apple Intelligence device (iPhone 15 Pro or later, iPad or Mac with M1 or later) |
| Input | person crop as an Attachment (CGImage, CIImage, CVPixelBuffer or image URL) plus a text prompt |
| Formats | api |
| Licence | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — Apple's acceptable-use requirements forbid classifying individuals from biometric data to infer sensitive attributes. |
| Links | [docs](https://developer.apple.com/documentation/foundationmodels/analyzing-images-with-multimodal-prompting) · [web](https://developer.apple.com/apple-intelligence/acceptable-use-requirements-for-the-foundation-models-framework/) |

**Used in**: [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/model-benchmark-plan.md) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Apple's acceptable-use requirements forbid using the framework to classify individuals based on biometric data to infer sensitive attributes, and Naqi's Apple plan excluded it for gender for that reason; check with App Review before shipping. Apart from that: Apple Intelligence devices only, after the model download, region and language limits, no published accuracy or latency, and the model may refuse or hedge on questions about a person. It changes with every OS update.

<a id="face-gender-lcnet-050"></a>

### face-gender-lcnet-050 (kunkunlin1221)

From a face crop · kunkunlin1221 (Hugging Face) · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A 2.4 MB permissive PP-LCNet face-gender ONNX. One of the few phone-sized models with a clean licence; it needs our own benchmark because the card reports nothing.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 2.4 MB (ONNX) |
| Input | Face crop (size not documented) |
| Formats | onnx |
| Licence | Apache-2.0 — Empty model card: training data unknown. |
| Links | [weights](https://huggingface.co/kunkunlin1221/face-gender-lcnet-050) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No accuracy, no data description, no input size on the card. Listed in Naqi's benchmark plan but never run.

<a id="mlkit-genai-image-description"></a>

### ML Kit GenAI Image Description API

Small vision-language models · Google · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A fixed-prompt captioner on Gemini Nano that returns one short sentence per image (alt-text style). Captions often name 'a woman' or 'a man', so you can keyword-match them, but the Prompt API on the same devices gives you far more control.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (Uses Gemini Nano in AICore plus a small task adapter it downloads on first use.) |
| Built in | <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"> Android — In the OS; Android 8+ (API 26) on an AICore device with Gemini Nano (Pixel 9/10/11, Galaxy S25/S26, other recent flagships) |
| Input | One bitmap; no prompt |
| Formats | api |
| Licence | ML Kit GenAI terms / Proprietary (Gemini Nano + task LoRA) <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — ML Kit GenAI API Additional Terms: 18+ only, no apps likely used by under-18s. |
| Links | [docs](https://developers.google.com/ml-kit/genai/image-description/android) · [code](https://github.com/googlesamples/mlkit/tree/master/android/genai) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Beta. You cannot ask a question, so the caption may simply say 'a person'. Same limits as the Prompt API: listed devices only, foreground only, per-app quotas, and terms that exclude apps likely used by under-18s. English captions; no published accuracy or speed.

<a id="mlkit-genai-prompt"></a>

### ML Kit GenAI Prompt API (Gemini Nano on AICore)

Small vision-language models · Google · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Direct prompting of the Gemini Nano model that Android ships in AICore, with image plus text input and JSON-structured output. On supported flagships it is a free on-device VLM: ask 'is this person a man or a woman?' about a person crop, with no model in your APK.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (Gemini Nano is managed and downloaded by Android AICore and shared by all apps; only the small genai-prompt library ships in the app.) |
| Built in | <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"> Android — In the OS; Android 8+ (API 26) on an AICore device with Gemini Nano (Pixel 9/10/11, Galaxy S25/S26, other recent flagships) |
| Input | Up to 10 images plus a text prompt; about 4,000 tokens of context in total |
| Formats | api |
| Licence | ML Kit GenAI terms / Proprietary (Gemini Nano, not downloadable) <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — ML Kit GenAI API Additional Terms: 18+ only, and apps must not be directed at or likely used by under-18s. Generative AI Prohibited Use Policy applies. |
| Links | [docs](https://developers.google.com/ml-kit/genai/prompt/android) · [code](https://github.com/googlesamples/mlkit/tree/master/android/genai) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Beta. Works only on the devices Google lists (mostly 2024+ flagships), and the Gemini Nano version (2, 3 or 4) differs by device, so answers differ too; image support and quality must be checked on each target. Foreground only: calls from the background, including a foreground service with the UI hidden, can fail with BACKGROUND_USE_BLOCKED, which rules out long video jobs in the background. Per-app quotas (BUSY, PER_APP_BATTERY_USE_QUOTA_EXCEEDED) limit how many frames you can send. Not on devices with an unlocked bootloader. The terms forbid apps likely to be used by under-18s, which matters for family filters. Safety filters may refuse or hedge on gender questions; no published gender accuracy or latency.

<a id="pulc-person-attribute"></a>

### PaddleClas PULC person_attribute (PP-LCNet)

From the body / person crop · Baidu PaddlePaddle · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A 7 MB whole-person attribute model that outputs Female plus a Back/Side/Front orientation, so it works when the face is hidden. Our candidate pick for a body vote on phones and CPUs; it must be measured first.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 7.1 MB (PPLCNet_x1_0 distilled. Variants: MobileNetV3_small_x0_35 1.7 MB, SwinT 111 MB, Res2Net200 293 MB.) |
| Input | Pedestrian (whole person) crop, 256×192; 26 attributes incl. Female, orientation Front/Side/Back, hat, skirt/dress |
| Formats | paddle, onnx |
| Licence | Apache-2.0 — Trained on PA-100K, a research-only pedestrian dataset. |
| Links | [code](https://github.com/PaddlePaddle/PaddleClas) · [docs](https://github.com/PaddlePaddle/PaddleClas/blob/release/2.5/docs/en/PULC/PULC_person_attribute_en.md) |

**Reported results**

- mA over all 26 attributes 78.59 % (PA-100K) — the Female attribute alone is not reported · [source](https://github.com/PaddlePaddle/PaddleClas/blob/release/2.5/docs/en/PULC/PULC_person_attribute_en.md)

**Speed**

- Intel Xeon CPU (PaddleClas docs): 2.01 ms per crop · [source](https://github.com/PaddlePaddle/PaddleClas/blob/release/2.5/docs/en/PULC/PULC_person_attribute_en.md)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Trained on surveillance-style pedestrian photos from China, not on hijab, abaya or thobe, and not on video frames from social media. No per-attribute Female accuracy is published. Needs Paddle2ONNX to leave the Paddle runtime. Listed in Naqi's plan, never run.

<a id="yolo-wholebody34-gender"></a>

### YOLO-Wholebody34 male/female classes (PINTO)

From the body / person crop · Katsuya Hyodo (PINTO0309) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The male and female classes of PINTO's whole-body detector, which labels each detected body from its whole appearance (a child class too). Could merge person detection and gender in one pass; the detector itself is described under person segmentation.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 2.4 MB (N variant; T, S, C and E are larger (sizes not listed)) |
| Input | Whole frame; one detector returns body, adult/child, male/female, face, head and more (34 classes) |
| Formats | onnx |
| Licence | MIT — README says MIT; it is trained with a YOLOv9 fork, so check the upstream training-code licence. Labels are the author's own on COCO images. |
| Links | [code](https://github.com/PINTO0309/PINTO_model_zoo/tree/main/471_YOLO-Wholebody34) |

**Reported results**

- female AP / male AP T 0.717 / 0.768; S 0.887 / 0.894; N 0.430 / 0.593 (author's labels on COCO val) · [source](https://github.com/PINTO0309/PINTO_model_zoo/tree/main/471_YOLO-Wholebody34)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Female AP is lower than male AP in every variant, the wrong direction for a women filter; the N model's 0.43 is too weak. Detection AP is not the same as 'women shown', so it needs our directional test. Listed in Naqi's plan, never run.

<a id="crangana-trained-gender"></a>

### crangana/trained-gender (ResNet-50, FairFace)

From a face crop · crangana (Hugging Face) · 2023 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

The smallest permissive face-gender model ready for transformers.js (23.7 MB int8). Easy to drop into a web page, but clearly less accurate than the FairFace ViT.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 23.7 MB (onnx-community int8/uint8 ONNX; fp16 47 MB; original 94.4 MB) |
| Input | 224×224 face crop |
| Formats | pytorch, onnx, transformers-js, coreml |
| Licence | Apache-2.0 — Trained on FairFace (padding 0.25), CC BY 4.0; base microsoft/resnet-50. |
| Links | [weights](https://huggingface.co/crangana/trained-gender) · [onnx](https://huggingface.co/onnx-community/trained-gender-ONNX) |

**Reported results**

- accuracy / Unknown (P < 0.80) 89.5 % / 15.3 % (Sitr Commons set, 334 single-face images) — profile 78.4 %, child 84.1 %; Unknown 27.5 % on children and 34.6 % in low light · [source](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md)
- accuracy (model card) 89.86 % (FairFace val) · [source](https://huggingface.co/crangana/trained-gender)

**Speed**

- M3 Mac, Core ML fp16, all compute units (preliminary, noisy): 2.6–4.1 ms per crop · [source](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md)

**Used in**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Sitr rejected it on quality: 89.5 % accuracy and many Unknown answers, worst on children, low light and profiles.

<a id="mobileclip-zero-shot"></a>

### MobileCLIP / MobileCLIP2 zero-shot (S0)

Zero-shot (CLIP-style) · Apple · 2025 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

The fastest CLIP-style encoder for phones, with an 11M image tower. Technically the best zero-shot option on a phone, but its licence is research-only.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — (MobileCLIP2-S0: 11.4M image encoder + 63.4M text encoder; S1–S4, B and L are larger) |
| Input | Image or person crop with text prompts |
| Formats | pytorch, onnx, transformers-js |
| Licence | Apple custom licence (repo LICENSE) / Apple AMLR (research use) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — Apple's Machine Learning Research licence allows research use only. |
| Links | [code](https://github.com/apple/ml-mobileclip) · [weights](https://huggingface.co/apple/MobileCLIP2-S0) · [onnx](https://huggingface.co/Xenova/mobileclip_s0) |

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/perf-plan-v4.md) (Rejected), [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md) (Rejected), [Mubah](https://github.com/haithamassoli/mubah/blob/main/docs/decisions.md) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Sitr and Mubah rejected it for its research-only licence. Naqi rejected CLIP-style zero-shot on Android because transformer glue ran poorly on ARM CPUs and because of documented demographic bias. No gender numbers are published.

<a id="openvino-age-gender-retail-0013"></a>

### OpenVINO age-gender-recognition-retail-0013

From a face crop · Intel (Open Model Zoo) · 2018 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

A tiny Apache-licensed age and gender model from Intel, built for retail cameras. Looks ideal on paper, but it failed badly on real video of a woman.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 2.138M · 8.6 MB (Naqi's ONNX (opset 12) conversion: fp32 8,555,017 B; dynamic int8 2.2 MB (slower on CPU)) |
| Input | 62×62 BGR face crop; adults 18–75; yaw/pitch within ±45° |
| Formats | openvino, onnx |
| Licence | Apache-2.0 — Training data undisclosed (Intel internal). Open Model Zoo is in maintenance mode. |
| Links | [docs](https://github.com/openvinotoolkit/open_model_zoo/blob/master/models/intel/age-gender-recognition-retail-0013/README.md) |

**Reported results**

- female-track accuracy / women exposed (Women mode) 62.0 % / 28.4 % (Naqi vlog bench, 82 face tracks (same set as InsightFace genderage: 94.8 % / 4.5 %)) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/gen-t0.md)
- gender accuracy (Intel) 95.80 % (age MAE 6.99) (Intel internal set, about 20k subjects) · [source](https://github.com/openvinotoolkit/open_model_zoo/blob/master/models/intel/age-gender-recognition-retail-0013/README.md)

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/gen-t0.md) (Rejected), [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Rejected by Naqi: it showed 28 % of women in Women mode, and 11 of 12 non-face crops voted male. Intel says it is not for children. Sitr also rejected it for undisclosed data.

<a id="sitr-edgenext-xxs-160"></a>

### Sitr EdgeNeXt-XXS 160 (distilled face gender)

From a face crop · Sitr project · 2026 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

The smallest of Sitr's distilled face models and the best on FairFace, but on real web photos it showed twice as many women as men as the shipped model did. A lesson that a benchmark win can hide the error that matters.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 4.8 MB (fp32 ONNX) |
| Input | 160×160 face crop |
| Formats | onnx |
| Licence | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — Trained like sitr-mnv3l-128 on FairFace (CC BY 4.0) with the dima806 ViT as teacher. Weights were not shipped. |
| Links | [docs](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md) |

**Reported results**

- women shown as men / men covered 2.4 % / 15.4 % (Commons); 1.9 % / 8.4 % (FairFace val) (232 Commons portraits; 10,919 FairFace val faces) · [source](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)
- accuracy 93.5 % (Commons), 95.1 % (FairFace val) (same sets) · [source](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)

**Speed**

- M3 Mac, Chrome, ONNX Runtime Web WASM, 1 thread: 20 ms per face · [source](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)

**Used in**: [Sitr (browser extension)](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Rejected: on the Commons photos it showed 2.4 % of women as men, double the shipped MobileNetV3-Large, even though its FairFace numbers were slightly better.

<a id="sitr-mnv3s-128"></a>

### Sitr MobileNetV3-Small 128 (distilled face gender)

From a face crop · Sitr project · 2026 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

A smaller sibling of Sitr's shipped face model. As safe for women, but it covers far more men; only worth it where every millisecond counts.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 6.1 MB (fp32 ONNX; int8 1.9 MB, but int8 fell to 53 % accuracy.) |
| Input | 128×128 face crop, same pipeline as sitr-mnv3l-128 |
| Formats | onnx |
| Licence | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — Trained like sitr-mnv3l-128 (timm Apache-2.0 backbone, FairFace CC BY 4.0, dima806 ViT teacher). Weights were not shipped. |
| Links | [docs](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md) |

**Reported results**

- women shown as men / men covered 1.2 % / 23.1 % (Commons); 2.1 % / 12.2 % (FairFace val) (232 Commons portraits; 10,919 FairFace val faces) · [source](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)
- accuracy 94.0 % (Commons), 94.0 % (FairFace val) (same sets) · [source](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)

**Speed**

- M3 Mac, Chrome, ONNX Runtime Web WASM, 1 thread: 6 ms per face · [source](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)

**Used in**: [Sitr (browser extension)](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Rejected by Sitr because 23 % of men were covered on real web photos, against 15 % for the Large model at a similar speed in 4-thread WASM.

<a id="ssr-net-gender"></a>

### SSR-Net gender

From a face crop · Tsun-Yi Yang et al. · 2018 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

A tiny 64 px age and gender network. Useful only as the smallest possible baseline.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 0.16 MB (158 KB TF.js port inside vladmandic/human) |
| Input | 64×64 face crop |
| Formats | keras, tfjs |
| Licence | Apache-2.0 — Trained on IMDB / WIKI / Morph2, which are academic-only or need an application. |
| Links | [code](https://github.com/shamangary/SSR-Net) |

**Used in**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: The author warns that the gender model is overfitted and 'not practical', and that the pretrained models are not meant for real-world images. Sitr rejected it on training-data licence.

<a id="chrome-prompt-api"></a>

### Chrome Prompt API with image input (Gemini Nano)

Small vision-language models · Google · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

LanguageModel.create({expectedInputs: [{type: 'image'}]}) gives a web page or extension a free on-device VLM in desktop Chrome. You can pass the current frame of a <video> element and ask for the gender of a cropped person with a JSON responseConstraint.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (Nothing to ship; Chrome downloads Gemini Nano once (several GB, see chrome://on-device-internals).) |
| Built in | <img src="../../site/icons/compass.svg" width="16" height="16" alt="Browser built-in" title="Browser built-in"> Browser built-in — In the browser; Desktop Chrome 148+ on Windows 10/11, macOS 13+, Linux or Chromebook Plus; GPU with >4 GB VRAM or 16 GB RAM and 4 cores; 22 GB free disk |
| Input | Text plus images (Blob, canvas, ImageBitmap, VideoFrame, the current frame of a <video>, ...) |
| Formats | api |
| Licence | Browser API (W3C WebML CG draft) / Proprietary (Gemini Nano, not downloadable) <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — The model is downloaded by Chrome on first use and shared across sites. |
| Links | [docs](https://developer.chrome.com/docs/ai/prompt-api) · [demo](https://chrome.dev/web-ai-demos/canvas-image-prompt/) · [code](https://github.com/webmachinelearning/prompt-api) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Desktop only: no Chrome for Android or iOS, and Edge's own Prompt API (Aion Instruct) is text-only. The hardware bar (more than 4 GB VRAM, or 16 GB RAM on CPU, plus 22 GB free disk) excludes many laptops, and the first use waits for a multi-GB download on an unmetered connection. Not available in Web Workers. Inference with images is slow by Google's own note, so sample a few frames rather than every frame. Prompt languages: en, ja, es, de, fr. No published accuracy, latency or refusal rate for gender questions.

<a id="face-api-js-age-gender"></a>

### face-api.js age_gender_model

From a face crop · Vincent Mühler (justadudewhohacks) · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A 0.4 MB TensorFlow.js age and gender model with detectors in the same library. A cheap per-face prefilter for web pages; pair it with strict mode.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 0.42 MB (429,708 B) |
| Input | Face crop, about 112×112 (unverified) |
| Formats | tfjs |
| Licence | MIT / MIT (bundled) — Weights ship in the MIT repo; training data is not documented. The upstream repo is unmaintained (last npm release 2020) and the @vladmandic/face-api fork is archived. |
| Links | [code](https://github.com/justadudewhohacks/face-api.js) |

**Reported results**

- accuracy (README) 95 % overall; 69 % at ages 0–3, 80 % at 4–8, 88 % at 9–18 (UTK, Chalearn, Wiki, CACD) · [source](https://github.com/justadudewhohacks/face-api.js)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Very weak on children (69 % at ages 0–3). Unmaintained.

<a id="human-js-gender"></a>

### Human (vladmandic) face description models

From a face crop · Vladimir Mandic · 2025 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

An all-in-one browser SDK (version 3.3.6) with face detection, several gender heads and body pose, on WebGPU, WebGL or WASM. The quickest way to try face gender in a web page.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 6.7 MB (FaceRes (default, age + gender + descriptor, 224 px); FaceRes-deep 13.9 MB; GEAR 1.5 MB; SSR-Net gender 158 KB; Oarriaga gender 198 KB) |
| Input | Face crop from Human's own detector |
| Formats | tfjs |
| Licence | MIT / inherited from each original model <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — Models were not re-trained, so each inherits its source's licence and bias. The gender and SSR-Net heads were trained on IMDB-WIKI (academic only). |
| Links | [code](https://github.com/vladmandic/human) · [docs](https://github.com/vladmandic/human/wiki/Models) |

**Used in**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No published accuracy. Sitr rejected its gender and gender-ssrnet-imdb heads because of IMDB-WIKI data; FaceRes and GEAR were not tested.

<a id="levi-hassner-gender-net"></a>

### Levi & Hassner gender_net (Caffe, Adience)

From a face crop · Gil Levi, Tal Hassner · 2015 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The classic 2015 baseline that OpenCV tutorials load with cv2.dnn. Use it only as a floor to compare newer models against.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 45.6 MB (gender_net.caffemodel) |
| Input | 227×227 crop from a 256 px face |
| Formats | caffe |
| Licence | none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — No licence in the release; trained on Adience (research use). |
| Links | [paper](https://www.cv-foundation.org/openaccess/content_cvpr_workshops_2015/W08/papers/Levi_Age_and_Gender_2015_CVPR_paper.pdf) · [docs](https://talhassner.github.io/home/publication/2015_CVPR) |

**Reported results**

- accuracy (over-sample / single crop) 86.8 ± 1.4 % / 85.9 ± 1.4 % (Adience) · [source](https://www.cv-foundation.org/openaccess/content_cvpr_workshops_2015/W08/papers/Levi_Age_and_Gender_2015_CVPR_paper.pdf)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: The paper says most errors come from blur, low resolution, occlusion and babies or young children. Outdated and unlicensed.

<a id="lfm2-vl-450m"></a>

### LFM2-VL 450M / 1.6B

Small vision-language models · Liquid AI · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A small VLM built for phones and laptops. Another on-device verifier to try, under a custom licence.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 450M (450M; 1.6B (1.58B) also exists) |
| Input | Image + question |
| Formats | safetensors, ggml |
| Licence | LFM Open License v1.0 <img src="../../site/icons/file-text.svg" width="16" height="16" alt="Custom terms" title="Custom terms"> — Free use below a company revenue threshold (unverified wording); read the terms. |
| Links | [weights](https://huggingface.co/LiquidAI/LFM2-VL-450M) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No published gender numbers on veiled people, back views or video. Safety-tuned VLMs may refuse or hedge on 'what is this person's gender', so measure the refusal rate as well as accuracy.

<a id="openvino-person-attributes-0238"></a>

### OpenVINO person-attributes-recognition-crossroad-0238

From the body / person crop · Intel (Open Model Zoo) · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A permissive Intel person-attribute model with an is_male output. Easy on CPUs, but its published gender F1 is weak.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> |
| Size | 21.8M |
| Input | 160×80 BGR person crop; standing people, under 20 % occlusion, at least 80 px wide; outputs is_male, has_bag, has_hat, has_longhair… |
| Formats | openvino |
| Licence | Apache-2.0 |
| Links | [docs](https://github.com/openvinotoolkit/open_model_zoo/blob/master/models/intel/person-attributes-recognition-crossroad-0238/README.md) |

**Reported results**

- is_male F1 0.80 (Intel internal) · [source](https://github.com/openvinotoolkit/open_model_zoo/blob/master/models/intel/person-attributes-recognition-crossroad-0238/README.md)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: is_male F1 of 0.80 is far below what a filter needs. Naqi's experience with Intel's face model (0013) was poor on real video. Open Model Zoo is in maintenance mode.

<a id="smolvlm-256m"></a>

### SmolVLM 256M / 500M

Small vision-language models · Hugging Face · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The cheapest VLM there is, small enough for a browser. Likely too weak for a fine call like gender on a small crop, but cheap to rule in or out.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 256M (256M; 500M (0.51B) and SmolVLM2-2.2B also exist. ONNX files are in the repo.) |
| Input | Image + question |
| Formats | safetensors, onnx, transformers-js |
| Licence | Apache-2.0 |
| Links | [weights](https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No published gender numbers on veiled people, back views or video. Safety-tuned VLMs may refuse or hedge on 'what is this person's gender', so measure the refusal rate as well as accuracy.

<a id="fairface-resnet34"></a>

### FairFace ResNet-34 (official)

From a face crop · Kimmo Kärkkäinen, Jungseock Joo (UCLA) · 2021 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

The reference model from the FairFace paper, trained on race-balanced faces and tested across datasets. A good research baseline, but the code has no licence.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | 224×224 dlib-aligned face, padding 0.25 |
| Formats | pytorch |
| Licence | none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — The repo has no licence (all rights reserved by default). The FairFace dataset itself is CC BY 4.0. |
| Links | [code](https://github.com/dchen236/FairFace) · [paper](https://arxiv.org/abs/1908.04913) |

**Reported results**

- gender accuracy 94.2–94.4 % (FairFace test) — cross-dataset: UTKFace 94.0 %, LFWA+ 92.0–93.0 %, CelebA 98.1 % · [source](https://arxiv.org/abs/1908.04913)

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/plan-censor-who.md) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Naqi set it aside before testing because a roughly 90 MB model was five times its per-frame budget on a phone. Needs a dlib-detectable frontal face.

<a id="fairface-vit-dima806"></a>

### FairFace gender ViT-B/16 (dima806)

From a face crop · dima806 (Hugging Face) · 2024 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped

A permissive FairFace-trained ViT, shipped in Sitr for macOS as an 86 MB Core ML int8 model at about 6 ms per face on the Neural Engine. The best measured face classifier on hijab faces; choose it on Apple silicon or a GPU.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 85.8M · 86 MB (Sitr's Core ML int8-weight build is 86.2 MB (fp16 171.7 MB, fp32 safetensors 343 MB). onnx-community ONNX: int8 87.3 MB, q4f16 49.7 MB.) |
| Input | 224×224 face crop (Sitr: largest face box, 1.4× square), RGB; output [P(woman), P(man)] |
| Formats | safetensors, onnx, transformers-js, coreml |
| Licence | Apache-2.0 — Trained on FairFace (CC BY 4.0, race-balanced); base google/vit-base-patch16-224-in21k is Apache-2.0. |
| Links | [weights](https://huggingface.co/dima806/fairface_gender_image_detection) · [onnx](https://huggingface.co/onnx-community/fairface_gender_image_detection-ONNX) · [docs](https://github.com/haithamassoli/Sitr/blob/main/Models/dist/SOURCE.md) |

**Reported results**

- accuracy / Unknown (P < 0.80), Sitr Commons faces 93.7 % / 3.6 % (Sitr Commons set, 334 single-face images (general, hijab, child, low-light, profile)) — per tag: hijab 97.0 %, child 92.8 %, profile 89.2 %, low-light 88.5 % · [source](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md)
- misclassification among confident answers (shipped app pipeline) 5.6 % (14/252) (sitr-bench on Commons faces, 488 labelled) — 13 of 14 errors had P ≥ 0.90, so a higher threshold does not help; Sitr's own target is ≤ 2 % · [source](https://github.com/haithamassoli/Sitr/blob/main/docs/bench.md)
- women shown as men / men covered (browser test, 3-view rule) 2.4 % / 4.6 % (Commons); 3.1 % / 6.9 % (FairFace val) (232 Commons portraits; 10,919 FairFace val faces) · [source](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)
- accuracy (model card) 93.42 % (female recall 0.905, male recall 0.960) (FairFace, author's 10k split) · [source](https://huggingface.co/dima806/fairface_gender_image_detection)

**Speed**

- M3 Mac, Core ML int8, CPU + Neural Engine, p50 / p95: 5.74 / 6.98 ms per crop · [source](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md)
- M3 Mac, Chrome, ONNX Runtime Web WASM, 1 / 4 threads (int8 ONNX): 970–1700 ms / 370–415 ms per face · [source](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)

**Used in**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/Models/dist/SOURCE.md) (Shipped), [Sitr (browser extension)](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Misses about 1 woman in 10 on its own model card (female recall 0.905), and its errors are confident. Face only. Too slow in browser WASM (0.4–1.7 s per face), so Sitr's extension replaced it with a distilled MobileNetV3. Part of the int8 graph falls back to the CPU on Apple silicon.

<a id="siglip2-zero-shot"></a>

### SigLIP2 zero-shot on body crops (base-patch16-256)

Zero-shot (CLIP-style) · Google DeepMind · 2025 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped

A general Apache-licensed image-text encoder asked 'man or not?' on whole-person crops, so it still works for back views and hidden faces. Shipped in Mubah as a fail-safe gate; our pick on Apple silicon, GPUs and servers.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 375M (image + text towers; the image tower is about 93M. Text prompts are embedded once, so only the image tower runs per crop. Larger so400m and giant variants exist.) |
| Input | Person (body) crop, 256 px; 12 prompts: 3 male ('a photo of a man', 'a man', 'an adult man') vs 9 non-male (woman, girl, boy, child, elderly woman, person seen from behind…) |
| Formats | pytorch, safetensors, onnx, transformers-js |
| Licence | Apache-2.0 — Pre-trained on Google's WebLI web data, which is not published. |
| Links | [weights](https://huggingface.co/google/siglip2-base-patch16-256) · [onnx](https://huggingface.co/onnx-community/siglip2-base-patch16-256-ONNX) · [paper](https://arxiv.org/abs/2502.14786) · [docs](https://github.com/haithamassoli/mubah/blob/main/docs/spikes/notes.md) |

**Reported results**

- women/non-male shown / men passed (fail-safe gate, p_male > 0.85) 0 leaks / 100 % men passed (Mubah calibration set: 35 Wikimedia Commons portraits (16 male, 19 non-male); also 0 leaks on 96 px and 48 px JPEG-q30 copies) — a tiny set; women-only mode threshold is uncalibrated · [source](https://github.com/haithamassoli/mubah/blob/main/docs/spikes/notes.md)
- unblurred-woman frames (release bar, Balanced preset) 0 (Mubah eval clips (3 synthetic, 2 real NASA clips judged frame by frame)) · [source](https://github.com/haithamassoli/mubah/blob/main/eval/README.md)

**Speed**

- M3 Mac, PyTorch MPS fp32, batch 8 (noisy under thermal load): about 29 crops/s · [source](https://github.com/haithamassoli/mubah/blob/main/docs/spikes/notes.md)

**Used in**: [Mubah](https://github.com/haithamassoli/mubah/blob/main/docs/decisions.md) (Shipped)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Calibrated on only 35 images, so real-world leak rates are unknown. By design it covers back-turned men too. Unreliable on cartoons. The threshold was set in fp32; re-check it before switching to fp16. Naqi's plan also lists a SigLIP2 B/32 + linear probe (estimated 21 ms int8 on a host CPU), never built.

<a id="awiros-person-attribute"></a>

### Awiros person-attribute-recognition (ConvNeXt V2 Tiny)

From the body / person crop · Awiros · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A body-attribute model measured on hard real CCTV crops, including night scenes. Useful mostly for its benchmark, which shows a general encoder plus a probe beating it.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 112 MB (ONNX) |
| Input | Person crop from CCTV; 17 attributes including gender |
| Formats | onnx |
| Licence | other / other (custom terms) <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — The model card licence is 'other'; read the terms before use. The 35,831-crop benchmark is gated. |
| Links | [weights](https://huggingface.co/Awiros/person-attribute-recognition) |

**Reported results**

- gender accuracy 91.57 % (Awiros real-world CCTV benchmark, 35,831 person crops, indoor and night) — same benchmark: a frozen PE-Core-G14 linear probe reached 96.00 % · [source](https://huggingface.co/Awiros/person-attribute-recognition)

<a id="openclip-zero-shot"></a>

### CLIP / OpenCLIP zero-shot (ViT-B/32, ViT-L/14)

Zero-shot (CLIP-style) · OpenAI; LAION / OpenCLIP · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The original image-text encoder, usable as a training-free 'woman or man' classifier with a ready transformers.js port. A baseline for the zero-shot family; prefer SigLIP2 or PE-Core for new work.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 151M (ViT-B/32, image + text; ViT-L/14 is larger) |
| Input | Image or person crop with text prompts such as 'a photo of a woman' / 'a photo of a man' |
| Formats | pytorch, onnx, transformers-js |
| Licence | MIT — Trained on web-scraped image-text pairs (OpenAI WIT, LAION-2B), with documented gender disparities. |
| Links | [code](https://github.com/mlfoundations/open_clip) · [weights](https://huggingface.co/laion/CLIP-ViT-B-32-laion2B-s34B-b79K) · [onnx](https://huggingface.co/Xenova/clip-vit-base-patch32) · [paper](https://arxiv.org/abs/2103.00020) |

**Reported results**

- zero-shot gender accuracy, full face / eyes only 95.54 % / up to 85.29 % after threshold re-alignment (Adience frontal faces (full and periocular crops)) — eyes-only predictions are strongly biased toward 'male', i.e. niqab-wearing women risk being labelled men · [source](https://arxiv.org/abs/2610.06102)
- linear-probe gender accuracy above 95 % for every race group (FairFace) · [source](https://arxiv.org/abs/2103.00020)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: On eyes-only crops it leans strongly toward 'male', the worst failure for veiled women. Scaling OpenCLIP data did not make gender predictions fairer. Calibrate the threshold per domain and use a prompt ensemble. Naqi set CLIP-style zero-shot aside on Android for ARM speed and bias, without measuring it.

<a id="dima806-man-woman-face"></a>

### dima806/man_woman_face_image_detection (ViT-B/16)

From a face crop · dima806 (Hugging Face) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A sibling of the FairFace ViT trained on an undocumented dataset. Only worth benchmarking against it; its high self-reported score is on its own split.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 85.8M · 343 MB (fp32 safetensors; no official ONNX) |
| Input | 224×224 face crop |
| Formats | safetensors |
| Licence | Apache-2.0 — Training data provenance is not stated. |
| Links | [weights](https://huggingface.co/dima806/man_woman_face_image_detection) |

**Reported results**

- accuracy (model card) 98.71 % (author's own split, 102,124 images) · [source](https://huggingface.co/dima806/man_woman_face_image_detection)

<a id="fastvlm-0-5b"></a>

### FastVLM 0.5B / 1.5B (Apple)

Small vision-language models · Apple · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Apple's VLM tuned for fast image encoding on iPhone and Mac, with MLX support. Research-only licence.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 760M |
| Input | Image + question |
| Formats | pytorch, mlx, tflite |
| Licence | Apple AMLR / Apple AMLR (research use) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> |
| Links | [weights](https://huggingface.co/apple/FastVLM-0.5B) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No published gender numbers on veiled people, back views or video. Safety-tuned VLMs may refuse or hedge on 'what is this person's gender', so measure the refusal rate as well as accuracy.

<a id="florence-2"></a>

### Florence-2 (base / large)

Small vision-language models · Microsoft · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A small MIT vision model that captions images and grounds phrases to boxes. It cannot answer questions, but a caption like 'a woman wearing a hijab' plus grounding can serve as an offline second opinion.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 230M (base 0.23B; large 0.78B) |
| Input | Image + task token (caption, detailed caption, phrase grounding); no free-form questions |
| Formats | pytorch, onnx, transformers-js |
| Licence | MIT |
| Links | [weights](https://huggingface.co/microsoft/Florence-2-base) · [onnx](https://huggingface.co/onnx-community/Florence-2-base-ft) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Gender must be parsed from captions, which is fragile. No published gender numbers on veiled people, back views or video. Safety-tuned VLMs may refuse or hedge on 'what is this person's gender', so measure the refusal rate as well as accuracy.

<a id="gemma-4-e2b"></a>

### Gemma 4 E2B / E4B

Small vision-language models · Google · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Google's on-device multimodal model, now Apache-licensed, with a transformers.js port. A candidate verifier for phones and browsers in offline jobs.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 5120M (E2B, including embeddings (about 2B effective)) |
| Input | Image + question |
| Formats | safetensors, onnx, transformers-js |
| Licence | Apache-2.0 — Its predecessor Gemma 3n E2B used the Gemma licence. |
| Links | [weights](https://huggingface.co/google/gemma-4-E2B-it) · [onnx](https://huggingface.co/onnx-community/gemma-4-E2B-it-ONNX) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No published gender numbers on veiled people, back views or video. Safety-tuned VLMs may refuse or hedge on 'what is this person's gender', so measure the refusal rate as well as accuracy.

<a id="inafaceanalyzer"></a>

### inaFaceAnalyzer (ResNet-50 age + gender)

From a face crop · INA (French National Audiovisual Institute) · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A face-gender toolkit built for analysing TV archives, with a full video pipeline and tracking. A useful reference design for offline video jobs.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — (ResNet-50 backbone) |
| Input | Face crops from video, with face tracking |
| Formats | keras, onnx |
| Licence | MIT / shipped with the package (licence not stated separately; unverified) <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> |
| Links | [code](https://github.com/ina-foss/inaFaceAnalyzer) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: The README claims competitive results with reduced bias, but we did not verify the numbers.

<a id="internvl3-5-1b"></a>

### InternVL3.5-1B

Small vision-language models · Shanghai AI Lab (OpenGVLab) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A 1B Apache VLM. An alternative desktop verifier to Moondream and Qwen3-VL.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 1060M |
| Input | Image + question |
| Formats | pytorch, safetensors |
| Licence | Apache-2.0 |
| Links | [weights](https://huggingface.co/OpenGVLab/InternVL3_5-1B) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No published gender numbers on veiled people, back views or video. Safety-tuned VLMs may refuse or hedge on 'what is this person's gender', so measure the refusal rate as well as accuracy.

<a id="pe-core-linear-probe"></a>

### Meta Perception Encoder (PE-Core) + linear probe

Zero-shot (CLIP-style) · Meta FAIR · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

An Apache-licensed image encoder family (T16 to G14) whose frozen features reach 96 % gender accuracy on hard body crops with only a linear head. The strongest evidence that encoder + probe works without faces.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | Person crop; a small linear head trained on frozen image features (or zero-shot with text prompts) |
| Formats | pytorch |
| Licence | Apache-2.0 |
| Links | [code](https://github.com/facebookresearch/perception_models) · [weights](https://huggingface.co/facebook/PE-Core-B16-224) · [docs](https://huggingface.co/facebook/PE-Core-G14-448) |

**Reported results**

- gender accuracy, frozen G14 + linear probe 96.00 % (Awiros real-world CCTV benchmark, 35,831 person crops, indoor and night) · [source](https://huggingface.co/Awiros/person-attribute-recognition)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: The 96 % is for the huge G14 model; the small T16/S16/B16 variants have no gender numbers and need our own probe and test. The probe has to be trained, ideally on LAGENDA (CC BY 2.0) bodies plus veiled examples.

<a id="mivolo-v1"></a>

### MiVOLO v1 (mivolo_d1, 224)

Face and body together · Layer Team, SaluteDevices (Kuprashevich, Tolstykh) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The first MiVOLO, at 224 px, lighter than v2 and published with body-only results. Try it where v2 is too slow; MiVOLO-Next has no released weights yet.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | 224×224 face and body crops |
| Formats | pytorch |
| Licence | Apache-2.0 / none stated (Google Drive release) <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — Treat the weights as non-commercial like v2. Trained on LAGENDA (CC BY 2.0) and IMDB-clean (academic). |
| Links | [code](https://github.com/WildChlamydia/MiVOLO) · [paper](https://arxiv.org/abs/2307.04616) |

**Reported results**

- gender accuracy, body only 96.48 % (IMDB-clean) — face + body 99.46 %; LAGENDA 97.36 %; FairFace 95.73 % · [source](https://github.com/WildChlamydia/MiVOLO)

<a id="moondream2"></a>

### Moondream 2

Small vision-language models · Vikhyat Korrapati (M87 Labs) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A 1.9B Apache VLM that answers questions and can point at or detect objects. A cheap desktop verifier for tracks the fast models are unsure about.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 1930M |
| Input | Image + question; also has point and detect skills |
| Formats | pytorch, safetensors, ggml |
| Licence | Apache-2.0 — Moondream 3 preview (9.27B MoE) uses a custom licence. |
| Links | [weights](https://huggingface.co/vikhyatk/moondream2) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No published gender numbers on veiled people, back views or video. Safety-tuned VLMs may refuse or hedge on 'what is this person's gender', so measure the refusal rate as well as accuracy.

<a id="ntqai-pedestrian-gender"></a>

### NTQAI pedestrian_gender_recognition (BEiT-base)

From the body / person crop · NTQ AI · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A permissive whole-body gender classifier with a ready ONNX file, trained on far-away pedestrians. A good offline body vote for desktops.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 86.2M · 365.3 MB (model.onnx fp32 (safetensors 346.8 MB); int8 quantization should bring it near 90 MB (not done)) |
| Input | 224×224 pedestrian crop |
| Formats | safetensors, onnx |
| Licence | Apache-2.0 — Trained on PETA, a research-only pedestrian dataset. A companion age model exists (NTQAI/pedestrian_age_recognition). |
| Links | [weights](https://huggingface.co/NTQAI/pedestrian_gender_recognition) |

**Reported results**

- accuracy 91.07 % (PETA eval) · [source](https://huggingface.co/NTQAI/pedestrian_gender_recognition)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: PETA is surveillance footage; no veiled people or social-media video. 365 MB is heavy for a browser until quantized.

<a id="paligemma2-3b"></a>

### PaliGemma 2 3B

Small vision-language models · Google · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A 3B vision-language base model meant for fine-tuning. Its FaceScan gender fine-tune shows what it can do; use it as a base for a body-gender fine-tune, not as-is.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 3030M |
| Input | 224 px image + text prompt |
| Formats | pytorch, safetensors |
| Licence | Gemma Terms of Use <img src="../../site/icons/file-text.svg" width="16" height="16" alt="Custom terms" title="Custom terms"> — Custom Gemma terms with a prohibited-use policy; read them before redistribution. |
| Links | [weights](https://huggingface.co/google/paligemma2-3b-pt-224) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No published gender numbers on veiled people, back views or video. Safety-tuned VLMs may refuse or hedge on 'what is this person's gender', so measure the refusal rate as well as accuracy.

<a id="qwen2-5-vl-3b"></a>

### Qwen2.5-VL-3B

Small vision-language models · Alibaba Qwen · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A capable small VLM with grounding, but the 3B size carries a research-only licence. Use Qwen3-VL-2B/4B (Apache) instead.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 3750M |
| Input | Image + question; can return boxes |
| Formats | pytorch, safetensors, ggml, mlx |
| Licence | Qwen Research License <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> |
| Links | [weights](https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No published gender numbers on veiled people, back views or video. Safety-tuned VLMs may refuse or hedge on 'what is this person's gender', so measure the refusal rate as well as accuracy.

<a id="qwen3-vl-2b"></a>

### Qwen3-VL-2B / 4B

Small vision-language models · Alibaba Qwen · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

An Apache VLM with strong grounding that can be asked 'is the person in the box a man, a woman, or unclear?'. A good GPU verifier for uncertain tracks in offline jobs.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 2130M (2B; the 4B is 4.44B) |
| Input | Image or video + question; can return boxes |
| Formats | pytorch, safetensors, ggml, mlx |
| Licence | Apache-2.0 |
| Links | [weights](https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No published gender numbers on veiled people, back views or video. Safety-tuned VLMs may refuse or hedge on 'what is this person's gender', so measure the refusal rate as well as accuracy.

<a id="qwen3-5-0-8b"></a>

### Qwen3.5-0.8B (multimodal)

Small vision-language models · Alibaba Qwen · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A sub-1B natively multimodal Apache model with a transformers.js ONNX port. The smallest VLM worth testing as an on-device second opinion.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 870M (0.8B; 2B (2.27B) and 4B sizes exist) |
| Input | Image + question |
| Formats | safetensors, onnx, transformers-js, ggml |
| Licence | Apache-2.0 |
| Links | [weights](https://huggingface.co/Qwen/Qwen3.5-0.8B) · [onnx](https://huggingface.co/onnx-community/Qwen3.5-0.8B-ONNX) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No published gender numbers on veiled people, back views or video. Safety-tuned VLMs may refuse or hedge on 'what is this person's gender', so measure the refusal rate as well as accuracy.

<a id="rethinking-par"></a>

### Rethinking of PAR (strong baselines)

From the body / person crop · Jian Jia et al. (valencebond) · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The standard research baseline for pedestrian attribute recognition, including a Female attribute. Useful for training a body-gender head of our own, not for shipping.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | Pedestrian crop, about 256×192 (unverified); ResNet-50 or ViT backbones |
| Formats | pytorch |
| Licence | none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — No licence in the repo; weights on Google Drive; trained on PA-100K / RAP / PETA (research only). |
| Links | [code](https://github.com/valencebond/Rethinking_of_PAR) · [paper](https://arxiv.org/abs/2107.03576) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No licence, so the weights cannot be redistributed. Only aggregate mA is reported, not Female accuracy.

<a id="syntheticbot-clip-face-attribute"></a>

### syntheticbot/clip-face-attribute-classifier (CLIP ViT-L/14)

From a face crop · syntheticbot (Hugging Face) · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A large CLIP ViT-L/14 fine-tune with the highest permissive FairFace gender score we found. An offline teacher or reference, not a live model.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 303M · 1210 MB (safetensors) |
| Input | 224×224 face crop |
| Formats | safetensors |
| Licence | Apache-2.0 — Fine-tuned from OpenAI CLIP ViT-L/14 (MIT) on FairFace (CC BY 4.0). |
| Links | [weights](https://huggingface.co/syntheticbot/clip-face-attribute-classifier) |

**Reported results**

- gender accuracy (model card) 96.38 % (FairFace) · [source](https://huggingface.co/syntheticbot/clip-face-attribute-classifier)

<a id="abhilash88-age-gender"></a>

### abhilash88/age-gender-prediction (ViT, UTKFace)

From a face crop · abhilash88 (Hugging Face) · 2025 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

A ViT that predicts age and gender, with a transformers.js port. UTKFace covers children and old people, but the data licence makes the weights hard to rely on.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 345 MB (fp32 ONNX (347 MB safetensors)) |
| Input | 224×224 face crop |
| Formats | pytorch, onnx, transformers-js |
| Licence | Apache-2.0 — Trained on UTKFace, which is licensed for non-commercial research only, so the Apache-2.0 label on the weights is doubtful. |
| Links | [weights](https://huggingface.co/abhilash88/age-gender-prediction) · [onnx](https://huggingface.co/onnx-community/age-gender-prediction-ONNX) |

**Reported results**

- gender accuracy (model card) 94.3 % (age MAE 4.5) (UTKFace) · [source](https://huggingface.co/abhilash88/age-gender-prediction)

**Used in**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Sitr rejected it because UTKFace is non-commercial. Large for a face model (345 MB).

<a id="deepface-gender"></a>

### DeepFace gender (VGG-Face)

From a face crop · Sefik Ilkin Serengil · 2020 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

A convenient Python wrapper that bundles detection, alignment and a VGG-Face gender head. Handy for quick offline experiments on a desktop, too heavy for anything else.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 537 MB (gender_model_weights.h5; .onnx and .pth copies exist) |
| Input | 224×224 face crop; DeepFace can call many detectors (RetinaFace, MediaPipe, YuNet, YOLO…) |
| Formats | keras, onnx, pytorch |
| Licence | MIT / inherited from training data (IMDB-WIKI, academic only) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — The README says model licences are inherited from their sources; IMDB-WIKI is for academic research only. |
| Links | [code](https://github.com/serengil/deepface) · [weights](https://github.com/serengil/deepface_models/releases) |

**Reported results**

- accuracy / precision / recall (author's tutorial) 97.44 % / 96.29 % / 95.05 % (author's test split) · [source](https://github.com/serengil/deepface)

**Used in**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Old (VGG-16, 537 MB) and trained on academic-only data. Sitr rejected VGG-Face derivatives on licence.

<a id="prithivmlmods-gender-classifier-mini"></a>

### prithivMLmods Gender-Classifier-Mini (SigLIP2 fine-tune)

From a face crop · prithivMLmods (Hugging Face) · 2025 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

A fine-tuned SigLIP2-base image tower with a gender head. Shows that SigLIP2 features carry gender well; a home-made probe on body crops is the more useful version.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 92.9M · 371.6 MB (fp32 safetensors (SigLIP2-base vision tower + head). The sibling Realistic-Gender-Classification is the same size (97.06 % on 3,200 portraits).) |
| Input | 224×224 image |
| Formats | safetensors |
| Licence | Apache-2.0 — Training data (myvision/gender-classification; 'realistic portraits' for the sibling model) could not be verified by Sitr. |
| Links | [weights](https://huggingface.co/prithivMLmods/Gender-Classifier-Mini) · [docs](https://huggingface.co/prithivMLmods/Realistic-Gender-Classification) |

**Reported results**

- accuracy (model card) 97.20 % (5,000 images of myvision/gender-classification) · [source](https://huggingface.co/prithivMLmods/Gender-Classifier-Mini)

**Used in**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Sitr rejected both prithivMLmods models: 372 MB is six times its 60 MB limit, and the training data is unverifiable. Trained on portraits, so full-body and video frames are untested.

<a id="rizvandwiki-gender-classification"></a>

### rizvandwiki/gender-classification (ViT, HuggingPics)

From a face crop · rizvandwiki (Hugging Face) · 2022 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

The most downloaded gender model on Hugging Face, with ready ONNX and TFLite ports. Avoid it as a default: it has no licence and unknown, scraped training data.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 85.8M · 49.7 MB (onnx-community q4f16 ONNX; fp32 343 MB; TFLite fp16 port of the -2 model 171.8 MB) |
| Input | 224×224 image |
| Formats | safetensors, onnx, transformers-js, tflite |
| Licence | none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — No licence on the model card; trained on images scraped from web search (HuggingPics). The TFLite port is of gender-classification-2 (99.11 % on its own small val set). |
| Links | [weights](https://huggingface.co/rizvandwiki/gender-classification) · [onnx](https://huggingface.co/onnx-community/gender-classification-ONNX) · [tflite](https://huggingface.co/SynthAIzer/gender-classification-tflite) |

**Reported results**

- accuracy (model card) 92.44 % (HuggingPics web-scraped val set) · [source](https://huggingface.co/rizvandwiki/gender-classification)

**Used in**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Sitr rejected it on licence and data grounds. Its score is on its own scraped validation set.

<a id="sitr-createml-gender"></a>

### Sitr Create ML scene print + logistic regression

From a face crop · Sitr project · 2026 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

A home-grown Apple-only classifier made with Create ML on top of the OS image features. Tiny to ship, but clearly weaker than a trained network.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | — (6.8 KB head plus the feature extractor built into the OS) |
| Input | 360×360 face crop, Apple platforms only |
| Formats | coreml |
| Licence | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — A 6.8 KB logistic-regression head of Sitr's own on top of Apple's built-in Vision feature print, which ships with macOS/iOS and cannot be taken elsewhere. Trained on FairFace 1.25 (CC BY 4.0). |
| Links | [docs](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md) |

**Reported results**

- accuracy / Unknown (P < 0.80) 88.9 % / 17.7 % (Sitr Commons set, 334 single-face images) — profile 73.0 %, child 82.6 %, hijab 94.8 %; FairFace 762 faces 87.3 % · [source](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md)

**Speed**

- M3 Mac, Core ML, CPU + Neural Engine (preliminary, noisy): 6.1–6.2 ms per crop · [source](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md)

**Used in**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/classifier.md) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Rejected by Sitr: 88.9 % accuracy with 17.7 % Unknown, and only 73 % on profile faces. Runs only where Apple's feature extractor exists.

<a id="aws-rekognition-gender"></a>

### AWS Rekognition DetectFaces (Gender)

From a face crop · Amazon Web Services · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The last big cloud API that still returns a gender label (Azure retired its own in 2023). A proprietary reference only; uploading private media defeats the point of an on-device filter.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> |
| Size | — |
| Input | Any image; returns Male/Female with a 0–100 confidence per detected face |
| Formats | api |
| Licence | proprietary <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — Paid cloud API: every image leaves the device. |
| Links | [docs](https://docs.aws.amazon.com/rekognition/latest/APIReference/API_Gender.html) |

**Reported results**

- average accuracy (third-party study) 79.49 % (arXiv 2305.03881 (worse on non-frontal faces)) — unverified · [source](https://arxiv.org/pdf/2305.03881)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: AWS says the label reflects appearance only and recommends a 99 % threshold for sensitive uses; its own docs show a long-haired man predicted female. Face only.

<a id="facescan-paligemma-gender"></a>

### FaceScanPaliGemma_Gender (NYU Abu Dhabi)

Small vision-language models · NYUAD ComNets · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

PaliGemma fine-tuned to answer face gender, from a university in the Gulf. Accurate on FairFace but a 3B model for a job a 17 MB CNN does nearly as well.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 2920M · 5850 MB (bf16 safetensors) |
| Input | 224 px face image + prompt |
| Formats | safetensors |
| Licence | Gemma Terms of Use <img src="../../site/icons/file-text.svg" width="16" height="16" alt="Custom terms" title="Custom terms"> — Gemma terms; the card says research purposes. |
| Links | [weights](https://huggingface.co/NYUAD-ComNets/FaceScanPaliGemma_Gender) |

**Reported results**

- accuracy / F1 95.8 % / 96 % (FairFace) · [source](https://huggingface.co/NYUAD-ComNets/FaceScanPaliGemma_Gender)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Face only, so it shares the face-model blind spots. No published gender numbers on veiled people, back views or video. Safety-tuned VLMs may refuse or hedge on 'what is this person's gender', so measure the refusal rate as well as accuracy.

<a id="llava-next-34b"></a>

### LLaVA-NeXT-34B (reference VLM)

Small vision-language models · LLaVA team · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A large open VLM that, in a 2024 study, judged gender better than any specialised model when faces were hidden. Proof that whole-body context works; a server-only verifier or labeller.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 34000M |
| Input | Image + question |
| Formats | pytorch |
| Licence | Apache-2.0 / depends on the Yi-34B base model licence <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — unverified; check the base model terms |
| Links | [weights](https://huggingface.co/liuhaotian/llava-v1.6-34b) · [paper](https://arxiv.org/abs/2403.02302) |

**Reported results**

- gender accuracy with the face hidden 97.82 % (NanoLAGENDA (faces hidden)) — same study: fine-tuned ShareGPT4V-13B 98.10 %, GPT-4o 96.92 %, MiVOLO v2 95.61 %; ChatGPT refused over 21 % of images and Gemini refused images of people · [source](https://arxiv.org/abs/2403.02302)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Errors in that study clustered on long-haired men. Server GPU only. No published gender numbers on veiled people, back views or video. Safety-tuned VLMs may refuse or hedge on 'what is this person's gender', so measure the refusal rate as well as accuracy.

<a id="openpar"></a>

### OpenPAR toolkit (PromptPAR, SequencePAR, LLM-PAR…)

From the body / person crop · Event-AHU (Xiao Wang et al.) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A research toolkit with the newest pedestrian-attribute methods, many built on CLIP. Worth a look for ideas, too heavy and too loosely licensed to ship.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | Pedestrian crop, 224 px; mostly CLIP ViT-L/14 backbones |
| Formats | pytorch |
| Licence | MIT / not stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — Checkpoints are partly on BaiduDrive/Dropbox without a stated licence; trained on research-only PAR datasets. |
| Links | [code](https://github.com/Event-AHU/OpenPAR) |

<a id="mivolo-v2"></a>

### MiVOLO v2 (face + body)

Face and body together · Layer Team, SaluteDevices (Kuprashevich, Tolstykh) · 2024 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

The strongest open model that decides from the body when no face is visible (95.6 % with faces hidden). Our pick for server GPUs, if non-commercial weights are acceptable.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 28.76M · 115 MB (fp32 safetensors; fp16 supported) |
| Input | 384×384 face crop and body crop stacked as 6 channels; either may be missing (body only works) |
| Formats | pytorch, safetensors |
| Licence | Apache-2.0 / CC BY-NC 4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — The matching person + face detector (yolov8x_person_face, 136.7 MB) is AGPL-3.0. A community ONNX (Sam-Apostel/mivolo-v2-age-onnx) exports the age head only and its Apache-2.0 tag conflicts with upstream. |
| Links | [code](https://github.com/WildChlamydia/MiVOLO) · [weights](https://huggingface.co/iitolstykh/mivolo_v2) · [paper](https://arxiv.org/abs/2403.02302) |

**Reported results**

- gender accuracy with no face visible 95.61 % (NanoLAGENDA (faces hidden)) · [source](https://arxiv.org/abs/2403.02302)
- gender accuracy, face + body 97.99 % (LAGENDA), 97.5 % (FairFace), 97.39 % (Adience) (LAGENDA / FairFace / Adience) — LAGENDA and Adience (face) from the GitHub README; FairFace from the 2024 paper (arXiv 2403.02302). The Hugging Face card lists only Adience, 97.3 %. · [source](https://github.com/WildChlamydia/MiVOLO)

**Speed**

- M3 Mac, PyTorch fp32 on MPS (col2im falls back to CPU), warm median: 80.42 ms per crop; a whole Short took 37.44 s vs 0.29 s for InsightFace genderage · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)

**Used in**: [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/decision-ios.md) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Naqi rejected it for iPhone: Core ML export fails (col2im), and on an M3 it was about 130 times slower than genderage per video. Upstream says ONNX works poorly with batches and TensorRT/OpenVINO export is impossible. Known weak spots: hair-length cues, children, small crops. Not yet measured on hijab or niqab.
<!-- END GENERATED: details -->
