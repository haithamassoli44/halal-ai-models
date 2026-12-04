<p align="center"><b>English</b> · <a href="README.ar.md">العربية</a></p>

# 🎯 Tracking (keep covers stable in video)

> Follow each person across frames so a cover does not flicker or slip.

[← All categories](../../README.md) · [How to choose](../../docs/choosing.md) · [Device tiers](../../docs/device-tiers.md)

## What it is for

A detector looks at each frame on its own. In video that is not enough: a cover that disappears for even one frame
shows the person, and a cover that jumps around is distracting. A tracker links detections of the same person across
frames and gives each person an ID. That gives a filter four things it cannot do without it:

1. **No flicker.** When the detector misses someone for a frame or two (motion blur, a turn, low confidence), the
   tracker predicts where they are and the cover stays.
2. **Gender decided per person, not per frame.** A gender model is wrong on some frames. Voting over a track is far
   steadier: Naqi takes up to 5 face votes per track and needs 2 agreeing votes before it spares anyone; Mubah blurs a
   track unless *every* sample of it was confidently male. A tie or no vote means covered.
3. **The detector can skip frames.** Naqi detects at 10 fps, Sitr at 8 fps, Mubah's fast preset every 3rd frame; the
   tracker carries covers through the frames in between, which is what makes phone and browser filtering affordable.
4. **Covers linger after a miss.** Naqi holds a lost box for 900 ms on Android and 300 ms on Apple; Mubah pads every
   cover by 0.5 s. Exposure is worse than a cover that stays a moment too long.

"Good" here is not the usual tracking score (MOTA, IDF1, HOTA). It is **how many frames stay covered** while a person is
on screen. ID switches matter only because they restart the gender vote.

## Where it sits in a pipeline

```text
frames ──► person / face detector every N frames ──► tracker: match + predict + hold ──► per-track state
           (05, 04)                                   (this page)                        (last box, gender votes)
                                                         ▲                                     │
                    scene-cut detector resets IDs ───────┘                                     ▼
                                                                    dilate + hold ──► blur / cover ──► render
```

- **Before:** a person or face detector ([05](../05-person-segmentation/README.md), [04](../04-face-detection/README.md)).
  Both Naqi (16×16 luma difference) and Sitr (32×32) run a cheap scene-cut check that resets IDs, so a vote never
  carries over to a different person after a cut.
- **This page:** matching detections to tracks (by box overlap, motion and optionally appearance), predicting boxes on
  frames without detections, and keeping lost tracks alive for a while.
- **After:** the gender vote ([03](../03-gender-recognition/README.md)) attaches to the track, and the renderer covers
  each track's box, enlarged.
- **Mask propagation** is a different kind of tracker: instead of boxes it carries a pixel mask from frame to frame
  (SAM 2.1, EdgeTAM). It still needs a detector to say where each person starts.

## Quick picks

Our current recommendation for each device. "Candidate" picks are educated guesses until we benchmark them.

<!-- BEGIN GENERATED: picks -->
| Device | Recommended |
|---|---|
| 📱 Phone | [ByteTrack](#bytetrack) |
| 🌐 Browser | [ByteTrack](#bytetrack) |
| 💻 Desktop CPU | [ByteTrack](#bytetrack), [roboflow/trackers (SORT, ByteTrack, OC-SORT, C-BIoU, BoT-SORT, McByte)](#roboflow-trackers) |
| 🎮 GPU / Apple silicon | [roboflow/trackers (SORT, ByteTrack, OC-SORT, C-BIoU, BoT-SORT, McByte)](#roboflow-trackers), [SAM 2.1 video propagation](#sam2-video-predictor) |
| ☁️ Server GPU | [roboflow/trackers (SORT, ByteTrack, OC-SORT, C-BIoU, BoT-SORT, McByte)](#roboflow-trackers), [SAM 2.1 video propagation](#sam2-video-predictor) |
<!-- END GENERATED: picks -->

## By the lightest device each model runs well on

<!-- BEGIN GENERATED: by-tier -->
- 📱 **Phone**: [ByteTrack](#bytetrack), [ML Kit face tracking IDs (enableTracking)](#mlkit-face-tracking) 🤖🍎, [Naqi IoU tracker with hold and track-level gender vote](#naqi-iou-tracker), [Sitr IoU tracker (Tracker.swift + JS port)](#sitr-iou-tracker), [Apple Vision object tracking (VNTrackObjectRequest)](#apple-vision-track-object) 🍎, [ML Kit Object Detection & Tracking (STREAM_MODE IDs)](#mlkit-object-tracking) 🤖🍎, [OC-SORT (and Deep OC-SORT)](#oc-sort), [SORT](#sort)
- 💻 **Desktop CPU**: [BoT-SORT (optional Re-ID)](#bot-sort), [Norfair](#norfair), [roboflow/trackers (SORT, ByteTrack, OC-SORT, C-BIoU, BoT-SORT, McByte)](#roboflow-trackers)
- 🎮 **GPU / Apple silicon**: [BoxMOT (StrongSORT, Deep OC-SORT, BoostTrack, BoT-SORT…)](#boxmot), [DeepSORT](#deepsort), [EdgeTAM](#edgetam), [EfficientTAM](#efficienttam), [SAM 2.1 video propagation](#sam2-video-predictor)
<!-- END GENERATED: by-tier -->

## Comparison

<!-- BEGIN GENERATED: table -->
| Model | Type | 📱 | 🌐 | 💻 | 🎮 | ☁️ | Size | Headline result | Licence | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| [ByteTrack](#bytetrack) | Motion-only trackers | ✅ | ✅ | ✅ | ✅ | ✅ | — | MOT17 test MOTA / IDF1 / HOTA 80.3 / 77.3 / 63.1 (MOT17 test (private detector)) | MIT | 🟢 Shipped |
| [ML Kit face tracking IDs (enableTracking)](#mlkit-face-tracking) 🤖🍎 | Motion-only trackers | ✅ | ❌ | ❌ | ❌ | ❌ | — | tracks over 4 identical runs of the same video 11 / 11 / 11 / 13 (Naqi Android test clip) | ML Kit terms 🔒 | 🟢 Shipped |
| [Naqi IoU tracker with hold and track-level gender vote](#naqi-iou-tracker) | Motion-only trackers | ✅ | ✅ | ✅ | ✅ | ✅ | — | frames covered by the body blur (vs ByteTrack) 1233 vs 1121 of 1598 (Naqi Apple body comparison, one 53 s Short) | GPL-3.0 (core, Android); Naqi Personal Non-Commercial (Apple app) ⛔ | 🟢 Shipped |
| [Sitr IoU tracker (Tracker.swift + JS port)](#sitr-iou-tracker) | Motion-only trackers | ✅ | ✅ | ✅ | ✅ | ✅ | — | — | GPL-3.0 ⚠️ | 🟢 Shipped |
| [Apple Vision object tracking (VNTrackObjectRequest)](#apple-vision-track-object) 🍎 | Trackers with appearance (Re-ID) | ✅ | ❌ | 🟡 | ✅ | ❌ | 0 MB | — | Apple SDK 🔒 | ⚪ Candidate |
| [ML Kit Object Detection & Tracking (STREAM_MODE IDs)](#mlkit-object-tracking) 🤖🍎 | Motion-only trackers | 🟡 | ❌ | ❌ | ❌ | ❌ | — | — | ML Kit terms 🔒 | ⚪ Candidate |
| [OC-SORT (and Deep OC-SORT)](#oc-sort) | Motion-only trackers | ✅ | ✅ | ✅ | ✅ | ✅ | — | MOT17 test HOTA / MOTA / IDF1 63.2 / 78.0 / 77.5 (MOT17 test (private detector)) | MIT | ⚪ Candidate |
| [SORT](#sort) | Motion-only trackers | ✅ | ✅ | ✅ | ✅ | ✅ | — | MOT15 MOTA 34.0 (2D MOT 2015 train sequences) | GPL-3.0 ⚠️ | ⚪ Candidate |
| [BoT-SORT (optional Re-ID)](#bot-sort) | Trackers with appearance (Re-ID) | 🟡 | 🟡 | ✅ | ✅ | ✅ | — | MOT17 test MOTA / IDF1 / HOTA (with Re-ID) 80.5 / 80.2 / 65.0 (MOT17 test (private detector)) | MIT / varies (Re-ID model) | ⚪ Candidate |
| [Norfair](#norfair) | Motion-only trackers | ❌ | ❌ | ✅ | ✅ | ✅ | — | — | BSD-3-Clause | ⚪ Candidate |
| [roboflow/trackers (SORT, ByteTrack, OC-SORT, C-BIoU, BoT-SORT, McByte)](#roboflow-trackers) | Motion-only trackers | ❌ | ❌ | ✅ | ✅ | ✅ | — | MOT17 HOTA, default parameters (SORT / ByteTrack / OC-SORT / C-BIoU / BoT-SORT / BoT-SORT+ReID / McByte) 58.4 / 60.1 / 61.9 / 63.0 / 63.7 / 63.9 / 64.1 (MOT17, YOLOX detections) | Apache-2.0 / varies (optional Re-ID / SAM / Cutie for McByte) | ⚪ Candidate |
| [BoxMOT (StrongSORT, Deep OC-SORT, BoostTrack, BoT-SORT…)](#boxmot) | Trackers with appearance (Re-ID) | ❌ | ❌ | 🟡 | ✅ | ✅ | — | MOT17 HOTA (BoT-SORT / StrongSORT / Deep OC-SORT / ByteTrack / OC-SORT) 69.68 / 68.05 / 67.95 / 67.68 / 66.44 (MOT17 ablation split (BoxMOT harness)) | AGPL-3.0 / varies (Re-ID models) ⚠️ | ⚪ Candidate |
| [DeepSORT](#deepsort) | Trackers with appearance (Re-ID) | 🟡 | 🟡 | 🟡 | ✅ | ✅ | — | — | GPL-3.0 / GPL-3.0 (repo) ⚠️ | ⚪ Candidate |
| [EdgeTAM](#edgetam) | Mask propagation | 🟡 | 🟡 | 🟡 | ✅ | ✅ | — | video J&F 72.3 (SA-V val); 87.7 (DAVIS 2017) (SA-V val / DAVIS 2017) | Apache-2.0 | ⚪ Candidate |
| [EfficientTAM](#efficienttam) | Mask propagation | 🟡 | ❔ | 🟡 | ✅ | ✅ | — | — | Apache-2.0 | ⚪ Candidate |
| [SAM 2.1 video propagation](#sam2-video-predictor) | Mask propagation | ❌ | 🟡 | 🟡 | ✅ | ✅ | 38.9M | video J&F (tiny / large) 76.5 / 79.5 (SA-V test) | Apache-2.0 | ⚪ Candidate |

<sub>Generated from `data/models/` by `scripts/build.py`. 🍎🤖🧭🪟 built into Apple / Android / the browser / Windows. ✅ practical · 🟡 works with caveats · ❌ not practical · ❔ unknown. Licence: 📜 custom terms · ⚠️ copyleft · ⛔ non-commercial · ❓ unclear · 🔒 proprietary.</sub>
<!-- END GENERATED: table -->

Numbers come from each model's paper, model card or from our sibling projects, on different datasets and devices,
so compare within a row's source, not across rows. Our own like-for-like benchmark is planned: see
[the test queue](../../docs/test-queue.md).

## How to choose

**Cost is not the issue.** Motion trackers are a few dozen lines of arithmetic. In Naqi's Mac test ByteTrack took
0.031 s for a whole 53-second video and a plain IoU tracker 0.004 s. Any device that can run a detector can afford
any motion tracker here; where the table shows ❌ for phones or browsers, the package is Python-only, and the
algorithm itself is short enough to port. Choose by behaviour and licence.

- **Start with ByteTrack (MIT)** or an equally simple IoU tracker, then add a hold time and box padding. Mubah ships
  ByteTrack and lets boxes down to 0.1 confidence extend a track (never start one). Naqi found that ByteTrack with default
  settings covered fewer frames than its own IoU tracker with a hold (1121 vs 1233 of 1598), so tune the track buffer
  for covering, not for MOT scores.
- **Dancing, sport, erratic motion:** OC-SORT recovers better after occlusion.
- **Panning or handheld camera:** BoT-SORT's camera-motion compensation keeps boxes on people when the whole image moves.
- **Appearance (Re-ID)** helps only when a person's gender decision must survive leaving and re-entering the frame. It
  runs a network on every box, which is rarely worth it on a phone in live mode. Use BoT-SORT with Re-ID or Deep OC-SORT
  on a desktop or server.
- **Python pipelines:** roboflow/trackers (Apache-2.0) has clean-room SORT, ByteTrack, OC-SORT, C-BIoU and BoT-SORT
  behind one API, which makes it easy to measure which keeps covers on longest. The original SORT and DeepSORT code is
  GPL-3.0 and BoxMOT is AGPL-3.0: fine for benchmarking, a problem to ship in a closed app.
- **Platform trackers:** ML Kit's face tracking IDs are free on Android (Naqi ships them) but non-deterministic and
  faces-only. Apple's VNTrackObjectRequest follows one box per request. MediaPipe has no general tracker: its landmarkers
  track internally in video mode, so run ByteTrack on top of MediaPipe detections if you need IDs.
- **Mask propagation:** for offline jobs on a GPU, SAM 2.1's video predictor (Apache) keeps pixel-accurate masks
  through occlusion. On iPhone, EdgeTAM runs at 16 FPS on an iPhone 15 Pro Max with an official Core ML export. For one
  or two people in front of the camera, Robust Video Matting (on the person page) is a recurrent alternative.

**Live or offline?** Live filtering can only look backwards, so it predicts and holds. Offline filtering can look
ahead: run the tracker over the whole video, then extend each cover a little *before* the first detection and after the
last one (Mubah's 0.5 s pad), which removes the first-frames exposure that live filters cannot avoid.

## Known limits

- **IDs break at cuts, pans and in crowds.** Motion trackers do not recognise people. In one Naqi Short a single crowd
  shot produced 256 of 433 tracks and the median track lasted 101 ms, so gender votes keep restarting. Fail closed:
  a track without enough votes stays covered.
- **A new person is uncovered until the first detection.** At 8 fps sampling this is 125–200 ms (Sitr). Live filters
  can only shrink it by detecting more often; offline filters can pad backwards.
- **Hold time is a trade-off.** A long hold covers through misses but leaves a blur over empty background after a
  person walks out; a short hold exposes people when the detector blinks. Our projects use 0.3–0.9 s.
- **Low-confidence moments kill tracks.** In Mubah, a woman's track died on an extreme close-up when detector confidence
  fell to 0.10–0.27; a cross-fade left a "ghost" person uncovered. Letting low-confidence boxes extend tracks and padding
  covers fixed both.
- **Platform trackers are not reproducible.** ML Kit gave 11, 11, 11 and 13 tracks on four identical runs, and 4,786 vs
  4,550 faces on identical input.
- **Mask propagation drifts and does not discover people.** SAM 2.1 and EdgeTAM need a detector to seed newcomers, cost
  more with each person tracked, and can leak onto background after long occlusions.
- **Published scores measure the wrong thing for us.** MOTA, IDF1 and HOTA reward correct IDs. We care about exposed
  body-seconds, which no public benchmark reports; that is what our own test plan will measure.

## Models in detail

<!-- BEGIN GENERATED: details -->
<a id="bytetrack"></a>

### ByteTrack

Motion-only trackers · ByteDance / HUST (Zhang et al.) · 2021 · 🟢 Shipped

The default motion tracker: Kalman prediction plus IoU matching, with a second pass that uses low-confidence boxes to keep existing tracks alive; Mubah ships it, and it costs almost nothing on any device. Choose it as your first tracker, with a hold time and box padding added on top.

| | |
|---|---|
| Runs on | 📱✅ 🌐✅ 💻✅ 🎮✅ ☁️✅ |
| Size | — (no model: Kalman filter + IoU matching) |
| Input | per-frame boxes with scores from any detector |
| Formats | cpp, pytorch |
| Licence | MIT — The tracker has no weights. Clean ports: supervision (MIT, used by Mubah) and roboflow/trackers (Apache-2.0). |
| Links | [code](https://github.com/ifzhang/ByteTrack) · [paper](https://arxiv.org/abs/2110.06864) |

**Reported results**

- MOT17 test MOTA / IDF1 / HOTA 80.3 / 77.3 / 63.1 (MOT17 test (private detector)) · [source](https://github.com/ifzhang/ByteTrack)
- frames covered by the body blur (vs Naqi's IoU tracker with hold) 1121 vs 1233 of 1598 (Naqi Apple body comparison, one 53 s Short, YOLO11n boxes at 5 fps) — default ByteTrack settings dropped covers that the simpler hold-based tracker kept · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)

**Speed**

- M3 Mac, Python, whole 53 s Short (283 detection samples): 0.031 s in total (IoU tracker: 0.004 s) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)

**Used in**: [Mubah](https://github.com/haithamassoli/mubah) (Shipped), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Measured)

> ⚠️ **Caveats**: No appearance model, so IDs switch when people cross or after a cut. With default settings it ends tracks sooner than a simple hold-based tracker (Naqi: 1121 vs 1233 covered frames), so for covering raise the track buffer or keep covers for a while after a miss. Mubah lets 0.1-confidence boxes extend tracks (never start them) and pads covers by 0.5 s after a woman's track died during a close-up.

<a id="mlkit-face-tracking"></a>

### ML Kit face tracking IDs (enableTracking)

Motion-only trackers · Google · 2018 · 🟢 Shipped

Free face IDs from ML Kit's face detector on Android, which Naqi uses to group faces into tracks for its gender vote. Choose it only for face tracking in an Android app that already uses ML Kit.

| | |
|---|---|
| Runs on | 📱✅ 🌐❌ 💻❌ 🎮❌ ☁️❌ |
| Size | — (part of the ML Kit face detector) |
| Built in | 🤖 Android · 🍎 Apple (iOS, iPadOS, macOS) — Bundled by the vendor SDK; Android 5+ or iOS |
| Input | camera frames or decoded video frames |
| Formats | api |
| Licence | ML Kit terms 🔒 — Closed SDK under Google's terms; blocks fully open (F-Droid) builds. |
| Links | [docs](https://developers.google.com/ml-kit/vision/face-detection) |

**Reported results**

- tracks over 4 identical runs of the same video 11 / 11 / 11 / 13 (Naqi Android test clip) — non-deterministic; 4,786 vs 4,550 faces on identical input · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/tree/main/apps/android/docs)

**Speed**

- Galaxy S23, ML Kit FAST mode with tracking (detection included): 1.46 ms per frame · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/tree/main/apps/android/docs)

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Shipped)

> ⚠️ **Caveats**: Faces only, motion-based, no Re-ID: IDs churn at cuts and pans, and results differ between identical runs. Tracking depends on wall-clock timing for bitmaps, so offline jobs can track differently from live ones.

<a id="naqi-iou-tracker"></a>

### Naqi IoU tracker with hold and track-level gender vote

Motion-only trackers · Naqi project · 2026 · 🟢 Shipped

Naqi's own tracker: reciprocal IoU matching, a hold that keeps a missed box covered (900 ms on Android, 300 ms on Apple), ID reset on scene cuts, and a gender decision made per track from up to 5 face votes, never per frame. Read it as a worked recipe for covering, not as a library.

| | |
|---|---|
| Runs on | 📱✅ 🌐✅ 💻✅ 🎮✅ ☁️✅ |
| Size | — (no model: reciprocal / greedy IoU matching, no Re-ID) |
| Input | person boxes at 10 fps (Android) or face/person boxes (Apple) |
| Formats | cpp |
| Licence | GPL-3.0 (core, Android); Naqi Personal Non-Commercial (Apple app) ⛔ — The shared core and Android code are GPL-3.0; the Apple app is under the Naqi Personal Non-Commercial License. |
| Links | [code](https://github.com/haithamassoli/NaqiHalalVideoFilter) · [docs](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/body-10fps-2026-10.md) |

**Reported results**

- frames covered by the body blur (vs ByteTrack) 1233 vs 1121 of 1598 (Naqi Apple body comparison, one 53 s Short) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)
- body-interior probes covered (women / everyone) 28/28 (Naqi Apple integration review, 3 hard cases) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/vision-integration-review.md)

**Speed**

- M3 Mac, whole 53 s Short (283 detection samples): 0.004 s in total · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/body-comparison-2026-10-05.ar.md)

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Shipped), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Shipped)

> ⚠️ **Caveats**: No appearance model: IDs churn at cuts and in crowds (one crowd shot produced 256 of 433 tracks; median track length 101 ms), so a gender vote can restart. Naqi requires 2 agreeing votes before sparing anyone, and a tie or abstention means covered.

<a id="sitr-iou-tracker"></a>

### Sitr IoU tracker (Tracker.swift + JS port)

Motion-only trackers · Sitr · 2026 · 🟢 Shipped

Sitr's small IoU tracker, written in Swift for the Mac app and ported to JavaScript for the Chrome extension. It shows that a few dozen lines are enough to keep live screen covers stable.

| | |
|---|---|
| Runs on | 📱✅ 🌐✅ 💻✅ 🎮✅ ☁️✅ |
| Size | — (no model: IoU matching) |
| Input | person and face boxes from YOLOX + Vision (app) or YOLOX-Nano + YuNet (extension) |
| Formats | cpp |
| Licence | GPL-3.0 ⚠️ |
| Links | [code](https://github.com/haithamassoli/Sitr) |

**Used in**: [Sitr (macOS)](https://github.com/haithamassoli/Sitr) (Shipped), [Sitr (browser extension)](https://github.com/haithamassoli/Sitr) (Shipped)

> ⚠️ **Caveats**: No published tracking metric. With 8 fps sampling a new person can be visible for 125–200 ms before the first cover; Sitr covers when unsure and on scene cuts (32×32 luma difference) to compensate.

<a id="apple-vision-track-object"></a>

### Apple Vision object tracking (VNTrackObjectRequest)

Trackers with appearance (Re-ID) · Apple · 2017 · ⚪ Candidate

Apple's built-in visual tracker: give it one box and it follows that region by appearance. Useful on iOS to carry a cover between detector runs; Naqi's Apple plan lists it but never tested it.

| | |
|---|---|
| Runs on | 📱✅ 🌐❌ 💻🟡 🎮✅ ☁️❌ |
| Size | 0 MB (in the OS) |
| Built in | 🍎 Apple (iOS, iPadOS, macOS) — In the OS; iOS 11+, macOS 10.13+ |
| Input | a seed box, then video frames |
| Formats | api |
| Licence | Apple SDK 🔒 — Built into iOS/macOS; free to use under Apple's SDK terms. |
| Links | [docs](https://developer.apple.com/documentation/vision/vntrackobjectrequest) |

> ⚠️ **Caveats**: One request per object, so cost grows with the number of people; it drifts when the person turns or is occluded. Apple-only.

<a id="mlkit-object-tracking"></a>

### ML Kit Object Detection & Tracking (STREAM_MODE IDs)

Motion-only trackers · Google · 2019 · ⚪ Candidate

ML Kit's generic object detector, which gives each object a tracking ID across frames in STREAM_MODE. It does not know what a person is, so it is only useful as a way to keep IDs on boxes you already care about in an Android or iOS app.

| | |
|---|---|
| Runs on | 📱🟡 🌐❌ 💻❌ 🎮❌ ☁️❌ |
| Size | — (Bundled in the app; Google does not publish the size increase) |
| Built in | 🤖 Android · 🍎 Apple (iOS, iPadOS, macOS) — Bundled by the vendor SDK; Android 6+ (API 23); iOS through the ML Kit pod |
| Input | Camera frames (YUV_420_888 / NV21) or bitmaps |
| Formats | api |
| Licence | ML Kit terms 🔒 — Closed SDK. Bundled only (statically linked into the app), per Google's installation-paths table. |
| Links | [docs](https://developers.google.com/ml-kit/vision/object-detection) |

> ⚠️ **Caveats**: No person class: the built-in coarse classifier knows only fashion goods, food, home goods, places and plants, so people come back unlabelled or not at all. Tracks only the most prominent object by default, at most five with enableMultipleObjects, and Google advises against multiple objects in live streams. May need about 30 frames before the first detection, and gives no IDs in SINGLE_IMAGE_MODE. A custom TFLite classifier can be plugged in, but then you ship your own model.

<a id="oc-sort"></a>

### OC-SORT (and Deep OC-SORT)

Motion-only trackers · Carnegie Mellon University (Cao et al.) · 2022 · ⚪ Candidate

A motion tracker that corrects its Kalman filter after occlusions, so it holds people through non-linear motion such as dancing or sport. Choose it over ByteTrack for footage with lots of fast, erratic movement.

| | |
|---|---|
| Runs on | 📱✅ 🌐✅ 💻✅ 🎮✅ ☁️✅ |
| Size | — (no model for OC-SORT; Deep OC-SORT adds a Re-ID CNN) |
| Input | per-frame boxes from any detector |
| Formats | pytorch |
| Licence | MIT — Deep OC-SORT adds an appearance (Re-ID) model; its weights carry their own terms. |
| Links | [code](https://github.com/noahcao/OC_SORT) · [paper](https://arxiv.org/abs/2203.14360) |

**Reported results**

- MOT17 test HOTA / MOTA / IDF1 63.2 / 78.0 / 77.5 (MOT17 test (private detector)) · [source](https://github.com/noahcao/OC_SORT)
- DanceTrack test HOTA 55.1 (DanceTrack test) · [source](https://github.com/noahcao/OC_SORT)

> ⚠️ **Caveats**: Still motion-only: IDs can switch after cuts. Not measured in our sibling projects.

<a id="sort"></a>

### SORT

Motion-only trackers · Bewley et al. · 2016 · ⚪ Candidate

The simplest Kalman + IoU tracker that every later motion tracker builds on. Use ByteTrack instead, which adds low-confidence matching for almost no extra cost.

| | |
|---|---|
| Runs on | 📱✅ 🌐✅ 💻✅ 🎮✅ ☁️✅ |
| Size | — (no model: Kalman filter + Hungarian IoU matching) |
| Input | per-frame boxes from any detector |
| Formats | pytorch |
| Licence | GPL-3.0 ⚠️ — The reference code is GPL-3.0; roboflow/trackers has an Apache-2.0 clean-room SORT. |
| Links | [code](https://github.com/abewley/sort) · [paper](https://arxiv.org/abs/1602.00763) |

**Reported results**

- MOT15 MOTA 34.0 (2D MOT 2015 train sequences) · [source](https://github.com/abewley/sort)
- MOT17 HOTA (roboflow/trackers reimplementation, default parameters) 58.4 (MOT17, YOLOX detections) · [source](https://github.com/roboflow/trackers)

> ⚠️ **Caveats**: Drops a track as soon as the detector misses it for a few frames, which is exactly when a cover must stay. Reference code is GPL.

<a id="bot-sort"></a>

### BoT-SORT (optional Re-ID)

Trackers with appearance (Re-ID) · Aharon, Orfaig, Bobrovsky · 2022 · ⚪ Candidate

ByteTrack plus camera-motion compensation, with an optional Re-ID model. Choose it for handheld or panning footage; the Re-ID part helps keep a person's gender vote attached after they leave and return.

| | |
|---|---|
| Runs on | 📱🟡 🌐🟡 💻✅ 🎮✅ ☁️✅ |
| Size | — (no model without Re-ID; with Re-ID it runs a CNN per box) |
| Input | per-frame boxes (+ crops for Re-ID) |
| Formats | pytorch |
| Licence | MIT / varies (Re-ID model) — Tracker code MIT. The optional FastReID weights are trained on person Re-ID datasets with their own terms; check before shipping them. |
| Links | [code](https://github.com/NirAharon/BoT-SORT) · [paper](https://arxiv.org/abs/2206.14651) |

**Reported results**

- MOT17 test MOTA / IDF1 / HOTA (with Re-ID) 80.5 / 80.2 / 65.0 (MOT17 test (private detector)) · [source](https://github.com/NirAharon/BoT-SORT)
- MOT17 test MOTA / IDF1 / HOTA (motion + camera compensation only) 80.6 / 79.5 / 64.6 (MOT17 test) · [source](https://github.com/NirAharon/BoT-SORT)

> ⚠️ **Caveats**: Camera-motion compensation (image registration) costs real CPU time on phones; Re-ID adds a network per person per frame. It is the Ultralytics default tracker, but the original repo is MIT.

<a id="norfair"></a>

### Norfair

Motion-only trackers · Tryolabs · 2020 · ⚪ Candidate

A small Python tracking library where you choose the distance function (boxes, keypoints, embeddings). Handy for quick desktop prototypes; prefer roboflow/trackers for benchmarked algorithms.

| | |
|---|---|
| Runs on | 📱❌ 🌐❌ 💻✅ 🎮✅ ☁️✅ |
| Size | — (no model: Kalman filter with a user-defined distance) |
| Input | any points or boxes |
| Formats | pytorch |
| Licence | BSD-3-Clause |
| Links | [code](https://github.com/tryolabs/norfair) |

> ⚠️ **Caveats**: No published MOT benchmark; Python only.

<a id="roboflow-trackers"></a>

### roboflow/trackers (SORT, ByteTrack, OC-SORT, C-BIoU, BoT-SORT, McByte)

Motion-only trackers · Roboflow · 2025 · ⚪ Candidate

One permissive Python package with the main motion trackers behind a single API, plus a tuning tool. Choose it for desktop or server pipelines so you can swap ByteTrack, OC-SORT and BoT-SORT and measure which keeps covers on longest.

| | |
|---|---|
| Runs on | 📱❌ 🌐❌ 💻✅ 🎮✅ ☁️✅ |
| Size | — (pip install trackers; Re-ID and McByte extras pull in torch and larger models) |
| Input | per-frame detections (supervision format) |
| Formats | pytorch |
| Licence | Apache-2.0 / varies (optional Re-ID / SAM / Cutie for McByte) — Clean-room reimplementations under Apache-2.0, so no GPL from the original SORT code. |
| Links | [code](https://github.com/roboflow/trackers) |

**Reported results**

- MOT17 HOTA, default parameters (SORT / ByteTrack / OC-SORT / C-BIoU / BoT-SORT / BoT-SORT+ReID / McByte) 58.4 / 60.1 / 61.9 / 63.0 / 63.7 / 63.9 / 64.1 (MOT17, YOLOX detections) · [source](https://github.com/roboflow/trackers)
- DanceTrack HOTA (ByteTrack / BoT-SORT / McByte) 53.3 / 57.8 / 67.2 (DanceTrack) · [source](https://github.com/roboflow/trackers)

> ⚠️ **Caveats**: Python only; for phones and browsers port the algorithm (it is short). Its benchmark scores identity accuracy, not how many frames stay covered, which is what matters here.

<a id="boxmot"></a>

### BoxMOT (StrongSORT, Deep OC-SORT, BoostTrack, BoT-SORT…)

Trackers with appearance (Re-ID) · Mikel Broström · 2020 · ⚪ Candidate

A benchmark harness with nine trackers and pluggable Re-ID models under one CLI. Use it to compare appearance trackers offline; ship a permissive implementation instead.

| | |
|---|---|
| Runs on | 📱❌ 🌐❌ 💻🟡 🎮✅ ☁️✅ |
| Size | — (trackers are tiny; Re-ID backbones (e.g. LightMBN, OSNet) add a CNN per box) |
| Input | per-frame detections + crops for Re-ID |
| Formats | pytorch, onnx, cpp |
| Licence | AGPL-3.0 / varies (Re-ID models) ⚠️ — AGPL-3.0; each Re-ID model keeps its upstream licence. |
| Links | [code](https://github.com/mikel-brostrom/boxmot) |

**Reported results**

- MOT17 HOTA (BoT-SORT / StrongSORT / Deep OC-SORT / ByteTrack / OC-SORT) 69.68 / 68.05 / 67.95 / 67.68 / 66.44 (MOT17 ablation split (BoxMOT harness)) · [source](https://github.com/mikel-brostrom/boxmot)

> ⚠️ **Caveats**: AGPL-3.0. Its MOT17 numbers use its own split, so they do not match the papers' test-set figures.

<a id="deepsort"></a>

### DeepSORT

Trackers with appearance (Re-ID) · Wojke, Bewley, Paulus · 2017 · ⚪ Candidate

SORT plus a small appearance network, the classic way to re-identify a person after occlusion. Superseded by BoT-SORT and Deep OC-SORT; listed for reference.

| | |
|---|---|
| Runs on | 📱🟡 🌐🟡 💻🟡 🎮✅ ☁️✅ |
| Size | — (Re-ID CNN giving a 128-d appearance vector per box) |
| Input | per-frame boxes + person crops |
| Formats | tensorflow |
| Licence | GPL-3.0 / GPL-3.0 (repo) ⚠️ — Ships a small Re-ID CNN (mars-small128) trained on the MARS person Re-ID dataset. |
| Links | [code](https://github.com/nwojke/deep_sort) · [paper](https://arxiv.org/abs/1703.07402) |

> ⚠️ **Caveats**: GPL-3.0; the Re-ID model is old TensorFlow 1 and runs per box, which hurts on phones.

<a id="edgetam"></a>

### EdgeTAM

Mask propagation · Meta AI · 2025 · ⚪ Candidate

SAM 2-style mask tracking built for phones: 16 FPS on an iPhone 15 Pro Max with an official Core ML export. The best candidate for stable silhouettes on iOS; seed it with a person detector.

| | |
|---|---|
| Runs on | 📱🟡 🌐🟡 💻🟡 🎮✅ ☁️✅ |
| Size | — (official Core ML parts: image encoder 9.6 MB, prompt encoder 2 MB, mask decoder 8 MB) |
| Input | video + a box or points per person |
| Formats | pytorch, coreml, onnx |
| Licence | Apache-2.0 |
| Links | [code](https://github.com/facebookresearch/EdgeTAM) · [paper](https://arxiv.org/abs/2501.07256) · [onnx](https://huggingface.co/onnx-community/EdgeTAM-ONNX) |

**Reported results**

- video J&F 72.3 (SA-V val); 87.7 (DAVIS 2017) (SA-V val / DAVIS 2017) · [source](https://github.com/facebookresearch/EdgeTAM)

**Speed**

- iPhone 15 Pro Max, Core ML, no quantization: 16 FPS · [source](https://github.com/facebookresearch/EdgeTAM)

> ⚠️ **Caveats**: 16 FPS is for one object on a flagship; several people or a mid-range phone will be slower, so it suits offline phone jobs better than live ones. Untested by us.

<a id="efficienttam"></a>

### EfficientTAM

Mask propagation · Meta AI (Xiong et al.) · 2024 · ⚪ Candidate

A lighter SAM 2 with plain ViT encoders, aimed at on-device video tracking. An alternative to EdgeTAM if you work in PyTorch rather than Core ML.

| | |
|---|---|
| Runs on | 📱🟡 🌐❔ 💻🟡 🎮✅ ☁️✅ |
| Size | — |
| Input | video + a box or points per person |
| Formats | pytorch |
| Licence | Apache-2.0 |
| Links | [code](https://github.com/yformer/EfficientTAM) · [paper](https://arxiv.org/abs/2411.18933) |

> ⚠️ **Caveats**: No official mobile export; on-device speed figures were not verified for this catalogue.

<a id="sam2-video-predictor"></a>

### SAM 2.1 video propagation

Mask propagation · Meta AI · 2024 · ⚪ Candidate

Seed each person once with a detector box, and SAM 2.1's memory carries a pixel mask through the video, including occlusions and re-appearances. Choose it for offline jobs on a GPU when covers must not flicker or slip.

| | |
|---|---|
| Runs on | 📱❌ 🌐🟡 💻🟡 🎮✅ ☁️✅ |
| Size | 38.9M (tiny; up to 224.4M for large. Same weights as the image model (see sam2.1-tiny).) |
| Input | video + a box or points per person on one frame |
| Formats | pytorch, onnx |
| Licence | Apache-2.0 |
| Links | [code](https://github.com/facebookresearch/sam2) · [paper](https://arxiv.org/abs/2408.00714) |

**Reported results**

- video J&F (tiny / large) 76.5 / 79.5 (SA-V test) · [source](https://github.com/facebookresearch/sam2)

**Speed**

- A100 GPU (tiny / large): 91 / 40 FPS · [source](https://github.com/facebookresearch/sam2)

> ⚠️ **Caveats**: Cost grows with the number of people tracked; it does not discover new people, so rerun the detector every few frames and seed newcomers. Masks can drift onto background after long occlusions; dilate them.
<!-- END GENERATED: details -->
