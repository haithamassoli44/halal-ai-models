<p align="center"><b>English</b> · <a href="README.ar.md">العربية</a></p>

# <img src="../../site/icons/person-standing.svg" width="28" height="28" alt="Person detection & segmentation (for body blurring)" title="Person detection & segmentation (for body blurring)"> Person detection & segmentation (for body blurring)

> Find whole people, as a box or as an outline, so the entire body can be covered.

[← All categories](../../README.md) · [How to choose](../../docs/choosing.md) · [Device tiers](../../docs/device-tiers.md)

## What it is for

Covering a face is not enough for many Muslim viewers. What a person wants hidden is usually the whole body: hair,
arms, figure, the way clothes fit. Face blurring also fails exactly where it matters most: a woman seen from behind,
from far away or in profile has no detectable face, so a face-only filter leaves her fully visible.

The models on this page find **whole people**, either as a rectangle (a box) or as an outline (a mask), so that the
entire body can be blurred or covered. Two different jobs use them:

- **Cover everyone.** Every person in the frame is covered. This is the safe default and needs nothing else.
- **Cover some people.** For example, cover women but not men. This needs a gender decision for each person (see
  [Gender recognition](../03-gender-recognition/README.md)), and that decision is the weak link, so it should fail
  closed: anyone the system is unsure about stays covered.

"Good" here is not a high COCO score. A good model leaves **no body exposed**. It has to find small and far people,
people seen from the back, people cut off by the frame edge and people in crowds, and its cover must reach the edges
of the body. Covering a bit of background by mistake is a much smaller problem than leaving a person visible.

## Where it sits in a pipeline

```text
video frame ──► downscale (or tile) ──► person detector / segmenter ──► tracker ──► per-person state
                                         (this page)                    (06)          │
                                                                                      ├─ gender vote per track (03), optional
                                                                                      ▼
                                       render ◄── blur / solid cover ◄── dilate box or mask, hold after a miss
```

- **Before:** frames are sampled (Naqi analyses 10 fps, Sitr 8 fps, Mubah every frame or every 3rd) and scaled to the
  detector input. Network input size decides how many small people you find (see below).
- **This page:** boxes or masks for every person.
- **After:** a [tracker](../06-tracking/README.md) keeps each person's cover steady between detections and carries the
  gender vote. Covers are then enlarged (Naqi: box +12 %; Mubah: +12 % per side, +4 % per skipped frame) and held for a
  short time after the detector misses someone.
- **Alongside:** a face detector ([04](../04-face-detection/README.md)) feeds the gender vote, and a whole-frame NSFW gate
  ([07](../07-nsfw/README.md)) covers scenes that should be hidden entirely.

## Quick picks

Our current recommendation for each device. "Candidate" picks are educated guesses until we benchmark them.

<!-- BEGIN GENERATED: picks -->
| Device | Recommended |
|---|---|
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> Phone | [YOLO11n-seg (Ultralytics)](#yolo11n-seg), [YOLOX-Nano](#yolox-nano) |
| <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> Browser | [YOLOX-Nano](#yolox-nano) |
| <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> Desktop CPU | [YOLOX-S](#yolox-s) |
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> GPU / Apple silicon | [D-FINE-S](#d-fine-s), [YOLOX-S](#yolox-s) |
| <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> Server GPU | [Faster R-CNN ResNet-50 FPN v2 (torchvision)](#faster-rcnn-r50-fpn-v2), [SAM 3 / SAM 3.1](#sam3) |
<!-- END GENERATED: picks -->

## By the lightest device each model runs well on

<!-- BEGIN GENERATED: by-tier -->
- <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> **Phone**: [YOLO11n-seg (Ultralytics)](#yolo11n-seg), [YOLOX-Nano](#yolox-nano), [Apple Vision human body pose (DetectHumanBodyPoseRequest)](#apple-vision-body-pose) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)">, [Apple Vision human rectangles (VNDetectHumanRectanglesRequest)](#apple-vision-human-rectangles) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)">, [Apple Vision person segmentation (VNGeneratePersonSegmentationRequest)](#apple-vision-person-segmentation) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)">, [YOLO11n / s / m detect (Ultralytics)](#yolo11n), [YOLO26n / s / m detect (Ultralytics)](#yolo26n), [YOLO26n / s / m-seg (Ultralytics)](#yolo26n-seg), [YOLOv8n detect / seg (Ultralytics)](#yolov8n), [Apple Vision subject lifting (GenerateForegroundInstanceMaskRequest)](#apple-vision-foreground-instance-mask) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)">, [D-FINE-N](#d-fine-n), [DEIMv2 Atto / Femto / Pico / N / S](#deimv2), [MediaPipe Object Detector (EfficientDet-Lite0 / SSD-MobileNetV2)](#mediapipe-efficientdet-lite0), [MediaPipe Selfie Segmenter (square / landscape)](#mediapipe-selfie-segmenter), [ML Kit Pose Detection](#mlkit-pose-detection) <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"><img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)">, [ML Kit Selfie Segmentation](#mlkit-selfie-segmentation) <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"><img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)">, [ML Kit Subject Segmentation](#mlkit-subject-segmentation) <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android">, [MODNet (portrait matting)](#modnet), [NanoDet-Plus](#nanodet-plus), [PP-PicoDet XS / S / M / L](#pp-picodet), [RF-DETR Atto / Femto / Pico](#rf-detr-atto-pico), [RTMDet tiny / s / m (detect)](#rtmdet), [YOLO-Wholebody34 N / T / S / C / E (PINTO)](#yolo-wholebody34), [YOLOv10 n / s / m](#yolov10n), [Apple Vision person instance masks (VNGeneratePersonInstanceMaskRequest)](#apple-vision-person-instance-mask) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)">, [MediaPipe Pose Landmarker (lite / full) as a body detector](#mediapipe-pose-landmarker), [YOLOX-Tiny](#yolox-tiny)
- <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> **Browser**: [BodyPix 2.0 (TensorFlow.js)](#bodypix), [DeepLabV3 MobileNet (MediaPipe / torchvision)](#deeplabv3-mobilenet), [MobileSAM / MobileSAMv2](#mobilesam), [Robust Video Matting (RVM) MobileNetV3 / ResNet50](#robust-video-matting)
- <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> **Desktop CPU**: [YOLOX-S](#yolox-s), [deepghs anime_person_detection](#deepghs-anime-person), [DEIM (D-FINE / RT-DETRv2 based) N / S / M](#deim-d-fine), [MediaPipe Selfie Multiclass 256](#mediapipe-selfie-multiclass), [RTMDet-Ins tiny / s / m](#rtmdet-ins-s), [Windows AI Image Foreground Extractor (ImageForegroundExtractor)](#windows-image-foreground-extractor) <img src="../../site/icons/windows.svg" width="16" height="16" alt="Windows" title="Windows">, [Windows AI Image Object Extractor (ImageObjectExtractor)](#windows-image-object-extractor) <img src="../../site/icons/windows.svg" width="16" height="16" alt="Windows" title="Windows">, [YOLO (MultimediaTechLab, MIT YOLOv9/v7)](#yolo-multimediatechlab)
- <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> **GPU / Apple silicon**: [D-FINE-S](#d-fine-s), [Faster R-CNN ResNet-50 FPN v2 (torchvision)](#faster-rcnn-r50-fpn-v2), [D-FINE-M](#d-fine-m), [RT-DETRv2 R18 (also RT-DETR R18/R34)](#rt-detrv2-r18), [RT-DETRv2 R50](#rt-detrv2-r50), [BiRefNet (general / lite / portrait / matting)](#birefnet), [EfficientSAM Ti / S](#efficientsam), [EfficientSAM3 / SAM3-LiteText](#efficientsam3), [Grounding DINO T / B](#grounding-dino), [OWLv2 B/16 / L/14](#owlv2), [RF-DETR Nano / Small / Medium / Large](#rf-detr), [RF-DETR-Seg Nano / Small / Medium / Large](#rf-detr-seg), [RT-DETRv4 S / M / L / X](#rt-detrv4), [SAM 2.1 tiny (also small / base+ / large)](#sam2.1-tiny), [Segment Anything (SAM) ViT-B / L / H](#sam-vit), [YOLO-World v2.1 S / M / L / X](#yolo-world), [YOLO12 n / s](#yolo12n), [YOLOX-M](#yolox-m)
- <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> **Server GPU**: [SAM 3 / SAM 3.1](#sam3)
- <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> **Unknown (no released weights or no reports yet)**: [Apple Vision tap-to-segment (GenerateIterativeSegmentationRequest)](#apple-vision-iterative-segmentation) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)">
<!-- END GENERATED: by-tier -->

## Comparison

<!-- BEGIN GENERATED: table -->
| Model | Type | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> | <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> | <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> | <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> | <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> | Size | Headline result | Licence | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| [YOLO11n-seg (Ultralytics)](#yolo11n-seg) | Instance segmentation (outlines) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 2.9M · 5.8 MB | COCO mask mAP50-95 (box) 32.0 (38.9) (COCO val2017) | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped |
| [YOLOX-Nano](#yolox-nano) | Person detection (boxes) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 0.91M · 3.7 MB | women shown (whole Sitr pipeline, hide-women strict) 1 of 299 (0.3 %) (366 Wikimedia Commons photos) | Apache-2.0 | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped |
| [Apple Vision human body pose (DetectHumanBodyPoseRequest)](#apple-vision-body-pose) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> | Built-in platform APIs | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | person recall (box = hull of joints, centre rule) 16.6 % overall; 54.4 % large, 22.4 % back views, 0 % small (Sitr COCO person-recall set (796 people)) | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured |
| [Apple Vision human rectangles (VNDetectHumanRectanglesRequest)](#apple-vision-human-rectangles) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> | Built-in platform APIs | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | person recall (IoU ≥ 0.5), revision 2 25.8 % full body; 37.8 % full ∪ upper body (Sitr COCO person-recall set (796 people)) | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured |
| [Apple Vision person segmentation (VNGeneratePersonSegmentationRequest)](#apple-vision-person-segmentation) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> | Built-in platform APIs | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | body-interior points covered (fast / balanced / accurate) 28/28, 25/28, 26/28 (Naqi Apple review, 3 hard cases from two YouTube Shorts) | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured |
| [YOLO11n / s / m detect (Ultralytics)](#yolo11n) | Person detection (boxes) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 2.6M | COCO box mAP50-95 (n / s / m) 39.5 / 47.0 / 51.5 (COCO val2017) | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured |
| [YOLO26n / s / m detect (Ultralytics)](#yolo26n) | Person detection (boxes) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 2.4M · 9.9 MB | COCO box mAP50-95 (n / s / m) 40.9 / 48.6 / 53.1 (COCO val2017) | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured |
| [YOLO26n / s / m-seg (Ultralytics)](#yolo26n-seg) | Instance segmentation (outlines) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 2.7M · 5.5 MB | COCO mask mAP50-95 (box), n / s / m 33.9 (39.6) / 40.0 (47.3) / 44.1 (52.5) (COCO val2017) | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured |
| [YOLOv8n detect / seg (Ultralytics)](#yolov8n) | Person detection (boxes) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 3.2M | COCO box mAP50-95 (det n); seg n mask (box) 37.3; 30.5 (36.7) (COCO val2017) | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured |
| [Apple Vision subject lifting (GenerateForegroundInstanceMaskRequest)](#apple-vision-foreground-instance-mask) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> | Built-in platform APIs | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | — | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [D-FINE-N](#d-fine-n) | Person detection (boxes) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 4M · 4.5 MB | COCO box mAP50-95 42.8 (COCO val2017) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [DEIMv2 Atto / Femto / Pico / N / S](#deimv2) | Person detection (boxes) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 0.5M | COCO box mAP50-95 (Atto / Femto / Pico / N / S) 23.8 / 31.0 / 38.5 / 43.0 / 50.9 (COCO val2017) | DEIMv2 License / DEIMv2 License (non-commercial) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [MediaPipe Object Detector (EfficientDet-Lite0 / SSD-MobileNetV2)](#mediapipe-efficientdet-lite0) | Person detection (boxes) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [MediaPipe Selfie Segmenter (square / landscape)](#mediapipe-selfie-segmenter) | Selfie / portrait segmentation and matting | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 0.106M · 0.25 MB | mask IoU 96.5 % (Google's 1,594-image evaluation set (model card)) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [ML Kit Pose Detection](#mlkit-pose-detection) <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"><img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> | Built-in platform APIs | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 10.1 MB | — | ML Kit terms <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [ML Kit Selfie Segmentation](#mlkit-selfie-segmentation) <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"><img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> | Built-in platform APIs | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | — | — | ML Kit terms <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [ML Kit Subject Segmentation](#mlkit-subject-segmentation) <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"> | Built-in platform APIs | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | — | — | ML Kit terms <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [MODNet (portrait matting)](#modnet) | Selfie / portrait segmentation and matting | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 6.6 MB | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [NanoDet-Plus](#nanodet-plus) | Person detection (boxes) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [PP-PicoDet XS / S / M / L](#pp-picodet) | Person detection (boxes) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 1.18M | COCO box mAP50-95 (XS-320 / S-416 / M-416 / L-640) 23.5 / 32.5 / 37.5 / 42.6 (COCO val2017) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [RF-DETR Atto / Femto / Pico](#rf-detr-atto-pico) | Person detection (boxes) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 7.4M | COCO box mAP50-95 (Atto / Femto / Pico) 30.5 / 37.8 / 41.6 (COCO val2017) | PML-1.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [RTMDet tiny / s / m (detect)](#rtmdet) | Person detection (boxes) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 4.8M | COCO box mAP50-95 (tiny / s / m) 41.1 / 44.6 / 49.4 (COCO val2017) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [YOLO-Wholebody34 N / T / S / C / E (PINTO)](#yolo-wholebody34) | Person detection (boxes) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 2.4 MB | body AP50-95 (N / T / S / C / E) 0.606 / 0.743 / 0.850 / 0.877 / 0.894 (author's own validation set (not comparable with COCO)) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [YOLOv10 n / s / m](#yolov10n) | Person detection (boxes) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 2.3M | COCO box mAP50-95 (n / s / m) 38.5 / 46.3 / 51.1 (COCO val2017) | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Apple Vision person instance masks (VNGeneratePersonInstanceMaskRequest)](#apple-vision-person-instance-mask) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> | Built-in platform APIs | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | principal people found / body points covered 10/11, 22/28 (Naqi Apple review, 107 frames) | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [MediaPipe Pose Landmarker (lite / full) as a body detector](#mediapipe-pose-landmarker) | Person detection (boxes) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | frames covered by the body blur (lite / full) 1332 / 1241 of 1598 (Naqi Apple body comparison, one 53 s Short) | Apache-2.0 | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [YOLOX-Tiny](#yolox-tiny) | Person detection (boxes) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 5.06M · 10.3 MB | person recall (IoU ≥ 0.5) 78.9 % at 1280×768; 71.0 % at 640×384 (Sitr COCO person-recall set (200 images, 796 people ≥ 40 px)) | Apache-2.0 | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [BodyPix 2.0 (TensorFlow.js)](#bodypix) | Selfie / portrait segmentation and matting | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | — | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [DeepLabV3 MobileNet (MediaPipe / torchvision)](#deeplabv3-mobilenet) | Selfie / portrait segmentation and matting | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 2.78 MB | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [MobileSAM / MobileSAMv2](#mobilesam) | Promptable segmentation (SAM family) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 9.66M | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Robust Video Matting (RVM) MobileNetV3 / ResNet50](#robust-video-matting) | Selfie / portrait segmentation and matting | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [YOLOX-S](#yolox-s) | Person detection (boxes) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 9.0M · 18.2 MB | person recall (IoU ≥ 0.5) 85.1 % (677/796) (Sitr COCO person-recall set, 1280×768 input) | Apache-2.0 | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped |
| [deepghs anime_person_detection](#deepghs-anime-person) | Person detection (boxes) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | MIT / MIT (model card) / AGPL in practice <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [DEIM (D-FINE / RT-DETRv2 based) N / S / M](#deim-d-fine) | Person detection (boxes) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 4M | COCO box mAP50-95 (DEIM-D-FINE N / S / M) 43.0 / 49.0 / 52.7 (COCO val2017) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [MediaPipe Selfie Multiclass 256](#mediapipe-selfie-multiclass) | Selfie / portrait segmentation and matting | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 16.4 MB | mean IoU over 6 classes 77.2 % (Google's 918-image evaluation set (model card)) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [RTMDet-Ins tiny / s / m](#rtmdet-ins-s) | Instance segmentation (outlines) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 10.2M | COCO mask mAP50-95 (box), tiny / s / m 35.4 (40.5) / 38.7 (44.0) / 42.1 (48.8) (COCO val2017) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Windows AI Image Foreground Extractor (ImageForegroundExtractor)](#windows-image-foreground-extractor) <img src="../../site/icons/windows.svg" width="16" height="16" alt="Windows" title="Windows"> | Built-in platform APIs | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | — | Windows App SDK / Windows OS component <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Windows AI Image Object Extractor (ImageObjectExtractor)](#windows-image-object-extractor) <img src="../../site/icons/windows.svg" width="16" height="16" alt="Windows" title="Windows"> | Built-in platform APIs | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | — | Windows App SDK / Windows OS component <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [YOLO (MultimediaTechLab, MIT YOLOv9/v7)](#yolo-multimediatechlab) | Person detection (boxes) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [D-FINE-S](#d-fine-s) | Person detection (boxes) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 10M | COCO box mAP50-95 48.5 (COCO val2017) | Apache-2.0 | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped |
| [Faster R-CNN ResNet-50 FPN v2 (torchvision)](#faster-rcnn-r50-fpn-v2) | Person detection (boxes) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 43.7M · 167 MB | COCO box mAP50-95 46.7 (COCO val2017) | BSD-3-Clause | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped |
| [D-FINE-M](#d-fine-m) | Person detection (boxes) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 19M | COCO box mAP50-95 52.3 (COCO val2017) | Apache-2.0 | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured |
| [RT-DETRv2 R18 (also RT-DETR R18/R34)](#rt-detrv2-r18) | Person detection (boxes) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 20M | COCO box mAP50-95 (v2-S, R18) 48.1 (COCO val2017) | Apache-2.0 | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured |
| [RT-DETRv2 R50](#rt-detrv2-r50) | Person detection (boxes) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 42M | COCO box mAP50-95 (v2-M R50) 51.9 (COCO val2017) | Apache-2.0 | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured |
| [BiRefNet (general / lite / portrait / matting)](#birefnet) | Selfie / portrait segmentation and matting | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 115 MB | — | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [EfficientSAM Ti / S](#efficientsam) | Promptable segmentation (SAM family) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [EfficientSAM3 / SAM3-LiteText](#efficientsam3) | Promptable segmentation (SAM family) | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | Apache-2.0 / Apache-2.0 (tag) <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Grounding DINO T / B](#grounding-dino) | Open-vocabulary detection (text prompts) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 719 MB | COCO zero-shot box AP (T) 48.4 (COCO val2017) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [OWLv2 B/16 / L/14](#owlv2) | Open-vocabulary detection (text prompts) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 128 MB | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [RF-DETR Nano / Small / Medium / Large](#rf-detr) | Person detection (boxes) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 30.5M · 28.8 MB | COCO box mAP50-95 (N / S / M / L) 48.4 / 53.0 / 54.7 / 56.5 (COCO val2017) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [RF-DETR-Seg Nano / Small / Medium / Large](#rf-detr-seg) | Instance segmentation (outlines) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 33.6M | COCO mask mAP50-95 (N / S / M / L) 40.3 / 43.1 / 45.3 / 47.1 (COCO val2017) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [RT-DETRv4 S / M / L / X](#rt-detrv4) | Person detection (boxes) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | COCO box mAP50-95 (S / M / L / X) 49.8 / 53.7 / 55.4 / 57.0 (COCO val2017) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [SAM 2.1 tiny (also small / base+ / large)](#sam2.1-tiny) | Promptable segmentation (SAM family) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 38.9M | video J&F (tiny / small / base+ / large) 76.5 / 76.6 / 78.2 / 79.5 (SA-V test) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Segment Anything (SAM) ViT-B / L / H](#sam-vit) | Promptable segmentation (SAM family) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 636M | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [YOLO-World v2.1 S / M / L / X](#yolo-world) | Open-vocabulary detection (text prompts) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | LVIS zero-shot AP (S / M / L / X) 18.5 / 24.1 / 26.8 / 28.6 (LVIS minival) | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [YOLO12 n / s](#yolo12n) | Person detection (boxes) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 2.6M | COCO box mAP50-95 (n / s) 40.6 / 48.0 (COCO val2017) | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [YOLOX-M](#yolox-m) | Person detection (boxes) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 25.3M · 50.8 MB | person recall (IoU ≥ 0.5) 87.1 % at 1280×768 (Sitr COCO person-recall set) | Apache-2.0 | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [SAM 3 / SAM 3.1](#sam3) | Promptable segmentation (SAM family) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 848M | — | SAM License / SAM License (gated) <img src="../../site/icons/file-text.svg" width="16" height="16" alt="Custom terms" title="Custom terms"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Apple Vision tap-to-segment (GenerateIterativeSegmentationRequest)](#apple-vision-iterative-segmentation) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> | Built-in platform APIs | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | — | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |

<sub>Generated from `data/models/` by `scripts/build.py`. <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"> <img src="../../site/icons/compass.svg" width="16" height="16" alt="Browser built-in" title="Browser built-in"> <img src="../../site/icons/windows.svg" width="16" height="16" alt="Windows" title="Windows"> built into Apple / Android / the browser / Windows. <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> Practical · <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> Works with caveats · <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> Not practical · <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> Unknown. Licence: <img src="../../site/icons/file-text.svg" width="16" height="16" alt="Custom terms" title="Custom terms"> Custom terms · <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> Copyleft · <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> Non-commercial · <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> Unclear · <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> Proprietary.</sub>
<!-- END GENERATED: table -->

Numbers come from each model's paper, model card or from our sibling projects, on different datasets and devices,
so compare within a row's source, not across rows. Our own like-for-like benchmark is planned: see
[the test queue](../../docs/test-queue.md).

## How to choose

**1. Box or outline?** A box is a superset of the body, so it is the safer cover. Mubah blurs dilated boxes and dropped
masks on purpose. In Naqi's tests a YOLO11n-seg mask left a strip of abdomen visible on a close-up that the box covered,
so Naqi uses an expanded box for normal "Body" mode and masks only for "Precise body". Choose masks only when covering
background really bothers the viewer, and dilate them.

**2. Mind the licence (the Ultralytics trap).** Ultralytics YOLOv8, YOLO11, YOLO12, YOLO26, THU's YOLOv10, and *every*
model trained with the Ultralytics library (face and NudeNet fine-tunes included, whatever their model card says) are
AGPL-3.0. That is fine for an open-source app that publishes its full source, including for a hosted web demo, but it
traps anyone who later wants a closed or paid app. Permissive alternatives exist at every size:

| Need | Apache / MIT / BSD option | Avoid if you cannot share source |
|---|---|---|
| Tiny box detector (phone, browser) | YOLOX-Nano, PP-PicoDet, D-FINE-N, YOLO-Wholebody34 (MIT) | YOLO26n, YOLO11n |
| Mid box detector | YOLOX-S, D-FINE-S, DEIM, RT-DETRv2/v4, RTMDet | YOLO11s/m |
| Best accuracy | RF-DETR N–L, Faster R-CNN v2 (BSD) | — |
| Outlines | RF-DETR-Seg, RTMDet-Ins | YOLO11n-seg, YOLO26n-seg |

Also watch: DEIMv2 is non-commercial, RF-DETR Atto/Femto/Pico use Roboflow's PML licence, RVM and YOLO-World are GPL,
and SAM 3 has its own Meta licence.

**3. Per device.**

- <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> **Phone.** YOLOX-Nano (3.7 MB, Apache) is the permissive pick; YOLO11n-seg is the measured one: on a Galaxy S23 at
  10 fps it adds about 1.4× the video length to an offline job and gives masks too. On iPhone, Apple Vision human
  rectangles (revision 3) are a zero-download fallback; revision 2 is too weak (25.8 % recall). D-FINE-N and PP-PicoDet
  are the Apache candidates to test next.
- <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> **Browser.** YOLOX-Nano runs in Sitr's Chrome extension at 24–27 ms per frame on 4 WASM threads. D-FINE-N and
  RF-DETR-Nano have transformers.js ports for WebGPU, untested by us.
- <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> **Desktop CPU.** YOLOX-S. Its recall is the best documented of any detector here (85 % on Sitr's COCO set at
  1280×768). Drop to 640 input if it is too slow, knowing that small-person recall falls.
- <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> **GPU / Apple silicon.** YOLOX-S on the Neural Engine runs at 15 ms at 1280×768 (Sitr, live screen blur). For
  offline files D-FINE-S (Mubah) at 640–960 is a good Apache choice; RF-DETR-Seg is the permissive candidate for
  outlines.
- <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> **Server.** Faster R-CNN v2 at 1280 found the most people in Mubah's crowd photo. SAM 3 can take a text prompt
  ("woman") and track masks through the video; it needs a big GPU and its own licence review.

**4. Input size matters more than the model.** YOLOX-S found 72.2 % of people at 640×384 and 85.1 % at 1280×768; the
capture size (1280 vs 1920) changed nothing. Small people need a large network input or tiling. The exception is DETRs
trained at 640 (D-FINE, RT-DETR): they get *worse* above about 960 (D-FINE-S found 36 people at 960 and 16 at 1280 on the
same crowd photo), so tile instead of upscaling them.

**5. Live or offline?**

| | Live (screen, call, playing video) | Offline (cleaning a file) |
|---|---|---|
| Budget | ~33 ms per frame, often less | minutes per video are fine |
| Detector | nano/small, run every 2–4 frames | larger model, every frame, higher resolution |
| Between detections | tracker prediction + hold | can look ahead and pad covers backwards in time |
| Outlines | box or cheap mask | masks, SAM 2.1 propagation, matting |

**6. Selective covering.** Standard detectors only say "person". To spare men or women you need a gender decision per
track ([03](../03-gender-recognition/README.md)), and every project here makes it fail closed. Open-vocabulary models
(YOLO-World, Grounding DINO, SAM 3 "woman") and YOLO-Wholebody34's male/female attributes are interesting experiments,
not a replacement for that rule.

## Known limits

- **Small and far people.** This is the most common miss. Pedestrians about 20 px tall in Naqi's 640 analysis frame
  stayed visible; Vision human rectangles (rev 2) found 1.6 % of small people on Sitr's set; even YOLOX-S at 1280×768
  found 78.4 %. A person on a screen inside the video (a camera viewfinder, a TV) was missed by both YOLO models in
  Naqi's review.
- **Masks leave gaps.** Silhouettes miss loose clothing, fingers and edges, and one Naqi close-up showed abdomen through
  a mask gap. Dilate masks or use boxes.
- **Extreme close-ups and odd framing.** Detector confidence can sag to 0.10–0.27 on a face-filling close-up; Mubah lost
  a woman's track that way until it let low-confidence boxes extend tracks. Collages and split screens also confuse
  detectors (Vision rev 2 missed a three-panel collage).
- **Crowds.** Box counts in crowds swing widely between models and resolutions, and trackers fragment (one Naqi crowd
  shot produced 256 tracks). Covering the whole region, or the whole frame, is often the honest answer.
- **Cartoons and anime.** COCO detectors partly work on 3D animation and poorly on anime; a dedicated model
  (deepghs anime_person_detection) is needed and untested.
- **Latency of the first cover.** With 8 fps sampling a new person can be visible for 125–200 ms before the first
  cover (Sitr). Offline jobs can pad covers backwards in time; live jobs cannot.
- **Gender is not detection.** All-person models cannot implement "women only" by themselves, and zero-shot text
  prompts carry bias. Keep "cover everyone" as the default.
- **Thin evidence.** Our sibling projects measured on one Galaxy S23 and one M3 Mac; there are no mid-range phone,
  Windows, NVIDIA or browser-GPU numbers. Sitr's recall set is 200 COCO photos; there is no labelled set of hijab, niqab
  or abaya wearers, back views in modest dress, or cartoons yet. Mubah's crowd figures are box counts, not recall.

## Models in detail

<!-- BEGIN GENERATED: details -->
<a id="yolo11n-seg"></a>

### YOLO11n-seg (Ultralytics)

Instance segmentation (outlines) · Ultralytics · 2024 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped

Naqi's shipped body detector on Android, iOS, web and server: one 6–12 MB model gives both person boxes and silhouettes, measured on a real phone. Choose it for open-source apps that can accept AGPL; otherwise use YOLOX or RF-DETR-Seg.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 2.9M · 5.8 MB (Core ML MLProgram fp16 as shipped by Naqi (Apple); the ONNX fp32 export is 11.7 MB) |
| Input | 640×640 letterbox |
| Formats | pytorch, onnx, coreml, tflite, tfjs, openvino, ncnn |
| Licence | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — AGPL-3.0 or a paid Ultralytics Enterprise licence. Anything you train with Ultralytics is treated as AGPL too, and AGPL covers network use, so a hosted demo must publish its source. COCO-trained. |
| Links | [code](https://github.com/ultralytics/ultralytics) · [docs](https://docs.ultralytics.com/models/yolo11/) |

**Reported results**

- COCO mask mAP50-95 (box) 32.0 (38.9) (COCO val2017) · [source](https://docs.ultralytics.com/models/yolo11/)
- principal people found / body points covered (union of masks) 10/11 people, 26/28 points (Naqi Apple review, 107 frames from two YouTube Shorts (diagnostic, not recall)) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)
- face→body unique association 8/8 (YOLO26n-seg 6/8) (same Naqi review) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)
- mean covered area vs old face-only output box 0.723, mask 0.620 (before 0.585) (Naqi Android, 53 s Short) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/body-10fps-2026-10.md)

**Speed**

- Galaxy S23, CPU (ONNX Runtime XNNPACK, 4 threads), 10 fps sampling: 74.8 s analysis for a 53.3 s Short (≈1.3–1.4× the source length) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/body-10fps-2026-10.md)
- M3 Mac, Core ML, all compute units: 7.02 ms per frame (CPU+GPU 11.93 ms, CPU only 17.73 ms) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)
- M3 Mac, ONNX Runtime CPU, 4 threads: 43.0 ms boxes, 44.1 ms with masks (p50) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/body-10fps-2026-10.md)

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Shipped), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Shipped), [Naqi (web)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Shipped), [Naqi (server)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Shipped)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: AGPL: any app that bundles it must publish its source under AGPL (or buy a licence). Pedestrians about 20 px tall in a 640 analysis frame stay visible. Masks alone left a strip of abdomen and clothing holes visible in Naqi's tests, so Naqi covers a 12 % expanded box for normal body mode.

<a id="yolox-nano"></a>

### YOLOX-Nano

Person detection (boxes) · Megvii · 2021 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped

A 3.7 MB Apache-licensed person detector that already runs live in Sitr's Chrome extension at about 25 ms per frame on CPU. Choose it when you need a box detector that is small, permissive and proven in the browser or on a phone.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 0.91M · 3.7 MB (official yolox_nano.onnx, fp32) |
| Input | 416×416 |
| Formats | pytorch, onnx, ncnn, openvino |
| Licence | Apache-2.0 — Trained on COCO train2017 (annotations CC BY 4.0, images under their Flickr licences). |
| Links | [code](https://github.com/Megvii-BaseDetection/YOLOX) · [paper](https://arxiv.org/abs/2107.08430) |

**Reported results**

- women shown (whole Sitr pipeline, hide-women strict) 1 of 299 (0.3 %) (366 Wikimedia Commons photos) — YOLOX-Nano + YuNet + MobileNetV3 gender model; a half-size second pass rescues small people · [source](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)
- COCO box mAP50-95 25.8 (COCO val2017) · [source](https://github.com/Megvii-BaseDetection/YOLOX)

**Speed**

- M3 Mac, Chrome, ONNX Runtime Web WASM, 4 threads: 24–27 ms per frame (p50) · [source](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)
- M3 Mac, Chrome, ONNX Runtime Web WASM, 1 thread: 36–50 ms per frame (p50) · [source](https://github.com/haithamassoli/Sitr/blob/main/blur-extension/README.md)

**Used in**: [Sitr (browser extension)](https://github.com/haithamassoli/Sitr) (Shipped)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Low COCO accuracy (25.8 AP). Misses small or far people and heavy occlusion; Sitr adds a half-size second pass and covers whole frames when unsure. A new person can stay visible for 125–200 ms before the cover appears at 8 fps sampling.

<a id="apple-vision-body-pose"></a>

### Apple Vision human body pose (DetectHumanBodyPoseRequest)

Built-in platform APIs · Apple · 2020 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured

Vision's 2D skeleton (19 joints per person), free on every iPhone, iPad and Mac since iOS 14. It can find a body whose face is hidden and tells you where the torso and legs are, but in Sitr's test it found fewer people than the human-rectangles request, so use it only as an extra signal.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (Built into the OS) |
| Built in | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> Apple (iOS, iPadOS, macOS) — In the OS; iOS 14+, macOS 11+ (revision 2 with hands: iOS 18+, macOS 15+) |
| Input | any image or pixel buffer; returns one observation of up to 19 named body joints per person |
| Formats | api |
| Licence | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — Part of iOS, iPadOS and macOS; nothing to download or redistribute. |
| Links | [docs](https://developer.apple.com/documentation/vision/detecthumanbodyposerequest) · [web](https://developer.apple.com/documentation/vision/vndetecthumanbodyposerequest) |

**Reported results**

- person recall (box = hull of joints, centre rule) 16.6 % overall; 54.4 % large, 22.4 % back views, 0 % small (Sitr COCO person-recall set (796 people)) · [source](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md)
- joints per person 19 (revision 1) · [source](https://developer.apple.com/documentation/vision/vnhumanbodyposeobservation/jointname)

**Speed**

- M3 Mac, Vision, 1280 px CGImage (noisy run): 32.0 ms p50 / 73.3 ms p95 · [source](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md)

**Used in**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md) (Measured)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Gives joints, not a box or a mask: you build the cover from the joint hull and must pad it generously. On Sitr's COCO set it found 16.6 % of people (25.8 % for human rectangles), none under 80 px and only 22.4 % of back views. Adding it to human rectangles raised recall by under one point at twice the cost. No published results for seated people, loose clothing such as an abaya that hides the limbs, or video.

<a id="apple-vision-human-rectangles"></a>

### Apple Vision human rectangles (VNDetectHumanRectanglesRequest)

Built-in platform APIs · Apple · 2019 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured

Free person boxes built into iOS and macOS. Revision 3 (iOS 27) is much better than revision 2 and was one of Naqi's two recommended starting points; keep it as a zero-download fallback, not as the main detector.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (in the OS) |
| Built in | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> Apple (iOS, iPadOS, macOS) — In the OS; iOS 13+, macOS 10.15+ (full body from iOS 15) |
| Input | any image; optional upperBodyOnly |
| Formats | api |
| Licence | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — Built into iOS/macOS. Revision 3 ships with iOS 27. |
| Links | [docs](https://developer.apple.com/documentation/vision/vndetecthumanrectanglesrequest) |

**Reported results**

- person recall (IoU ≥ 0.5), revision 2 25.8 % full body; 37.8 % full ∪ upper body (Sitr COCO person-recall set (796 people)) — small people 1.6 %, back views 43.5 %; YOLOX-S got 85.1 % on the same set · [source](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md)
- principal people found (rev 2 / rev 3) 7/11 / 10/11 (Naqi Apple review, 107 frames) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)

**Speed**

- M3 Mac, Vision, quiet run, 1280 px: 2.7 ms p50 · [source](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md)
- M3 Mac, Vision, 360×640 frames (rev 2 / rev 3): 6.44 / 8.78 ms · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)

**Used in**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr) (Rejected), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Measured)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Revision 2 found only 25.8 % of people on Sitr's COCO set and almost no small people (1.6 %); adding body pose added under one point at 2× the cost. It also missed a three-panel collage in Naqi's review. Sitr rejected it as the primary detector.

<a id="apple-vision-person-segmentation"></a>

### Apple Vision person segmentation (VNGeneratePersonSegmentationRequest)

Built-in platform APIs · Apple · 2021 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured

A free, zero-download person mask on iPhone and Mac; the 'fast' level is quick enough for video. Choose it when you want to cover everyone in an Apple app without bundling a model.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (in the OS) |
| Built in | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> Apple (iOS, iPadOS, macOS) — In the OS; iOS 15+, macOS 12+ |
| Input | any image; quality levels fast / balanced / accurate |
| Formats | api |
| Licence | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — Built into iOS/macOS; free to use in apps under Apple's SDK terms. Nothing to download. |
| Links | [docs](https://developer.apple.com/documentation/vision/vngeneratepersonsegmentationrequest) |

**Reported results**

- body-interior points covered (fast / balanced / accurate) 28/28, 25/28, 26/28 (Naqi Apple review, 3 hard cases from two YouTube Shorts) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)

**Speed**

- M3 Mac, Vision (fast / balanced / accurate): 8.30 / 18.88 / 60.67 ms per frame · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)

**Used in**: [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Measured)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: One mask for all people, so it cannot spare men or women selectively. Apple-only. Naqi tested it but shipped YOLO11n-seg as one model for every iOS version it supports.

<a id="yolo11n"></a>

### YOLO11n / s / m detect (Ultralytics)

Person detection (boxes) · Ultralytics · 2024 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured

The box-only YOLO11; Naqi's 2026-10-05 body comparison chose 'YOLO11n box + IoU tracker' as its starting point. Choose it when you only need boxes and AGPL is acceptable.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 2.6M (n; s 9.4M, m 20.1M) |
| Input | 640×640 (Naqi's Apple test exported n at 320) |
| Formats | pytorch, onnx, coreml, tflite, tfjs, openvino, ncnn |
| Licence | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — AGPL-3.0 or Ultralytics Enterprise. COCO-trained. |
| Links | [code](https://github.com/ultralytics/ultralytics) · [docs](https://docs.ultralytics.com/models/yolo11/) |

**Reported results**

- COCO box mAP50-95 (n / s / m) 39.5 / 47.0 / 51.5 (COCO val2017) · [source](https://docs.ultralytics.com/models/yolo11/)
- frames covered by the body blur 1233 of 1598 (IoU tracker) vs 849 for face-only (Naqi Apple body comparison, one 53 s Short) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)

**Speed**

- M3 Mac, Core ML fp16, all compute units, 320 input: 2.21 ms per frame (p50) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)
- M3 Mac, LiteRT CPU XNNPACK, 1 thread: 22.1 ms per frame (p50) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)
- T4 GPU, TensorRT (n / s / m): 1.5 / 2.5 / 4.7 ms · [source](https://docs.ultralytics.com/models/yolo11/)

**Used in**: [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Measured)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: AGPL. The box also blurs background around the person; that is the price of not leaving skin visible at the edges.

<a id="yolo26n"></a>

### YOLO26n / s / m detect (Ultralytics)

Person detection (boxes) · Ultralytics · 2026 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured

The newest Ultralytics detector: NMS-free and quick on CPU (about 1.4× faster per inference than YOLO11n-seg on the S23). Choose it for the fastest AGPL box detector.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 2.4M · 9.9 MB (n ONNX fp32 (int8 2.85 MB); s 9.5M, m 20.4M params) |
| Input | 640×640 |
| Formats | pytorch, onnx, coreml, tflite, tfjs, openvino, ncnn |
| Licence | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — AGPL-3.0 or Ultralytics Enterprise. COCO-trained. |
| Links | [code](https://github.com/ultralytics/ultralytics) · [docs](https://docs.ultralytics.com/models/yolo26/) · [onnx](https://huggingface.co/onnx-community/yolo26n-ONNX) |

**Reported results**

- COCO box mAP50-95 (n / s / m) 40.9 / 48.6 / 53.1 (COCO val2017) · [source](https://docs.ultralytics.com/models/yolo26/)

**Speed**

- M3 Mac, ONNX Runtime CPU, 4 threads: 25.4–25.7 ms per frame (p50) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/body-10fps-2026-10.md)
- Galaxy S23, CPU (ONNX Runtime), 10 fps sampling: 52.4 s analysis for a 53.3 s Short (every frame: 154.7 s) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/body-10fps-2026-10.md)
- CPU, ONNX (Ultralytics docs; n / s / m): 38.9 / 87.2 / 220 ms · [source](https://docs.ultralytics.com/models/yolo26/)

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Measured)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: AGPL. It was Naqi Android's body mode v1 (2026-10-02) and was replaced ten days later by YOLO11n-seg, which also gives masks and associated faces to bodies better on Apple (8/8 vs 6/8).

<a id="yolo26n-seg"></a>

### YOLO26n / s / m-seg (Ultralytics)

Instance segmentation (outlines) · Ultralytics · 2026 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured

Ultralytics' newest segmenter, with the best mask AP among the AGPL nano models. Choose it when you want silhouettes at YOLO speed and can live with AGPL.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 2.7M · 5.5 MB (n-seg Core ML fp16 weights as measured by Naqi; ONNX fp32 9.29 MB; s 10.4M, m 23.6M params) |
| Input | 640×640 |
| Formats | pytorch, onnx, coreml, tflite, tfjs, openvino, ncnn |
| Licence | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — AGPL-3.0 or Ultralytics Enterprise. COCO-trained. |
| Links | [code](https://github.com/ultralytics/ultralytics) · [docs](https://docs.ultralytics.com/models/yolo26/) · [web](https://huggingface.co/qualcomm/YOLO26-Segmentation) |

**Reported results**

- COCO mask mAP50-95 (box), n / s / m 33.9 (39.6) / 40.0 (47.3) / 44.1 (52.5) (COCO val2017) · [source](https://docs.ultralytics.com/models/yolo26/)
- principal people found / body points 10/11, 26/28; face→body association 6/8 (Naqi Apple review, 107 frames) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)

**Speed**

- M3 Mac, Core ML, all compute units: 7.84 ms per frame · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)
- Snapdragon 8 Elite, NPU (Qualcomm AI Hub, n-seg): 1.7–3.5 ms · [source](https://huggingface.co/qualcomm/YOLO26-Segmentation)

**Used in**: [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Measured)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: AGPL. In Naqi's Apple review it gave two overlapping boxes for one person and paired faces with bodies less reliably than YOLO11n-seg (6/8 vs 8/8). With all compute units, one frame dropped from 2 detections to 1.

<a id="yolov8n"></a>

### YOLOv8n detect / seg (Ultralytics)

Person detection (boxes) · Ultralytics · 2023 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured

The older Ultralytics baseline that many fine-tunes (faces, NudeNet) build on. Superseded by YOLO11 and YOLO26; keep it only as a reference point.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 3.2M (det n; seg n 3.4M; s/m variants 11–27M) |
| Input | 640×640 (Naqi's Apple test exported det at 320) |
| Formats | pytorch, onnx, coreml, tflite, tfjs, openvino, ncnn |
| Licence | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — AGPL-3.0 or Ultralytics Enterprise. COCO-trained. |
| Links | [code](https://github.com/ultralytics/ultralytics) · [docs](https://docs.ultralytics.com/models/yolov8/) |

**Reported results**

- COCO box mAP50-95 (det n); seg n mask (box) 37.3; 30.5 (36.7) (COCO val2017) · [source](https://docs.ultralytics.com/models/yolov8/)
- frames covered by the body blur (boxes / masks) 1191 / 1381 of 1598 (Naqi Apple body comparison, one 53 s Short) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)

**Speed**

- M3 Mac, Core ML fp16, all compute units: 2.22 ms det (320 input), 7.34 ms seg (p50) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)
- M3 Mac, LiteRT CPU XNNPACK, 1 thread: 28 ms det (p50) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)

**Used in**: [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Measured)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: AGPL. Slower and less accurate than YOLO11n on the same Mac test.

<a id="apple-vision-foreground-instance-mask"></a>

### Apple Vision subject lifting (GenerateForegroundInstanceMaskRequest)

Built-in platform APIs · Apple · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The 'lift subject from background' engine behind iOS stickers, open to apps: one call returns a mask for each prominent object in the picture. A zero-download way to cut out the main subject of a still, when that subject is a person.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (Built into the OS) |
| Built in | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> Apple (iOS, iPadOS, macOS) — In the OS; iOS 17+, macOS 14+ |
| Input | any image or pixel buffer; returns an instance mask of the salient foreground objects |
| Formats | api |
| Licence | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — Part of iOS, iPadOS and macOS; nothing to download or redistribute. |
| Links | [docs](https://developer.apple.com/documentation/vision/generateforegroundinstancemaskrequest) · [web](https://developer.apple.com/documentation/vision/vngenerateforegroundinstancemaskrequest) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Not a person detector: it lifts whatever looks like the main subject (a pet, a cup, a car) and may leave background people out. For people only, Apple's person instance mask and person segmentation requests are the better fit. Apple publishes no accuracy or speed figures, and we know of no test of it on video frames.

<a id="d-fine-n"></a>

### D-FINE-N

Person detection (boxes) · USTC (Peterande) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A 4 MB (int8) Apache detector that beats YOLO11n on COCO and already runs in transformers.js. The strongest permissive candidate for phones and browsers; untested by us.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 4M · 4.5 MB (int8 ONNX; fp32 ONNX 15.3 MB) |
| Input | 640×640 |
| Formats | pytorch, onnx, transformers-js |
| Licence | Apache-2.0 — COCO-only weights. |
| Links | [code](https://github.com/Peterande/D-FINE) · [paper](https://arxiv.org/abs/2410.13842) · [onnx](https://huggingface.co/onnx-community/dfine_n_coco-ONNX) |

**Reported results**

- COCO box mAP50-95 42.8 (COCO val2017) · [source](https://github.com/Peterande/D-FINE)

**Speed**

- T4 GPU, TensorRT: 2.12 ms · [source](https://github.com/Peterande/D-FINE)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No phone or browser timing exists yet. Transformer decoders can be slower on mobile CPUs than their FLOPs suggest.

<a id="deimv2"></a>

### DEIMv2 Atto / Femto / Pico / N / S

Person detection (boxes) · Intellindust AI Lab · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Tiny DINOv3-backed detectors: Pico reaches 38.5 AP with 1.5M parameters. Choose them for a free, non-commercial phone app; PINTO also publishes DEIMv2-Wholebody34 models that add male/female attributes.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 0.5M (Atto; Femto 1.0M, Pico 1.5M, N 3.6M, S 9.7M) |
| Input | 320 (Atto–Pico), 640 (N, S) |
| Formats | pytorch, onnx |
| Licence | DEIMv2 License / DEIMv2 License (non-commercial) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — Custom licence that allows non-commercial use only. Uses a DINOv3-based backbone. |
| Links | [code](https://github.com/Intellindust-AI-Lab/DEIMv2) |

**Reported results**

- COCO box mAP50-95 (Atto / Femto / Pico / N / S) 23.8 / 31.0 / 38.5 / 43.0 / 50.9 (COCO val2017) · [source](https://github.com/Intellindust-AI-Lab/DEIMv2)

**Speed**

- T4 GPU, TensorRT (Atto / Femto / Pico / N / S): 1.10 / 1.45 / 2.13 / 2.32 / 5.78 ms · [source](https://github.com/Intellindust-AI-Lab/DEIMv2)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Non-commercial licence: a free app is fine, but anyone who later sells or monetises the app cannot use these weights.

<a id="mediapipe-efficientdet-lite0"></a>

### MediaPipe Object Detector (EfficientDet-Lite0 / SSD-MobileNetV2)

Person detection (boxes) · Google · 2020 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The zero-friction 'person' class in MediaPipe Tasks on Android, iOS and the web. Choose it when you are already using MediaPipe and want boxes without adding a new runtime.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — (EfficientDet-Lite0 int8 is a few MB; Lite2 is larger) |
| Input | 320×320 (Lite0), 448 (Lite2), 256 (SSD-MobileNetV2) |
| Formats | tflite, mediapipe |
| Licence | Apache-2.0 — Licence per MediaPipe model cards, not re-checked for each file. |
| Links | [docs](https://developers.google.com/edge/mediapipe/solutions/vision/object_detector) |

**Speed**

- Pixel 6, CPU, EfficientDet-Lite0 int8: 29.3 ms · [source](https://developers.google.com/edge/mediapipe/solutions/vision/object_detector)
- Pixel 6, GPU, SSD-MobileNetV2: 24 ms · [source](https://developers.google.com/edge/mediapipe/solutions/vision/object_detector)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Low input resolution: weak on small or far people, which matter most for body covering in wide shots.

<a id="mediapipe-selfie-segmenter"></a>

### MediaPipe Selfie Segmenter (square / landscape)

Selfie / portrait segmentation and matting · Google · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A 250 KB model that cuts one or two people near the camera out of the background, made for video calls. Choose it to cover a presenter or a person in a selfie-style video; not for wide shots.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 0.106M · 0.25 MB (fp16 TFLite) |
| Input | 256×256 (square) or 144×256 (landscape) |
| Formats | tflite, mediapipe, tfjs |
| Licence | Apache-2.0 |
| Links | [docs](https://developers.google.com/edge/mediapipe/solutions/vision/image_segmenter) · [weights](https://huggingface.co/litert-community/MediaPipe-ImageSegmenter-Selfie-Square) · [web](https://huggingface.co/qualcomm/MediaPipe-Selfie-Segmentation) |

**Reported results**

- mask IoU 96.5 % (Google's 1,594-image evaluation set (model card)) — female 96.25 %, male 96.86 % · [source](https://huggingface.co/litert-community/MediaPipe-ImageSegmenter-Selfie-Square)

**Speed**

- Pixel 6, CPU: 33.5 ms (whole pipeline) · [source](https://developers.google.com/edge/mediapipe/solutions/vision/image_segmenter)
- Snapdragon 8 Elite, NPU (Qualcomm AI Hub): 0.12–0.38 ms · [source](https://huggingface.co/qualcomm/MediaPipe-Selfie-Segmentation)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: The model card rules out people more than 4 m from the camera and multiple people at very different scales. It gives one mask for all people, so it cannot spare anyone.

<a id="mlkit-pose-detection"></a>

### ML Kit Pose Detection

Built-in platform APIs · Google · 2020 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Google's 33-point body skeleton for Android and iOS, with an in-frame score per point. It finds a body even when the face is turned away or hidden, so it can draw a cover around one person where a face detector sees nothing.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 10.1 MB (Android app-size increase for the base SDK; about 13.3 MB for the accurate SDK. Up to 29.6 MB (base) on iOS.) |
| Built in | <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"> Android · <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> Apple (iOS, iPadOS, macOS) — Bundled by the vendor SDK; Android 6+ (API 23); iOS through the ML Kit pod |
| Input | Camera frames or still images; Google suggests at least 480x360 px for real time |
| Formats | api |
| Licence | ML Kit terms <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — Closed SDK, beta. Bundled only: the model ships inside the app; there is no Play-services variant. |
| Links | [docs](https://developers.google.com/ml-kit/vision/pose-detection) |

**Speed**

- Pixel 3 XL, base SDK: about 30 fps · [source](https://developers.google.com/ml-kit/vision/pose-detection/android)
- Pixel 3 XL, accurate SDK: about 23 fps on CPU, about 30 fps on GPU · [source](https://developers.google.com/ml-kit/vision/pose-detection/android)
- iPhone X, base SDK: about 45 fps · [source](https://developers.google.com/ml-kit/vision/pose-detection)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: One person per image only: with several people it returns the most confident one, so it cannot cover a group. Beta with no SLA. A skeleton is not a mask: you must pad the landmarks into a box or hull yourself. Adds about 10 MB to the app (13 MB for the accurate model).

<a id="mlkit-selfie-segmentation"></a>

### ML Kit Selfie Segmentation

Built-in platform APIs · Google · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Google's packaged selfie segmenter for Android and iOS, a wrapper around the MediaPipe selfie model. Choose it only if your app already uses ML Kit; otherwise use the MediaPipe model directly.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | — |
| Built in | <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"> Android · <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> Apple (iOS, iPadOS, macOS) — Bundled by the vendor SDK; Android 5+ or iOS |
| Input | camera frames or bitmaps |
| Formats | api |
| Licence | ML Kit terms <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — Closed SDK, free to use under Google's ML Kit / Google APIs terms; blocks F-Droid style fully-open builds. |
| Links | [docs](https://developers.google.com/ml-kit/vision/selfie-segmentation) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Same limits as the MediaPipe Selfie Segmenter: close-up people only, one mask for everyone.

<a id="mlkit-subject-segmentation"></a>

### ML Kit Subject Segmentation

Built-in platform APIs · Google · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Gives a separate mask per subject (people, pets, objects) on Android. Usable for covering people in photos, not video.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | — |
| Built in | <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"> Android — Google Play services; Android with Google Play services (beta) |
| Input | still images only |
| Formats | api |
| Licence | ML Kit terms <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — Closed SDK, beta; the model downloads through Google Play services. |
| Links | [docs](https://developers.google.com/ml-kit/vision/subject-segmentation) |

**Speed**

- Pixel 7 Pro: about 200 ms per image · [source](https://developers.google.com/ml-kit/vision/subject-segmentation)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Beta, Android only, still images only, and it does not label which subject is a person.

<a id="modnet"></a>

### MODNet (portrait matting)

Selfie / portrait segmentation and matting · ZHKKKe · 2020 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A trimap-free portrait matting model that gives soft, hair-accurate edges for one foreground person. Choose it for a talking-head video where a clean silhouette matters.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 6.6 MB (uint8 ONNX; fp32 25.9 MB) |
| Input | portrait image, any size (resized internally) |
| Formats | pytorch, onnx, transformers-js |
| Licence | Apache-2.0 |
| Links | [code](https://github.com/ZHKKKe/MODNet) · [onnx](https://huggingface.co/Xenova/modnet) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Portrait-only, single person; no temporal smoothing, so it can flicker in video.

<a id="nanodet-plus"></a>

### NanoDet-Plus

Person detection (boxes) · RangiLyu · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A very light Apache detector with mature ncnn/MNN Android demos. Sitr listed it but stopped once YOLOX cleared its recall floor; consider it only if YOLOX-Nano and PicoDet do not fit.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | 320 / 416 |
| Formats | pytorch, onnx, ncnn, mnn, openvino |
| Licence | Apache-2.0 — COCO-trained. |
| Links | [code](https://github.com/RangiLyu/nanodet) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Older (2021) and less accurate than D-FINE-N at similar cost; little recent maintenance.

<a id="pp-picodet"></a>

### PP-PicoDet XS / S / M / L

Person detection (boxes) · Baidu PaddlePaddle · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The smallest Apache detectors with published phone-CPU timings (S-416 in 15 ms on a Snapdragon 865). Choose it as a permissive alternative to YOLOX-Nano for older phones.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 1.18M (S; XS 0.70M, M 3.46M, L 5.80M) |
| Input | 320 / 416 / 640 |
| Formats | paddle, onnx, openvino, ncnn, mnn |
| Licence | Apache-2.0 — COCO-trained. |
| Links | [code](https://github.com/PaddlePaddle/PaddleDetection/tree/release/2.8/configs/picodet) · [paper](https://arxiv.org/abs/2111.00902) |

**Reported results**

- COCO box mAP50-95 (XS-320 / S-416 / M-416 / L-640) 23.5 / 32.5 / 37.5 / 42.6 (COCO val2017) · [source](https://github.com/PaddlePaddle/PaddleDetection/tree/release/2.8/configs/picodet)

**Speed**

- Snapdragon 865, ARM CPU (Paddle Lite): XS-320 7.8 ms, S-416 15.2 ms · [source](https://github.com/PaddlePaddle/PaddleDetection/tree/release/2.8/configs/picodet)
- Core i7-10750H, OpenVINO, S-320: 4.8 ms · [source](https://github.com/PaddlePaddle/PaddleDetection/tree/release/2.8/configs/picodet)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Paddle-first tooling; the ONNX export may need the post-processing stripped. Small models miss small people. Naqi listed it as a candidate (9.6 ms on SD865) but never tested it.

<a id="rf-detr-atto-pico"></a>

### RF-DETR Atto / Femto / Pico

Person detection (boxes) · Roboflow · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Small RF-DETR sizes aimed at phones. Technically attractive, but the licence ties them to Roboflow; prefer D-FINE-N or YOLOX-Nano.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 7.4M (Atto; Femto 7.9M, Pico 8.4M) |
| Input | 380 / 384 / 560 |
| Formats | pytorch, onnx |
| Licence | PML-1.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — Roboflow Platform Model License (rfdetr[plus]); commercial use only through Roboflow or an Enterprise licence. |
| Links | [code](https://github.com/roboflow/rf-detr) |

**Reported results**

- COCO box mAP50-95 (Atto / Femto / Pico) 30.5 / 37.8 / 41.6 (COCO val2017) · [source](https://github.com/roboflow/rf-detr)

**Speed**

- T4 GPU, TensorRT (Atto / Femto / Pico): 1.0 / 1.4 / 1.7 ms · [source](https://github.com/roboflow/rf-detr)

<a id="rtmdet"></a>

### RTMDet tiny / s / m (detect)

Person detection (boxes) · OpenMMLab · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

OpenMMLab's Apache real-time detector, with mobile backends through MMDeploy; Naqi listed its person-only RTMDet-nano as a candidate. Choose it if you already use the OpenMMLab stack.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 4.8M (tiny; s 8.89M, m 24.7M. MMPose also ships a person-only RTMDet-nano.) |
| Input | 640×640 |
| Formats | pytorch, onnx, ncnn |
| Licence | Apache-2.0 — COCO-trained. |
| Links | [code](https://github.com/open-mmlab/mmdetection/tree/main/configs/rtmdet) · [paper](https://arxiv.org/abs/2212.07784) |

**Reported results**

- COCO box mAP50-95 (tiny / s / m) 41.1 / 44.6 / 49.4 (COCO val2017) · [source](https://github.com/open-mmlab/mmdetection/tree/main/configs/rtmdet)

**Speed**

- T4 GPU, TensorRT fp16 (tiny / s / m): 2.34 / 2.96 / 6.41 ms · [source](https://github.com/open-mmlab/mmdetection/tree/main/configs/rtmdet)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: The MMDetection repo has had little activity since 2024; exporting needs MMDeploy.

<a id="yolo-wholebody34"></a>

### YOLO-Wholebody34 N / T / S / C / E (PINTO)

Person detection (boxes) · Katsuya Hyodo (PINTO0309) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

One small MIT detector that outputs body, head, face, hands, front/back orientation and male/female attributes in a single pass, listed by Naqi as a candidate. Worth testing because it could find people and pre-sort them by gender without a second model.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 2.4 MB (N; larger T/S/C/E sizes are in the same folder) |
| Input | any (resize is inside the ONNX graph) |
| Formats | onnx, tflite |
| Licence | MIT — Trained on COCO-derived images (incl. CD-COCO) that the author re-annotated by hand; the training set is not published. Built on the MIT MultimediaTechLab YOLO. |
| Links | [code](https://github.com/PINTO0309/PINTO_model_zoo/tree/main/471_YOLO-Wholebody34) |

**Reported results**

- body AP50-95 (N / T / S / C / E) 0.606 / 0.743 / 0.850 / 0.877 / 0.894 (author's own validation set (not comparable with COCO)) · [source](https://github.com/PINTO0309/PINTO_model_zoo/tree/main/471_YOLO-Wholebody34)
- male / female AP50-95 (N; T) 0.59 / 0.43; 0.77 / 0.72 (same author set) · [source](https://github.com/PINTO0309/PINTO_model_zoo/tree/main/471_YOLO-Wholebody34)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: All accuracy numbers come from the author's private set. The female attribute is weak on the N size (0.43 AP), so do not trust it to decide who stays visible without a fail-safe; covering everyone it calls 'body' is the safe use.

<a id="yolov10n"></a>

### YOLOv10 n / s / m

Person detection (boxes) · Tsinghua University (THU-MIG) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The first NMS-free YOLO, with a ready transformers.js port. Superseded by YOLO26; only worth a look for an AGPL browser demo.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 2.3M (n; s 7.2M, m 15.4M) |
| Input | 640×640 |
| Formats | pytorch, onnx, transformers-js |
| Licence | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — Built on the Ultralytics codebase. |
| Links | [code](https://github.com/THU-MIG/yolov10) · [paper](https://arxiv.org/abs/2405.14458) · [onnx](https://huggingface.co/onnx-community/yolov10n) |

**Reported results**

- COCO box mAP50-95 (n / s / m) 38.5 / 46.3 / 51.1 (COCO val2017) · [source](https://github.com/THU-MIG/yolov10)

**Speed**

- T4 GPU, TensorRT (n / s / m): 1.84 / 2.49 / 4.74 ms · [source](https://github.com/THU-MIG/yolov10)

<a id="apple-vision-person-instance-mask"></a>

### Apple Vision person instance masks (VNGeneratePersonInstanceMaskRequest)

Built-in platform APIs · Apple · 2023 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

Apple's per-person masks, which would allow covering some people and not others. Too slow and too limited (4 people) for video; Sitr keeps it on its v2 wish list for stills.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (in the OS) |
| Built in | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> Apple (iOS, iPadOS, macOS) — In the OS; iOS 17+, macOS 14+ |
| Input | any image |
| Formats | api |
| Licence | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — Built into iOS 17+ / macOS 14+. |
| Links | [docs](https://developer.apple.com/documentation/vision/generatepersoninstancemaskrequest) |

**Reported results**

- principal people found / body points covered 10/11, 22/28 (Naqi Apple review, 107 frames) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)

**Speed**

- M3 Mac, Vision: 112.86 ms per frame (132 ms with mask creation) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-ios-comparison.md)

**Used in**: [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: At most 4 people per frame; in Naqi's review it split one body into several IDs and was 13× slower than the semantic 'fast' mask.

<a id="mediapipe-pose-landmarker"></a>

### MediaPipe Pose Landmarker (lite / full) as a body detector

Person detection (boxes) · Google · 2023 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

Turns 33 body keypoints into a cover hull. It is useful when you also need pose, but a plain box detector covers the body more reliably.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | 256×256 crop after a person detector |
| Formats | tflite, mediapipe |
| Licence | Apache-2.0 — Licence per MediaPipe model cards. |
| Links | [docs](https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker) |

**Reported results**

- frames covered by the body blur (lite / full) 1332 / 1241 of 1598 (Naqi Apple body comparison, one 53 s Short) — blurred hands and camera but left the abdomen visible on the 28.5 s close-up · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)

**Speed**

- M3 Mac, MediaPipe CPU, video mode (lite / full): 16.49 / 21.50 ms per frame (p50) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)

**Used in**: [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Naqi's comparison left the abdomen visible on a close-up and the setup favoured YOLO11n boxes. Tracks only a few people; designed for one main subject.

<a id="yolox-tiny"></a>

### YOLOX-Tiny

Person detection (boxes) · Megvii · 2021 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

A mid-step between YOLOX-Nano and YOLOX-S. Choose it for phones that cannot afford YOLOX-S but need better recall than Nano.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 5.06M · 10.3 MB (Core ML fp16 as converted by Sitr; the .pth is 40.8 MB) |
| Input | 416×416 upstream; Sitr tried 640×384 and 1280×768 |
| Formats | pytorch, onnx, coreml, ncnn, openvino |
| Licence | Apache-2.0 — COCO-trained. |
| Links | [code](https://github.com/Megvii-BaseDetection/YOLOX) · [paper](https://arxiv.org/abs/2107.08430) |

**Reported results**

- person recall (IoU ≥ 0.5) 78.9 % at 1280×768; 71.0 % at 640×384 (Sitr COCO person-recall set (200 images, 796 people ≥ 40 px)) · [source](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md)
- COCO box mAP50-95 32.8 (COCO val2017) · [source](https://github.com/Megvii-BaseDetection/YOLOX)

**Speed**

- M3 Mac, Core ML, Neural Engine, 1280×768 (noisy run): 17.9 ms p50 · [source](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md)

**Used in**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Sitr rejected it for its Mac app because recall (78.9 %) fell below the 85 % floor it set; on small people it found 69.5 % against 78.4 % for YOLOX-S.

<a id="bodypix"></a>

### BodyPix 2.0 (TensorFlow.js)

Selfie / portrait segmentation and matting · Google (TensorFlow.js) · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

An old browser person segmenter that can also split the body into 24 parts. Deprecated in favour of the TF.js body-segmentation package (MediaPipe Selfie); listed for completeness.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> |
| Size | — (MobileNetV1 or ResNet50 backbones; download depends on the configuration) |
| Input | variable |
| Formats | tfjs |
| Licence | Apache-2.0 |
| Links | [code](https://github.com/tensorflow/tfjs-models) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Deprecated and unmaintained.

<a id="deeplabv3-mobilenet"></a>

### DeepLabV3 MobileNet (MediaPipe / torchvision)

Selfie / portrait segmentation and matting · Google / torchvision · 2018 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A generic semantic segmenter with a 'person' class among the PASCAL VOC labels. Beaten by the Selfie Segmenter for close-ups and by YOLO-seg for scenes; keep it as a baseline.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 2.78 MB (MediaPipe TFLite) |
| Input | 257×257 |
| Formats | tflite, mediapipe, pytorch |
| Licence | Apache-2.0 — MediaPipe model Apache-2.0; torchvision deeplabv3_mobilenet_v3_large and lraspp_mobilenet_v3_large are BSD-3. |
| Links | [docs](https://developers.google.com/edge/mediapipe/solutions/vision/image_segmenter) · [code](https://github.com/pytorch/vision) |

**Speed**

- Pixel 6, CPU / GPU: 124 ms / 103 ms · [source](https://developers.google.com/edge/mediapipe/solutions/vision/image_segmenter)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: One mask for all people and slow for its size.

<a id="mobilesam"></a>

### MobileSAM / MobileSAMv2

Promptable segmentation (SAM family) · Kyung Hee University · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

SAM with a tiny encoder, for turning a person box into a mask on light hardware. Choose it to refine boxes into outlines on still images or keyframes.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 9.66M (total; the image encoder is about 5M) |
| Input | 1024×1024; box / point prompts |
| Formats | pytorch, onnx |
| Licence | Apache-2.0 |
| Links | [code](https://github.com/ChaoningZhang/MobileSAM) · [paper](https://arxiv.org/abs/2306.14289) |

**Speed**

- GPU (README, unnamed): about 12 ms per image · [source](https://github.com/ChaoningZhang/MobileSAM)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Image-only: no video memory, so masks are recomputed per frame and can flicker. About 3 s per image on an i5 CPU per the README.

<a id="robust-video-matting"></a>

### Robust Video Matting (RVM) MobileNetV3 / ResNet50

Selfie / portrait segmentation and matting · ByteDance (Peter Lin) · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A recurrent matting model: it carries memory from frame to frame, so its person mask stays stable in video without a tracker. Choose it for covering presenters or vloggers smoothly in live or offline video, if GPL is acceptable.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | video frames, any resolution (downsample ratio set per input) |
| Formats | pytorch, onnx, tfjs, coreml, tensorflow |
| Licence | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> |
| Links | [code](https://github.com/PeterL1n/RobustVideoMatting) · [paper](https://arxiv.org/abs/2108.11515) |

**Speed**

- RTX 3090, fp16: HD 172 FPS, 4K 154 FPS · [source](https://github.com/PeterL1n/RobustVideoMatting)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: GPL-3.0. Built for one or a few foreground people; one mask for everyone, so no per-person choice.

<a id="yolox-s"></a>

### YOLOX-S

Person detection (boxes) · Megvii · 2021 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped

Sitr's shipped screen-blur detector: Apache-licensed and the best-measured person detector in our sibling projects (85 % recall, 78 % on small people at 1280×768). Choose it on Apple silicon or any desktop when you want a permissive detector with known recall.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 9.0M · 18.2 MB (Core ML fp16 at 1280×768 as shipped by Sitr; the .pth is 72.1 MB) |
| Input | 640×640 upstream; Sitr ships 1280×768 |
| Formats | pytorch, onnx, coreml, ncnn, openvino |
| Licence | Apache-2.0 — COCO-trained. |
| Links | [code](https://github.com/Megvii-BaseDetection/YOLOX) · [paper](https://arxiv.org/abs/2107.08430) |

**Reported results**

- person recall (IoU ≥ 0.5) 85.1 % (677/796) (Sitr COCO person-recall set, 1280×768 input) — small 78.4 %, back view 91.8 %, partial 83.3 %, crowd regions 96.7 % · [source](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md)
- person recall at 640×384 72.2 % (same set) — input size, not capture size, is the lever · [source](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md)
- COCO box mAP50-95 40.5 (COCO val2017) · [source](https://github.com/Megvii-BaseDetection/YOLOX)

**Speed**

- M3 Mac, Core ML, CPU + Neural Engine, 1280×768 (quiet run): 15.2 ms p50, 16.9 ms p95 · [source](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md)

**Used in**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr) (Shipped)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Needs a large input (1280×768) for small people, which costs about 4× the compute of 640. Sitr had to rewrite the SPP pooling to keep every op on the Neural Engine (132–185 ms before the fix).

<a id="deepghs-anime-person"></a>

### deepghs anime_person_detection

Person detection (boxes) · deepghs (dghs-imgutils) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A person detector for anime and cartoon drawings, where COCO detectors fail. Choose it for children's cartoons, alongside a normal detector for live action.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | 640 |
| Formats | onnx |
| Licence | MIT / MIT (model card) / AGPL in practice <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — The card says MIT, but the models are YOLOv8 trained with Ultralytics, which treats trained weights as AGPL derivatives. |
| Links | [weights](https://huggingface.co/deepghs/anime_person_detection) · [code](https://github.com/deepghs/imgutils) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No published accuracy. Licence is contradictory (MIT card, Ultralytics training).

<a id="deim-d-fine"></a>

### DEIM (D-FINE / RT-DETRv2 based) N / S / M

Person detection (boxes) · Intellindust AI Lab · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

D-FINE retrained with a better matching scheme: the same model sizes and speed, about half a point more AP. Choose it over D-FINE once someone exports it for your runtime.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 4M (DEIM-D-FINE-N; S 10M, M 19M) |
| Input | 640×640 |
| Formats | pytorch, onnx |
| Licence | Apache-2.0 — Code is Apache-2.0; the README names no separate weight licence. COCO-trained. |
| Links | [code](https://github.com/Intellindust-AI-Lab/DEIM) · [paper](https://arxiv.org/abs/2412.04234) |

**Reported results**

- COCO box mAP50-95 (DEIM-D-FINE N / S / M) 43.0 / 49.0 / 52.7 (COCO val2017) · [source](https://github.com/Intellindust-AI-Lab/DEIM)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No ready ONNX or transformers.js port was found; you export it yourself.

<a id="mediapipe-selfie-multiclass"></a>

### MediaPipe Selfie Multiclass 256

Selfie / portrait segmentation and matting · Google · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Splits a person into hair, face skin, body skin, clothes and accessories. Choose it when you want to cover only uncovered hair or exposed skin rather than the whole person, in close-up footage.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 16.4 MB (fp32 TFLite) |
| Input | 256×256 |
| Formats | tflite, mediapipe |
| Licence | Apache-2.0 |
| Links | [docs](https://developers.google.com/edge/mediapipe/solutions/vision/image_segmenter) · [weights](https://huggingface.co/litert-community/MediaPipe-ImageSegmenter-Selfie-Multiclass) |

**Reported results**

- mean IoU over 6 classes 77.2 % (Google's 918-image evaluation set (model card)) — female 77.3 %, male 77.1 %; darkest skin tones 68.3 % · [source](https://huggingface.co/litert-community/MediaPipe-ImageSegmenter-Selfie-Multiclass)

**Speed**

- Pixel 6, CPU / GPU: 218 ms / 71 ms · [source](https://developers.google.com/edge/mediapipe/solutions/vision/image_segmenter)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Selfie framing only, and slow on a phone CPU (218 ms). Accuracy is lower on the darkest skin tones (68 % IoU). Skin masks miss pixels at edges, so a partial cover can leave skin showing.

<a id="rtmdet-ins-s"></a>

### RTMDet-Ins tiny / s / m

Instance segmentation (outlines) · OpenMMLab · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

An Apache alternative to YOLO-seg at similar size: RTMDet-Ins-s has better mask AP than YOLO11s-seg. Choose it when you need silhouettes without AGPL and can export through MMDeploy.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 10.2M (s; tiny 5.6M, m 27.6M) |
| Input | 640×640 |
| Formats | pytorch, onnx |
| Licence | Apache-2.0 — COCO-trained. |
| Links | [code](https://github.com/open-mmlab/mmdetection/tree/main/configs/rtmdet) · [paper](https://arxiv.org/abs/2212.07784) |

**Reported results**

- COCO mask mAP50-95 (box), tiny / s / m 35.4 (40.5) / 38.7 (44.0) / 42.1 (48.8) (COCO val2017) · [source](https://github.com/open-mmlab/mmdetection/tree/main/configs/rtmdet)

**Speed**

- RTX 3090, TensorRT (tiny / s / m): 1.70 / 1.93 / 2.69 ms · [source](https://github.com/open-mmlab/mmdetection/tree/main/configs/rtmdet)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Mubah listed it in its plan and then dropped masks in favour of dilated boxes, so it was never tested. MMDeploy export to mobile is fiddly.

<a id="windows-image-foreground-extractor"></a>

### Windows AI Image Foreground Extractor (ImageForegroundExtractor)

Built-in platform APIs · Microsoft · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Background removal built into Copilot+ PCs: one call returns a soft mask of the image's foreground, with no hints needed. A zero-download way to cut out the main subject of a still in a Windows app, when that subject is a person.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (Built into the OS on Copilot+ PCs) |
| Built in | <img src="../../site/icons/windows.svg" width="16" height="16" alt="Windows" title="Windows"> Windows — In the OS; Windows 11 Copilot+ PC (NPU); Windows App SDK 2.0 experimental only; packaged app with the systemAIModels capability |
| Input | SoftwareBitmap or ImageBuffer; returns a Gray8 soft mask (0 background to 255 foreground) |
| Formats | api |
| Licence | Windows App SDK / Windows OS component <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — Marked Experimental in the Windows App SDK. |
| Links | [docs](https://learn.microsoft.com/en-us/windows/ai/apis/image-foreground-extractor) · [web](https://learn.microsoft.com/en-us/windows/windows-app-sdk/api/winrt/microsoft.windows.ai.imaging.imageforegroundextractor) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Only in the experimental Windows App SDK channel, so not yet usable in a Store release built on the stable SDK. Copilot+ PCs with an NPU only. Not a person detector: it separates whatever the model sees as foreground and may drop background people or keep objects. No published speed or accuracy.

<a id="windows-image-object-extractor"></a>

### Windows AI Image Object Extractor (ImageObjectExtractor)

Built-in platform APIs · Microsoft · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A promptable segmenter that ships with Copilot+ PCs: give it a box or a few points and it returns the mask of that one object. Pair it with any person detector to turn person boxes into body outlines in a Windows app, with nothing to download.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (Built into the OS on Copilot+ PCs) |
| Built in | <img src="../../site/icons/windows.svg" width="16" height="16" alt="Windows" title="Windows"> Windows — In the OS; Windows 11 Copilot+ PC (NPU); Windows App SDK 1.7+; packaged app with the systemAIModels capability |
| Input | SoftwareBitmap or ImageBuffer plus hints: include points, exclude points and/or a rectangle (at most 32 coordinates); returns a Gray8 mask |
| Formats | api |
| Licence | Windows App SDK / Windows OS component <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — The model is a Windows component on Copilot+ PCs; the app ships only the Windows App SDK. |
| Links | [docs](https://learn.microsoft.com/en-us/windows/ai/apis/image-object-extractor) · [web](https://learn.microsoft.com/en-us/windows/windows-app-sdk/api/winrt/microsoft.windows.ai.imaging.imageobjectextractor) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Copilot+ PCs with an NPU only (ordinary Windows PCs get NotSupportedOnCurrentSystem), and the app must be MSIX-packaged with the systemAIModels capability. It needs a hint, so it does not find people by itself; one object per call, and Microsoft warns that several rectangles in one hint give a poor mask. No published speed or accuracy; Naqi's Windows app has not tried it.

<a id="yolo-multimediatechlab"></a>

### YOLO (MultimediaTechLab, MIT YOLOv9/v7)

Person detection (boxes) · MultimediaTechLab (Kin-Yiu Wong et al.) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

An MIT-licensed reimplementation of YOLOv9 by its original author, and the base of PINTO's YOLO-Wholebody models. Choose it if you want YOLO-style training without AGPL or GPL.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — (v9-t / s / m / c variants) |
| Input | 640×640 |
| Formats | pytorch, onnx |
| Licence | MIT — COCO-trained. The original WongKinYiu/yolov9 repo is GPL-3.0; this clean reimplementation is MIT. |
| Links | [code](https://github.com/MultimediaTechLab/YOLO) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No published accuracy table was checked for this repo; expect roughly YOLOv9 numbers. Export tooling is less polished than Ultralytics.

<a id="d-fine-s"></a>

### D-FINE-S

Person detection (boxes) · USTC (Peterande) · 2024 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped

Mubah's shipped detector for its fast and balanced presets: Apache, NMS-free and about as accurate as YOLO11s. Choose it for offline video on a GPU or Apple silicon when you want a permissive model with modern accuracy.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 10M |
| Input | 640×640 (Mubah also runs 960) |
| Formats | pytorch, onnx, transformers-js |
| Licence | Apache-2.0 — COCO-only weights used by Mubah; the Objects365-pretrained variants may carry Objects365 dataset terms. |
| Links | [code](https://github.com/Peterande/D-FINE) · [paper](https://arxiv.org/abs/2410.13842) · [weights](https://huggingface.co/ustc-community/dfine-small-coco) |

**Reported results**

- COCO box mAP50-95 48.5 (COCO val2017) · [source](https://github.com/Peterande/D-FINE)
- raw person boxes on a crowd photo (no ground truth) 31 at 640, 36 at 960, 16 at 1280 (Mubah detector spike, 6 Commons photos) — 640-trained DETRs collapse above ~960; never scale them to 1280 · [source](https://github.com/haithamassoli/mubah/blob/main/docs/decisions.md)

**Speed**

- M3 Mac, PyTorch MPS fp32: 51.3 ms at 640, 93.9 ms at 960 · [source](https://github.com/haithamassoli/mubah/tree/main/scratch/spike_det)
- M3 Mac, whole Mubah job (fast preset, every 3rd frame, incl. htdemucs): 5.5× the clip length (60 s 1080p clip in 327.6 s) · [source](https://github.com/haithamassoli/mubah/blob/main/docs/perf.md)
- T4 GPU, TensorRT: 3.49 ms · [source](https://github.com/Peterande/D-FINE)

**Used in**: [Mubah](https://github.com/haithamassoli/mubah) (Shipped)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Do not run it above about 960 px: on Mubah's crowd photo it found 16 people at 1280 against 36 at 960. On transformers 5.13 the MPS backend needs a patch (float64 position embeddings). Phone and browser use need your own ONNX/Core ML export; only the N size has a ready transformers.js port.

<a id="faster-rcnn-r50-fpn-v2"></a>

### Faster R-CNN ResNet-50 FPN v2 (torchvision)

Person detection (boxes) · PyTorch / torchvision · 2022 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped

A classic two-stage detector that keeps working at high resolution: in Mubah's crowd photo it found twice as many people as the DETRs. Choose it for slow, thorough offline jobs where small people in crowds matter more than speed.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 43.7M · 167 MB |
| Input | any; Mubah runs it at a 1280 long side |
| Formats | pytorch, onnx |
| Licence | BSD-3-Clause — torchvision weights, COCO-trained. |
| Links | [code](https://github.com/pytorch/vision) · [docs](https://docs.pytorch.org/vision/main/models/generated/torchvision.models.detection.fasterrcnn_resnet50_fpn_v2.html) |

**Reported results**

- COCO box mAP50-95 46.7 (COCO val2017) · [source](https://docs.pytorch.org/vision/main/models/generated/torchvision.models.detection.fasterrcnn_resnet50_fpn_v2.html)
- raw person boxes on a crowd photo (no ground truth) 72 at 1280 (D-FINE-S: 36 at 960) (Mubah detector spike) · [source](https://github.com/haithamassoli/mubah/blob/main/docs/decisions.md)

**Speed**

- M3 Mac, PyTorch MPS fp32: 307 ms per frame at 1280 · [source](https://github.com/haithamassoli/mubah/tree/main/scratch/spike_det)
- M3 Mac, whole Mubah job (thorough preset, every frame): 25.1× the clip length · [source](https://github.com/haithamassoli/mubah/blob/main/docs/perf.md)

**Used in**: [Mubah](https://github.com/haithamassoli/mubah) (Shipped)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Slow (about 25× the video length end to end on an M3) and not practical on phones or in a browser. Mubah's crowd figure is a box count, not recall against ground truth.

<a id="d-fine-m"></a>

### D-FINE-M

Person detection (boxes) · USTC (Peterande) · 2024 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured

The medium D-FINE. Mubah measured it and found no crowd-recall gain over D-FINE-S at 1.6× the time, so prefer D-FINE-S unless a benchmark says otherwise.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 19M |
| Input | 640×640 |
| Formats | pytorch, onnx |
| Licence | Apache-2.0 — COCO-only weights; Objects365-pretrained variants may carry dataset terms. |
| Links | [code](https://github.com/Peterande/D-FINE) · [paper](https://arxiv.org/abs/2410.13842) · [weights](https://huggingface.co/ustc-community/dfine-medium-coco) |

**Reported results**

- COCO box mAP50-95 52.3 (COCO val2017) · [source](https://github.com/Peterande/D-FINE)
- raw person boxes on a crowd photo (no ground truth) 28 at 640, 37 at 960 (Mubah detector spike) · [source](https://github.com/haithamassoli/mubah/tree/main/scratch/spike_det)

**Speed**

- M3 Mac, PyTorch MPS fp32: 82.0 ms at 640, 153.7 ms at 960 · [source](https://github.com/haithamassoli/mubah/tree/main/scratch/spike_det)
- T4 GPU, TensorRT: 5.62 ms · [source](https://github.com/Peterande/D-FINE)

**Used in**: [Mubah](https://github.com/haithamassoli/mubah) (Measured)

<a id="rt-detrv2-r18"></a>

### RT-DETRv2 R18 (also RT-DETR R18/R34)

Person detection (boxes) · Baidu (lyuwenyu) · 2024 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured

The original real-time DETR, Apache-licensed and available in transformers and transformers.js. Choose it if your stack already uses RT-DETR; otherwise D-FINE-S is as fast and slightly more accurate in Mubah's test.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 20M |
| Input | 640×640 |
| Formats | pytorch, paddle, onnx, transformers-js |
| Licence | Apache-2.0 — COCO-trained. |
| Links | [code](https://github.com/lyuwenyu/RT-DETR) · [paper](https://arxiv.org/abs/2407.17140) · [weights](https://huggingface.co/PekingU/rtdetr_v2_r18vd) · [onnx](https://huggingface.co/onnx-community/rtdetr_v2_r18vd-ONNX) |

**Reported results**

- COCO box mAP50-95 (v2-S, R18) 48.1 (COCO val2017) · [source](https://github.com/lyuwenyu/RT-DETR)
- raw person boxes on a crowd photo (no ground truth) 33 at 640, 35 at 960, 19 at 1280 (Mubah detector spike) · [source](https://github.com/haithamassoli/mubah/tree/main/scratch/spike_det)

**Speed**

- M3 Mac, PyTorch MPS fp32: 57.9 ms at 640, 113.0 ms at 960 · [source](https://github.com/haithamassoli/mubah/tree/main/scratch/spike_det)
- T4 GPU, TensorRT fp16 (RT-DETR R18): 217 FPS · [source](https://github.com/lyuwenyu/RT-DETR)

**Used in**: [Mubah](https://github.com/haithamassoli/mubah) (Measured)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Like other 640-trained DETRs it loses people when run above about 960 px. Not chosen by Mubah.

<a id="rt-detrv2-r50"></a>

### RT-DETRv2 R50

Person detection (boxes) · Baidu (lyuwenyu) · 2024 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured

The larger RT-DETRv2. It found more people in Mubah's crowd photo than the small DETRs but was 3× slower than D-FINE-S; Faster R-CNN v2 won the thorough slot instead.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 42M |
| Input | 640×640 |
| Formats | pytorch, paddle, onnx |
| Licence | Apache-2.0 — COCO-trained. |
| Links | [code](https://github.com/lyuwenyu/RT-DETR) · [paper](https://arxiv.org/abs/2407.17140) · [weights](https://huggingface.co/PekingU/rtdetr_v2_r50vd) |

**Reported results**

- COCO box mAP50-95 (v2-M R50) 51.9 (COCO val2017) · [source](https://github.com/lyuwenyu/RT-DETR)
- raw person boxes on a crowd photo (no ground truth) 39 at 640, 47 at 960, 49 at 1280 (Mubah detector spike) · [source](https://github.com/haithamassoli/mubah/tree/main/scratch/spike_det)

**Speed**

- M3 Mac, PyTorch MPS fp32: 177.0 ms at 640, 275.6 ms at 960 · [source](https://github.com/haithamassoli/mubah/tree/main/scratch/spike_det)
- T4 GPU, TensorRT fp16 (RT-DETR R50): 108 FPS · [source](https://github.com/lyuwenyu/RT-DETR)

**Used in**: [Mubah](https://github.com/haithamassoli/mubah) (Measured)

<a id="birefnet"></a>

### BiRefNet (general / lite / portrait / matting)

Selfie / portrait segmentation and matting · ZhengPeng7 · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The highest-quality open foreground matte. Choose it for still images or slow offline work where the cover must follow hair and fingers exactly.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 115 MB (lite fp16 ONNX (fp32 224 MB); the full Swin-L model is several times larger) |
| Input | 1024×1024 |
| Formats | pytorch, onnx, transformers-js |
| Licence | MIT |
| Links | [code](https://github.com/ZhengPeng7/BiRefNet) · [onnx](https://huggingface.co/onnx-community/BiRefNet_lite-ONNX) |

**Speed**

- RTX 4090, fp16, 1024²: about 17 FPS · [source](https://github.com/ZhengPeng7/BiRefNet)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Heavy and not temporally stable; overkill for video. It segments the salient foreground, not every person.

<a id="efficientsam"></a>

### EfficientSAM Ti / S

Promptable segmentation (SAM family) · Meta AI (Xiong et al.) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Another light SAM for box-to-mask refinement on images. Similar role to MobileSAM; pick whichever exports more cleanly to your runtime.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — (Ti about 10M and S about 26M parameters (unverified)) |
| Input | 1024×1024; box / point prompts |
| Formats | pytorch, onnx |
| Licence | Apache-2.0 |
| Links | [code](https://github.com/yformer/EfficientSAM) · [paper](https://arxiv.org/abs/2312.00863) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Image-only, no video memory.

<a id="efficientsam3"></a>

### EfficientSAM3 / SAM3-LiteText

Promptable segmentation (SAM family) · Zeng et al. (SMU) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Early research distilling SAM 3 into smaller models (MobileCLIP text encoder). Watch it: a phone-sized 'segment every woman' model would change this category.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | images; text prompts |
| Formats | pytorch |
| Licence | Apache-2.0 / Apache-2.0 (tag) <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — Tagged Apache-2.0, but distilled from SAM 3; how the SAM License applies to a distilled student is unclear. |
| Links | [weights](https://huggingface.co/Simon7108528/EfficientSAM3) · [paper](https://arxiv.org/abs/2511.15833) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Accuracy claims are the authors' own; no edge timings or exports were found.

<a id="grounding-dino"></a>

### Grounding DINO T / B

Open-vocabulary detection (text prompts) · IDEA Research · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A strong text-prompted detector ('woman', 'man in a thobe'). Too slow for live use; choose it for offline labelling or for distilling a small detector.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 719 MB (tiny fp32 ONNX (int8 204 MB)) |
| Input | image + text prompt |
| Formats | pytorch, onnx, transformers-js |
| Licence | Apache-2.0 |
| Links | [code](https://github.com/IDEA-Research/GroundingDINO) · [paper](https://arxiv.org/abs/2303.05499) · [onnx](https://huggingface.co/onnx-community/grounding-dino-tiny-ONNX) |

**Reported results**

- COCO zero-shot box AP (T) 48.4 (COCO val2017) · [source](https://github.com/IDEA-Research/GroundingDINO)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Hundreds of MB and slow per frame. Grounding DINO 1.5/1.6 are API-only.

<a id="owlv2"></a>

### OWLv2 B/16 / L/14

Open-vocabulary detection (text prompts) · Google · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

An open-vocabulary detector that also accepts an example image as the query. Choose it for offline experiments; it is too heavy for live covering.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 128 MB (B/16 q4f16 ONNX (fp32 614 MB)) |
| Input | 960×960 + text or image queries |
| Formats | jax, pytorch, onnx, transformers-js |
| Licence | Apache-2.0 |
| Links | [code](https://github.com/google-research/scenic) · [paper](https://arxiv.org/abs/2306.09683) · [onnx](https://huggingface.co/Xenova/owlv2-base-patch16-ensemble) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Heavy; no LVIS or COCO number was verified for this catalogue.

<a id="rf-detr"></a>

### RF-DETR Nano / Small / Medium / Large

Person detection (boxes) · Roboflow · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The most accurate Apache real-time detector (Nano 48.4 AP, the level of YOLO11s) with a DINOv2 backbone that should help on unusual poses. Sitr listed it but never needed to test it; a strong candidate for GPU and flagship phones.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 30.5M · 28.8 MB (Nano int8 ONNX (fp32 108 MB, q4f16 19 MB); S 32.1M, M 33.7M, L 33.9M params) |
| Input | 384 (N) / 512 (S) / 576 (M) / 704 (L) |
| Formats | pytorch, onnx, transformers-js, tflite |
| Licence | Apache-2.0 — Only N/S/M/L detection and all Seg sizes are Apache; the smaller Atto/Femto/Pico and the XL sizes are under PML 1.0 (see rf-detr-atto-pico). |
| Links | [code](https://github.com/roboflow/rf-detr) · [onnx](https://huggingface.co/onnx-community/rfdetr_nano-ONNX) · [web](https://huggingface.co/qualcomm/RF-DETR) |

**Reported results**

- COCO box mAP50-95 (N / S / M / L) 48.4 / 53.0 / 54.7 / 56.5 (COCO val2017) · [source](https://github.com/roboflow/rf-detr)

**Speed**

- T4 GPU, TensorRT fp16 (N / S / M / L): 2.3 / 3.5 / 4.4 / 6.8 ms · [source](https://github.com/roboflow/rf-detr)
- Snapdragon 8 Elite, NPU (Qualcomm AI Hub, Small): 15–18 ms (29 ms on 8 Gen 3) · [source](https://huggingface.co/qualcomm/RF-DETR)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: About 30M parameters even for Nano, so it is heavy for mid-range phones and plain WASM; use int8 or WebGPU.

<a id="rf-detr-seg"></a>

### RF-DETR-Seg Nano / Small / Medium / Large

Instance segmentation (outlines) · Roboflow · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The best Apache instance segmenter we found: Nano's mask AP (40.3) is level with YOLO26s-seg (40.0). Choose it as the permissive replacement for YOLO-seg on a GPU, Apple silicon or a server; untested by us.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 33.6M (N; S 33.7M, M 35.7M, L 36.2M) |
| Input | 312 (N) / 384 (S) / 432 (M) / 504 (L) |
| Formats | pytorch, onnx |
| Licence | Apache-2.0 — All Seg sizes are Apache-2.0. COCO-trained. |
| Links | [code](https://github.com/roboflow/rf-detr) |

**Reported results**

- COCO mask mAP50-95 (N / S / M / L) 40.3 / 43.1 / 45.3 / 47.1 (COCO val2017) · [source](https://github.com/roboflow/rf-detr)

**Speed**

- T4 GPU, TensorRT (N / S / M / L): 3.4 / 4.4 / 5.9 / 8.8 ms · [source](https://github.com/roboflow/rf-detr)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: About 34M parameters even for Nano; no phone or browser timing yet. Masks still leave gaps at clothing edges, so dilate them or cover the box.

<a id="rt-detrv4"></a>

### RT-DETRv4 S / M / L / X

Person detection (boxes) · RT-DETRs team · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The newest Apache RT-DETR (November 2025): S matches D-FINE-S speed with about one more point of AP. A candidate for offline GPU jobs.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | 640×640 |
| Formats | pytorch, onnx |
| Licence | Apache-2.0 — COCO-trained. |
| Links | [code](https://github.com/RT-DETRs/RT-DETRv4) |

**Reported results**

- COCO box mAP50-95 (S / M / L / X) 49.8 / 53.7 / 55.4 / 57.0 (COCO val2017) · [source](https://github.com/RT-DETRs/RT-DETRv4)

**Speed**

- T4 GPU, TensorRT (S / M / L / X): 3.66 / 5.91 / 8.07 / 12.90 ms · [source](https://github.com/RT-DETRs/RT-DETRv4)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: New; no transformers.js or mobile export was found. Parameter counts are not listed in the README.

<a id="sam2.1-tiny"></a>

### SAM 2.1 tiny (also small / base+ / large)

Promptable segmentation (SAM family) · Meta AI · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Turns a detector's person box into a pixel mask, and in video carries that mask forward frame by frame through occlusions. Choose it for offline jobs where a fast detector seeds people and SAM 2.1 keeps their outlines stable; see the tracking page for the video side.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 38.9M (tiny; small 46M, base+ 80.8M, large 224.4M) |
| Input | 1024×1024 image encoder; prompts are boxes, points or masks |
| Formats | pytorch, onnx, transformers-js |
| Licence | Apache-2.0 — Trained on SA-1B and SA-V. |
| Links | [code](https://github.com/facebookresearch/sam2) · [paper](https://arxiv.org/abs/2408.00714) · [weights](https://huggingface.co/facebook/sam2.1-hiera-tiny) · [onnx](https://huggingface.co/onnx-community/sam2.1-hiera-tiny-ONNX) |

**Reported results**

- video J&F (tiny / small / base+ / large) 76.5 / 76.6 / 78.2 / 79.5 (SA-V test) · [source](https://github.com/facebookresearch/sam2)

**Speed**

- A100 GPU (tiny / small / base+ / large): 91 / 85 / 64 / 40 FPS · [source](https://github.com/facebookresearch/sam2)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: It does not find people by itself: it needs a prompt (box or point) from a detector. The image encoder is heavy for phones; on iPhone use EdgeTAM instead. Masks can still miss loose clothing edges.

<a id="sam-vit"></a>

### Segment Anything (SAM) ViT-B / L / H

Promptable segmentation (SAM family) · Meta AI · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The original promptable segmenter. Superseded by SAM 2.1 (better and faster, and it handles video); listed for reference.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 636M (ViT-H; ViT-B and ViT-L are smaller) |
| Input | 1024×1024; box / point prompts |
| Formats | pytorch, onnx |
| Licence | Apache-2.0 — Trained on SA-1B. |
| Links | [code](https://github.com/facebookresearch/segment-anything) · [paper](https://arxiv.org/abs/2304.02643) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Image-only and slow; the ONNX export covers only the light decoder, the encoder still runs separately.

<a id="yolo-world"></a>

### YOLO-World v2.1 S / M / L / X

Open-vocabulary detection (text prompts) · Tencent AI Lab (AILab-CVC) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A real-time open-vocabulary detector: write 'woman, girl, man' once, bake the words into the weights, and run it like a normal YOLO. Choose it to experiment with selective covering on a GPU, or on a phone with the small reparameterised model.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | 640 |
| Formats | pytorch, onnx, tflite |
| Licence | GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — Commercial licence by contacting the authors. The Ultralytics YOLO-World and YOLOE ports are AGPL. |
| Links | [code](https://github.com/AILab-CVC/YOLO-World) · [paper](https://arxiv.org/abs/2401.17270) |

**Reported results**

- LVIS zero-shot AP (S / M / L / X) 18.5 / 24.1 / 26.8 / 28.6 (LVIS minival) · [source](https://github.com/AILab-CVC/YOLO-World)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: GPL-3.0. Zero-shot gender words are much less reliable than its 'person' detection; treat them as a hint and keep a fail-safe that covers uncertain people.

<a id="yolo12n"></a>

### YOLO12 n / s

Person detection (boxes) · Tian, Ye, Doermann (hosted by Ultralytics) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

An attention-based YOLO. Ultralytics itself recommends YOLO11 or YOLO26 for production, so skip it unless you are comparing architectures.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 2.6M (n; s 9.3M) |
| Input | 640×640 |
| Formats | pytorch, onnx |
| Licence | AGPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> |
| Links | [code](https://github.com/sunsmarterjie/yolov12) · [docs](https://docs.ultralytics.com/models/yolo12/) |

**Reported results**

- COCO box mAP50-95 (n / s) 40.6 / 48.0 (COCO val2017) · [source](https://docs.ultralytics.com/models/yolo12/)

**Speed**

- T4 GPU, TensorRT (n / s): 1.64 / 2.61 ms · [source](https://docs.ultralytics.com/models/yolo12/)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: AGPL. Attention layers make it slower on CPU and phones than its GPU numbers suggest; Ultralytics notes training instability and memory use.

<a id="yolox-m"></a>

### YOLOX-M

Person detection (boxes) · Megvii · 2021 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

The larger YOLOX. Choose it only for offline jobs on a GPU where two extra points of recall over YOLOX-S are worth about 2.5× the compute.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 25.3M · 50.8 MB (Core ML fp16 as converted by Sitr; the .pth is 203 MB) |
| Input | 640×640 upstream; Sitr tried 640×384 and 1280×768 |
| Formats | pytorch, onnx, coreml, ncnn, openvino |
| Licence | Apache-2.0 — COCO-trained. |
| Links | [code](https://github.com/Megvii-BaseDetection/YOLOX) · [paper](https://arxiv.org/abs/2107.08430) |

**Reported results**

- person recall (IoU ≥ 0.5) 87.1 % at 1280×768 (Sitr COCO person-recall set) — small 80.5 %, back 97.6 %, partial 87.7 % · [source](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md)
- COCO box mAP50-95 46.9 (COCO val2017) · [source](https://github.com/Megvii-BaseDetection/YOLOX)

**Speed**

- M3 Mac, Core ML, Neural Engine, 1280×768 (noisy run): 44.2 ms p50 · [source](https://github.com/haithamassoli/Sitr/blob/main/docs/spike/detect.md)

**Used in**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Rejected by Sitr: 50.8 MB and about 2.5× the compute of YOLOX-S for +2 points of recall.

<a id="sam3"></a>

### SAM 3 / SAM 3.1

Promptable segmentation (SAM family) · Meta AI · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

One model that takes a text prompt such as 'woman' and returns every matching person as a mask, tracked through the video. Choose it for offline server jobs and for labelling data to train smaller models; SAM 3.1 adds faster multi-object tracking for crowds.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 848M |
| Input | images or video; text prompts ('woman', 'person') or boxes/points |
| Formats | pytorch, onnx |
| Licence | SAM License / SAM License (gated) <img src="../../site/icons/file-text.svg" width="16" height="16" alt="Custom terms" title="Custom terms"> — Custom Meta licence, not open source in the OSI sense: royalty-free and commercial use is not excluded, but it bans military/ITAR uses and redistribution must include the agreement. Weights are gated on Hugging Face. |
| Links | [code](https://github.com/facebookresearch/sam3) · [weights](https://huggingface.co/facebook/sam3) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Needs a CUDA GPU with lots of memory; not for phones or browsers. Text prompts like 'woman' carry the same bias and error risks as any gender classifier, so check them before trusting a selective cover. Only the tracker part has a community ONNX port.

<a id="apple-vision-iterative-segmentation"></a>

### Apple Vision tap-to-segment (GenerateIterativeSegmentationRequest)

Built-in platform APIs · Apple · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Apple's promptable segmenter, new in iOS 27 and macOS 27: give it a point or a box and it returns the mask of that one object. Seed it with a box from Vision's human rectangles to turn a person box into a body outline without shipping a SAM-style model.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (Built into the OS; the model is fetched once by the system (downloadAssets / assetStatus), size not published) |
| Built in | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> Apple (iOS, iPadOS, macOS) — In the OS; iOS 27+, macOS 27+; the OS downloads the model on first use |
| Input | image plus a seed point, box or scribble; up to 13 refinement points (11 when seeded with a box); returns one grey mask |
| Formats | api |
| Licence | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — Part of iOS 27 and macOS 27; the model is an Apple-hosted asset, not shipped with the app. |
| Links | [docs](https://developer.apple.com/documentation/vision/generateiterativesegmentationrequest) · [web](https://developer.apple.com/videos/play/wwdc2026/237/) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: One object per request, so a frame with five people needs five calls. The model must be downloaded before first use, which needs a network connection once. Apple gives no model name, speed, accuracy or device list, so treat it as a tool for stills or keyframes until someone measures it on video.
<!-- END GENERATED: details -->
