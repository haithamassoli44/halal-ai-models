<p align="center"><b>English</b> · <a href="README.ar.md">العربية</a></p>

# <img src="../../site/icons/scan-face.svg" width="28" height="28" alt="Face detection (for face blurring)" title="Face detection (for face blurring)"> Face detection (for face blurring)

> Find every face in a frame so it can be blurred or covered.

[← All categories](../../README.md) · [How to choose](../../docs/choosing.md) · [Device tiers](../../docs/device-tiers.md)

## What it is for

Many Muslims lower their gaze from the faces of people they are not allowed to look at, most often the faces of
non-mahram women. On screen that means covering faces as they appear: in a film, a news clip, a vlog or a video call.
A face detector finds every face in a frame and returns a box, so the face can be blurred or blocked out while the rest
of the scene stays watchable. In Naqi the same boxes also feed a gender classifier, so a user can cover only women's or
only men's faces ([gender recognition](../03-gender-recognition/README.md)).

"Good" here means **no exposed face-seconds**: every face is covered in every frame, including small, side-on and
partly hidden ones, without covering so much junk that the video becomes useless. Missing a face is worse than covering
a lamp. The public benchmark closest to this is the *hard* split of WIDER FACE (small, blurred and occluded faces), but
the number that matters is the one Naqi plans to measure: exposed face-seconds per minute of video at a fixed
false-cover rate.

**Face blur is the light option.** A face detector does not see a face behind a niqab (only the eyes show), the back of
a head, or a person far away, and it never covers hair or body. If the goal is strict covering, use
[person detection and segmentation](../05-person-segmentation/README.md) to cover the whole person, and keep face blur
for users who only want faces hidden.

## Where it sits in a pipeline

```mermaid
flowchart LR
  A[Decoded frame<br/>5–10 fps] --> B[Face detector]
  B --> C[Tracker<br/>join, pad, hold]
  C --> D{Cover whom?}
  D -->|everyone| F[Blur or cover]
  D -->|women or men only| E[Gender classifier<br/>per track] --> F
```

- **Before:** the frame is decoded and scaled. The detector's input size decides the smallest face it can see, so do
  not shrink a 1080p frame to 320 px and expect to find faces in a crowd.
- **After:** a [tracker](../06-tracking/README.md) joins boxes from frame to frame, pads them and keeps the cover on for
  a short time after the last detection, so a face that is missed for one frame does not flash. Naqi's server holds a
  cover 900 ms after the last sighting and starts it 300 ms early. Then an optional gender vote per track, then the
  blur.
- **Next to it:** a person detector for body covering and a whole-frame NSFW gate. They catch what a face detector
  cannot.

## Quick picks

Our current recommendation for each device. "Candidate" picks are educated guesses until we benchmark them.

<!-- BEGIN GENERATED: picks -->
| Device | Recommended |
|---|---|
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> Phone | [Apple Vision face detection](#apple-vision-face) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)">, [Google ML Kit Face Detection](#mlkit-face) <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"><img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> |
| <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> Browser | [YuNet 2023mar (OpenCV Zoo)](#yunet) |
| <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> Desktop CPU | [YuNet 2023mar (OpenCV Zoo)](#yunet) |
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> GPU / Apple silicon | [Apple Vision face detection](#apple-vision-face) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)">, [SCRFD-10G (InsightFace det_10g)](#scrfd-10g) |
| <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> Server GPU | [SCRFD-10G (InsightFace det_10g)](#scrfd-10g) |
<!-- END GENERATED: picks -->

## By the lightest device each model runs well on

<!-- BEGIN GENERATED: by-tier -->
- <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> **Phone**: [Apple Vision face detection](#apple-vision-face) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)">, [Google ML Kit Face Detection](#mlkit-face) <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"><img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)">, [YuNet 2023mar (OpenCV Zoo)](#yunet), [BlazeFace full-range (and sparse)](#blazeface-full-range), [BlazeFace short-range (MediaPipe)](#blazeface-short), [CenterFace](#centerface), [deepghs anime_face_detection (YOLOv8 n / s)](#deepghs-anime-face), [lbpcascade_animeface](#lbpcascade-animeface), [libfacedetection (CNN, C++)](#libfacedetection), [Lightweight-Face-Detection (Qualcomm AI Hub)](#qualcomm-lightweight-face), [MediaPipe Face Detector task](#mediapipe-face-detector), [OpenCV Haar cascade (frontal face)](#opencv-haar-face), [RetinaFace MobileNet-0.25](#retinaface-mnet025), [SCRFD-2.5G](#scrfd-2.5g), [SCRFD-500M](#scrfd-500m), [Shape Detection API FaceDetector (browser)](#shape-detection-face) <img src="../../site/icons/compass.svg" width="16" height="16" alt="Browser built-in" title="Browser built-in">, [Ultra-Light-Fast-Generic-Face-Detector-1MB (slim / RFB)](#ulfg-1mb), [YOLO face detection 320 (wesjos)](#yolo-face-320), [YOLO-face family (YOLO11 / 12 / 26, akanametov)](#yolo26n-face), [YOLOv5-Face (n-0.5 to l)](#yolov5-face), [YOLOv8n-face](#yolov8n-face), [YuNet 2026may (dynamic input)](#yunet-2026may)
- <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> **Browser**: [face-api.js (TinyFaceDetector / SSD MobileNetV1)](#face-api-js), [vladmandic/human (BlazeFace-back + FaceMesh)](#human-js)
- <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> **Desktop CPU**: [SCRFD-10G (InsightFace det_10g)](#scrfd-10g), [DamoFD (0.5G / 2.5G / 10G / 34G)](#damofd), [Windows.Media.FaceAnalysis FaceDetector](#windows-face-analysis) <img src="../../site/icons/windows.svg" width="16" height="16" alt="Windows" title="Windows">
- <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> **GPU / Apple silicon**: [anime-face-detector (hysts)](#hysts-anime-face-detector), [dlib face detectors (HOG and MMOD CNN)](#dlib-face), [MTCNN](#mtcnn), [RetinaFace ResNet-50](#retinaface-r50), [SCRFD-34G](#scrfd-34g), [YOLO Face+Person Detector (YOLOv8x)](#yolo-face-person), [yolov8_animeface (YOLOv8x6)](#yolov8-animeface)
- <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> **Server GPU**: [DSFD (Dual Shot Face Detector)](#dsfd)
- <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> **Unknown (no released weights or no reports yet)**: [FDLite](#fdlite), [Niqab-Face detector and dataset](#niqab-face-detector)
<!-- END GENERATED: by-tier -->

## Comparison

<!-- BEGIN GENERATED: table -->
| Model | Type | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> | <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> | <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> | <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> | <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> | Size | Headline result | Licence | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| [Apple Vision face detection](#apple-vision-face) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> | Built-in platform APIs | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | smallest faces found 17–23 px long side (5.7% of a 360 px frame) (Naqi QA clip test-video.mp4, 360×640 detector buffer) | Apple OS API <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped |
| [Google ML Kit Face Detection](#mlkit-face) <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"><img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> | Built-in platform APIs | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 6.9 MB | returned boxes that were not faces ~23% (Naqi QA clips (two vlogs), FAST mode) | Proprietary (Google APIs ToS) <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped |
| [YuNet 2023mar (OpenCV Zoo)](#yunet) | Face detection | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 0.23 MB | WIDER FACE hard AP 0.750 (easy 0.884, medium 0.866) (WIDER FACE val (OpenCV Zoo table; the zoo intro gives 0.834 / 0.824 / 0.708)) | MIT | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped |
| [BlazeFace full-range (and sparse)](#blazeface-full-range) | Face detection | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 1.08 MB | average recall / precision (perceived gender groups) 98.9% / 99.8% (Google fairness set of consented images (model card); not WIDER FACE) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [BlazeFace short-range (MediaPipe)](#blazeface-short) | Face detection | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 0.23 MB | average recall / precision (perceived gender groups) 98.4% / 99.9% (Google fairness set of consented selfie-style AR images (model card)) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [CenterFace](#centerface) | Face detection | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 7.3 MB | WIDER FACE hard AP 0.875 (easy 0.935, medium 0.924) (WIDER FACE val) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [deepghs anime_face_detection (YOLOv8 n / s)](#deepghs-anime-face) | Cartoon / anime faces | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 3.01M | F1 (v1.4_n) 0.94 (deepghs anime face validation set) | MIT / MIT on the card; AGPL-3.0 in practice <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [lbpcascade_animeface](#lbpcascade-animeface) | Cartoon / anime faces | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | no licence file <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [libfacedetection (CNN, C++)](#libfacedetection) | Face detection | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | BSD-3-Clause | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Lightweight-Face-Detection (Qualcomm AI Hub)](#qualcomm-lightweight-face) | Face detection | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 0.878M · 0.97 MB | — | BSD-3-Clause | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [MediaPipe Face Detector task](#mediapipe-face-detector) | Built-in platform APIs | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | 0.23 MB | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [OpenCV Haar cascade (frontal face)](#opencv-haar-face) | Face detection | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | Apache-2.0 / Intel BSD-style licence | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [RetinaFace MobileNet-0.25](#retinaface-mnet025) | Face detection | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 1.7 MB | WIDER FACE hard AP 73.82 (easy 90.70, medium 88.16) (WIDER FACE val, original scale (biubug6 port)) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [SCRFD-2.5G](#scrfd-2.5g) | Face detection | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 0.67M · 2.8 MB | WIDER FACE hard AP 77.87 (easy 93.78, medium 92.16) (WIDER FACE val) | MIT / InsightFace non-commercial research only <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [SCRFD-500M](#scrfd-500m) | Face detection | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 0.57M · 2.5 MB | WIDER FACE hard AP 68.51 (easy 90.57, medium 88.12) (WIDER FACE val) | MIT / InsightFace non-commercial research only <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Shape Detection API FaceDetector (browser)](#shape-detection-face) <img src="../../site/icons/compass.svg" width="16" height="16" alt="Browser built-in" title="Browser built-in"> | Built-in platform APIs | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | — | Browser API / OS-provided <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Ultra-Light-Fast-Generic-Face-Detector-1MB (slim / RFB)](#ulfg-1mb) | Face detection | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 1.04 MB | WIDER FACE hard AP (RFB, 640×480) 0.579 (easy 0.855, medium 0.822) (WIDER FACE val) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [YOLO face detection 320 (wesjos)](#yolo-face-320) | Face detection | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 2.53M · 5.5 MB | mAP50-95 0.914 (author's own auto-labelled validation set (5,797 images), not WIDER FACE) | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [YOLO-face family (YOLO11 / 12 / 26, akanametov)](#yolo26n-face) | Face detection | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 5.9 MB | — | GPL-3.0 / AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [YOLOv5-Face (n-0.5 to l)](#yolov5-face) | Face detection | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 1.73M | WIDER FACE hard AP (YOLOv5n-face) 80.32 (easy 93.74, medium 91.54) (WIDER FACE val) | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [YOLOv8n-face](#yolov8n-face) | Face detection | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 6.4 MB | WIDER FACE hard AP (derronqi n) 79.6 (easy 94.6, medium 92.3) (WIDER FACE val) | GPL-3.0 / AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [YuNet 2026may (dynamic input)](#yunet-2026may) | Face detection | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 0.23 MB | — | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [face-api.js (TinyFaceDetector / SSD MobileNetV1)](#face-api-js) | Face detection | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | 0.19 MB | — | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [vladmandic/human (BlazeFace-back + FaceMesh)](#human-js) | Face detection | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | — | — | MIT / various (bundled models) | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [SCRFD-10G (InsightFace det_10g)](#scrfd-10g) | Face detection | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 4.23M · 16.9 MB | WIDER FACE hard AP (10G_KPS, the det_10g build) 82.80 (easy 95.40, medium 94.01) (WIDER FACE val) | MIT / InsightFace non-commercial research only <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped |
| [DamoFD (0.5G / 2.5G / 10G / 34G)](#damofd) | Face detection | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 0.44M | WIDER FACE hard AP (2.5G) 78.70 (easy 92.82, medium 91.48) (WIDER FACE val) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Windows.Media.FaceAnalysis FaceDetector](#windows-face-analysis) <img src="../../site/icons/windows.svg" width="16" height="16" alt="Windows" title="Windows"> | Built-in platform APIs | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | — | Windows OS API <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [anime-face-detector (hysts)](#hysts-anime-face-detector) | Cartoon / anime faces | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [dlib face detectors (HOG and MMOD CNN)](#dlib-face) | Face detection | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | BSL-1.0 / Public domain | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [MTCNN](#mtcnn) | Face detection | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [RetinaFace ResNet-50](#retinaface-r50) | Face detection | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | WIDER FACE hard AP 84.43 (easy 95.48, medium 94.04) (WIDER FACE val, original scale (biubug6 port)) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [SCRFD-34G](#scrfd-34g) | Face detection | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 9.8M · 39.7 MB | WIDER FACE hard AP 85.29 (easy 96.06, medium 94.92) (WIDER FACE val) | MIT / InsightFace non-commercial research only <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [YOLO Face+Person Detector (YOLOv8x)](#yolo-face-person) | Face detection | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 68.2M · 136 MB | — | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [yolov8_animeface (YOLOv8x6)](#yolov8-animeface) | Cartoon / anime faces | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | mAP50 / mAP50-95 0.953 / 0.532 (author's own Safebooru validation split (self-reported)) | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [DSFD (Dual Shot Face Detector)](#dsfd) | Face detection | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | Tencent academic-research-only licence <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [FDLite](#fdlite) | Face detection | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | 0.26M | WIDER FACE hard AP 82.2 (easy 92.3, medium 89.8) (WIDER FACE val (paper; not re-checked)) | not published <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Niqab-Face detector and dataset](#niqab-face-detector) | Face detection | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | — | — | not published <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |

<sub>Generated from `data/models/` by `scripts/build.py`. <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"> <img src="../../site/icons/compass.svg" width="16" height="16" alt="Browser built-in" title="Browser built-in"> <img src="../../site/icons/windows.svg" width="16" height="16" alt="Windows" title="Windows"> built into Apple / Android / the browser / Windows. <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> Practical · <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> Works with caveats · <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> Not practical · <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> Unknown. Licence: <img src="../../site/icons/file-text.svg" width="16" height="16" alt="Custom terms" title="Custom terms"> Custom terms · <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> Copyleft · <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> Non-commercial · <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> Unclear · <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> Proprietary.</sub>
<!-- END GENERATED: table -->

Numbers come from each model's paper, model card or from our sibling projects, on different datasets and devices,
so compare within a row's source, not across rows. Our own like-for-like benchmark is planned: see
[the test queue](../../docs/test-queue.md).

## How to choose

**By device**

| Device | Start with | Why | If that does not fit |
|---|---|---|---|
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> Android | ML Kit Face Detection | Shipped in Naqi: 1.46 ms per frame on a Galaxy S23, with tracking IDs built in | Lower `minFaceSize` from 0.1 to 0.05 to catch smaller faces (Naqi's cheapest planned gain). Need open source or F-Droid? YuNet or BlazeFace full-range. SCRFD-2.5G is more accurate but non-commercial; YOLOv5n-face if GPL is fine |
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> iPhone / iPad | Apple Vision | Shipped in Naqi; zero download; finds faces down to about 20 px | Same open models via Core ML or ONNX Runtime |
| <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> Browser / extension | YuNet (ONNX Runtime Web, WASM) | Shipped in the Sitr extension and Naqi web: 12–16 ms per frame on 4 WASM threads (M3) | BlazeFace full-range through MediaPipe Tasks for Web. Skip face-api.js (unmaintained) and the Shape Detection API (behind a flag) |
| <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> Desktop CPU | YuNet | Shipped in Naqi Windows; 0.23 MB; built into OpenCV | For offline files, run it at full resolution (the 2026may export takes any size) or in tiles |
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> Mac | Apple Vision | Shipped in Sitr: about 4 ms per 1280 px frame on an M3 | — |
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> NVIDIA GPU | SCRFD-10G | Shipped on Naqi's server; strong hard-set AP | Non-commercial weights. For a permissive model, test CenterFace, RetinaFace-ResNet50 or DamoFD-10G |
| <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> Server | SCRFD-10G | Shipped; Naqi tuned it to threshold 0.35 with no size floor | SCRFD-34G or RetinaFace-ResNet50 with tiling for the last few small faces |

The picks above are all shipped in a sibling project. The only pick with a licence problem is SCRFD-10G (InsightFace
weights are for non-commercial research); it is there because it is the one GPU detector that has actually been run
and tuned for this job. CenterFace and DamoFD are the first permissive models we will benchmark against it.

**By job**

- **Live (screen, extension, video call, playing video):** a small detector plus a tracker. Detect at 5–10 fps and
  let the tracker carry the boxes between detections. Be careful when you lower the rate: in Naqi, dropping faces from
  10 to 5 fps cut analysis time by 73 % but left one face fully visible, so pad and hold the boxes if you sample less.
- **Offline (cleaning a file before watching):** use a bigger model, a higher input size and tiles for 1080p or 4K
  crowds, and a lower score threshold. Over-covering a few objects is cheap; missing a face is not.
- **Cartoons and anime:** detectors trained on real faces miss drawn ones. For anime, start with deepghs
  `anime_face_detection` (3M-parameter ONNX); hysts' detector is the MIT choice on a GPU. Western cartoons and 3D
  animation are untested by every model here, so fall back to body or scene covering.
- **Licence:** non-commercial weights (SCRFD, other InsightFace releases, DSFD) cannot go in a paid or store app;
  GPL/AGPL models (YOLOv5-Face, every Ultralytics-trained face YOLO) oblige you to publish your source. YuNet,
  BlazeFace, CenterFace, RetinaFace (biubug6), ULFG and libfacedetection are permissive.

**Judge by coverage, not by counts.** Naqi found that the number of faces or tracks is a bad gate: ML Kit returned 4,786
and 4,550 faces on two identical runs, and track counts looked *better* at 5 fps while a face was left uncovered.
Compare detectors on exposed face-seconds, by face size, at the same false-cover rate.

## Known limits

- **What is not a visible face is never covered.** A niqab leaves only the eyes, which WIDER-trained detectors do
  not treat as a face; the back of a head, a far figure, a hand over the face or heavy motion blur are missed too.
  Naqi's own plan says back-turned, distant and occluded faces are covered in no mode. Use body covering when that
  matters, or a detector with a *head* class (PINTO's YOLO-Wholebody34, listed under person detection).
- **Hair and body stay visible.** A face box does not cover hair under a loose scarf or anything below the chin.
- **Small faces.** Each model has a floor set by its input size. ML Kit's default `minFaceSize` 0.1 works out to about
  36 px on a 360 px frame; Apple Vision found faces of 17–23 px on the same clip. BlazeFace is rated only for faces at
  least 5 % (full-range) or 20 % (short-range) of the image side. Tiling helps and costs time.
- **Flicker.** Per-frame detection drops faces for a frame here and there. Without a tracker, padding and hold-over the
  cover blinks. ML Kit's tracking is motion-only, so IDs break at scene cuts and fast pans.
- **False positives.** About 23 % of the face crops ML Kit returned in Naqi's tests were not faces (a dog, earrings, a
  wheel). For blurring that is harmless over-covering, but it pollutes a gender vote.
- **Non-determinism.** ML Kit gave different face counts on identical input.
- **Training data.** Almost every open detector is trained on WIDER FACE, web photos with research-only terms and few
  women in hijab or niqab. Google's BlazeFace cards report fairness across skin tone and region, not across covering.
  The only niqab-specific work we found (Niqab-Face) has no public weights.
- **Blur strength.** A weak blur leaves a face recognisable. Sitr's calibration needed at least a Gaussian radius of
  about 0.083 × face height before Apple Vision stopped finding the face.
- **Numbers.** Published results are mostly the authors' own on WIDER FACE val; sibling-project numbers come from one
  Galaxy S23 and one M3 Mac. Nothing here has been compared like-for-like yet.

## Models in detail

<!-- BEGIN GENERATED: details -->
<a id="apple-vision-face"></a>

### Apple Vision face detection

Built-in platform APIs · Apple · 2017 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped

The face detector built into every iPhone, iPad and Mac: zero download, a few milliseconds per frame, and it finds smaller faces than ML Kit's default. Shipped in Naqi Apple and Sitr; the default on Apple devices.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (Built into the OS) |
| Built in | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> Apple (iOS, iPadOS, macOS) — In the OS; iOS 11+, macOS 10.13+ |
| Input | Any CVPixelBuffer or CGImage; no minimum-size setting |
| Formats | api |
| Licence | Apple OS API <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — Part of iOS, iPadOS and macOS; nothing to download or redistribute. |
| Links | [docs](https://developer.apple.com/documentation/vision/vndetectfacerectanglesrequest) |

**Reported results**

- smallest faces found 17–23 px long side (5.7% of a 360 px frame) (Naqi QA clip test-video.mp4, 360×640 detector buffer) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/apple-port/vision-tuning.md)

**Speed**

- M3 Mac, 1280 px frame, quiet: 4.1 ms p50 / 4.6 ms p95 · [source](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md)
- M3 Mac, 360×640 frames, revision 3 / revision 4: 6.90 ms / 8.49 ms median · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)

**Used in**: [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md) (Shipped), [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md) (Shipped)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Misses strong profiles and occluded faces (Sitr: 6 of 48 profile images had no face; 3 of 4 clear faces in a crowded composite). Revision 4 (iOS 27 default) is slower than revision 3 and found slightly fewer faces in Naqi's comparison. No tracking in this request: pair it with VNTrackObjectRequest or your own tracker.

<a id="mlkit-face"></a>

### Google ML Kit Face Detection

Built-in platform APIs · Google · 2018 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped

Google's on-device face detector for Android and iOS, with built-in tracking IDs, landmarks and contours, at about 1.5 ms per frame on a Galaxy S23. Shipped in Naqi Android; the practical default on Android.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 6.9 MB (App-size increase for the bundled model; about 0.8 MB with the unbundled Play-services model) |
| Built in | <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"> Android · <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> Apple (iOS, iPadOS, macOS) — Bundled by the vendor SDK; Android 5+ or iOS; optional unbundled model via Google Play services |
| Input | Any; Google asks for faces of at least 100×100 px (200×200 for contours). minFaceSize defaults to 0.1 of image width. |
| Formats | api |
| Licence | Proprietary (Google APIs ToS) <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — Free to use, closed source; blocks F-Droid distribution. |
| Links | [docs](https://developers.google.com/ml-kit/vision/face-detection) |

**Reported results**

- returned boxes that were not faces ~23% (Naqi QA clips (two vlogs), FAST mode) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/plan-censor-who.md)

**Speed**

- Galaxy S23, FAST mode with tracking, NV21 input (benchmark build): 1.46 ms per frame · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/perf-plan-v5.md)
- Galaxy S23, same, debuggable build: 1.59 ms per frame · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/perf-plan-v3.md)

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/model-benchmark-plan.md) (Shipped)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Closed and non-deterministic (4,786 vs 4,550 faces on identical runs). The default minFaceSize (0.1) drops small faces; back-turned, distant and occluded faces are never found. About 23% of crops it returned in Naqi's test were not faces (a dog, earrings, a wheel). Tracking is motion-only, so IDs churn at cuts.

<a id="yunet"></a>

### YuNet 2023mar (OpenCV Zoo)

Face detection · Shiqi Yu et al. / OpenCV · 2023 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped

A 0.23 MB MIT face detector with landmarks, built into OpenCV and shipped in Naqi (Windows, web) and the Sitr extension. The default choice for browsers and plain CPUs.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 0.23 MB (face_detection_yunet_2023mar.onnx, fp32 (233 kB). int8 and block-quantized int8 files exist with almost the same AP.) |
| Input | Fixed shape per export (Naqi and Sitr feed 640 px); detects faces of roughly 10–300 px; 5 landmarks |
| Formats | onnx, cpp |
| Licence | MIT — Trained on WIDER FACE (via libfacedetection.train); WIDER's own terms are for research use. |
| Links | [code](https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet) · [weights](https://huggingface.co/opencv/face_detection_yunet) · [docs](https://docs.opencv.org/4.x/df/d20/classcv_1_1FaceDetectorYN.html) |

**Reported results**

- WIDER FACE hard AP 0.750 (easy 0.884, medium 0.866) (WIDER FACE val (OpenCV Zoo table; the zoo intro gives 0.834 / 0.824 / 0.708)) · [source](https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet)

**Speed**

- M3 Mac, Chrome 152, ONNX Runtime Web WASM, 1 thread / 4 threads, 640 px (noisy): 26–31 ms / 12–16 ms per frame · [source](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)

**Used in**: [Naqi (Windows)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/windows/README.md) (Shipped), [Naqi (web)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/web/src/vision/yunet.ts) (Shipped), [Sitr (browser extension)](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md) (Shipped)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Recall drops on profiles, small faces and heavy occlusion. Naqi's Windows/web thresholds (score 0.6, NMS 0.3) were picked by hand and never compared with ML Kit on the same clips.

<a id="blazeface-full-range"></a>

### BlazeFace full-range (and sparse)

Face detection · Google (MediaPipe) · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

BlazeFace for back-camera scenes: faces up to about 5 m away, 1 MB, Apache-2.0, runs everywhere MediaPipe runs. The cleanest-licensed small detector and a strong candidate for phones and browsers.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 1.08 MB (blaze_face_full_range.tflite fp16 (1,083,786 bytes). The sparse variant is 0.68 MB with similar recall.) |
| Input | 192×192 RGB |
| Formats | tflite, mediapipe |
| Licence | Apache-2.0 |
| Links | [weights](https://huggingface.co/litert-community/MediaPipe-FaceDetector-BlazeFace-Full-Range) · [docs](https://developers.google.com/edge/mediapipe/solutions/vision/face_detector) |

**Reported results**

- average recall / precision (perceived gender groups) 98.9% / 99.8% (Google fairness set of consented images (model card); not WIDER FACE) · [source](https://huggingface.co/litert-community/MediaPipe-FaceDetector-BlazeFace-Full-Range)

**Speed**

- Pixel 4, CPU (XNNPACK) / GPU: ~145 FPS / ~165 FPS · [source](https://huggingface.co/litert-community/MediaPipe-FaceDetector-BlazeFace-Full-Range)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Rated for faces whose box is at least 5% of the image side: the whole frame is shrunk to 192 px, so small faces in a 1080p crowd are lost unless you tile. No WIDER FACE numbers are published.

<a id="blazeface-short"></a>

### BlazeFace short-range (MediaPipe)

Face detection · Google (MediaPipe) · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A tiny selfie-camera face detector, the default model in MediaPipe's Face Detector. Choose it only for webcam or video-call frames where faces are large and close.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 0.23 MB (blaze_face_short_range.tflite, fp16 (229,746 bytes)) |
| Input | 128×128 RGB |
| Formats | tflite, mediapipe, tfjs |
| Licence | Apache-2.0 |
| Links | [weights](https://huggingface.co/litert-community/MediaPipe-FaceDetector-BlazeFace-Short-Range) · [docs](https://developers.google.com/edge/mediapipe/solutions/vision/face_detector) · [paper](https://arxiv.org/abs/1907.05047) |

**Reported results**

- average recall / precision (perceived gender groups) 98.4% / 99.9% (Google fairness set of consented selfie-style AR images (model card)) · [source](https://huggingface.co/litert-community/MediaPipe-FaceDetector-BlazeFace-Short-Range)

**Speed**

- Pixel 6, CPU / GPU (MediaPipe Tasks, end to end): 2.94 ms / 7.41 ms · [source](https://developers.google.com/edge/mediapipe/solutions/vision/face_detector)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: The model card limits it to faces within about 2 m whose box is at least 20% of the image side, and caps the number of detections. It is out of scope for crowds and faces turned away. Naqi ruled it out on these grounds without benchmarking it. Wrong tool for films.

<a id="centerface"></a>

### CenterFace

Face detection · Star-Clouds · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A 7 MB anchor-free detector with an unusually strong hard-set result for its size, under MIT; it powers the deface anonymiser CLI. The best permissive candidate for small faces on desktop and GPU.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 7.3 MB (ONNX in the repo) |
| Input | Any size (anchor-free) |
| Formats | onnx, ncnn, mnn |
| Licence | MIT — Trained on WIDER FACE. Naqi's Android plan flagged possible InsightFace annotation contamination (landmark labels). |
| Links | [code](https://github.com/Star-Clouds/CenterFace) · [paper](https://arxiv.org/abs/1911.03599) · [demo](https://github.com/ORB-HD/deface) |

**Reported results**

- WIDER FACE hard AP 0.875 (easy 0.935, medium 0.924) (WIDER FACE val) · [source](https://github.com/Star-Clouds/CenterFace)

**Speed**

- RTX 2080 Ti, VGA / 1080p: 5.5 ms / 8.7 ms · [source](https://github.com/Star-Clouds/CenterFace)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: The repo has not been updated since 2021. Naqi listed it as a fallback only if YuNet misses hard faces. Its WIDER numbers come from the authors and have not been reproduced here.

<a id="deepghs-anime-face"></a>

### deepghs anime_face_detection (YOLOv8 n / s)

Cartoon / anime faces · deepghs (dghs-imgutils) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Small ONNX anime face detectors used through the imgutils Python package; a nano model is 3M params. The first thing to try for covering cartoon and anime faces on any device.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 3.01M (n variants; s variants are 11.1M params) |
| Formats | onnx |
| Licence | MIT / MIT on the card; AGPL-3.0 in practice <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — The card says MIT, but the models are YOLOv8 trained with Ultralytics. Training set: deepghs/anime_face_detection. |
| Links | [weights](https://huggingface.co/deepghs/anime_face_detection) · [code](https://github.com/deepghs/imgutils) |

**Reported results**

- F1 (v1.4_n) 0.94 (deepghs anime face validation set) · [source](https://huggingface.co/deepghs/anime_face_detection)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Trained on anime illustration; Western cartoons and 3D animation are untested. The same group also publishes anime_person_detection, which suits whole-body covering.

<a id="lbpcascade-animeface"></a>

### lbpcascade_animeface

Cartoon / anime faces · nagadomi · 2011 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A tiny OpenCV LBP cascade for frontal anime faces. Only a zero-cost fallback where no neural network can run.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Formats | cpp |
| Licence | no licence file <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> |
| Links | [code](https://github.com/nagadomi/lbpcascade_animeface) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Low recall, frontal faces only, and no licence.

<a id="libfacedetection"></a>

### libfacedetection (CNN, C++)

Face detection · Shiqi Yu · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

YuNet compiled into plain C/C++ with SIMD and no runtime dependency. Choose it for native desktop or embedded builds where you cannot add ONNX Runtime or OpenCV.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Formats | cpp |
| Licence | BSD-3-Clause — Weights are embedded in the C++ source; same YuNet lineage and WIDER FACE training. |
| Links | [code](https://github.com/ShiqiYu/libfacedetection) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Same accuracy limits as YuNet. Browser use needs your own WASM build.

<a id="qualcomm-lightweight-face"></a>

### Lightweight-Face-Detection (Qualcomm AI Hub)

Face detection · Qualcomm · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A sub-1 MB detector tuned for Qualcomm NPUs, where it runs in a fraction of a millisecond. Worth testing on Snapdragon phones, but its accuracy is unpublished.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 0.878M · 0.97 MB (w8a8 build; w8a16 1.09 MB, fp32 3.37 MB) |
| Input | 480×640 |
| Formats | onnx, tflite |
| Licence | BSD-3-Clause — Per the model card; trained on a proprietary dataset. |
| Links | [weights](https://huggingface.co/qualcomm/Lightweight-Face-Detection) |

**Speed**

- Snapdragon 8 Elite, NPU, w8a8: 0.19–0.25 ms · [source](https://huggingface.co/qualcomm/Lightweight-Face-Detection)
- Snapdragon 8 Elite, fp32: ~1.0 ms · [source](https://huggingface.co/qualcomm/Lightweight-Face-Detection)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No accuracy numbers and an undisclosed training set. Running on the NPU needs Qualcomm's QNN runtime, whose licence Naqi found restrictive.

<a id="mediapipe-face-detector"></a>

### MediaPipe Face Detector task

Built-in platform APIs · Google (MediaPipe) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The ready-made MediaPipe Tasks wrapper that runs BlazeFace on Android, iOS, web, Python and Flutter with one API. Choose it for a quick cross-platform prototype; load the full-range model for anything but selfies.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> |
| Size | 0.23 MB (With the default BlazeFace short-range model; full-range is 1.08 MB) |
| Input | Image, video or live stream; the model sets the resolution (128 or 192 px) |
| Formats | mediapipe, tflite |
| Licence | Apache-2.0 |
| Links | [docs](https://developers.google.com/edge/mediapipe/solutions/vision/face_detector) · [code](https://github.com/google-ai-edge/mediapipe) |

**Speed**

- Pixel 6, CPU / GPU, short-range model: 2.94 ms / 7.41 ms · [source](https://developers.google.com/edge/mediapipe/solutions/vision/face_detector)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Accuracy is that of the BlazeFace model you load (see blazeface-short and blazeface-full-range). No tracking IDs.

<a id="opencv-haar-face"></a>

### OpenCV Haar cascade (frontal face)

Face detection · Viola & Jones / Intel / OpenCV · 2001 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The pre-deep-learning baseline that ships with every OpenCV build, including OpenCV.js. Only useful as a zero-download fallback; any CNN detector here is far better.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — (XML cascade files of under 1 MB) |
| Formats | cpp |
| Licence | Apache-2.0 / Intel BSD-style licence |
| Links | [code](https://github.com/opencv/opencv/tree/4.x/data/haarcascades) · [docs](https://docs.opencv.org/4.x/db/d28/tutorial_cascade_classifier.html) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Frontal faces only, many false positives, and very poor on small, tilted or partly covered faces.

<a id="retinaface-mnet025"></a>

### RetinaFace MobileNet-0.25

Face detection · Deng et al. (InsightFace); PyTorch port by biubug6 · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The classic light RetinaFace with 5 landmarks and many community ports (ncnn, TFLite). A reasonable MIT-coded fallback on phones, but SCRFD-2.5G is better at a similar cost.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 1.7 MB (PyTorch weights from the biubug6 repo) |
| Input | Any size (paper numbers at original scale) |
| Formats | pytorch, onnx, ncnn, tflite |
| Licence | MIT — Trained on WIDER FACE with InsightFace's landmark annotations; Naqi's Android plan flagged possible InsightFace-terms contamination. |
| Links | [code](https://github.com/biubug6/Pytorch_Retinaface) · [paper](https://arxiv.org/abs/1905.00641) |

**Reported results**

- WIDER FACE hard AP 73.82 (easy 90.70, medium 88.16) (WIDER FACE val, original scale (biubug6 port)) · [source](https://github.com/biubug6/Pytorch_Retinaface)
- WIDER FACE hard AP (original MXNet weights) 80.99 (easy 88.67, medium 87.09) (WIDER FACE val) · [source](https://github.com/biubug6/Pytorch_Retinaface)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Naqi's Android plan did not pursue it because the training annotations may carry InsightFace terms. Numbers differ between the port and the original weights.

<a id="scrfd-2.5g"></a>

### SCRFD-2.5G

Face detection · InsightFace (Guo et al.) · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A 3 MB detector with a higher WIDER hard AP than YuNet (77.9 vs 75.0) at phone cost. A strong choice for its size if the non-commercial weights are acceptable to you.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 0.67M · 2.8 MB (PyTorch checkpoint (2.8 MB; 3.3 MB for the keypoint version, 0.82M params). ONNX export is similar.) |
| Input | 640×640 (VGA) in the paper |
| Formats | onnx, pytorch, ncnn, mnn |
| Licence | MIT / InsightFace non-commercial research only <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — Trained on WIDER FACE. |
| Links | [code](https://github.com/deepinsight/insightface/tree/master/detection/scrfd) · [paper](https://arxiv.org/abs/2105.04714) |

**Reported results**

- WIDER FACE hard AP 77.87 (easy 93.78, medium 92.16) (WIDER FACE val) · [source](https://github.com/deepinsight/insightface/tree/master/detection/scrfd)

**Speed**

- GPU (model not stated in the README), VGA: 4.2 ms · [source](https://github.com/deepinsight/insightface/tree/master/detection/scrfd)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Non-commercial weights block app-store or paid use. Naqi's Android plan kept SCRFD as an offline reference only for this reason.

<a id="scrfd-500m"></a>

### SCRFD-500M

Face detection · InsightFace (Guo et al.) · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

InsightFace's smallest SCRFD, about YuNet's size class. Choose it only for private, non-commercial work where you already use InsightFace.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 0.57M · 2.5 MB (det_500m.onnx from InsightFace buffalo_s (2,524,817 bytes, with keypoints)) |
| Input | 640×640 (VGA) in the paper; any size works |
| Formats | onnx, pytorch, ncnn, mnn |
| Licence | MIT / InsightFace non-commercial research only <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — Released weights are for non-commercial research; trained on WIDER FACE. |
| Links | [code](https://github.com/deepinsight/insightface/tree/master/detection/scrfd) · [paper](https://arxiv.org/abs/2105.04714) |

**Reported results**

- WIDER FACE hard AP 68.51 (easy 90.57, medium 88.12) (WIDER FACE val) — model without keypoints; the keypoint version shipped as det_500m scores 69.49 hard (easy 90.97, medium 88.44) · [source](https://github.com/deepinsight/insightface/tree/master/detection/scrfd)

**Speed**

- AMD Ryzen 3950X, 1 CPU thread, PyTorch, VGA: 28.3 ms · [source](https://github.com/deepinsight/insightface/tree/master/detection/scrfd)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Weights are non-commercial. Its hard-set AP (68.5) is below YuNet's 0.75 in the zoo table, so it gives no reason to accept the licence.

<a id="shape-detection-face"></a>

### Shape Detection API FaceDetector (browser)

Built-in platform APIs · W3C WICG / Chromium · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A browser-native face detector that calls the OS detector with no model download. Interesting for extensions, but face detection is still behind a flag in Chrome.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (Nothing to download) |
| Built in | <img src="../../site/icons/compass.svg" width="16" height="16" alt="Browser built-in" title="Browser built-in"> Browser built-in — In the browser; Chrome behind an experimental flag; uses the OS face detector underneath |
| Formats | api |
| Licence | Browser API / OS-provided <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — The browser forwards to the operating system's detector, so behaviour differs per OS. |
| Links | [docs](https://developer.chrome.com/docs/capabilities/shape-detection) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Behind the experimental-web-platform-features flag for face detection; results differ by OS and some platforms do not implement it. Not usable for a public extension today.

<a id="ulfg-1mb"></a>

### Ultra-Light-Fast-Generic-Face-Detector-1MB (slim / RFB)

Face detection · Linzaer · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A very fast 1 MB detector with ports to almost every runtime. Only for very weak devices with large, close faces; YuNet is as small and finds far more small faces.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 1.04 MB (slim fp32 (RFB 1.11 MB); about 300 KB as int8 MNN) |
| Input | 320×240 or 640×480 |
| Formats | pytorch, onnx, ncnn, mnn, caffe, tflite, paddle |
| Licence | MIT — Trained on WIDER FACE (cleaned). |
| Links | [code](https://github.com/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB) |

**Reported results**

- WIDER FACE hard AP (RFB, 640×480) 0.579 (easy 0.855, medium 0.822) (WIDER FACE val) · [source](https://github.com/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB)
- WIDER FACE hard AP (slim, 640×480) 0.539 (easy 0.853, medium 0.819) (WIDER FACE val) · [source](https://github.com/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB)

**Speed**

- iPhone 6s Plus, MNN, slim 320×240: 6.3 ms · [source](https://github.com/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB)
- Raspberry Pi 4, MNN int8, 320×240: 9.5–29 ms · [source](https://github.com/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Poor hard-set recall (0.54–0.58 at 640, much lower at 320): tiny and distant faces are missed.

<a id="yolo-face-320"></a>

### YOLO face detection 320 (wesjos)

Face detection · wesjos (Hugging Face) · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Recent nano face YOLOs trained at 320 px for mobile speed. Worth a quick test only if 640 px models are too slow on your phone.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 2.53M · 5.5 MB (yolo26n-face320.pt; YOLOv8n, YOLO11n and YOLOv5nu builds are 5.5–6.5 MB) |
| Input | 320×320 fixed (accuracy drops at 640) |
| Formats | pytorch |
| Licence | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — Training labels came from an automatic detector and were not hand-checked; the dataset is not named. |
| Links | [weights](https://huggingface.co/wesjos/YOLO-face-detection320) |

**Reported results**

- mAP50-95 0.914 (author's own auto-labelled validation set (5,797 images), not WIDER FACE) · [source](https://huggingface.co/wesjos/YOLO-face-detection320)

**Speed**

- RTX 4090, FP16, batch 1 (yolo26n-face320): 6.41 ms · [source](https://huggingface.co/wesjos/YOLO-face-detection320)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Low input resolution loses small faces; the 0.914 mAP is on auto-labelled data and is not comparable with WIDER FACE. AGPL.

<a id="yolo26n-face"></a>

### YOLO-face family (YOLO11 / 12 / 26, akanametov)

Face detection · akanametov (now YapaLab) · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The most up-to-date face YOLOs, including YOLO26n-face, with matching person models in the same release. Choose it to test whether newer YOLO backbones beat YOLOv8n-face on small faces.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 5.9 MB (yolo26n-face.pt. yolov11n-face is 5.5 MB (.pt) / 10.6 MB (ONNX); yolov12n-face ONNX 10.6 MB; s/m/l sizes also released.) |
| Input | 640×640 |
| Formats | pytorch, onnx |
| Licence | GPL-3.0 / AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — Ultralytics-trained weights are AGPL in practice; an enterprise licence is offered. Trained on WIDER FACE. |
| Links | [code](https://github.com/akanametov/yolo-face) · [weights](https://github.com/akanametov/yolo-face/releases) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No numeric WIDER FACE results are published (plots only). AGPL.

<a id="yolov5-face"></a>

### YOLOv5-Face (n-0.5 to l)

Face detection · deepcam-cn (Qi et al.) · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Face-tuned YOLOv5 with landmarks, five sizes, many mobile ports, and the best hard-set AP among tiny models (n: 80.3). Choose the n size for phones if GPL is acceptable.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 1.73M (YOLOv5n-face. Family: n-0.5 0.45M, n 1.73M, s 7.08M, m 21.1M, l 46.6M params.) |
| Input | 640×640 |
| Formats | pytorch, onnx, ncnn, mnn, tflite |
| Licence | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — Trained on WIDER FACE. |
| Links | [code](https://github.com/deepcam-cn/yolov5-face) · [paper](https://arxiv.org/abs/2105.12931) · [weights](https://huggingface.co/qualcomm/YoloV5-Face) |

**Reported results**

- WIDER FACE hard AP (YOLOv5n-face) 80.32 (easy 93.74, medium 91.54) (WIDER FACE val) · [source](https://github.com/deepcam-cn/yolov5-face)
- WIDER FACE hard AP (n-0.5 / s / m / l) 73.82 / 83.03 / 85.28 / 86.13 (WIDER FACE val) · [source](https://github.com/deepcam-cn/yolov5-face)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: GPL-3.0: any app that ships it must publish its source under GPL. Listed in Naqi's plan (FACE-3) but never tested.

<a id="yolov8n-face"></a>

### YOLOv8n-face

Face detection · derronqi; also akanametov (separate training) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The most common YOLO face model, with easy ONNX export and a hard-set AP slightly above SCRFD-2.5G. Choose it if you already run an Ultralytics pipeline and accept AGPL.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 6.4 MB (akanametov yolov8n-face.pt (ONNX 12.7 MB). derronqi's build is a separate checkpoint with 5 landmarks; size not listed.) |
| Input | 640×640 |
| Formats | pytorch, onnx |
| Licence | GPL-3.0 / AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — Both repos say GPL-3.0, but weights trained with Ultralytics are AGPL derivatives in practice. Trained on WIDER FACE. |
| Links | [code](https://github.com/derronqi/yolov8-face) · [weights](https://github.com/akanametov/yolo-face/releases) |

**Reported results**

- WIDER FACE hard AP (derronqi n) 79.6 (easy 94.6, medium 92.3) (WIDER FACE val) · [source](https://github.com/derronqi/yolov8-face)
- WIDER FACE hard AP (derronqi lite-t / lite-s / s / m) 73.3 / 78.6 / 83.1 / 84.7 (WIDER FACE val) · [source](https://github.com/derronqi/yolov8-face)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Two different checkpoints share this name; the numbers here are derronqi's. AGPL covers network use too, so a hosted service must publish its source. Naqi's Android plan did not pursue YOLO-face repos for licence reasons.

<a id="yunet-2026may"></a>

### YuNet 2026may (dynamic input)

Face detection · OpenCV · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The 2023mar YuNet weights re-exported with dynamic input for OpenCV 5's ONNX Runtime engine; now the zoo default. Choose it when you want to run YuNet at the frame's native aspect ratio instead of a fixed square.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 0.23 MB (ONNX fp32. A re-export of the 2023mar weights with symbolic height and width.) |
| Input | Any H×W (dynamic), no resize needed |
| Formats | onnx |
| Licence | MIT — Same WIDER FACE training data as YuNet 2023mar. |
| Links | [code](https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet) · [weights](https://huggingface.co/pollen-robotics/face_detection_yunet_2026may) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No new accuracy numbers: expect 2023mar quality. Naqi's plan mentions YuNet-n / YuNet-s variants (55–76k params, WIDER hard 0.75–0.81) under this name; the OpenCV Zoo page we checked does not list them (unverified).

<a id="face-api-js"></a>

### face-api.js (TinyFaceDetector / SSD MobileNetV1)

Face detection · justadudewhohacks; fork by vladmandic · 2018 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The best-known TensorFlow.js face library, still in many tutorials. Legacy: prefer YuNet or MediaPipe in new browser projects.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> |
| Size | 0.19 MB (TinyFaceDetector, quantized; SSD MobileNetV1 is about 5.4 MB) |
| Input | TinyFaceDetector 128–608 px, configurable |
| Formats | tfjs |
| Licence | MIT |
| Links | [code](https://github.com/justadudewhohacks/face-api.js) · [web](https://github.com/vladmandic/face-api) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: The original is unmaintained and the maintained fork was archived in 2025. No WIDER FACE numbers.

<a id="human-js"></a>

### vladmandic/human (BlazeFace-back + FaceMesh)

Face detection · Vladimir Mandic · 2020 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

An all-in-one TensorFlow.js toolkit (face, mesh, body pose, selfie segmentation) for WebGPU, WebGL or WASM. Choose it if a browser project wants faces and bodies from one library.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> |
| Size | — |
| Formats | tfjs |
| Licence | MIT / various (bundled models) |
| Links | [code](https://github.com/vladmandic/human) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Its face detector is a BlazeFace variant, so it shares BlazeFace's weakness on small faces. Last pushed December 2025.

<a id="scrfd-10g"></a>

### SCRFD-10G (InsightFace det_10g)

Face detection · InsightFace (Guo et al.) · 2021 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped

The most widely deployed accurate face detector (InsightFace's default), shipped on Naqi's GPU server. Choose it for offline video on a GPU when non-commercial weights are acceptable.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 4.23M · 16.9 MB (det_10g.onnx from buffalo_l, with keypoints (16,923,827 bytes). 3.86M params without keypoints.) |
| Input | 640×640 (VGA) in the paper; Naqi server runs 640 px |
| Formats | onnx, pytorch |
| Licence | MIT / InsightFace non-commercial research only <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — Shipped inside buffalo_l, whose models are for non-commercial research. Trained on WIDER FACE. |
| Links | [code](https://github.com/deepinsight/insightface/tree/master/detection/scrfd) · [paper](https://arxiv.org/abs/2105.04714) · [weights](https://github.com/deepinsight/insightface/tree/master/python-package) |

**Reported results**

- WIDER FACE hard AP (10G_KPS, the det_10g build) 82.80 (easy 95.40, medium 94.01) (WIDER FACE val) · [source](https://github.com/deepinsight/insightface/tree/master/detection/scrfd)

**Speed**

- GPU (model not stated in the README), VGA: 5.0 ms · [source](https://github.com/deepinsight/insightface/tree/master/detection/scrfd)

**Used in**: [Naqi (server)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/server/naqi_analyze.py) (Shipped)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Non-commercial weights. Naqi runs it at threshold 0.35 with no minimum face size, because 0.5 with a size floor missed small faces on screens and in crowds. For a permissive alternative at this tier, test CenterFace, RetinaFace-ResNet50 or DamoFD-10G.

<a id="damofd"></a>

### DamoFD (0.5G / 2.5G / 10G / 34G)

Face detection · Alibaba DAMO Academy (Liu et al.) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A NAS-designed SCRFD successor (ICLR 2023) that matches or beats SCRFD at each size, with Apache-2.0 code. The most promising permissive replacement for SCRFD if the weights' terms check out.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 0.44M (DamoFD-2.5G. 0.5G 0.26M, 10G 1.27M, 34G 6.24M params (keypoint versions slightly larger).) |
| Input | VGA (SCRFD protocol) |
| Formats | pytorch |
| Licence | Apache-2.0 — Trained on WIDER FACE. Weights are on Google Drive and ModelScope. |
| Links | [code](https://github.com/ly19965/DamoFD) · [paper](https://openreview.net/forum?id=NkJOhtNKX91) · [weights](https://github.com/ly19965/FaceMaas/tree/master/face_project/face_detection/DamoFD) |

**Reported results**

- WIDER FACE hard AP (2.5G) 78.70 (easy 92.82, medium 91.48) (WIDER FACE val) · [source](https://github.com/ly19965/DamoFD)
- WIDER FACE hard AP (0.5G / 10G / 34G) 71.03 / 84.07 / 85.08 (WIDER FACE val) · [source](https://github.com/ly19965/DamoFD)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No ONNX export is published; you need ModelScope or the repo's PyTorch code. Listed in Naqi's Apple plan but never tested.

<a id="windows-face-analysis"></a>

### Windows.Media.FaceAnalysis FaceDetector

Built-in platform APIs · Microsoft · 2015 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The face detector built into Windows 10/11 (WinRT), with a FaceTracker companion for video. A zero-download option for a Windows app, but untested and with no published accuracy.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (Built into Windows 10 and 11) |
| Built in | <img src="../../site/icons/windows.svg" width="16" height="16" alt="Windows" title="Windows"> Windows — In the OS; Windows 10+ |
| Input | SoftwareBitmap; settable min and max face size in pixels |
| Formats | api |
| Licence | Windows OS API <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> |
| Links | [docs](https://learn.microsoft.com/en-us/uwp/api/windows.media.faceanalysis.facedetector) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: An old API (documented since 2015) of unknown quality on small faces; Naqi's Windows app uses YuNet instead.

<a id="hysts-anime-face-detector"></a>

### anime-face-detector (hysts)

Cartoon / anime faces · hysts · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

An MIT anime face detector (Faster R-CNN or YOLOv3) with a 28-point landmark model, now in plain PyTorch. The permissive choice for anime on a GPU.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Formats | pytorch |
| Licence | MIT |
| Links | [code](https://github.com/hysts/anime-face-detector) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Built for near-frontal faces. No published accuracy, and no ONNX export from the author.

<a id="dlib-face"></a>

### dlib face detectors (HOG and MMOD CNN)

Face detection · Davis King (dlib) · 2016 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The detectors behind the popular face_recognition Python package. Listed for completeness; HOG misses small and turned faces, and the CNN version is slow without CUDA.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Formats | cpp |
| Licence | BSL-1.0 / Public domain — The MMOD training set mixes images from ImageNet, AFLW, Pascal VOC, VGG, WIDER and FaceScrub. |
| Links | [code](https://github.com/davisking/dlib) · [weights](https://github.com/davisking/dlib-models) |

<a id="mtcnn"></a>

### MTCNN

Face detection · Zhang et al. · 2016 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A classic three-stage cascade still found in many face-recognition tutorials (facenet-pytorch, ipazc/mtcnn). Listed for completeness; modern single-shot detectors are faster and find more small faces.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Formats | pytorch, tensorflow |
| Licence | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — Weights are ported from the original authors' release, which states no licence. |
| Links | [code](https://github.com/timesler/facenet-pytorch) · [paper](https://arxiv.org/abs/1604.02878) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Its run time grows with the number of faces, which hurts on crowds. Weights have no clear licence.

<a id="retinaface-r50"></a>

### RetinaFace ResNet-50

Face detection · Deng et al. (InsightFace); PyTorch port by biubug6 · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A heavy, accurate detector for offline GPU or server runs, under an MIT repo licence. A permissive-ish alternative to SCRFD-10G when hard-set recall matters.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | Any size |
| Formats | pytorch, onnx |
| Licence | MIT — Trained on WIDER FACE with InsightFace's landmark annotations. |
| Links | [code](https://github.com/biubug6/Pytorch_Retinaface) · [paper](https://arxiv.org/abs/1905.00641) |

**Reported results**

- WIDER FACE hard AP 84.43 (easy 95.48, medium 94.04) (WIDER FACE val, original scale (biubug6 port)) · [source](https://github.com/biubug6/Pytorch_Retinaface)
- WIDER FACE hard AP (original MXNet weights) 89.60 (easy 94.82, medium 93.84) (WIDER FACE val) · [source](https://github.com/biubug6/Pytorch_Retinaface)

<a id="scrfd-34g"></a>

### SCRFD-34G

Face detection · InsightFace (Guo et al.) · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The largest SCRFD. Choose it for offline server jobs where every small face counts and the licence is not an issue.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 9.8M · 39.7 MB (PyTorch checkpoint) |
| Input | 640×640 (VGA) in the paper |
| Formats | pytorch, onnx |
| Licence | MIT / InsightFace non-commercial research only <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — Trained on WIDER FACE. |
| Links | [code](https://github.com/deepinsight/insightface/tree/master/detection/scrfd) · [paper](https://arxiv.org/abs/2105.04714) |

**Reported results**

- WIDER FACE hard AP 85.29 (easy 96.06, medium 94.92) (WIDER FACE val) · [source](https://github.com/deepinsight/insightface/tree/master/detection/scrfd)

**Speed**

- GPU (model not stated in the README), VGA: 11.7 ms · [source](https://github.com/deepinsight/insightface/tree/master/detection/scrfd)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Non-commercial weights; only +2 hard AP over SCRFD-10G for about 2.4× the time.

<a id="yolo-face-person"></a>

### YOLO Face+Person Detector (YOLOv8x)

Face detection · iitolstykh (MiVOLO authors) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

One heavy YOLOv8x pass returns both face and person boxes; it is the detector in front of MiVOLO. Choose it for offline server work where you need faces and bodies together.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 68.2M · 136 MB (fp16 weights) |
| Formats | pytorch, safetensors |
| Licence | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — Trained on about 150k proprietary images. |
| Links | [weights](https://huggingface.co/iitolstykh/YOLO-Face-Person-Detector) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No accuracy numbers are published. AGPL and proprietary training data.

<a id="yolov8-animeface"></a>

### yolov8_animeface (YOLOv8x6)

Cartoon / anime faces · Fuyucchi (Hugging Face) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A large, accurate anime face detector. Choose it for offline GPU cleaning of anime where the small deepghs models miss faces.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Formats | pytorch |
| Licence | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — Trained on about 10k Safebooru images. |
| Links | [weights](https://huggingface.co/Fuyucchi/yolov8_animeface) |

**Reported results**

- mAP50 / mAP50-95 0.953 / 0.532 (author's own Safebooru validation split (self-reported)) · [source](https://huggingface.co/Fuyucchi/yolov8_animeface)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Heavy (x6 size) and AGPL.

<a id="dsfd"></a>

### DSFD (Dual Shot Face Detector)

Face detection · Tencent Youtu · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A large, older high-accuracy detector from 2019. Useful only as an accuracy reference on a server.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Formats | pytorch |
| Licence | Tencent academic-research-only licence <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — License.txt allows use only for academic research. |
| Links | [code](https://github.com/Tencent/FaceDetection-DSFD) · [paper](https://arxiv.org/abs/1810.10220) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Academic-research-only licence and an old PyTorch stack. Newer detectors (SCRFD-34G, RetinaFace-R50) reach similar quality far faster.

<a id="fdlite"></a>

### FDLite

Face detection · academic (arXiv 2406.19107) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A 0.26M-parameter research detector whose reported hard-set AP rivals SCRFD-10G. Watch it, but code and weights are not confirmed public.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> |
| Size | 0.26M (from the paper (secondary source)) |
| Licence | not published <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> |
| Links | [paper](https://arxiv.org/abs/2406.19107) |

**Reported results**

- WIDER FACE hard AP 82.2 (easy 92.3, medium 89.8) (WIDER FACE val (paper; not re-checked)) · [source](https://arxiv.org/abs/2406.19107)

<a id="niqab-face-detector"></a>

### Niqab-Face detector and dataset

Face detection · Alashbi, Sunar et al. · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The only detector we found trained specifically for faces covered by niqab, with its own Niqab-Face dataset. Mainly interesting as an evaluation set for how badly general detectors miss covered faces.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> |
| Size | — |
| Licence | not published <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> |
| Links | [paper](https://jitm.ut.ac.ir/article_84888.html) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Weights are not confirmed public, and the reported gains come from a secondary source we did not re-check.
<!-- END GENERATED: details -->
