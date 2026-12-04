<p align="center"><b>English</b> · <a href="README.ar.md">العربية</a></p>

# <img src="../../site/icons/mic.svg" width="28" height="28" alt="Voice gender" title="Voice gender"> Voice gender

> Tell a woman's voice from a man's, for users who want to mute or flag one of them.

[← All categories](../../README.md) · [How to choose](../../docs/choosing.md) · [Device tiers](../../docs/device-tiers.md)

## What it is for

Some Muslims choose not to listen to women's voices in certain settings: songs and nasheeds sung by women, and
for some people women's voices in general, for example in adverts, films or cartoons. Others want the reverse, or only
want to be warned. Scholars differ on these questions and this catalogue takes no position; it helps a user apply the
setting they picked.

The task is to find the stretches of audio where a woman (or a man) is speaking or singing, so a player can mute,
duck or flag them. A good system here:

- **misses as little as possible of the class the user wants muted.** A woman's voice that slips through is the error
  the user hears; a man muted by mistake is an annoyance. Report female recall and male recall separately, never only
  accuracy.
- **says "unsure"** (low confidence, a child, overlap) instead of guessing, so the app can apply the user's default.
- **has tight boundaries**, so it does not cut the neighbouring speaker.
- **handles singing separately.** Nasheeds and songs are a different problem from speech, and most models here were
  trained only on speech.

None of our sibling projects (Naqi, Sitr, Mubah, Musicless) ships a voice-gender model yet, so every entry below is a
candidate.

## Where it sits in a pipeline

```text
audio ─► music / speech gate ─► speaker segmentation ─► voice gender per segment ─► smoothing + "unsure" rule ─► mute / flag
          (VAD, music detector)   (who speaks when)        (classifier, or pitch)
```

1. **Gate.** Drop silence and pure music first. A VAD such as Silero VAD, or a speech/music detector from
   [music detection](../02-music-detection/README.md), keeps the classifier from guessing on instruments and noise.
   [inaSpeechSegmenter](#ina-speech-segmenter-gender) does this step and the next two in one tool.
2. **Segment by speaker.** Fixed 1–3 s windows with a vote over neighbours are the simple option. A diarization model
   such as pyannote (segmentation-3.0 / speaker-diarization; MIT code, gated weights) groups the speech by speaker, so
   you can classify each speaker once from all their speech. That is steadier than window-by-window votes and also
   marks overlapping speech.
3. **Classify each segment** with a model from the table, or a pitch rule as a cheap first pass.
4. **Smooth and decide.** Merge short flips, add a small margin at each edge, and send low-confidence, child and
   overlap segments to the user's chosen default (mute or keep).
5. **Act**: mute or duck the segment, or show a marker on the timeline.

If [music removal](../01-music-removal/README.md) runs first, classify the separated vocal stem, but expect leftover
instruments and reverb in it (see Known limits).

## Quick picks

Our current recommendation for each device. "Candidate" picks are educated guesses until we benchmark them.

<!-- BEGIN GENERATED: picks -->
| Device | Recommended |
|---|---|
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> Phone | [ECAPA-TDNN voice gender classifier (JaesungHuh)](#ecapa-voice-gender) |
| <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> Browser | [ECAPA-TDNN voice gender classifier (JaesungHuh)](#ecapa-voice-gender) |
| <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> Desktop CPU | [Speaker Gender (EmpirioLabs, XLS-R 300M)](#empiriolabs-speaker-gender), [inaSpeechSegmenter (speech / music / noise + female / male)](#ina-speech-segmenter-gender) |
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> GPU / Apple silicon | [Speaker Gender (EmpirioLabs, XLS-R 300M)](#empiriolabs-speaker-gender) |
| <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> Server GPU | [Speaker Gender (EmpirioLabs, XLS-R 300M)](#empiriolabs-speaker-gender) |
<!-- END GENERATED: picks -->

## By the lightest device each model runs well on

<!-- BEGIN GENERATED: by-tier -->
- <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> **Phone**: [Apple Speech voice analytics (SFVoiceAnalytics pitch)](#apple-speech-voice-analytics) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)">, [CAM++ gender classifier with confidence gate (AswanthCManoj)](#campplus-gender), [ECAPA-TDNN voice gender classifier (JaesungHuh)](#ecapa-voice-gender), [Pitch (F0) threshold heuristic (pYIN / CREPE / autocorrelation)](#pitch-f0-heuristic)
- <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> **Desktop CPU**: [Common-Voice-Gender-Detection (prithivMLmods, wav2vec2-base)](#prithivmlmods-common-voice-gender), [Essentia singing-voice gender (Discogs-EffNet / MusiCNN / YAMNet heads)](#essentia-singing-voice-gender), [inaSpeechSegmenter (speech / music / noise + female / male)](#ina-speech-segmenter-gender), [Speaker Gender (EmpirioLabs, XLS-R 300M)](#empiriolabs-speaker-gender), [SpeechBrain ECAPA embeddings + SVM gender (griko)](#ecapa-svm-gender-griko), [wav2vec2 XLSR-53 gender recognition (alefiury)](#wav2vec2-gender-alefiury), [wav2vec2-base gender classification (7wolf)](#wav2vec2-base-gender-7wolf), [wav2vec2-large-robust age & gender, 6 layers (audEERING)](#audeering-w2v2-age-gender-6)
- <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> **GPU / Apple silicon**: [Vox-Profile WavLM-Large age & sex](#vox-profile-wavlm-age-sex), [wav2vec2-large-robust age & gender, 24 layers (audEERING)](#audeering-w2v2-age-gender-24)
<!-- END GENERATED: by-tier -->

## Comparison

<!-- BEGIN GENERATED: table -->
| Model | Type | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> | <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> | <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> | <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> | <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> | Size | Headline result | Licence | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| [Apple Speech voice analytics (SFVoiceAnalytics pitch)](#apple-speech-voice-analytics) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> | Signal heuristics (pitch) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | — | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [CAM++ gender classifier with confidence gate (AswanthCManoj)](#campplus-gender) | Utterance classifiers | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 7.26M · 29.7 MB | error rate at confidence ≥ 0.9 1.97% (answers 86.1% of clips) (simulated calls, held-out speakers) | none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [ECAPA-TDNN voice gender classifier (JaesungHuh)](#ecapa-voice-gender) | Utterance classifiers | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 15.5M · 16.1 MB | accuracy 98.7% (VoxCeleb1 identification test split) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Pitch (F0) threshold heuristic (pYIN / CREPE / autocorrelation)](#pitch-f0-heuristic) | Signal heuristics (pitch) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | typical speaking F0 adult men 90–155 Hz, adult women 165–255 Hz (phonetics reference, not a classifier test) | ISC (librosa), MIT (torchcrepe) / MIT (CREPE); none for pYIN | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Common-Voice-Gender-Detection (prithivMLmods, wav2vec2-base)](#prithivmlmods-common-voice-gender) | Utterance classifiers | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 94.6M · 66.5 MB | balanced accuracy (third party) 0.959 (FLEURS test, 12 languages (measured by EmpirioLabs)) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Essentia singing-voice gender (Discogs-EffNet / MusiCNN / YAMNet heads)](#essentia-singing-voice-gender) | Utterance classifiers | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 18.9 MB | normalised accuracy, 5-fold cross-validation 85.6% (Discogs-EffNet head) (in-house MTG collection, 3,311 tracks with vocals) | AGPL-3.0 / CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [inaSpeechSegmenter (speech / music / noise + female / male)](#ina-speech-segmenter-gender) | Segmenters (who speaks when) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 9.3 MB | female recall / IER 94.1% / 14.6% (inaGVAD test, French TV and radio) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Speaker Gender (EmpirioLabs, XLS-R 300M)](#empiriolabs-speaker-gender) | Utterance classifiers | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 316M · 356.5 MB | balanced accuracy, Arabic 0.997 (Arabic read speech, unseen speakers (vendor-measured)) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [SpeechBrain ECAPA embeddings + SVM gender (griko)](#ecapa-svm-gender-griko) | Utterance classifiers | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 100 MB | accuracy 92.3% (Mozilla Common Voice v10.0 English validated test) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [wav2vec2 XLSR-53 gender recognition (alefiury)](#wav2vec2-gender-alefiury) | Utterance classifiers | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 315.7M · 197 MB | balanced accuracy (third party) 0.876 (FLEURS test, 12 languages (measured by EmpirioLabs)) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [wav2vec2-base gender classification (7wolf)](#wav2vec2-base-gender-7wolf) | Utterance classifiers | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 94.6M · 378 MB | accuracy 98.92% (unstated evaluation set) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [wav2vec2-large-robust age & gender, 6 layers (audEERING)](#audeering-w2v2-age-gender-6) | Utterance classifiers | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 90.8M · 363 MB | — | MIT / CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Vox-Profile WavLM-Large age & sex](#vox-profile-wavlm-age-sex) | Utterance classifiers | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 317.8M · 1271 MB | — | unstated / OpenRAIL (no commercial use) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [wav2vec2-large-robust age & gender, 24 layers (audEERING)](#audeering-w2v2-age-gender-24) | Utterance classifiers | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 317.5M · 1270 MB | accuracy (female / male / child) ≥ 91.1% (aGender, Common Voice, TIMIT, VoxCeleb2 (each test set)) | MIT / CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |

<sub>Generated from `data/models/` by `scripts/build.py`. <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"> <img src="../../site/icons/compass.svg" width="16" height="16" alt="Browser built-in" title="Browser built-in"> <img src="../../site/icons/windows.svg" width="16" height="16" alt="Windows" title="Windows"> built into Apple / Android / the browser / Windows. <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> Practical · <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> Works with caveats · <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> Not practical · <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> Unknown. Licence: <img src="../../site/icons/file-text.svg" width="16" height="16" alt="Custom terms" title="Custom terms"> Custom terms · <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> Copyleft · <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> Non-commercial · <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> Unclear · <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> Proprietary.</sub>
<!-- END GENERATED: table -->

Numbers come from each model's paper, model card or from our sibling projects, on different datasets and devices,
so compare within a row's source, not across rows. Our own like-for-like benchmark is planned: see
[the test queue](../../docs/test-queue.md).

## How to choose

We have not tested any of these models yet, so every pick is a candidate chosen on licence, size and the
published multilingual numbers.

| Job | Start with | Why |
|---|---|---|
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> Phone, live or offline | [ECAPA-TDNN int8](#ecapa-voice-gender) (16 MB, MIT) | Small, permissive, fast. For offline work where accuracy matters more, try [prithivMLmods wav2vec2-base](#prithivmlmods-common-voice-gender) (66.5 MB q4f16), which scored 0.959 on FLEURS in an independent test. |
| <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> Browser extension, live tab audio | [ECAPA-TDNN int8](#ecapa-voice-gender) on the WASM backend | About 46–52 ms per 0.75 s window in desktop Chrome, per its card. A [pitch rule](#pitch-f0-heuristic) through Web Audio costs nothing and can skip obvious cases. |
| <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> Desktop, a downloaded video | [inaSpeechSegmenter](#ina-speech-segmenter-gender), then re-check with [EmpirioLabs Speaker Gender](#empiriolabs-speaker-gender) int8 | ina gives a ready female/male timeline but its gender model was trained on French; EmpirioLabs is the only model with a published Arabic number (0.997, vendor-measured on read speech). |
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> GPU / <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> server, large batches | [EmpirioLabs Speaker Gender](#empiriolabs-speaker-gender) | Best published multilingual results, Apache-2.0. Add [audEERING 24-layer](#audeering-w2v2-age-gender-24) (non-commercial) when children's voices matter: it is the only model here with a child class. |
| Songs and nasheeds | [Essentia singing-voice gender](#essentia-singing-voice-gender) (non-commercial) | The only model here trained on singing, but it labels a whole track. Separating vocals first and running a speech model on the vocal stem is the other route; nobody has measured it. |

Other points:

- **Live vs offline.** Live use forces short windows (under 2 s) and a small model, so labels flicker; use hysteresis
  and accept some delay. Offline you can diarize first and label each speaker from all their speech, which is the
  bigger accuracy gain.
- **Licences.** ECAPA, EmpirioLabs, alefiury, prithivMLmods, griko's ECAPA+SVM and inaSpeechSegmenter are permissive.
  audEERING, Vox-Profile and Essentia are non-commercial. The CAM++ model has no licence at all, which is a pity: its
  noise training and calibrated "abstain" confidence suit this job well. Ask its author before using it.
- **Baselines.** [alefiury](#wav2vec2-gender-alefiury) is the most downloaded model and a useful reference, but it was
  trained on English audiobooks and scored lowest on FLEURS (0.876) in the one independent comparison.

## Known limits

- **Children.** Children's voices are high and binary models usually call them female. Only audEERING has a child
  class; EmpirioLabs lists children as out of scope. A user who mutes women may find children's cartoons muted too.
- **Voices that cross the usual ranges.** High-pitched men, low-voiced women, older speakers and shouting or excited
  speech all fall into the overlap zone. A pitch rule fails here first; trained models do better but are not immune.
- **Singing, recitation and adhan.** Most models were trained on speech only. inaSpeechSegmenter labels singing as music
  and gives it no gender. The inaGVAD paper notes that gender is harder to predict from singing than from speech.
  Melodic Qur'an recitation and adhan move pitch far outside speaking ranges.
- **Overlapping speakers.** Classifiers assume one voice. A segment with a man and a woman together gets one label, and
  the inaGVAD benchmark leaves overlap out of its scores, so published numbers say nothing about it.
- **Language coverage.** Most training data is English (LibriSpeech, VoxCeleb, Common Voice) or French (inaSpeechSegmenter).
  Only EmpirioLabs publishes an Arabic figure, measured by the vendor on read speech. We know of no public Arabic test set
  with broadcast, film or cartoon audio, and none of the multilingual tests cover Malay or Indonesian.
- **Music bleed.** Speech over music confuses models trained on clean speech, and a separated vocal stem still carries
  instruments, reverb and artefacts. On inaGVAD, inaSpeechSegmenter's female/male accuracy was worst on music radio and
  generalist TV (cartoons, films): 25.5% identification error on generalist TV against 5.9% on generalist radio.
- **Dubbing and acted voices.** Women often voice boys in cartoons, and pitch-shifted or synthetic voices are common
  online. Every model here judges how a voice sounds, not who is speaking.
- **Numbers are not comparable.** Each card tests on its own data, often the same corpus it trained on. Our own benchmark
  should report female recall and male recall separately, with Arabic, child and singing subsets.

## Models in detail

<!-- BEGIN GENERATED: details -->
<a id="apple-speech-voice-analytics"></a>

### Apple Speech voice analytics (SFVoiceAnalytics pitch)

Signal heuristics (pitch) · Apple · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Apple's older speech recogniser returns per-frame pitch and voicing for each transcribed segment. That is enough for a pitch-threshold voice-gender guess with no extra code on iPhone and Mac, but computing F0 yourself is usually simpler and more reliable.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (Built into the OS) |
| Built in | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> Apple (iOS, iPadOS, macOS) — In the OS; iOS 14.5+, macOS 11.3+ (SFSpeechRecognitionMetadata); speech-recognition permission |
| Input | audio file or buffer through SFSpeechRecognizer; per-frame pitch, voicing, jitter and shimmer for each final transcription segment |
| Formats | api |
| Licence | Apple SDK <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — Part of the Speech framework; nothing to download or redistribute. |
| Links | [docs](https://developer.apple.com/documentation/speech/sfvoiceanalytics) · [web](https://developer.apple.com/documentation/speech/sfvoiceanalytics/pitch) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Only comes as a side product of speech recognition: the user must grant speech-recognition permission, values arrive only with final results and only for stretches the recogniser transcribes, so recitation, singing or an unsupported language may return nothing. Pitch is the natural log of a normalised estimate, not Hz, and Apple does not document the normalisation, so the usual 160 Hz threshold cannot be applied directly. Set requiresOnDeviceRecognition, or the audio may go to Apple's servers. The newer SpeechAnalyzer API (iOS 26) does not expose pitch. Same accuracy limits as any pitch heuristic.

<a id="campplus-gender"></a>

### CAM++ gender classifier with confidence gate (AswanthCManoj)

Utterance classifiers · AswanthCManoj (on WeSpeaker CAM++) · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A 7M-parameter CAM++ model trained with noise, babble and an opposite-sex interfering voice, with a calibrated confidence so you can abstain when unsure. Technically the best fit for a small on-device gate, but its licence is unstated.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 7.26M · 29.7 MB (ONNX; PyTorch safetensors 29.2 MB for fine-tuning) |
| Input | 16 kHz speech, one or more turns; also trained on an 8 kHz phone path |
| Formats | onnx, safetensors, pytorch |
| Licence | none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — The model card declares no licence; the base WeSpeaker CAM++ is Apache-2.0. Training sets (LibriTTS-R, VCTK, EdAcc, Kathbath) each carry their own licence. Ask the author before shipping it. |
| Links | [weights](https://huggingface.co/AswanthCManoj/campplus-gender-classifier) · [code](https://github.com/wenet-e2e/wespeaker) |

**Reported results**

- error rate at confidence ≥ 0.9 1.97% (answers 86.1% of clips) (simulated calls, held-out speakers) · [source](https://huggingface.co/AswanthCManoj/campplus-gender-classifier)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No licence on the card. Built for telephone-style speech and reports how a voice sounds, not who the person is. Arabic, children and singing are not covered by its training data.

<a id="ecapa-voice-gender"></a>

### ECAPA-TDNN voice gender classifier (JaesungHuh)

Utterance classifiers · Jaesung Huh · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A small ECAPA-TDNN speaker-embedding network with a two-class head, MIT-licensed, with a 16 MB int8 ONNX build that runs in the browser well faster than real time. The first model to try on phones and in browser extensions.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 15.5M · 16.1 MB (int8 ONNX (v2) for transformers.js / ONNX Runtime, log-mel front end inside the graph; fp32 safetensors is 61.9 MB) |
| Input | 16 kHz mono speech; the ONNX port is used on 0.75 s windows |
| Formats | pytorch, safetensors, onnx, transformers-js |
| Licence | MIT — Fine-tuned on VoxCeleb2 (celebrity interviews from YouTube); the author warns it may not represent the global population. The int8 ONNX port (Alice-Sabrina-Ivy, v2) is also MIT. |
| Links | [code](https://github.com/JaesungHuh/voice-gender-classifier) · [weights](https://huggingface.co/JaesungHuh/voice-gender-classifier) · [onnx](https://huggingface.co/Alice-Sabrina-Ivy/voice-gender-classifier-onnx-q8-v2) |

**Reported results**

- accuracy 98.7% (VoxCeleb1 identification test split) · [source](https://huggingface.co/JaesungHuh/voice-gender-classifier)
- speaker accuracy, int8 ONNX v2 100% (48/48 female, 45/45 male) (Hillenbrand vowel recordings) · [source](https://huggingface.co/Alice-Sabrina-Ivy/voice-gender-classifier-onnx-q8-v2)

**Speed**

- Desktop Chrome 150, onnxruntime-web 1.26, WASM (int8 v2): about 46–52 ms per 0.75 s window · [source](https://huggingface.co/Alice-Sabrina-Ivy/voice-gender-classifier-onnx-q8-v2)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Trained on celebrity interviews (VoxCeleb), mostly English; no published Arabic, child or singing results. Run the int8 build on the WASM backend: its card reports WebGPU errors and a 4x slowdown. Quantization v1 lost accuracy; use v2.

<a id="pitch-f0-heuristic"></a>

### Pitch (F0) threshold heuristic (pYIN / CREPE / autocorrelation)

Signal heuristics (pitch) · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Track the voice's pitch and call a voiced stretch female when its median F0 is above about 160 Hz. Costs almost nothing and runs anywhere, including Web Audio; use it as a pre-filter or a sanity check, not as the final decision.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — (pYIN and autocorrelation have no weights; CREPE / torchcrepe add a small pitch network (tiny and full sizes)) |
| Input | any mono audio; frame-wise F0 in Hz plus a voiced flag |
| Formats | pytorch, tfjs |
| Licence | ISC (librosa), MIT (torchcrepe) / MIT (CREPE); none for pYIN |
| Links | [code](https://github.com/maxrmorrison/torchcrepe) · [docs](https://librosa.org/doc/main/generated/librosa.pyin.html) · [paper](https://arxiv.org/abs/1802.06182) |

**Reported results**

- typical speaking F0 adult men 90–155 Hz, adult women 165–255 Hz (phonetics reference, not a classifier test) · [source](https://en.wikipedia.org/wiki/Voice_frequency)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: A heuristic, not a trained model, and no published accuracy for this use. Children and many women overlap with high-pitched men, low-voiced women and excited or shouting men; singing, Qur'an-style melodic recitation and adhan move F0 far outside speaking ranges; background music and a second speaker corrupt the pitch track. Expect many errors near the threshold.

<a id="prithivmlmods-common-voice-gender"></a>

### Common-Voice-Gender-Detection (prithivMLmods, wav2vec2-base)

Utterance classifiers · prithivMLmods · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A mid-sized wav2vec2-base classifier with 66–95 MB ONNX builds that held up well in an independent multilingual test (0.959 on FLEURS). The middle option when ECAPA is too weak and XLS-R 300M is too heavy, for example offline on a phone.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 94.6M · 66.5 MB (q4f16 ONNX; int8 95.4 MB, bnb4 84.6 MB, fp32 378 MB) |
| Input | 16 kHz mono speech |
| Formats | safetensors, pytorch, onnx, transformers-js |
| Licence | Apache-2.0 — Fine-tune of facebook/wav2vec2-base-960h (English LibriSpeech pre-training) on Common Voice (CC0). An Indian-English variant (Common-Voice-Gender-Detection-IND-En, 99.46% on its own split) has the same size and ONNX builds. |
| Links | [weights](https://huggingface.co/prithivMLmods/Common-Voice-Gender-Detection) · [onnx](https://huggingface.co/prithivMLmods/Common-Voice-Gender-Detection-ONNX) |

**Reported results**

- balanced accuracy (third party) 0.959 (FLEURS test, 12 languages (measured by EmpirioLabs)) · [source](https://huggingface.co/empiriolabsai/speaker-gender)
- accuracy 98.46% (6,545 Common Voice clips (author's split)) · [source](https://huggingface.co/prithivMLmods/Common-Voice-Gender-Detection)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: The base model was pre-trained on English only. EmpirioLabs notes that its read-speech test resembles this model's training data, so that score may be inflated; FLEURS is the fairer number.

<a id="essentia-singing-voice-gender"></a>

### Essentia singing-voice gender (Discogs-EffNet / MusiCNN / YAMNet heads)

Utterance classifiers · MTG, Universitat Pompeu Fabra · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The only open model here trained on singing in music rather than speech: it says whether a song's lead voice is female or male. Try it for flagging nasheeds or songs sung by women, which speech classifiers and inaSpeechSegmenter handle poorly.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 18.9 MB (Discogs-EffNet embedding model 18.4 MB + 0.5 MB gender head; the MusiCNN pair is about 3.3 MB) |
| Input | music audio (16 kHz in Essentia), whole tracks or excerpts |
| Formats | tensorflow |
| Licence | AGPL-3.0 / CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — MTG models are CC BY-NC-SA 4.0 (proprietary licence on request); the Essentia library is AGPL-3.0. Trained on an in-house MTG collection of 3,311 full tracks. |
| Links | [code](https://github.com/MTG/essentia) · [weights](https://essentia.upf.edu/models/classification-heads/gender/) · [docs](https://essentia.upf.edu/models.html) |

**Reported results**

- normalised accuracy, 5-fold cross-validation 85.6% (Discogs-EffNet head) (in-house MTG collection, 3,311 tracks with vocals) · [source](https://essentia.upf.edu/models/classification-heads/gender/gender-discogs-effnet-1.json)
- normalised accuracy, 5-fold cross-validation 85% (MusiCNN head); 80.4% (YAMNet head) (same) · [source](https://essentia.upf.edu/models.html)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Track-level labels, so it cannot say where in a song a woman sings, and duets are not modelled. 85.6% is cross-validation on the authors' own (mostly Western) collection; untested on Arabic nasheeds. Non-commercial weights inside an AGPL library.

<a id="ina-speech-segmenter-gender"></a>

### inaSpeechSegmenter (speech / music / noise + female / male)

Segmenters (who speaks when) · INA (Doukhan et al.) · 2018 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A turnkey segmenter that splits a whole file into speech, music and noise and labels each speech stretch female or male, built for counting women's speaking time on TV and radio. The easiest way to get a mute timeline for a downloaded video on a desktop.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 9.3 MB (keras_male_female_cnn.hdf5 6.0 MB + speech/music/noise CNN 3.2 MB) |
| Input | any file ffmpeg can decode; outputs time-stamped segments |
| Formats | tensorflow, keras |
| Licence | MIT — Gender CNN trained on French speakers. The inaGVAD evaluation corpus is free for research only. |
| Links | [code](https://github.com/ina-foss/inaSpeechSegmenter) · [weights](https://github.com/ina-foss/inaSpeechSegmenter/releases/tag/models) · [paper](https://aclanthology.org/2024.lrec-main.785/) |

**Reported results**

- female recall / IER 94.1% / 14.6% (inaGVAD test, French TV and radio) · [source](https://aclanthology.org/2024.lrec-main.785.pdf)
- women's speaking-time error (Werr) -0.1 points (inaGVAD test) · [source](https://aclanthology.org/2024.lrec-main.785.pdf)
- male recall 94.7% (inaGVAD test) · [source](https://aclanthology.org/2024.lrec-main.785.pdf)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: The gender model was trained on French speech. Singing is labelled music, so a woman's nasheed gets no gender label; speech over music is labelled speech. Python/TensorFlow only (no Python 3.14); phone or browser use needs your own conversion of both the CNNs and the feature extraction. Generalist TV (cartoons, films) was its hardest material: IER 25.5%.

<a id="empiriolabs-speaker-gender"></a>

### Speaker Gender (EmpirioLabs, XLS-R 300M)

Utterance classifiers · EmpirioLabs · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A wav2vec2 XLS-R 300M classifier tested on 43 languages, with 0.997 balanced accuracy reported on Arabic read speech and an Apache-2.0 licence. The best bet for Arabic and other non-English content on a desktop, GPU or server.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 316M · 356.5 MB (int8 ONNX (scores within 0.001 of fp32 per the card); safetensors 1.26 GB) |
| Input | 16 kHz mono, 2–15 s of one person speaking |
| Formats | safetensors, pytorch, onnx, transformers-js |
| Licence | Apache-2.0 — Fine-tune of facebook/wav2vec2-xls-r-300m. Card lists 43 tested languages including Arabic, Urdu, Persian, Turkish, Bengali, Uyghur and Uzbek; no Malay or Indonesian. |
| Links | [weights](https://huggingface.co/empiriolabsai/speaker-gender) · [onnx](https://huggingface.co/empiriolabsai/speaker-gender/tree/main/onnx) · [demo](https://huggingface.co/spaces/empiriolabsai/speech-and-text-classifiers) |

**Reported results**

- balanced accuracy, Arabic 0.997 (Arabic read speech, unseen speakers (vendor-measured)) · [source](https://huggingface.co/empiriolabsai/speaker-gender)
- balanced accuracy 0.973 (read speech, 40 languages (54,660 clips)) · [source](https://huggingface.co/empiriolabsai/speaker-gender)
- balanced accuracy 0.971 (FLEURS test, 12 languages) · [source](https://huggingface.co/empiriolabsai/speaker-gender)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: All numbers are the vendor's own, on read speech. The card puts children, singing, whispering, overlapping speakers and heavy noise out of scope, and all three models it compares label FLEURS Japanese female clips as male. 356 MB int8 is too big for a phone.

<a id="ecapa-svm-gender-griko"></a>

### SpeechBrain ECAPA embeddings + SVM gender (griko)

Utterance classifiers · griko (on SpeechBrain spkrec-ecapa-voxceleb) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The SpeechBrain route: the standard ECAPA speaker encoder plus a small SVM. Useful if you already run SpeechBrain for diarization or speaker ID and want gender from the same embeddings.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 100 MB (ECAPA embedding checkpoint 83.3 MB + SVM 16.7 MB (joblib)) |
| Input | 16 kHz mono speech |
| Formats | pytorch |
| Licence | Apache-2.0 — SpeechBrain has no official gender model; this pairs its Apache-2.0 ECAPA speaker encoder with an SVM trained on VoxCeleb2 (1,691 speakers, balanced). |
| Links | [weights](https://huggingface.co/griko/gender_cls_svm_ecapa_voxceleb) · [code](https://github.com/speechbrain/speechbrain) · [docs](https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb) |

**Reported results**

- accuracy 92.3% (Mozilla Common Voice v10.0 English validated test) · [source](https://huggingface.co/griko/gender_cls_svm_ecapa_voxceleb)
- accuracy 98.9% (VoxCeleb2 test) · [source](https://huggingface.co/griko/gender_cls_svm_ecapa_voxceleb)
- accuracy 99.6% (TIMIT test) · [source](https://huggingface.co/griko/gender_cls_svm_ecapa_voxceleb)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Drops to 92.3% on crowd-sourced read speech, against 98.9% on its own VoxCeleb domain. The SVM is a scikit-learn file, so phone or browser use means re-implementing it.

<a id="wav2vec2-gender-alefiury"></a>

### wav2vec2 XLSR-53 gender recognition (alefiury)

Utterance classifiers · Alef Iury · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The most downloaded open voice-gender model: wav2vec2 XLSR-53 fine-tuned on English audiobooks, with ready transformers.js ONNX builds. Use it as a well-known baseline; for Arabic prefer the EmpirioLabs model.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 315.7M · 197 MB (q4f16 ONNX (Xenova); int8 318 MB, fp16 632 MB, fp32 safetensors 1.26 GB) |
| Input | 16 kHz mono; the card's example uses 5 s clips |
| Formats | safetensors, pytorch, onnx, transformers-js |
| Licence | Apache-2.0 — Trained on LibriSpeech clean-100 (English audiobooks, CC BY 4.0). |
| Links | [weights](https://huggingface.co/alefiury/wav2vec2-large-xlsr-53-gender-recognition-librispeech) · [onnx](https://huggingface.co/Xenova/wav2vec2-large-xlsr-53-gender-recognition-librispeech) |

**Reported results**

- balanced accuracy (third party) 0.876 (FLEURS test, 12 languages (measured by EmpirioLabs)) · [source](https://huggingface.co/empiriolabsai/speaker-gender)
- balanced accuracy (third party) 0.957 (read speech, 40 languages (measured by EmpirioLabs)) · [source](https://huggingface.co/empiriolabsai/speaker-gender)
- F1 0.9993 (LibriSpeech clean-100, 20% held-out split (in-domain)) · [source](https://huggingface.co/alefiury/wav2vec2-large-xlsr-53-gender-recognition-librispeech)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Its 0.9993 F1 is on the same audiobook corpus it was trained on. An independent multilingual test puts it at 0.876 on FLEURS, the lowest of the three models compared there.

<a id="wav2vec2-base-gender-7wolf"></a>

### wav2vec2-base gender classification (7wolf)

Utterance classifiers · 7wolf · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Another wav2vec2-base fine-tune with an auto-generated card. Only worth testing as an extra data point next to the prithivMLmods model, which has the same size and is better documented.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 94.6M · 378 MB (fp32 safetensors; no ONNX build published) |
| Input | 16 kHz mono speech |
| Formats | safetensors, pytorch |
| Licence | Apache-2.0 — Training data not stated. |
| Links | [weights](https://huggingface.co/7wolf/wav2vec2-base-gender-classification) |

**Reported results**

- accuracy 98.92% (unstated evaluation set) · [source](https://huggingface.co/7wolf/wav2vec2-base-gender-classification)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Unknown training and evaluation data, so its 98.92% says little.

<a id="audeering-w2v2-age-gender-6"></a>

### wav2vec2-large-robust age & gender, 6 layers (audEERING)

Utterance classifiers · audEERING (Burkhardt et al.) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The cut-down 6-layer version of audEERING's female / male / child model, about a quarter of the size. Try it when you want the child class on a CPU or offline on a phone after your own int8 conversion.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 90.8M · 363 MB (fp32 safetensors; no official int8 build) |
| Input | 16 kHz mono speech |
| Formats | pytorch, safetensors |
| Licence | MIT / CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — Same training data as the 24-layer model, with only 6 transformer layers kept. |
| Links | [code](https://github.com/audeering/w2v2-age-gender-how-to) · [weights](https://huggingface.co/audeering/wav2vec2-large-robust-6-ft-age-gender) · [paper](https://arxiv.org/abs/2306.16962) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Non-commercial weights. The card gives no separate accuracy for this smaller version; expect it to be somewhat below the 24-layer model.

<a id="vox-profile-wavlm-age-sex"></a>

### Vox-Profile WavLM-Large age & sex

Utterance classifiers · Feng et al. (Vox-Profile) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A research benchmark model (WavLM-Large) that predicts sex and age together. Only worth a look on a GPU as a second opinion next to audEERING; the licence rules out commercial use.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 317.8M · 1271 MB (fp32 safetensors; WavLM-Large with LoRA) |
| Input | 16 kHz mono speech |
| Formats | pytorch, safetensors |
| Licence | unstated / OpenRAIL (no commercial use) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — The model card lists commercial use as out of scope; the GitHub repo reports no standard licence. Trained on Common Voice, TIMIT and VoxCeleb (age-enriched). Use restrictions also exclude surveillance and privacy-invasive applications. |
| Links | [weights](https://huggingface.co/tiantiaf/wavlm-large-age-sex) · [code](https://github.com/tiantiaf0627/vox-profile-release) · [paper](https://openreview.net/pdf?id=qmGQoZfkEN) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No headline accuracy on the card; numbers are in the paper only. The card lists English only. 1.27 GB.

<a id="audeering-w2v2-age-gender-24"></a>

### wav2vec2-large-robust age & gender, 24 layers (audEERING)

Utterance classifiers · audEERING (Burkhardt et al.) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A three-class model (female, male, child) plus an age estimate. Choose it on a GPU when children's voices matter, since binary models tend to call them female; the licence is non-commercial.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 317.5M · 1270 MB (fp32 safetensors; an ONNX export is on Zenodo) |
| Input | 16 kHz mono speech |
| Formats | pytorch, safetensors, onnx |
| Licence | MIT / CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — Weights are non-commercial share-alike. Trained on aGender, Mozilla Common Voice, TIMIT and VoxCeleb2. |
| Links | [code](https://github.com/audeering/w2v2-age-gender-how-to) · [weights](https://huggingface.co/audeering/wav2vec2-large-robust-24-ft-age-gender) · [onnx](https://doi.org/10.5281/zenodo.7761387) · [paper](https://arxiv.org/abs/2306.16962) |

**Reported results**

- accuracy (female / male / child) ≥ 91.1% (aGender, Common Voice, TIMIT, VoxCeleb2 (each test set)) · [source](https://arxiv.org/abs/2306.16962)
- age MAE 7.1–10.8 years (same test sets) · [source](https://arxiv.org/abs/2306.16962)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: CC BY-NC-SA 4.0 weights. 1.27 GB and slow on a CPU. Not tested on Arabic or on singing.
<!-- END GENERATED: details -->
