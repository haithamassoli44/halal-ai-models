<p align="center"><b>English</b> · <a href="built-in.ar.md">العربية</a></p>

# Built-in models by platform

Some models don't need to be downloaded or shipped with your app. Apple puts them in iOS and macOS, Google puts them
in Android (AICore) or delivers them through Google Play services, and Chrome and Windows ship their own. This page
lists every one in the catalogue, grouped by platform. In the category tables they carry a badge:
🍎 Apple · 🤖 Android · 🧭 browser · 🪟 Windows.

On the [interactive table](https://haithamassoli44.github.io/halal-ai-models/?platform=*) use the **Built into**
filter.

## Why use them

- **Nothing to download.** The app stays small and works the first time it opens.
- **Fast on that device.** The vendor tunes them for its own chips (Apple Neural Engine, Pixel TPU, Copilot+ NPU).
- **Free**, and the vendor updates them with the OS.

## What to watch for

- **Black box.** No published accuracy, no training data, and you can't fix a mistake. Measure them on your own
  clips before you trust them (the [bench](../bench/README.md) has a slot for each).
- **They change between OS versions.** Naqi found Apple Vision face detection revision 4 (iOS 27) slower than
  revision 3 and finding slightly fewer faces. Pin the revision when the API allows it.
- **One platform only.** You need another model elsewhere. Naqi uses ML Kit on Android, Apple Vision on Apple
  devices and YuNet on Windows and the web.
- **Some are gated.** By a user setting (Sensitive Content Analysis), an entitlement, a device list (Gemini Nano,
  Apple Intelligence, Copilot+ PCs), a region or a language.
- **Terms of service.** Licence class is 🔒 proprietary: free to call, but not yours to copy. ML Kit is a closed
  SDK, so an app that uses it can't be published on F-Droid.

## Where the model comes from

| Delivery | Meaning |
|---|---|
| In the OS | Part of iOS / macOS / Windows / Android AICore. Nothing in your app. |
| Google Play services | Google Play services downloads and updates the model; your app only has a small client. Not available on phones without Google services (e.g. Huawei, some Chinese ROMs). |
| Bundled by the vendor SDK | A free closed SDK (ML Kit) puts the model inside your app. Works without Google services but adds a few MB. |
| In the browser | Shipped with Chrome or Edge. Usually desktop only and behind a flag or origin trial at first. |

## What each platform covers

<!-- BEGIN GENERATED: coverage -->
| Category | 🍎 Apple (iOS, iPadOS, macOS) | 🤖 Android | 🧭 Browser built-in | 🪟 Windows |
|---|---|---|---|---|
| 🎵 Music removal | [Apple AUAudioMix (system audio unit)](../categories/01-music-removal/README.md#apple-auaudiomix), [Apple AUSoundIsolation (Voice Isolation)](../categories/01-music-removal/README.md#apple-ausoundisolation) | — | — | — |
| 🔎 Music detection | [Apple SoundAnalysis built-in classifier](../categories/02-music-detection/README.md#apple-soundanalysis) | — | [Chrome Prompt API with audio input (Gemini Nano)](../categories/02-music-detection/README.md#chrome-prompt-api-audio) | — |
| 🚻 Gender recognition (image) | [Apple Foundation Models image input (gender question)](../categories/03-gender-recognition/README.md#apple-foundation-models-gender) | [ML Kit GenAI Image Description API](../categories/03-gender-recognition/README.md#mlkit-genai-image-description), [ML Kit GenAI Prompt API (Gemini Nano on AICore)](../categories/03-gender-recognition/README.md#mlkit-genai-prompt) | [Chrome Prompt API with image input (Gemini Nano)](../categories/03-gender-recognition/README.md#chrome-prompt-api) | — |
| 🙂 Face detection (for face blurring) | [Apple Vision face detection](../categories/04-face-detection/README.md#apple-vision-face), [Google ML Kit Face Detection](../categories/04-face-detection/README.md#mlkit-face) | [Google ML Kit Face Detection](../categories/04-face-detection/README.md#mlkit-face) | [Shape Detection API FaceDetector (browser)](../categories/04-face-detection/README.md#shape-detection-face) | [Windows.Media.FaceAnalysis FaceDetector](../categories/04-face-detection/README.md#windows-face-analysis) |
| 🧍 Person detection & segmentation (for body blurring) | [Apple Vision human body pose (DetectHumanBodyPoseRequest)](../categories/05-person-segmentation/README.md#apple-vision-body-pose), [Apple Vision human rectangles (VNDetectHumanRectanglesRequest)](../categories/05-person-segmentation/README.md#apple-vision-human-rectangles), [Apple Vision person segmentation (VNGeneratePersonSegmentationRequest)](../categories/05-person-segmentation/README.md#apple-vision-person-segmentation), [Apple Vision subject lifting (GenerateForegroundInstanceMaskRequest)](../categories/05-person-segmentation/README.md#apple-vision-foreground-instance-mask), [ML Kit Pose Detection](../categories/05-person-segmentation/README.md#mlkit-pose-detection), [ML Kit Selfie Segmentation](../categories/05-person-segmentation/README.md#mlkit-selfie-segmentation), [Apple Vision person instance masks (VNGeneratePersonInstanceMaskRequest)](../categories/05-person-segmentation/README.md#apple-vision-person-instance-mask), [Apple Vision tap-to-segment (GenerateIterativeSegmentationRequest)](../categories/05-person-segmentation/README.md#apple-vision-iterative-segmentation) | [ML Kit Pose Detection](../categories/05-person-segmentation/README.md#mlkit-pose-detection), [ML Kit Selfie Segmentation](../categories/05-person-segmentation/README.md#mlkit-selfie-segmentation), [ML Kit Subject Segmentation](../categories/05-person-segmentation/README.md#mlkit-subject-segmentation) | — | [Windows AI Image Foreground Extractor (ImageForegroundExtractor)](../categories/05-person-segmentation/README.md#windows-image-foreground-extractor), [Windows AI Image Object Extractor (ImageObjectExtractor)](../categories/05-person-segmentation/README.md#windows-image-object-extractor) |
| 🎯 Tracking (keep covers stable in video) | [ML Kit face tracking IDs (enableTracking)](../categories/06-tracking/README.md#mlkit-face-tracking), [Apple Vision object tracking (VNTrackObjectRequest)](../categories/06-tracking/README.md#apple-vision-track-object), [ML Kit Object Detection & Tracking (STREAM_MODE IDs)](../categories/06-tracking/README.md#mlkit-object-tracking) | [ML Kit face tracking IDs (enableTracking)](../categories/06-tracking/README.md#mlkit-face-tracking), [ML Kit Object Detection & Tracking (STREAM_MODE IDs)](../categories/06-tracking/README.md#mlkit-object-tracking) | — | — |
| 🚫 Immodest / NSFW scene detection | [Apple Foundation Models image input (modesty check)](../categories/07-nsfw/README.md#apple-foundation-models-modesty), [Apple SensitiveContentAnalysis](../categories/07-nsfw/README.md#apple-sensitive-content-analysis), [Apple Vision image classifier (ClassifyImageRequest)](../categories/07-nsfw/README.md#apple-vision-classify-image), [ML Kit Image Labeling (base model)](../categories/07-nsfw/README.md#mlkit-image-labeling) | [Android ContentSafetyManager (SafetyCore)](../categories/07-nsfw/README.md#android-content-safety), [ML Kit GenAI Prompt API as a modesty check (Gemini Nano)](../categories/07-nsfw/README.md#mlkit-genai-prompt-nsfw), [ML Kit Image Labeling (base model)](../categories/07-nsfw/README.md#mlkit-image-labeling) | [Chrome Prompt API as a modesty check (Gemini Nano)](../categories/07-nsfw/README.md#chrome-prompt-api-nsfw) | [Windows AI Image Description (ImageDescriptionGenerator)](../categories/07-nsfw/README.md#windows-image-description) |
| 🗣️ Voice gender | [Apple Speech voice analytics (SFVoiceAnalytics pitch)](../categories/08-voice-gender/README.md#apple-speech-voice-analytics) | — | — | — |
<!-- END GENERATED: coverage -->

## What is not built in

- **Gender from an image: no platform has a dedicated API.** You can only ask a general vision-language model
  ("man or woman?"): Apple Foundation Models, Gemini Nano through ML Kit, or Chrome's Prompt API. Apple's acceptable-use
  rules forbid inferring sensitive attributes from biometric data, so Naqi left it out. Plan to ship your own model.
- **Music removal: Apple only, and neither option fits well.** AUSoundIsolation is a speech enhancer and damaged
  Qur'an recitation in Naqi's test. AUAudioMix is new and untested. Android, Windows and the browser ship nothing.
- **Music detection:** Apple's SoundAnalysis has music, singing and speech classes. Chrome's Prompt API can listen to
  audio, but only on a desktop with a GPU. Android and Windows have nothing.
- **Immodest scenes:** the system safety checks (Apple Sensitive Content Analysis, Android ContentSafetyManager) look
  for nudity only, work only after the user turns them on, and give no score. Clothed but immodest scenes need a
  vision-language prompt or your own classifier.
- **Voice gender:** only a pitch reading on Apple (voice analytics from speech recognition). Nothing elsewhere.
- **Faces and bodies:** well covered on Apple. Android has ML Kit face detection, but its pose detector finds one person
  per image and selfie segmentation is meant for one person near the camera, so crowds need your own detector.
- **Gemini Nano (ML Kit GenAI) terms** are for users 18 and over and forbid apps likely to be used by children. Check
  this before using it in a family filter.

## The list

<!-- BEGIN GENERATED: platforms -->
<a id="apple"></a>

### 🍎 Apple (iOS, iPadOS, macOS) (22)

| Category | Model | Delivery | Requires | 📱 | 🌐 | 💻 | 🎮 | ☁️ | Status |
|---|---|---|---|---|---|---|---|---|---|
| 🎵 Music removal | [Apple AUAudioMix (system audio unit)](../categories/01-music-removal/README.md#apple-auaudiomix) | In the OS | iOS 26+, macOS 26+ | 🟡 | ❌ | 🟡 | 🟡 | ❌ | ⚪ Candidate |
| 🎵 Music removal | [Apple AUSoundIsolation (Voice Isolation)](../categories/01-music-removal/README.md#apple-ausoundisolation) | In the OS | iOS 16+, macOS 13+ (HighQualityVoice: iOS 18+, macOS 15+) | ✅ | ❌ | ✅ | ✅ | ❌ | 🔴 Rejected |
| 🔎 Music detection | [Apple SoundAnalysis built-in classifier](../categories/02-music-detection/README.md#apple-soundanalysis) | In the OS | iOS 15+, macOS 12+ | ✅ | ❌ | 🟡 | ✅ | ❌ | ⚪ Candidate |
| 🚻 Gender recognition (image) | [Apple Foundation Models image input (gender question)](../categories/03-gender-recognition/README.md#apple-foundation-models-gender) | In the OS | iOS 27+, iPadOS 27+, macOS 27+; Apple Intelligence device (iPhone 15 Pro or later, iPad or Mac with M1 or later) | 🟡 | ❌ | ❌ | 🟡 | ❌ | ⚪ Candidate |
| 🙂 Face detection (for face blurring) | [Apple Vision face detection](../categories/04-face-detection/README.md#apple-vision-face) | In the OS | iOS 11+, macOS 10.13+ | ✅ | ❌ | 🟡 | ✅ | ❌ | 🟢 Shipped |
| 🙂 Face detection (for face blurring) | [Google ML Kit Face Detection](../categories/04-face-detection/README.md#mlkit-face) | Bundled by the vendor SDK | Android 5+ or iOS; optional unbundled model via Google Play services | ✅ | ❌ | ❌ | ❌ | ❌ | 🟢 Shipped |
| 🧍 Person detection & segmentation (for body blurring) | [Apple Vision human body pose (DetectHumanBodyPoseRequest)](../categories/05-person-segmentation/README.md#apple-vision-body-pose) | In the OS | iOS 14+, macOS 11+ (revision 2 with hands: iOS 18+, macOS 15+) | ✅ | ❌ | 🟡 | ✅ | ❌ | 🔵 Measured |
| 🧍 Person detection & segmentation (for body blurring) | [Apple Vision human rectangles (VNDetectHumanRectanglesRequest)](../categories/05-person-segmentation/README.md#apple-vision-human-rectangles) | In the OS | iOS 13+, macOS 10.15+ (full body from iOS 15) | ✅ | ❌ | 🟡 | ✅ | ❌ | 🔵 Measured |
| 🧍 Person detection & segmentation (for body blurring) | [Apple Vision person segmentation (VNGeneratePersonSegmentationRequest)](../categories/05-person-segmentation/README.md#apple-vision-person-segmentation) | In the OS | iOS 15+, macOS 12+ | ✅ | ❌ | 🟡 | ✅ | ❌ | 🔵 Measured |
| 🧍 Person detection & segmentation (for body blurring) | [Apple Vision subject lifting (GenerateForegroundInstanceMaskRequest)](../categories/05-person-segmentation/README.md#apple-vision-foreground-instance-mask) | In the OS | iOS 17+, macOS 14+ | 🟡 | ❌ | 🟡 | 🟡 | ❌ | ⚪ Candidate |
| 🧍 Person detection & segmentation (for body blurring) | [ML Kit Pose Detection](../categories/05-person-segmentation/README.md#mlkit-pose-detection) | Bundled by the vendor SDK | Android 6+ (API 23); iOS through the ML Kit pod | ✅ | ❌ | ❌ | ❌ | ❌ | ⚪ Candidate |
| 🧍 Person detection & segmentation (for body blurring) | [ML Kit Selfie Segmentation](../categories/05-person-segmentation/README.md#mlkit-selfie-segmentation) | Bundled by the vendor SDK | Android 5+ or iOS | ✅ | ❌ | ❌ | ❌ | ❌ | ⚪ Candidate |
| 🧍 Person detection & segmentation (for body blurring) | [Apple Vision person instance masks (VNGeneratePersonInstanceMaskRequest)](../categories/05-person-segmentation/README.md#apple-vision-person-instance-mask) | In the OS | iOS 17+, macOS 14+ | 🟡 | ❌ | 🟡 | 🟡 | ❌ | 🔴 Rejected |
| 🧍 Person detection & segmentation (for body blurring) | [Apple Vision tap-to-segment (GenerateIterativeSegmentationRequest)](../categories/05-person-segmentation/README.md#apple-vision-iterative-segmentation) | In the OS | iOS 27+, macOS 27+; the OS downloads the model on first use | ❔ | ❌ | ❔ | ❔ | ❌ | ⚪ Candidate |
| 🎯 Tracking (keep covers stable in video) | [ML Kit face tracking IDs (enableTracking)](../categories/06-tracking/README.md#mlkit-face-tracking) | Bundled by the vendor SDK | Android 5+ or iOS | ✅ | ❌ | ❌ | ❌ | ❌ | 🟢 Shipped |
| 🎯 Tracking (keep covers stable in video) | [Apple Vision object tracking (VNTrackObjectRequest)](../categories/06-tracking/README.md#apple-vision-track-object) | In the OS | iOS 11+, macOS 10.13+ | ✅ | ❌ | 🟡 | ✅ | ❌ | ⚪ Candidate |
| 🎯 Tracking (keep covers stable in video) | [ML Kit Object Detection & Tracking (STREAM_MODE IDs)](../categories/06-tracking/README.md#mlkit-object-tracking) | Bundled by the vendor SDK | Android 6+ (API 23); iOS through the ML Kit pod | 🟡 | ❌ | ❌ | ❌ | ❌ | ⚪ Candidate |
| 🚫 Immodest / NSFW scene detection | [Apple Foundation Models image input (modesty check)](../categories/07-nsfw/README.md#apple-foundation-models-modesty) | In the OS | iOS 27+, iPadOS 27+, macOS 27+; Apple Intelligence device (iPhone 15 Pro or later, iPad or Mac with M1 or later) | 🟡 | ❌ | ❌ | 🟡 | ❌ | ⚪ Candidate |
| 🚫 Immodest / NSFW scene detection | [Apple SensitiveContentAnalysis](../categories/07-nsfw/README.md#apple-sensitive-content-analysis) | In the OS | iOS 17+, macOS 14+; app entitlement and the user's Sensitive Content Warning setting | 🟡 | ❌ | 🟡 | 🟡 | ❌ | ⚪ Candidate |
| 🚫 Immodest / NSFW scene detection | [Apple Vision image classifier (ClassifyImageRequest)](../categories/07-nsfw/README.md#apple-vision-classify-image) | In the OS | iOS 13+, macOS 10.15+ | ✅ | ❌ | 🟡 | ✅ | ❌ | ⚪ Candidate |
| 🚫 Immodest / NSFW scene detection | [ML Kit Image Labeling (base model)](../categories/07-nsfw/README.md#mlkit-image-labeling) | Google Play services | Android 6+ (API 23) with Google Play services; iOS bundles the model | ✅ | ❌ | ❌ | ❌ | ❌ | ⚪ Candidate |
| 🗣️ Voice gender | [Apple Speech voice analytics (SFVoiceAnalytics pitch)](../categories/08-voice-gender/README.md#apple-speech-voice-analytics) | In the OS | iOS 14.5+, macOS 11.3+ (SFSpeechRecognitionMetadata); speech-recognition permission | 🟡 | ❌ | 🟡 | 🟡 | ❌ | ⚪ Candidate |

<a id="android"></a>

### 🤖 Android (11)

| Category | Model | Delivery | Requires | 📱 | 🌐 | 💻 | 🎮 | ☁️ | Status |
|---|---|---|---|---|---|---|---|---|---|
| 🚻 Gender recognition (image) | [ML Kit GenAI Image Description API](../categories/03-gender-recognition/README.md#mlkit-genai-image-description) | In the OS | Android 8+ (API 26) on an AICore device with Gemini Nano (Pixel 9/10/11, Galaxy S25/S26, other recent flagships) | 🟡 | ❌ | ❌ | ❌ | ❌ | ⚪ Candidate |
| 🚻 Gender recognition (image) | [ML Kit GenAI Prompt API (Gemini Nano on AICore)](../categories/03-gender-recognition/README.md#mlkit-genai-prompt) | In the OS | Android 8+ (API 26) on an AICore device with Gemini Nano (Pixel 9/10/11, Galaxy S25/S26, other recent flagships) | 🟡 | ❌ | ❌ | ❌ | ❌ | ⚪ Candidate |
| 🙂 Face detection (for face blurring) | [Google ML Kit Face Detection](../categories/04-face-detection/README.md#mlkit-face) | Bundled by the vendor SDK | Android 5+ or iOS; optional unbundled model via Google Play services | ✅ | ❌ | ❌ | ❌ | ❌ | 🟢 Shipped |
| 🧍 Person detection & segmentation (for body blurring) | [ML Kit Pose Detection](../categories/05-person-segmentation/README.md#mlkit-pose-detection) | Bundled by the vendor SDK | Android 6+ (API 23); iOS through the ML Kit pod | ✅ | ❌ | ❌ | ❌ | ❌ | ⚪ Candidate |
| 🧍 Person detection & segmentation (for body blurring) | [ML Kit Selfie Segmentation](../categories/05-person-segmentation/README.md#mlkit-selfie-segmentation) | Bundled by the vendor SDK | Android 5+ or iOS | ✅ | ❌ | ❌ | ❌ | ❌ | ⚪ Candidate |
| 🧍 Person detection & segmentation (for body blurring) | [ML Kit Subject Segmentation](../categories/05-person-segmentation/README.md#mlkit-subject-segmentation) | Google Play services | Android with Google Play services (beta) | 🟡 | ❌ | ❌ | ❌ | ❌ | ⚪ Candidate |
| 🎯 Tracking (keep covers stable in video) | [ML Kit face tracking IDs (enableTracking)](../categories/06-tracking/README.md#mlkit-face-tracking) | Bundled by the vendor SDK | Android 5+ or iOS | ✅ | ❌ | ❌ | ❌ | ❌ | 🟢 Shipped |
| 🎯 Tracking (keep covers stable in video) | [ML Kit Object Detection & Tracking (STREAM_MODE IDs)](../categories/06-tracking/README.md#mlkit-object-tracking) | Bundled by the vendor SDK | Android 6+ (API 23); iOS through the ML Kit pod | 🟡 | ❌ | ❌ | ❌ | ❌ | ⚪ Candidate |
| 🚫 Immodest / NSFW scene detection | [Android ContentSafetyManager (SafetyCore)](../categories/07-nsfw/README.md#android-content-safety) | In the OS | Android 17 QPR2 (API 37.2) and a content-safety provider such as Android System SafetyCore | 🟡 | ❌ | ❌ | ❌ | ❌ | ⚪ Candidate |
| 🚫 Immodest / NSFW scene detection | [ML Kit GenAI Prompt API as a modesty check (Gemini Nano)](../categories/07-nsfw/README.md#mlkit-genai-prompt-nsfw) | In the OS | Android 8+ (API 26) on an AICore device with Gemini Nano (Pixel 9/10/11, Galaxy S25/S26, other recent flagships) | 🟡 | ❌ | ❌ | ❌ | ❌ | ⚪ Candidate |
| 🚫 Immodest / NSFW scene detection | [ML Kit Image Labeling (base model)](../categories/07-nsfw/README.md#mlkit-image-labeling) | Google Play services | Android 6+ (API 23) with Google Play services; iOS bundles the model | ✅ | ❌ | ❌ | ❌ | ❌ | ⚪ Candidate |

<a id="web"></a>

### 🧭 Browser built-in (4)

| Category | Model | Delivery | Requires | 📱 | 🌐 | 💻 | 🎮 | ☁️ | Status |
|---|---|---|---|---|---|---|---|---|---|
| 🔎 Music detection | [Chrome Prompt API with audio input (Gemini Nano)](../categories/02-music-detection/README.md#chrome-prompt-api-audio) | In the browser | Desktop Chrome 148+ with a GPU of more than 4 GB VRAM (audio input needs a GPU); 22 GB free disk | ❌ | 🟡 | ❌ | 🟡 | ❌ | ⚪ Candidate |
| 🚻 Gender recognition (image) | [Chrome Prompt API with image input (Gemini Nano)](../categories/03-gender-recognition/README.md#chrome-prompt-api) | In the browser | Desktop Chrome 148+ on Windows 10/11, macOS 13+, Linux or Chromebook Plus; GPU with >4 GB VRAM or 16 GB RAM and 4 cores; 22 GB free disk | ❌ | 🟡 | 🟡 | 🟡 | ❌ | ⚪ Candidate |
| 🙂 Face detection (for face blurring) | [Shape Detection API FaceDetector (browser)](../categories/04-face-detection/README.md#shape-detection-face) | In the browser | Chrome behind an experimental flag; uses the OS face detector underneath | 🟡 | 🟡 | ❌ | ❌ | ❌ | ⚪ Candidate |
| 🚫 Immodest / NSFW scene detection | [Chrome Prompt API as a modesty check (Gemini Nano)](../categories/07-nsfw/README.md#chrome-prompt-api-nsfw) | In the browser | Desktop Chrome 148+ on Windows 10/11, macOS 13+, Linux or Chromebook Plus; GPU with >4 GB VRAM or 16 GB RAM and 4 cores; 22 GB free disk | ❌ | 🟡 | 🟡 | 🟡 | ❌ | ⚪ Candidate |

<a id="windows"></a>

### 🪟 Windows (4)

| Category | Model | Delivery | Requires | 📱 | 🌐 | 💻 | 🎮 | ☁️ | Status |
|---|---|---|---|---|---|---|---|---|---|
| 🙂 Face detection (for face blurring) | [Windows.Media.FaceAnalysis FaceDetector](../categories/04-face-detection/README.md#windows-face-analysis) | In the OS | Windows 10+ | ❌ | ❌ | ✅ | ✅ | ❌ | ⚪ Candidate |
| 🧍 Person detection & segmentation (for body blurring) | [Windows AI Image Foreground Extractor (ImageForegroundExtractor)](../categories/05-person-segmentation/README.md#windows-image-foreground-extractor) | In the OS | Windows 11 Copilot+ PC (NPU); Windows App SDK 2.0 experimental only; packaged app with the systemAIModels capability | ❌ | ❌ | 🟡 | ❌ | ❌ | ⚪ Candidate |
| 🧍 Person detection & segmentation (for body blurring) | [Windows AI Image Object Extractor (ImageObjectExtractor)](../categories/05-person-segmentation/README.md#windows-image-object-extractor) | In the OS | Windows 11 Copilot+ PC (NPU); Windows App SDK 1.7+; packaged app with the systemAIModels capability | ❌ | ❌ | 🟡 | ❌ | ❌ | ⚪ Candidate |
| 🚫 Immodest / NSFW scene detection | [Windows AI Image Description (ImageDescriptionGenerator)](../categories/07-nsfw/README.md#windows-image-description) | In the OS | Windows 11 Copilot+ PC (NPU); Windows App SDK 1.7+; packaged app with the systemAIModels capability | ❌ | ❌ | 🟡 | ❌ | ❌ | ⚪ Candidate |
<!-- END GENERATED: platforms -->
