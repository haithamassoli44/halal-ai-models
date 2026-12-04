<p align="center"><b>English</b> · <a href="README.ar.md">العربية</a></p>

# <img src="../../site/icons/audio-waveform.svg" width="28" height="28" alt="Music detection" title="Music detection"> Music detection

> Find where music plays, to mute it or to run separation only there.

[← All categories](../../README.md) · [How to choose](../../docs/choosing.md) · [Device tiers](../../docs/device-tiers.md)

## What it is for

Many Muslims avoid listening to musical instruments, and most video and audio today has music somewhere: an
intro, a jingle between segments, a bed under a lecture, a song in a cartoon. A music detector answers one question
for each short window of audio: **is there music here?** An app then does one of two things with the answer:

- **Skip separation where there is no music.** Separating voice from music (see
  [music removal](../01-music-removal/README.md)) is the expensive step. In Naqi, YAMNet costs about 1% of what
  htdemucs costs per second of audio, so every window the detector clears is almost free. It also protects quality:
  a separator run on clean speech or recitation still changes it (htdemucs strips some room sound and reverb), while a
  window the gate passes is left exactly as it was.
- **Simply mute.** Where music plays with no speech (intros, outros, interludes), muting is cheaper and cleaner than
  separating.

What "good" means here, in order:

1. **Music recall.** A missed second of music is something the user hears. Quiet beds under speech and short cues are
   where detectors fail (see [Known limits](#known-limits)).
2. **No muted speech.** If the result is used to mute, a false alarm silences someone talking.
3. **Saved work.** The share of music-free audio the gate lets through without separation.
4. **Recitation, adhan and vocal-only nasheed.** Most models here were trained on AudioSet, where chanting and
   singing sit next to music. Out of the box they call Qur'an recitation and the adhan "music". A catalogue for
   Muslims has to treat this as a first-class requirement, not an edge case.

## Where it sits in a pipeline

```
audio ─► mono, resample (16 or 32 kHz) ─► silence check ─► music detector, every 1–3 s window
                                                             │
           ┌─────────────────────────────────────────────────┼──────────────────────────────┐
           ▼                                                 ▼                              ▼
     no music: pass through               music, no speech (VAD agrees): mute    music under speech or unsure:
     untouched                                                                    vocal separator (category 01)
```

- **Before it:** decoding and resampling, and a plain silence check (Naqi skips windows quieter than −60 dBFS
  before running any model).
- **After it:** the separator, or a mute. Add a **hold**: keep treating the next window as music after a music
  window, because beds fade out slowly. Naqi widens every music decision by one or two chunks; Musicless separates
  the window after any window the separator changed.
- **Optional:** a VAD (Silero, WebRTC, TEN) as a veto, so a "mute" decision is never taken while someone is speaking.
  A VAD never decides that music is present.
- **How much a gate saves depends on the content, not only on the model.** A gate can only skip a whole window. Naqi
  measured this on its own chunk grid: on a music-heavy video a chunk gate could skip only 3% of chunks although 15%
  of the audio had no music, because the music-free gaps were shorter than a chunk. On a talking-head vlog it could
  skip 46%
  ([Naqi measurement](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/video-performance-plan-v2.md)).

## Quick picks

Our current recommendation for each device. "Candidate" picks are educated guesses until we benchmark them.

<!-- BEGIN GENERATED: picks -->
| Device | Recommended |
|---|---|
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> Phone | [CED-Tiny](#ced-tiny), [YAMNet](#yamnet) |
| <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> Browser | [CED-Tiny](#ced-tiny), [YAMNet](#yamnet) |
| <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> Desktop CPU | [EfficientAT mn10](#efficientat-mn10), [PANNs CNN14](#panns-cnn14) |
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> GPU / Apple silicon | [CED-Base](#ced-base) |
| <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> Server GPU | [CED-Base](#ced-base), [Whisper-AT](#whisper-at) |
<!-- END GENERATED: picks -->

## By the lightest device each model runs well on

<!-- BEGIN GENERATED: by-tier -->
- <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> **Phone**: [YAMNet](#yamnet), [Apple SoundAnalysis built-in classifier](#apple-soundanalysis) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)">, [CED-Tiny](#ced-tiny), [Silero VAD](#silero-vad), [TEN VAD](#ten-vad), [WebRTC VAD](#webrtc-vad)
- <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> **Browser**: [CED-Mini / CED-Small](#ced-mini), [Chrome Prompt API with audio input (Gemini Nano)](#chrome-prompt-api-audio) <img src="../../site/icons/compass.svg" width="16" height="16" alt="Browser built-in" title="Browser built-in">
- <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> **Desktop CPU**: [inaSpeechSegmenter](#ina-speech-segmenter), [PANNs CNN14](#panns-cnn14), [EfficientAT mn04 / mn05](#efficientat-mn04), [EfficientAT mn10](#efficientat-mn10), [Essentia models (voice/instrumental and others)](#essentia-models), [Opus encoder speech/music classifier](#opus-speech-music), [PANNs MobileNetV1 / V2](#panns-mobilenet), [pyannote segmentation-3.0](#pyannote-segmentation-3), [sherpa-onnx Zipformer audio tagging](#sherpa-zipformer-audio-tagging), [TVSM CRNN (speech and music activity)](#tvsm-crnn), [inaVAMOS](#inavamos), [PretrainedSED frame_mn06 / frame_mn10](#pretrainedsed-mn06)
- <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> **GPU / Apple silicon**: [AST (Audio Spectrogram Transformer)](#ast), [BEATs](#beats), [CED-Base](#ced-base), [Dasheng (base)](#dasheng-base), [EfficientAT mn40 (and mn20 / mn30)](#efficientat-mn40), [HTS-AT](#hts-at), [LAION CLAP](#laion-clap), [MS-CLAP (Microsoft CLAP)](#ms-clap), [MTUCI MusicDetection (WavLM)](#mtuci-music-detection), [PaSST](#passt), [Whisper-AT](#whisper-at)
<!-- END GENERATED: by-tier -->

## Comparison

<!-- BEGIN GENERATED: table -->
| Model | Type | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> | <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> | <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> | <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> | <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> | Size | Headline result | Licence | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| [YAMNet](#yamnet) | General audio tagging (AudioSet) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 3.7M · 4.1 MB | music F1 (frame-level) 90.3 (MIREX2015 + OpenBMAT + Seyerlehner (mean)) | Apache-2.0 | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped |
| [Apple SoundAnalysis built-in classifier](#apple-soundanalysis) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> | General audio tagging (AudioSet) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | labels 303, incl. music, singing, choir_singing, humming, speech; no chant label | Apple SDK terms <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [CED-Tiny](#ced-tiny) | General audio tagging (AudioSet) | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 5.5M · 6.7 MB | AudioSet mAP 48.1 (AudioSet eval (AS-2M training)) | GPL-3.0 / Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Silero VAD](#silero-vad) | Voice activity detection | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 2.2 MB | speech F1 95.0 (InaGVAD test (French TV and radio)) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [TEN VAD](#ten-vad) | Voice activity detection | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 0.3 MB | — | Apache-2.0 with Agora conditions <img src="../../site/icons/file-text.svg" width="16" height="16" alt="Custom terms" title="Custom terms"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [WebRTC VAD](#webrtc-vad) | Voice activity detection | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | BSD-3-Clause | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [CED-Mini / CED-Small](#ced-mini) | General audio tagging (AudioSet) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 9.6M · 10.9 MB | AudioSet mAP 49.0 (AudioSet eval (AS-2M training)) | GPL-3.0 / Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Chrome Prompt API with audio input (Gemini Nano)](#chrome-prompt-api-audio) <img src="../../site/icons/compass.svg" width="16" height="16" alt="Browser built-in" title="Browser built-in"> | Audio-text embeddings (zero-shot) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | — | Browser API (W3C WebML CG draft) / Proprietary (Gemini Nano, not downloadable) <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [inaSpeechSegmenter](#ina-speech-segmenter) | Speech / music segmentation | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 3.2 MB | music F1 (frame-level) 67.8 (MIREX2015 + OpenBMAT + Seyerlehner (mean)) | MIT | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured |
| [PANNs CNN14](#panns-cnn14) | General audio tagging (AudioSet) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 80.8M · 327 MB | music F1 (frame-level) 91.3 (MIREX2015 + OpenBMAT + Seyerlehner (mean)) | MIT / CC-BY-4.0 | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured |
| [EfficientAT mn04 / mn05](#efficientat-mn04) | General audio tagging (AudioSet) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 0.98M | AudioSet mAP 43.2 (AudioSet eval) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [EfficientAT mn10](#efficientat-mn10) | General audio tagging (AudioSet) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 4.88M | AudioSet mAP 47.1 (AudioSet eval) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Essentia models (voice/instrumental and others)](#essentia-models) | Speech / music segmentation | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | AGPL-3.0 / CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Opus encoder speech/music classifier](#opus-speech-music) | Speech / music segmentation | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | BSD-3-Clause | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [PANNs MobileNetV1 / V2](#panns-mobilenet) | General audio tagging (AudioSet) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 4.8M · 23.6 MB | AudioSet mAP 38.9 (AudioSet eval) | MIT / CC-BY-4.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [pyannote segmentation-3.0](#pyannote-segmentation-3) | Voice activity detection | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 1.5M · 5.9 MB | speech F1 89.7 (InaGVAD test (French TV and radio)) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [sherpa-onnx Zipformer audio tagging](#sherpa-zipformer-audio-tagging) | General audio tagging (AudioSet) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 111 MB | — | Apache-2.0 / not stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [TVSM CRNN (speech and music activity)](#tvsm-crnn) | Speech / music segmentation | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 0.83M · 3.3 MB | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [inaVAMOS](#inavamos) | Speech / music segmentation | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 80 MB | music F1 (frame-level) 92.9 (MIREX2015 + OpenBMAT + Seyerlehner (mean)) | Pantagruel Research-only License <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [PretrainedSED frame_mn06 / frame_mn10](#pretrainedsed-mn06) | General audio tagging (AudioSet) | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 1.62M · 5.5 MB | Qur'an recitation + adhan chunks passed (not called music) 71 of 97 (73.2%) (EveryAyah Al-Fatiha (3 reciters) + 1 adhan, Naqi gate settings) | MIT | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [AST (Audio Spectrogram Transformer)](#ast) | General audio tagging (AudioSet) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 87M · 51.4 MB | AudioSet mAP 45.9 (weight-averaged checkpoint) (AudioSet eval) | BSD-3-Clause | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [BEATs](#beats) | General audio tagging (AudioSet) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 90M | AudioSet mAP 50.6 (ensemble) (AudioSet eval (AS-2M, no external data)) | MIT / not stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [CED-Base](#ced-base) | General audio tagging (AudioSet) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 86M · 86.9 MB | AudioSet mAP 50.0 (AudioSet eval (AS-2M training)) | GPL-3.0 / Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Dasheng (base)](#dasheng-base) | General audio tagging (AudioSet) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 86M · 342 MB | — | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [EfficientAT mn40 (and mn20 / mn30)](#efficientat-mn40) | General audio tagging (AudioSet) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 68.4M | AudioSet mAP 48.7 (mn40_as_ext) (AudioSet eval) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [HTS-AT](#hts-at) | General audio tagging (AudioSet) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 31M | AudioSet mAP 47.1 (ensemble 48.7) (AudioSet eval) | MIT / not stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [LAION CLAP](#laion-clap) | Audio-text embeddings (zero-shot) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 34.3 MB | ESC-50 zero-shot accuracy about 90% (ESC-50) | CC0-1.0 / Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [MS-CLAP (Microsoft CLAP)](#ms-clap) | Audio-text embeddings (zero-shot) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 690 MB | — | MIT / MS-PL <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [MTUCI MusicDetection (WavLM)](#mtuci-music-detection) | Speech / music segmentation | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 380 MB | EER 2.5–3% (authors' test set) | CC-BY-NC-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [PaSST](#passt) | General audio tagging (AudioSet) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | AudioSet mAP 47.6 (passt_s_swa_p16_128_ap476) (AudioSet eval) | Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Whisper-AT](#whisper-at) | General audio tagging (AudioSet) | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | AudioSet mAP 42.1 (large-v1); tiny 36.5 (AudioSet eval) | BSD-2-Clause | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |

<sub>Generated from `data/models/` by `scripts/build.py`. <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"> <img src="../../site/icons/compass.svg" width="16" height="16" alt="Browser built-in" title="Browser built-in"> <img src="../../site/icons/windows.svg" width="16" height="16" alt="Windows" title="Windows"> built into Apple / Android / the browser / Windows. <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> Practical · <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> Works with caveats · <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> Not practical · <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> Unknown. Licence: <img src="../../site/icons/file-text.svg" width="16" height="16" alt="Custom terms" title="Custom terms"> Custom terms · <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> Copyleft · <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> Non-commercial · <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> Unclear · <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> Proprietary.</sub>
<!-- END GENERATED: table -->

Numbers come from each model's paper, model card or from our sibling projects, on different datasets and devices,
so compare within a row's source, not across rows. Our own like-for-like benchmark is planned: see
[the test queue](../../docs/test-queue.md).

## How to choose

**By device**

- <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> **Phone: [YAMNet](#yamnet) or [CED-Tiny](#ced-tiny).** YAMNet is the only model here that has shipped in a
  sibling app: Naqi runs it before separation on Android, Apple and Windows, at about 3.6 ms per window on a
  Galaxy S23. MediaPipe's Audio Classifier wraps the same model for Android, iOS and the web. Change its class list
  before you use it (next section). CED-Tiny is a candidate: a 6.7 MB ONNX file with mAP 48.1 against YAMNet's 30.6,
  and an int8 build in sherpa-onnx. Its training code is GPL, but the weights and ONNX are Apache-2.0, so ship the
  ONNX with your own inference code. If you can export a PyTorch model yourself,
  [EfficientAT mn04/mn05](#efficientat-mn04) (MIT, about 1M parameters) is the other strong small option. On iPhone
  and Mac, [SoundAnalysis](#apple-soundanalysis) costs no download and has no Chant label, but nobody has measured it
  on recitation.
- <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> **Browser: YAMNet or CED-Tiny.** YAMNet through `@mediapipe/tasks-audio`; CED-Tiny through ONNX Runtime Web.
  To try text prompts in the browser, LAION CLAP's quantised audio encoder is 34 MB. A small CNN trained for exactly
  this job (quiet beds, short cues, real Arabic podcasts and sermons) is in progress in Musicless:
  [ieasybooks/musicless#64](https://github.com/ieasybooks/musicless/pull/64).
- <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> **Desktop CPU: [EfficientAT mn10](#efficientat-mn10) as the gate, [PANNs CNN14](#panns-cnn14) as the judge.**
  mn10 has mAP 47.1 at 4.9M parameters (candidate). CNN14 is too big for a live gate, but both Naqi and Musicless use
  it offline as the reference that decides what counts as music, and its `DecisionLevelMax` variant gives frame
  timestamps. To find long music-only stretches to mute, [inaSpeechSegmenter](#ina-speech-segmenter) runs on whole
  files from the command line. [TVSM](#tvsm-crnn) gives speech and music activity separately and makes a good
  independent judge.
- <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> **GPU / Apple silicon: [CED-Base](#ced-base).** mAP 50.0 with an Apache-2.0 ONNX download. BEATs, PaSST and AST
  are similar in accuracy; BEATs and Dasheng are good backbones if you train your own head.
- <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> **Server: CED-Base, or [Whisper-AT](#whisper-at) if you transcribe anyway.** Whisper-AT adds music tags to a
  Whisper transcript for under 1% extra compute. [inaVAMOS](#inavamos) has the best published music-detection
  scores here, but its licence is research-only.

**Live or offline**

- **Window size sets the delay.** YAMNet looks at 0.96 s, CED and AST at up to 10 s, Naqi decides per 2.6 s chunk,
  and Musicless per 11.9 s window. In live playback you either delay the audio by one window plus inference time, or
  accept hearing the first part of every cue before the mute or separator takes over.
- **Short windows catch short cues; long windows are steadier.** For live use, run a small tagger on 1 s windows with
  a 0.5 s hop and a hold of one or two windows. Offline, a frame-level model ([PretrainedSED](#pretrainedsed-mn06)
  every 40 ms, inaVAMOS every 20 ms, TVSM every 0.19 s) gives sharper boundaries, and you can smooth decisions over
  the whole file.
- **Speed is rarely the problem.** Every phone-tier model here runs in a few milliseconds per window. The separator
  that follows costs 100–1,000 times more.

**Recitation, adhan and nasheed**

AudioSet taggers put Chant, Mantra, Singing, Choir, A capella and Middle Eastern music under or next to Music.
Naqi measured what that does: with its class list (the Music block plus classes 24–32: Singing, Choir, Chant,
Mantra, Humming…) and a 0.15 threshold, YAMNet passed **0 of 97** chunks of Qur'an recitation (Alafasy, Husary,
Minshawy) and adhan. The top class was Chant on 19 of 22 files
([Naqi gate test](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/gate-t0.md)). What helps,
from cheapest to most work:

1. **Change the class list.** Dropping Chant and Mantra let 37% of recitation through at no cost, with identical
   results on an English vlog. It does not fix the adhan, which also scores Music 0.45. Better still, decide on
   *instrument* classes (Musical instrument, Percussion, Guitar, Piano, Drum…) and treat Singing, Chant and Speech as
   voice. A vocal separator keeps voices anyway, so the gate only needs to find instruments.
2. **Use a model with better labels.** PretrainedSED `frame_mn06`, trained on frame-level AudioSet labels, let 73%
   of the same recitation through.
3. **Set thresholds on your own content.** Naqi moved its threshold from 0.15 to 0.10 after two chunks with music
   scored 0.11–0.13; the loudest non-music input it measured scored 0.024. Most recitation scored far above both (Chant 0.8–0.99 on many ayat), so
   a threshold alone cannot separate recitation from music.
4. **Try text prompts.** With [LAION CLAP](#laion-clap), compare "Qur'an recitation" and "a cappella singing"
   against "singing with musical instruments" and "speech with background music". Untested; measure before relying
   on it.
5. **Fine-tune.** Train a small head (a linear probe is often enough) on embeddings from CED, EfficientAT or BEATs,
   with recitation (EveryAyah), adhan, a cappella nasheed, nasheed with daff, songs and speech. No public model
   separates tarteel from singing today.

Nasheed with a daff is a separate decision: every detector here will call a daff "music" (it is a percussion
instrument). Some users accept it and some do not, so make it a setting, not a hidden threshold.

**How mistakes cost you.** If a gate wrongly sends recitation to the separator, the recitation is processed and
slightly degraded but still there. If a *mute* rule calls recitation or the adhan music, it is silenced. Never mute on
an AudioSet "Music" score alone: require a VAD to say there is no speech and the score to come from instrument
classes.

## Known limits

- **Quiet beds under speech and short cues are the hard case.** In Naqi, two vlog chunks holding about a second of
  music scored only 0.11–0.13 on YAMNet, under the 0.15 threshold, so they went unseparated until the threshold was
  lowered to 0.10. A quiet bed 20 dB under speech scored 0.000–0.018, which no threshold catches
  ([music-modes](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/music-modes.md)).
  Musicless tested YAMNet and hand-made DSP rules, and both missed quiet beds and short cues
  ([musicless#61](https://github.com/ieasybooks/musicless/pull/61)). Much of the music in real broadcasts plays
  under speech or effects, which is where clip-level taggers are weakest.
- **VAD is not music detection.** Silero, WebRTC VAD, TEN VAD and pyannote answer "is someone speaking?". Music can
  play at the same time, and instruments or singing can make a VAD report speech. Use a VAD only as a veto before
  muting.
- **Speech/music segmenters disagree on what "both" means.** inaSpeechSegmenter labels speech over music as speech
  (its music F1 on OpenBMAT is 45.4), which is why Musicless rejected it. inaVAMOS and TVSM report speech and music
  separately.
- **Singing is music to every detector here, and voice to every vocal separator.** A song with instruments goes to
  the separator, which removes the instruments and keeps the singing. If you also want singing gone, that is a
  different model (see [music removal](../01-music-removal/README.md)).
- **The numbers are not comparable.** AudioSet mAP measures tagging 527 sound classes, not finding music under
  speech. The only shared music-detection table here (MIREX2015, OpenBMAT, Seyerlehner) comes from the inaVAMOS
  authors, whose model was trained on the training splits of those same datasets.
- **The sibling-project tests are small.** Naqi's gate test used one 4.5-minute English vlog, 21 ayat from three
  reciters and one adhan, and one phone (Galaxy S23). No test anywhere covers Arabic lectures with music beds,
  nasheeds, or children's content.
- **Licences.** All AudioSet models are trained on YouTube clips. inaVAMOS is research-only, Essentia's models and the
  MTUCI detector are non-commercial, CED's training code is GPL, and BEATs and HTS-AT weights have no stated licence.
  See each model's details below.

## Models in detail

<!-- BEGIN GENERATED: details -->
<a id="yamnet"></a>

### YAMNet

General audio tagging (AudioSet) · Google (Plakal, Ellis) · 2019 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped

A small AudioSet tagger with the widest runtime support: Naqi ships it as the music gate in front of separation on Android, Apple and Windows. Choose it for a phone or browser gate, but change its class list first so it stops treating recitation as music.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 3.7M · 4.1 MB (MediaPipe TFLite 4.1 MB; Naqi's trimmed fp32 ONNX (scores only) is 16.1 MB; community fp16 ONNX 7.5 MB. Qualcomm AI Hub and STMicro publish device-optimised builds.) |
| Input | 16 kHz mono, 0.96 s windows (0.48 s hop); 521 AudioSet classes |
| Formats | tensorflow, tflite, mediapipe, onnx, tfjs |
| Licence | Apache-2.0 — Trained on AudioSet (YouTube clips). MediaPipe wrapper is Apache-2.0 too. |
| Links | [code](https://github.com/tensorflow/models/tree/master/research/audioset/yamnet) · [tflite](https://huggingface.co/litert-community/MediaPipe-AudioClassifier-YAMNet) · [onnx](https://huggingface.co/audiojs/yamnet) · [docs](https://developers.google.com/edge/mediapipe/solutions/audio/audio_classifier) |

**Reported results**

- music F1 (frame-level) 90.3 (MIREX2015 + OpenBMAT + Seyerlehner (mean)) — Music class with a tuned threshold; table published by the inaVAMOS authors · [source](https://github.com/ina-foss/inaVAMOS)
- Qur'an recitation + adhan chunks passed (not called music) 0 of 97 (0%) (EveryAyah Al-Fatiha (3 reciters) + 1 adhan, Naqi gate settings) — Top class Chant on 19 of 22 files; without Chant/Mantra 36 of 97 (37.1%) pass · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/gate-t0.md)
- music recall 0.978 (4.5 min English vlog, PANNs judge (Naqi)) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/gate-t0.md)
- AudioSet mAP 30.6 (AudioSet eval) · [source](https://github.com/tensorflow/models/tree/master/research/audioset/yamnet)

**Speed**

- Galaxy S23, ONNX Runtime XNNPACK 4 threads: 3.6 ms per 0.975 s window (sustained p50) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/baseline-2026-10.md)
- M3 Mac, ONNX Runtime XNNPACK 4 threads: 1.5 ms per window (Core ML 1.1 ms, but 0.7–1.0 s compile) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/apple-port/spec-inference-apple.md)
- Pixel 6, CPU (MediaPipe): 12.3 ms per window · [source](https://developers.google.com/edge/mediapipe/solutions/audio/audio_classifier)

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/core/src/main/kotlin/com/haithamassoli/naqi/audio/MusicGate.kt) (Shipped), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/naqi/Audio/MusicGate.swift) (Shipped), [Naqi (Windows)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/windows/scripts/stage-models.sh) (Shipped), [Musicless](https://github.com/ieasybooks/musicless/pull/61) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Scores Qur'an recitation and the adhan as music: with Naqi's class list (Music block plus Singing/Choir/Chant/Mantra) no recitation chunk passed. Dropping Chant and Mantra lets 37% through but not the adhan (Music 0.45). Misses quiet beds under speech: in Naqi a bed 20 dB under speech scored 0.000–0.018, and two chunks with music (0.11–0.13) slipped under the old 0.15 threshold, so it was lowered to 0.10. Musicless rejected it for missing quiet beds and short cues. Lowest mAP of the modern taggers.

<a id="apple-soundanalysis"></a>

### Apple SoundAnalysis built-in classifier

General audio tagging (AudioSet) · Apple · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Apple's on-device sound classifier, free on every iPhone and Mac. Choose it for an iOS or macOS gate with no model download; it has no Chant label, so test how it scores recitation.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (Built into the OS (SNClassifierIdentifierVersion1).) |
| Built in | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> Apple (iOS, iPadOS, macOS) — In the OS; iOS 15+, macOS 12+ |
| Input | any sample rate; configurable window duration |
| Formats | api |
| Licence | Apple SDK terms <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — Part of iOS 15+ / macOS 12+; nothing to download or redistribute. |
| Links | [docs](https://developer.apple.com/documentation/soundanalysis) |

**Reported results**

- labels 303, incl. music, singing, choir_singing, humming, speech; no chant label · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/model-benchmark-plan.md)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Apple platforms only (a Mac counts for desktop). No published accuracy figures. Naqi listed it as a candidate but never measured it in the app.

<a id="ced-tiny"></a>

### CED-Tiny

General audio tagging (AudioSet) · Dinkel et al. (Xiaomi) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A 5.5M-parameter transformer tagger with the best mAP in its size class and a ready ONNX file. Choose it as the phone or browser gate if you want more accuracy than YAMNet without exporting anything yourself.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 5.5M · 6.7 MB (Official fp32 ONNX on Hugging Face; sherpa-onnx ships an int8 build with Android, iOS and desktop examples.) |
| Input | 16 kHz mono, 64 mel bands, variable length (no padding to 10 s needed) |
| Formats | pytorch, onnx, safetensors |
| Licence | GPL-3.0 / Apache-2.0 — Training code is GPL-3.0; the Hugging Face weights and ONNX file are Apache-2.0, so running the ONNX with your own inference code avoids the GPL. Trained on AudioSet (YouTube clips). |
| Links | [code](https://github.com/RicherMans/CED) · [weights](https://huggingface.co/mispeech/ced-tiny) · [paper](https://arxiv.org/abs/2308.11957) · [onnx](https://github.com/k2-fsa/sherpa-onnx/releases/tag/audio-tagging-models) |

**Reported results**

- AudioSet mAP 48.1 (AudioSet eval (AS-2M training)) · [source](https://huggingface.co/mispeech/ced-tiny)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Not yet measured on a phone or on recitation. It outputs the same AudioSet classes as YAMNet, so the Chant/Singing class-list issue applies.

<a id="silero-vad"></a>

### Silero VAD

Voice activity detection · Silero · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The standard small open VAD, with a well-used browser package. Choose it to answer 'is someone speaking?', for example to stop a mute rule from muting speech; it does not detect music.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 2.2 MB (v6 ONNX 2.2 MB (a 16 kHz-only ONNX is 1.25 MB); JIT 2.2 MB.) |
| Input | 8 or 16 kHz mono, 32 ms chunks (512 samples at 16 kHz) |
| Formats | pytorch, onnx |
| Licence | MIT |
| Links | [code](https://github.com/snakers4/silero-vad) · [web](https://github.com/ricky0123/vad) |

**Reported results**

- speech F1 95.0 (InaGVAD test (French TV and radio)) · [source](https://github.com/ina-foss/inaVAMOS)

**Speed**

- 1 CPU thread: under 1 ms per 30+ ms chunk · [source](https://github.com/snakers4/silero-vad)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Not a music detector. Instruments and singing can raise its speech probability, so 'no speech' does not mean 'no music', and 'speech' does not mean 'no music'.

<a id="ten-vad"></a>

### TEN VAD

Voice activity detection · TEN framework (Agora) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A very small, low-latency VAD with Android, iOS and WASM builds. Choose it only if Silero's latency is not low enough and the licence conditions suit you.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 0.3 MB (WASM library 277 KB; native libraries up to about 731 KB.) |
| Input | 16 kHz mono, 10 or 16 ms frames |
| Formats | cpp, wasm |
| Licence | Apache-2.0 with Agora conditions <img src="../../site/icons/file-text.svg" width="16" height="16" alt="Custom terms" title="Custom terms"> — Apache-2.0 plus extra terms: you may not deploy it in a way that competes with Agora's offerings. Read the LICENSE before shipping. |
| Links | [code](https://github.com/TEN-framework/ten-vad) |

**Speed**

- Intel Xeon, CPU: RTF 0.0086 (Silero 0.0127 on the same machine) · [source](https://github.com/TEN-framework/ten-vad)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: VAD only, not music detection. Naqi excluded it over the non-compete terms.

<a id="webrtc-vad"></a>

### WebRTC VAD

Voice activity detection · Google (WebRTC project) · 2011 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The classic signal-model VAD from WebRTC, basically free to run. Use it only as a cheap baseline; Silero and TEN VAD are more accurate.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — (A small GMM in C, no model file.) |
| Input | 8–48 kHz mono, 10/20/30 ms frames |
| Formats | cpp |
| Licence | BSD-3-Clause — py-webrtcvad wrapper is MIT. |
| Links | [code](https://webrtc.googlesource.com/src) · [docs](https://github.com/wiseman/py-webrtcvad) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Not a music detector, and it tends to call music speech.

<a id="ced-mini"></a>

### CED-Mini / CED-Small

General audio tagging (AudioSet) · Dinkel et al. (Xiaomi) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The middle CED sizes. Choose Mini for a browser or desktop gate when Tiny misses too much; Small is close to Base at a quarter of its size.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 9.6M · 10.9 MB (CED-Mini ONNX 10.9 MB. CED-Small: 22M params, ONNX 22.8 MB, mAP 49.6.) |
| Input | 16 kHz mono, 64 mel bands, variable length |
| Formats | pytorch, onnx, safetensors |
| Licence | GPL-3.0 / Apache-2.0 — Weights and ONNX are Apache-2.0, so running the ONNX with your own inference code avoids the GPL; only the training code is GPL-3.0. |
| Links | [code](https://github.com/RicherMans/CED) · [weights](https://huggingface.co/mispeech/ced-mini) · [paper](https://arxiv.org/abs/2308.11957) · [onnx](https://github.com/k2-fsa/sherpa-onnx/releases/tag/audio-tagging-models) |

**Reported results**

- AudioSet mAP 49.0 (AudioSet eval (AS-2M training)) · [source](https://huggingface.co/mispeech/ced-mini)

<a id="chrome-prompt-api-audio"></a>

### Chrome Prompt API with audio input (Gemini Nano)

Audio-text embeddings (zero-shot) · Google · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Chrome's built-in Gemini Nano also takes audio, and the Chrome Platform Status entry lists classifying sound events as a use case. You can ask 'does this clip contain music or singing?' about a short chunk, zero-shot, from a page or extension.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (Nothing to ship; Chrome downloads Gemini Nano once.) |
| Built in | <img src="../../site/icons/compass.svg" width="16" height="16" alt="Browser built-in" title="Browser built-in"> Browser built-in — In the browser; Desktop Chrome 148+ with a GPU of more than 4 GB VRAM (audio input needs a GPU); 22 GB free disk |
| Input | Text plus audio (AudioBuffer, ArrayBufferView, Blob) |
| Formats | api |
| Licence | Browser API (W3C WebML CG draft) / Proprietary (Gemini Nano, not downloadable) <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — The model is downloaded by Chrome on first use and shared across sites. |
| Links | [docs](https://developer.chrome.com/docs/ai/prompt-api) · [demo](https://chrome.dev/web-ai-demos/mediarecorder-audio-prompt) · [web](https://chromestatus.com/feature/5134603979063296) · [code](https://github.com/webmachinelearning/prompt-api) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: A general LLM, not an audio tagger: no frame-level timestamps or scores, and no published music-detection accuracy. Audio input requires a GPU (no CPU fallback), desktop Chrome only. Slow per call compared with a dedicated tagger such as YAMNet, so it is better as a second opinion on chunks a cheap detector already flagged.

<a id="ina-speech-segmenter"></a>

### inaSpeechSegmenter

Speech / music segmentation · Doukhan et al. (INA, France) · 2018 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured

The most turnkey open speech/music/noise segmenter, with a command-line tool for whole files. Choose it offline to find long music-only stretches you can simply mute, not to find music under speech.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 3.2 MB ('smn' engine (speech / music / noise). Gender models are a separate download.) |
| Input | 16 kHz mono via ffmpeg; any media file |
| Formats | tensorflow, keras |
| Licence | MIT — Models ship inside the MIT package; trained on French TV and radio. |
| Links | [code](https://github.com/ina-foss/inaSpeechSegmenter) |

**Reported results**

- music F1 (frame-level) 67.8 (MIREX2015 + OpenBMAT + Seyerlehner (mean)) — OpenBMAT 45.4: speech over music is labelled speech · [source](https://github.com/ina-foss/inaVAMOS)
- speech F1 94.3 (InaGVAD test (French TV and radio)) · [source](https://github.com/ina-foss/inaVAMOS)
- MIREX 2018 speech detection 1st place · [source](https://github.com/ina-foss/inaSpeechSegmenter)

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/video-performance-plan-v2.md) (Measured), [Musicless](https://github.com/ieasybooks/musicless/pull/61) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: By design, speech over music is labelled speech and singing is labelled music. Musicless rejected it for that reason, and Naqi used it only to measure how much of a video is music. TensorFlow only, no mobile build.

<a id="panns-cnn14"></a>

### PANNs CNN14

General audio tagging (AudioSet) · Kong et al. (University of Surrey, ByteDance) · 2020 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured

A large, accurate CNN tagger that both Naqi and Musicless use offline as the reference 'is this music?' judge. Choose it on a desktop to label data or check another gate; the DecisionLevelMax variant gives frame timestamps.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 80.8M · 327 MB (Cnn14 fp32 checkpoint. Variants: Cnn14_16k (mAP 43.8, 16 kHz input), Cnn14_DecisionLevelMax (frame-level output every 10 ms, mAP 38.5), Wavegram-Logmel-Cnn14 (43.9), ResNet38 (43.4).) |
| Input | 32 kHz mono (16 kHz variant available), clip-level or 10 ms frames |
| Formats | pytorch |
| Licence | MIT / CC-BY-4.0 — Weights on Zenodo under CC BY 4.0; trained on AudioSet (YouTube clips). |
| Links | [code](https://github.com/qiuqiangkong/audioset_tagging_cnn) · [weights](https://zenodo.org/records/3987831) · [paper](https://arxiv.org/abs/1912.10211) |

**Reported results**

- music F1 (frame-level) 91.3 (MIREX2015 + OpenBMAT + Seyerlehner (mean)) — Music class with a tuned threshold; table published by the inaVAMOS authors · [source](https://github.com/ina-foss/inaVAMOS)
- AudioSet mAP 43.1 (AudioSet eval) · [source](https://github.com/qiuqiangkong/audioset_tagging_cnn)

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/gate-t0.md) (Measured), [Musicless](https://github.com/ieasybooks/musicless/pull/64) (Measured)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Too big for a phone or browser gate (327 MB). Musicless keeps it as an offline judge, not as the gate, because a clip-level tagger is not trusted on quiet beds and short cues under speech. Like every AudioSet tagger, expect recitation and a cappella nasheed to score as Chant or Singing.

<a id="efficientat-mn04"></a>

### EfficientAT mn04 / mn05

General audio tagging (AudioSet) · Schmid, Koutini, Widmer (JKU Linz) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The smallest useful AudioSet taggers (about 1M parameters) with far higher mAP than YAMNet at a sixth of its compute. Choose one as a phone or browser gate if you can export it yourself.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 0.98M (mn04: 0.98M params, 0.11 GMACs. mn05: 1.43M, 0.16 GMACs, mAP 44.3. Dynamic dymn04: 1.97M, 0.12 GMACs, mAP 45.0.) |
| Input | 32 kHz mono, 128 mel bands, 10 ms hop |
| Formats | pytorch |
| Licence | MIT — Weights are release assets of the MIT repo; trained on AudioSet (YouTube clips) with knowledge distillation from transformer ensembles. |
| Links | [code](https://github.com/fschmid56/EfficientAT) · [paper](https://arxiv.org/abs/2211.04772) |

**Reported results**

- AudioSet mAP 43.2 (AudioSet eval) · [source](https://github.com/fschmid56/EfficientAT)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No official ONNX or TFLite; the 32 kHz mel front-end has to be reimplemented on device. Same AudioSet label problem as YAMNet for recitation and nasheed (untested).

<a id="efficientat-mn10"></a>

### EfficientAT mn10

General audio tagging (AudioSet) · Schmid, Koutini, Widmer (JKU Linz) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A MobileNetV3 tagger with near-transformer accuracy (mAP 47.1) at 4.9M parameters. Choose it as the desktop gate, or on a phone where you can afford a bit more than mn04.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 4.88M (0.54 GMACs. Cheaper variants with a longer hop or fewer mels exist (e.g. hop 20 ms: 0.27 GMACs, mAP 45.6). Dynamic dymn10: 10.6M, 0.58 GMACs, mAP 47.7.) |
| Input | 32 kHz mono, 128 mel bands, 10 ms hop |
| Formats | pytorch |
| Licence | MIT — Trained on AudioSet (YouTube clips). |
| Links | [code](https://github.com/fschmid56/EfficientAT) · [paper](https://arxiv.org/abs/2211.04772) |

**Reported results**

- AudioSet mAP 47.1 (AudioSet eval) · [source](https://github.com/fschmid56/EfficientAT)

**Speed**

- M3 Mac, host CPU (frame-level mn10 from PretrainedSED): 12.4 ms per 2.6 s chunk — planning figure · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/model-benchmark-plan.md)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: PyTorch only; export and the mel front-end are on you. Clip-level output, so for timestamps run it on short overlapping windows or use the frame-level PretrainedSED version.

<a id="essentia-models"></a>

### Essentia models (voice/instrumental and others)

Speech / music segmentation · Music Technology Group, Universitat Pompeu Fabra · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A large zoo of music classifiers from MTG; the voice_instrumental head answers 'are there vocals?' rather than 'is there music?'. Choose it for research, not for a released app, because of the licence.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — (Many small TensorFlow graphs: classifier heads (voice_instrumental, voice gender, danceability…) on top of embeddings such as Discogs-EffNet, MusiCNN, VGGish, YAMNet, MAEST.) |
| Input | 16 kHz mono (most heads) |
| Formats | tensorflow, tfjs, onnx |
| Licence | AGPL-3.0 / CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — MTG model weights are CC BY-NC-SA 4.0; Essentia and essentia.js are AGPL-3.0. |
| Links | [docs](https://essentia.upf.edu/models.html) · [code](https://github.com/MTG/essentia) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Trained mostly on music collections, so its behaviour on speech, lectures and recitation is unknown. Non-commercial and share-alike.

<a id="opus-speech-music"></a>

### Opus encoder speech/music classifier

Speech / music segmentation · Xiph.Org (Valin et al.) · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The Opus encoder already computes a per-frame music probability to choose its coding mode. Use it as a near-free baseline to compare real gates against.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — (A tiny neural network inside the Opus encoder.) |
| Input | 48 kHz PCM fed to the Opus encoder; one value per frame |
| Formats | cpp |
| Licence | BSD-3-Clause — Part of libopus. The opus_sm tool that exposes the probability has no stated licence. |
| Links | [code](https://github.com/xiph/opus) · [demo](https://people.xiph.org/~xiphmont/demo/opus/demo3.shtml) · [docs](https://github.com/jzombi/opus_sm) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Built to pick a codec mode, not to find music under speech; no published accuracy. You need to patch or wrap the encoder (as opus_sm does) to read the value.

<a id="panns-mobilenet"></a>

### PANNs MobileNetV1 / V2

General audio tagging (AudioSet) · Kong et al. (University of Surrey, ByteDance) · 2020 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Small PANNs models from the same family as CNN14. Superseded: EfficientAT and CED reach higher mAP at the same or smaller size, so choose these only if you already use the PANNs code.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 4.8M · 23.6 MB (MobileNetV1 (4.8M, 3.6 G multiply-adds); MobileNetV2 is 4.1M, 20.8 MB, mAP 38.3. Cnn10 (25 MB, mAP 38.0) is a similar-size plain CNN.) |
| Input | 32 kHz mono, clip-level |
| Formats | pytorch |
| Licence | MIT / CC-BY-4.0 — Trained on AudioSet (YouTube clips). |
| Links | [code](https://github.com/qiuqiangkong/audioset_tagging_cnn) · [weights](https://zenodo.org/records/3987831) · [paper](https://arxiv.org/abs/1912.10211) |

**Reported results**

- AudioSet mAP 38.9 (AudioSet eval) · [source](https://github.com/qiuqiangkong/audioset_tagging_cnn)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: PyTorch only; you have to export ONNX or TFLite and port the 32 kHz mel front-end yourself.

<a id="pyannote-segmentation-3"></a>

### pyannote segmentation-3.0

Voice activity detection · pyannote (Bredin et al.) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A speaker-segmentation model that also gives speech activity and overlapped speech. Choose it as a second 'no speech here' check before muting a stretch, if you already use pyannote.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 1.5M · 5.9 MB |
| Input | 16 kHz mono, 10 s windows |
| Formats | pytorch, onnx |
| Licence | MIT — Hugging Face download is gated behind accepting the conditions. |
| Links | [weights](https://huggingface.co/pyannote/segmentation-3.0) · [code](https://github.com/pyannote/pyannote-audio) · [onnx](https://github.com/k2-fsa/sherpa-onnx/releases/tag/speaker-segmentation-models) |

**Reported results**

- speech F1 89.7 (InaGVAD test (French TV and radio)) · [source](https://github.com/ina-foss/inaVAMOS)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Not a music detector. Lower precision than Silero on broadcast audio in INA's table.

<a id="sherpa-zipformer-audio-tagging"></a>

### sherpa-onnx Zipformer audio tagging

General audio tagging (AudioSet) · k2-fsa (Next-gen Kaldi) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A Zipformer AudioSet tagger packaged for sherpa-onnx, with Android and WearOS demos. Worth a look only if your app already uses sherpa-onnx for speech; otherwise CED-Tiny from the same release page is smaller.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 111 MB (zipformer-small archive 111 MB (includes fp32 and int8); full zipformer archive 301 MB.) |
| Input | 16 kHz mono |
| Formats | onnx |
| Licence | Apache-2.0 / not stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — sherpa-onnx is Apache-2.0; the release assets carry no separate licence. Trained on AudioSet. |
| Links | [code](https://github.com/k2-fsa/sherpa-onnx) · [weights](https://github.com/k2-fsa/sherpa-onnx/releases/tag/audio-tagging-models) · [docs](https://k2-fsa.github.io/sherpa/onnx/audio-tagging/index.html) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: No published mAP or weights licence.

<a id="tvsm-crnn"></a>

### TVSM CRNN (speech and music activity)

Speech / music segmentation · Hung et al. (Georgia Tech, Netflix) · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A small CRNN trained on real TV mixes that outputs speech and music activity separately, so music under dialogue is a first-class label. Choose it as an independent offline judge, or to find music-only stretches to mute.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 0.83M · 3.3 MB (Inference .pt 3.3 MB; Lightning checkpoints 10.6 MB (cue-sheet and pseudo-label variants).) |
| Input | mel spectrogram; speech and music activity every ~0.19 s |
| Formats | pytorch |
| Licence | Apache-2.0 — Checkpoints are in the Apache-2.0 repo (git-lfs); trained on the TVSM dataset (1,600 h of TV audio, Apache-2.0). |
| Links | [code](https://github.com/biboamy/TVSM-dataset) · [paper](https://asmp-eurasipjournals.springeropen.com/articles/10.1186/s13636-022-00253-8) |

**Speed**

- M3 Mac, CPU: about 100 ms per 2.6 s chunk — planning figure · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/model-benchmark-plan.md)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: PyTorch Lightning code from a research repo; no mobile export. Trained on English-language TV; recitation and nasheed untested.

<a id="inavamos"></a>

### inaVAMOS

Speech / music segmentation · Pelloin, Bekkali, Dehak, Doukhan (INA, France) · 2026 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

INA's 2026 successor to inaSpeechSegmenter: separate speech and music detectors every 20 ms, so it outputs speech, music and speech+music. The best published music-detection numbers here; choose it for offline research and labelling only.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 80 MB (About 80 MB for both detectors (shared music2vec CNN plus first transformer layer, with small MLP heads).) |
| Input | 16 kHz mono; decisions every 20 ms, 30 s windows |
| Formats | pytorch, safetensors |
| Licence | Pantagruel Research-only License <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — Research and non-commercial use only; the licence also covers models distilled from its outputs. Music model trained on the train splits of MIREX2015, OpenBMAT and Seyerlehner. |
| Links | [code](https://github.com/ina-foss/inaVAMOS) · [weights](https://huggingface.co/ina-foss/ssl-music-detection-music2vec) · [paper](https://lrec.elra.info/lrec2026-main-802) |

**Reported results**

- music F1 (frame-level) 92.9 (MIREX2015 + OpenBMAT + Seyerlehner (mean)) — OpenBMAT 89.9; its own test splits, scored by its authors · [source](https://github.com/ina-foss/inaVAMOS)
- speech F1 97.1 (InaGVAD test (French TV and radio)) · [source](https://github.com/ina-foss/inaVAMOS)

**Speed**

- RTX 3080 Laptop GPU: 257× real time (speech + music) · [source](https://github.com/ina-foss/inaVAMOS)
- laptop CPU (Core i9-11950H): about 30× real time · [source](https://github.com/ina-foss/inaVAMOS)

**Used in**: [Musicless](https://github.com/ieasybooks/musicless/pull/61) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Research-only licence, which is why Musicless rejected it; it also restricts models trained on its outputs. The music detector fires on singing like the others; recitation is untested. Trained and scored on French and Western broadcast data.

<a id="pretrainedsed-mn06"></a>

### PretrainedSED frame_mn06 / frame_mn10

General audio tagging (AudioSet) · Schmid et al. (JKU Linz) · 2024 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

A tiny frame-level sound-event model trained on strong AudioSet labels, so it reports music under dialogue every 40 ms. In Naqi's test it let 73% of recitation through where YAMNet let none; choose it if recitation must not be touched.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 1.62M · 5.5 MB (frame_mn06: 1.6M params; Naqi's ONNX export (CNN and head on a mel input) is 5.5 MB. frame_mn10: 3.8M. The same repo has frame-level BEATs, ATST-F and fPaSST checkpoints for offline use.) |
| Input | 16 kHz mono mel spectrogram; 447 AudioSet-Strong classes every 40 ms |
| Formats | pytorch, onnx |
| Licence | MIT — Checkpoints are release assets of the MIT repo, no separate weights licence. Trained on AudioSet Strong (YouTube clips). |
| Links | [code](https://github.com/fschmid56/PretrainedSED) · [paper](https://arxiv.org/abs/2409.09546) |

**Reported results**

- Qur'an recitation + adhan chunks passed (not called music) 71 of 97 (73.2%) (EveryAyah Al-Fatiha (3 reciters) + 1 adhan, Naqi gate settings) — YAMNet passes 0 of 97 on the same set · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/gate-t0.md)
- music recall 0.978 (4.5 min English vlog, PANNs judge (Naqi)) — but 66 of 116 chunks sent to separation vs 60 for YAMNet · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/gate-t0.md)

**Speed**

- Mac host, ONNX Runtime CPU (idle): 8.8 ms per 2.6 s chunk (YAMNet 15.3 ms on the same host) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/fast-lane-results.md)

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/gate-t0.md) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Naqi did not adopt it: at matched recall it sent 10% more audio to separation on an English vlog (its threshold was fitted on that same clip). The waveform-input ONNX export fails on STFT, so the mel front-end must run outside the model. Still lets 27% of recitation be treated as music.

<a id="ast"></a>

### AST (Audio Spectrogram Transformer)

General audio tagging (AudioSet) · Gong, Chung, Glass (MIT) · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The best-known transformer tagger, with a one-line transformers.js pipeline. Choose it for an accurate browser check on WebGPU or as an offline judge; it is too slow for a live gate.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 87M · 51.4 MB (transformers.js ONNX: q4f16 51.4 MB, uint8 90 MB, fp16 174 MB, fp32 347 MB. Params from the ViT-Base design (unverified).) |
| Input | 16 kHz mono, 10.24 s clips, 128 mel bands |
| Formats | pytorch, safetensors, onnx, transformers-js |
| Licence | BSD-3-Clause — Trained on AudioSet (YouTube clips); initialised from ImageNet ViT weights. |
| Links | [code](https://github.com/YuanGongND/ast) · [weights](https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593) · [onnx](https://huggingface.co/Xenova/ast-finetuned-audioset-10-10-0.4593) · [paper](https://arxiv.org/abs/2104.01778) |

**Reported results**

- AudioSet mAP 45.9 (weight-averaged checkpoint) (AudioSet eval) · [source](https://github.com/YuanGongND/ast)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Fixed 10 s input with 1,212 patches, so it is several times heavier than CED at similar accuracy.

<a id="beats"></a>

### BEATs

General audio tagging (AudioSet) · Chen et al. (Microsoft) · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A strong self-supervised audio encoder, often used as a feature extractor for fine-tuning. Choose it on a GPU when you want to train your own recitation-vs-music head on top of good general audio features.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 90M (ViT-Base size (approximate). Pre-trained and AudioSet fine-tuned checkpoints for iter1–iter3+.) |
| Input | 16 kHz mono, 128 mel bands |
| Formats | pytorch |
| Licence | MIT / not stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — The unilm repo is MIT; checkpoints are OneDrive downloads with no separate licence. Trained on AudioSet. |
| Links | [code](https://github.com/microsoft/unilm/tree/master/beats) · [paper](https://arxiv.org/abs/2212.09058) |

**Reported results**

- AudioSet mAP 50.6 (ensemble) (AudioSet eval (AS-2M, no external data)) · [source](https://arxiv.org/abs/2212.09058)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Weights have no stated licence. Heavy for CPU. A frame-level BEATs checkpoint trained on strong labels is in PretrainedSED.

<a id="ced-base"></a>

### CED-Base

General audio tagging (AudioSet) · Dinkel et al. (Xiaomi) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The most accurate single tagger here with a permissive ONNX download. Choose it for offline labelling and as the reference judge on a GPU or server, or for fine-tuning a recitation-aware head.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 86M · 86.9 MB (Official fp32 ONNX.) |
| Input | 16 kHz mono, 64 mel bands, variable length |
| Formats | pytorch, onnx, safetensors |
| Licence | GPL-3.0 / Apache-2.0 — Weights and ONNX are Apache-2.0, so running the ONNX with your own inference code avoids the GPL; only the training code is GPL-3.0. |
| Links | [code](https://github.com/RicherMans/CED) · [weights](https://huggingface.co/mispeech/ced-base) · [paper](https://arxiv.org/abs/2308.11957) · [demo](https://huggingface.co/spaces/mispeech/ced-base) |

**Reported results**

- AudioSet mAP 50.0 (AudioSet eval (AS-2M training)) · [source](https://huggingface.co/mispeech/ced-base)

<a id="dasheng-base"></a>

### Dasheng (base)

General audio tagging (AudioSet) · Dinkel et al. (Xiaomi) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A large self-supervised encoder that covers speech, music and environmental sound in one representation. Choose it as a backbone for a custom speech/music/recitation classifier on a GPU or server.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 86M · 342 MB (base safetensors (params from the ViT-Base design, unverified). Larger sizes go up to 1.2B.) |
| Input | 16 kHz mono |
| Formats | pytorch, safetensors |
| Licence | Apache-2.0 — Self-supervised on 272k hours of mixed audio. |
| Links | [code](https://github.com/RicherMans/Dasheng) · [weights](https://huggingface.co/mispeech/dasheng-base) · [paper](https://arxiv.org/abs/2406.06992) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Released as an encoder; you need to train or find a classification head.

<a id="efficientat-mn40"></a>

### EfficientAT mn40 (and mn20 / mn30)

General audio tagging (AudioSet) · Schmid, Koutini, Widmer (JKU Linz) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The wide EfficientAT models, for offline labelling where accuracy matters more than size. Choose dymn20 or mn40 as a cheap teacher or judge on a GPU.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 68.4M (mn40: 68.4M, 8.0 GMACs. mn20: 17.9M, 2.1 GMACs, mAP 47.8. mn30: 39.1M, mAP 48.2. dymn20: 40.0M, 2.2 GMACs, mAP 49.1. A 9-model ensemble reaches 49.8.) |
| Input | 32 kHz mono, 128 mel bands |
| Formats | pytorch |
| Licence | MIT — Trained on AudioSet (YouTube clips). |
| Links | [code](https://github.com/fschmid56/EfficientAT) · [paper](https://arxiv.org/abs/2211.04772) |

**Reported results**

- AudioSet mAP 48.7 (mn40_as_ext) (AudioSet eval) · [source](https://github.com/fschmid56/EfficientAT)

<a id="hts-at"></a>

### HTS-AT

General audio tagging (AudioSet) · Chen et al. (UC San Diego, ByteDance) · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A Swin-style audio transformer whose token-semantic layer gives frame-level event positions. It is also the audio encoder inside LAION CLAP; choose it directly only if you need its localisation.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 31M |
| Input | 32 kHz mono, 10 s clips |
| Formats | pytorch |
| Licence | MIT / not stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — Repo is MIT; checkpoints are a Google Drive download with no separate licence. Trained on AudioSet. |
| Links | [code](https://github.com/RetroCirce/HTS-Audio-Transformer) · [paper](https://arxiv.org/abs/2202.00874) |

**Reported results**

- AudioSet mAP 47.1 (ensemble 48.7) (AudioSet eval) · [source](https://arxiv.org/abs/2202.00874)

<a id="laion-clap"></a>

### LAION CLAP

Audio-text embeddings (zero-shot) · LAION (Wu, Chen et al.) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Scores audio against text prompts, so you can ask 'Qur'an recitation', 'a cappella singing', 'singing with instruments' or 'speech with background music' without training. Choose it to test whether prompts separate recitation and nasheed from music before you train anything.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 34.3 MB (transformers.js quantised audio encoder 34 MB (fp16 60 MB); text prompts can be embedded once ahead of time. Full PyTorch model 615 MB; larger_clap_music_and_speech 776 MB.) |
| Input | 48 kHz mono, 10 s |
| Formats | pytorch, onnx, transformers-js |
| Licence | CC0-1.0 / Apache-2.0 — Trained on LAION-Audio-630K and AudioSet-derived captions. |
| Links | [code](https://github.com/LAION-AI/CLAP) · [weights](https://huggingface.co/laion/clap-htsat-unfused) · [onnx](https://huggingface.co/Xenova/clap-htsat-unfused) · [paper](https://arxiv.org/abs/2211.06687) |

**Reported results**

- ESC-50 zero-shot accuracy about 90% (ESC-50) · [source](https://github.com/LAION-AI/CLAP)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Untested on recitation; zero-shot scores are sensitive to prompt wording and need a threshold set on your own data. Heavier than a tagger for the same window.

<a id="ms-clap"></a>

### MS-CLAP (Microsoft CLAP)

Audio-text embeddings (zero-shot) · Elizalde et al. (Microsoft) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Microsoft's audio-text model, an alternative to LAION CLAP for zero-shot prompts. Choose it only to cross-check LAION CLAP offline.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 690 MB (2023 weights 690 MB; 2022 weights 2.3 GB.) |
| Formats | pytorch |
| Licence | MIT / MS-PL <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — Weights under the Microsoft Public License (weak copyleft). The GitHub repo is archived. |
| Links | [code](https://github.com/microsoft/CLAP) · [weights](https://huggingface.co/microsoft/msclap) · [paper](https://arxiv.org/abs/2309.05767) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Weights are MS-PL and the repo is archived; Naqi excluded it for the licence.

<a id="mtuci-music-detection"></a>

### MTUCI MusicDetection (WavLM)

Speech / music segmentation · lab260 / MTUCI (Borodin et al.) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A binary 'does this clip contain music?' classifier built to clean speech datasets, which is close to the question a music gate asks. Choose it offline on a GPU for whole-clip screening.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 380 MB (safetensors and ONNX, both about 380 MB; WavLM Base+ backbone.) |
| Input | 16 kHz mono clip; one 'contains music' probability per file |
| Formats | pytorch, safetensors, onnx |
| Licence | CC-BY-NC-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — Fine-tuned from microsoft/wavlm-base-plus on Russian speech-dataset material. |
| Links | [weights](https://huggingface.co/lab260/MusicDetection) · [code](https://github.com/lab260ru/balalaika) · [paper](https://arxiv.org/abs/2507.13563) |

**Reported results**

- EER 2.5–3% (authors' test set) · [source](https://huggingface.co/lab260/MusicDetection)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Clip-level only, no timestamps. Non-commercial. Large for what it does. Trained on Russian material; recitation untested.

<a id="passt"></a>

### PaSST

General audio tagging (AudioSet) · Koutini, Schlüter, Eghbal-zadeh, Widmer (JKU Linz) · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

An audio transformer trained with patchout, and the teacher behind EfficientAT. Choose it as an offline judge or teacher; for anything on device, its distilled EfficientAT students are the better pick.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — (ViT-Base size; several stride variants.) |
| Input | 32 kHz mono, 10 s clips, 128 mel bands |
| Formats | pytorch |
| Licence | Apache-2.0 — Weights are release assets of the Apache-2.0 repo; trained on AudioSet, initialised from ImageNet DeiT. |
| Links | [code](https://github.com/kkoutini/PaSST) · [paper](https://arxiv.org/abs/2110.05069) |

**Reported results**

- AudioSet mAP 47.6 (passt_s_swa_p16_128_ap476) (AudioSet eval) · [source](https://github.com/kkoutini/PaSST)

<a id="whisper-at"></a>

### Whisper-AT

General audio tagging (AudioSet) · Gong et al. (MIT) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Whisper with an audio-tagging head, so one pass gives both the transcript and music tags. Choose it on a server when you already transcribe lectures or khutbahs for subtitles.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — (Adds a 3.8M (tiny) to 40M (large) tagging head on top of a frozen Whisper model.) |
| Input | 16 kHz mono; tags every 10 s by default (any multiple of 0.4 s) |
| Formats | pytorch |
| Licence | BSD-2-Clause — Sits on OpenAI Whisper (MIT). Tagging head trained on AudioSet. |
| Links | [code](https://github.com/YuanGongND/whisper-at) · [paper](https://arxiv.org/abs/2307.03183) |

**Reported results**

- AudioSet mAP 42.1 (large-v1); tiny 36.5 (AudioSet eval) · [source](https://github.com/YuanGongND/whisper-at)

**Speed**

- any (relative): under 1% extra over Whisper transcription · [source](https://arxiv.org/abs/2307.03183)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Lower mAP than dedicated taggers, and the tag window is coarse. Only worth it if Whisper runs anyway.
<!-- END GENERATED: details -->
