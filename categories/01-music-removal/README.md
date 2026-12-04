<p align="center"><b>English</b> · <a href="README.ar.md">العربية</a></p>

# <img src="../../site/icons/music.svg" width="28" height="28" alt="Music removal" title="Music removal"> Music removal

> Keep speech (and vocals), drop the instruments.

[← All categories](../../README.md) · [How to choose](../../docs/choosing.md) · [Device tiers](../../docs/device-tiers.md)

## What it is for

Many Muslims avoid listening to musical instruments but still want to watch lectures, documentaries, news,
cartoons, vlogs and podcasts that come with a soundtrack. Music removal takes that soundtrack apart and keeps the
human voice while dropping the instruments, so the video stays watchable without the music.

A good result has three parts:

- **Speech stays natural and complete.** No missing words, no muffled or "underwater" voice, no clicks at chunk
  seams.
- **Instruments go below hearing,** including the quiet music bed *under* speech. That bed is where most models
  leak, because the voice opens the model's mask.
- **Qur'an recitation and the adhan pass through untouched.** A separator treats them as voice, which is what we
  want. The risk comes from tools around it (see below).

**Speech vs singing.** Every model under "vocal separation" keeps *all* human voice, and that includes singing.
Nasheeds and a-cappella pieces survive, and so do the sung lyrics of ordinary songs, which come out as an
a-cappella song. This is deliberate in our sibling project Naqi: its rule is "remove instruments, keep speech,
singing, chanting and recitation". If you also want songs gone, you need a **dialogue separator** (Bandit v2 and the
other "dialogue / music / effects" models below). These models try to put talking in one stem and all music,
including singing, in another. They are the closer fit for that goal, but they are much less tested, especially on
Arabic.

## Where it sits in a pipeline

```text
video ─► decode audio (44.1 kHz stereo) ─► split into chunks
            │
            ├─► music detector (optional gate, per chunk) ── no music ─► keep the original audio
            │                                              └─ music ──► separator ─► keep the vocals
            │                                                                        (or dialogue) stem
            └──────────────────────────────────────────────────────────────────────────┐
                                           crossfade chunks ◄─ match loudness ◄──────────┘
                                                   │
                                                   ▼
                                     re-mux with the untouched video
```

- **Before:** decoding, and often a **music detection gate** (see [Music detection](../02-music-detection/README.md)).
  The gate runs a cheap tagger such as YAMNet on each chunk and only sends chunks with music to the separator.
  In Naqi it skipped about half the chunks of a vlog and roughly halved the job time on a Galaxy S23. It also
  keeps speech-only parts bit-exact, because they never pass through the separator.
- **The separator** works on fixed chunks: 2.6 s in Naqi's phone build of htdemucs, 11.9 s windows for Spleeter in
  Musicless. Chunks overlap or crossfade so the seams do not click. Choose which stems to keep:
  - **Vocals only.** This is what every sibling project ships. It loses sound effects and ambience.
  - **Vocals + other.** This keeps effects, but htdemucs's `other` stem also holds guitars, pianos, strings and
    synths, so most of the music stays audible. That leakage is why nobody ships it.
  - **Dialogue stem.** Dialogue separators keep effects in their own stem and are the only clean way to keep both
    speech and effects.
- **After:** loudness matching, crossfades, then re-muxing with the original video stream.

**Offline vs live.** *Offline* means cleaning a file before you watch it. Naqi and Mubah work this way, and a
model may take minutes. *Live* means cleaning while the video plays. Musicless does this in the browser with
Spleeter, and Sitr streams htdemucs from a Mac helper with the first audio after about 3 s. Every strong separator is
chunk-based and looks ahead, so "live" really means running ahead of playback with a few seconds of buffer. Truly
low-latency streaming separators (HS-TasNet, Band-SCNet) exist only as research, with no usable weights and far lower
quality. Real-time speech enhancers (DeepFilterNet, RNNoise, GTCRN, Apple Voice Isolation) treat music as noise and
were rejected for music removal.

## Quick picks

Our current recommendation for each device. "Candidate" picks are educated guesses until we benchmark them.

<!-- BEGIN GENERATED: picks -->
| Device | Recommended |
|---|---|
| <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> Phone | [HT-Demucs v4](#htdemucs), [Spleeter 2-stem (also 4- and 5-stem)](#spleeter-2stems) |
| <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> Browser | [Spleeter 2-stem (also 4- and 5-stem)](#spleeter-2stems) |
| <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> Desktop CPU | [HT-Demucs v4](#htdemucs) |
| <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> GPU / Apple silicon | [HT-Demucs v4](#htdemucs), [Mel-Band RoFormer (Kim vocals)](#mel-band-roformer-kim) |
| <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> Server GPU | [Bandit v2 (DnR v3, multilingual)](#bandit-v2), [Mel-Band RoFormer (Kim vocals)](#mel-band-roformer-kim) |
<!-- END GENERATED: picks -->

## By the lightest device each model runs well on

<!-- BEGIN GENERATED: by-tier -->
- <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> **Phone**: [Spleeter 2-stem (also 4- and 5-stem)](#spleeter-2stems), [Apple AUAudioMix (system audio unit)](#apple-auaudiomix) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)">, [DeepFilterNet 2 / 3](#deepfilternet), [RNNoise](#rnnoise), [Apple AUSoundIsolation (Voice Isolation)](#apple-ausoundisolation) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)">, [GTCRN](#gtcrn)
- <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> **Browser**: [Musicless website model (band-split GRU)](#musicless-website-model)
- <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> **Desktop CPU**: [HT-Demucs v4](#htdemucs), [SCNet (small / base)](#scnet), [UVR MDX-Net 3_9662 (and 9482, 1_9703, 2_9682)](#uvr-mdx-net-3-9662), [HT-Demucs v4 six-stem (htdemucs_6s)](#htdemucs-6s), [Open-Unmix umxhq / umx](#open-unmix-umxhq), [Open-Unmix umxl](#open-unmix-umxl), [UVR MDX-Net Inst HQ 1-5 (and Inst Main)](#uvr-mdx-net-inst-hq), [UVR MDX-Net Kim Vocal 2 (and Kim Vocal 1)](#uvr-mdx-net-kim-vocal-2), [UVR MDX-Net Voc_FT](#uvr-mdx-net-voc-ft)
- <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> **GPU / Apple silicon**: [BS-RoFormer viperx 1297 (and 1296)](#bs-roformer-viperx-1297), [DTTNet (vocals)](#dttnet), [Mel-Band RoFormer (Kim vocals)](#mel-band-roformer-kim), [Apollo (audio restoration, not a separator)](#apollo), [AudioSep (Separate Anything You Describe)](#audiosep), [Band-Split RNN (BSRNN)](#bsrnn), [BandIt (DnR v2)](#bandit), [BandIt Plus (DnR, ZFTurbo MSST)](#bandit-plus-dnr), [Bandit v2 (DnR v3, multilingual)](#bandit-v2), [Banquet (query-bandit)](#banquet), [becruily Mel-Band / BS-RoFormer models (vocals, deux, karaoke, 124-band duality)](#mel-roformer-becruily), [BS-RoFormer anvuew (ft1)](#bs-roformer-anvuew), [Facebook Denoiser (dns48 / dns64 / master64)](#facebook-denoiser), [Gabox Mel-Band RoFormer models (Vocals FV1-FV7, Inst v1-v10, small_inst)](#mel-roformer-gabox), [Kim Mel-Band RoFormer fine-tunes by unwa (FT, Big Beta, InstVoc Duality, BS HyperACE…)](#mel-roformer-unwa), [MDX23C-8KFFT-InstVoc HQ](#mdx23c), [Mini-BS-RoFormer V2 (46.8M)](#mini-bs-roformer-v2), [MRX (Cocktail Fork)](#mrx-cocktail-fork), [SCNet large / XL / XL IHF](#scnet-xl), [Demucs MDX models (mdx, mdx_extra, mdx_q, mdx_extra_q)](#demucs-mdx-extra), [HT-Demucs v4 fine-tuned (htdemucs_ft)](#htdemucs-ft), [Hybrid Demucs v3 (hdemucs_mmi)](#hdemucs-mmi)
- <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> **Server GPU**: [MVSEP DnR v3 models (SCNet Large, Mel-Band, ensemble)](#mvsep-dnr-v3), [MVSEP hosted separation (ensembles, BS-RoFormer 124-band, SubRoformer…)](#mvsep-hosted), [SAM Audio (small / base / large)](#sam-audio)
- <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> **Unknown (no released weights or no reports yet)**: [Band-SCNet (streaming)](#band-scnet), [HS-TasNet (real-time, low latency)](#hs-tasnet)
<!-- END GENERATED: by-tier -->

## Comparison

<!-- BEGIN GENERATED: table -->
| Model | Type | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> | <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> | <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> | <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> | <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> | Size | Headline result | Licence | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| [Spleeter 2-stem (also 4- and 5-stem)](#spleeter-2stems) | Vocal / instrumental separation | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 19.6M · 39 MB | speech SI-SDR vs htdemucs -4.85 dB (SIR -4.06 dB) (Naqi, 8 speech-over-music mixes at -5 to +10 dB (speech SI-SDR)) | MIT / MIT (released with the MIT repo) | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped |
| [Apple AUAudioMix (system audio unit)](#apple-auaudiomix) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> | Dialogue / music / effects separation | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | — | proprietary OS API / proprietary, built into the OS <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [DeepFilterNet 2 / 3](#deepfilternet) | Speech enhancement / denoising | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | MIT OR Apache-2.0 | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [RNNoise](#rnnoise) | Speech enhancement / denoising | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | PESQ 2.29 (VCTK-DEMAND (as reported in the GTCRN comparison)) | BSD-3-Clause | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Apple AUSoundIsolation (Voice Isolation)](#apple-ausoundisolation) <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> | Speech enhancement / denoising | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | 0 MB | SI-SDR on English / recitation / singing mixes 8.28 / 5.60 / 6.51 dB (htdemucs 15.00 / 14.03 / 14.01 dB) (Naqi Apple reference controls (speech SI-SDR)) | proprietary OS API / proprietary, built into the OS <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [GTCRN](#gtcrn) | Speech enhancement / denoising | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 0.048M · 0.54 MB | speech SI-SDR, music 0 dB under speech 5.96 dB mean (htdemucs 8.87 dB) (Naqi, 96 speech-over-music mixes (speech SI-SDR)) | MIT | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [Musicless website model (band-split GRU)](#musicless-website-model) | Vocal / instrumental separation | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 12.0M · 49.6 MB | music removed alone / under loud / under quiet speech 57 / 16.5 / 11.2 dB (Spleeter 40 / 12.7 / 6.2 dB) (Musicless, English and Arabic voice-over and a recitation over 4 music tracks) | MIT (website) / not stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped |
| [HT-Demucs v4](#htdemucs) | Vocal / instrumental separation | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 42M · 88 MB | vocals SDR 8.18 dB (instrumental 14.49 dB) (MVSEP Multisong (uSDR, private 100-song set)) | MIT / research only (maintainer statement) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped |
| [SCNet (small / base)](#scnet) | Vocal / instrumental separation | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 10.1M · 42 MB | vocals SDR 10.25 dB (instrumental 16.56 dB) (MVSEP Multisong (uSDR, private 100-song set)) | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured |
| [UVR MDX-Net 3_9662 (and 9482, 1_9703, 2_9682)](#uvr-mdx-net-3-9662) | Vocal / instrumental separation | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 7.4M · 30 MB | speech SI-SDR vs htdemucs +1.80 dB (SIR +2.46 dB) (Naqi, 8 speech-over-music mixes at -5 to +10 dB (speech SI-SDR)) | MIT (UVR GUI) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured |
| [HT-Demucs v4 six-stem (htdemucs_6s)](#htdemucs-6s) | Vocal / instrumental separation | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 53 MB | vocals SDR 8.17 dB (instrumental 14.48 dB) (MVSEP Multisong (uSDR, private 100-song set)) | MIT / research only (maintainer statement) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Open-Unmix umxhq / umx](#open-unmix-umxhq) | Vocal / instrumental separation | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | vocals SDR (median of frames, median of tracks) 6.25 dB (umx 6.32 dB) (MUSDB18 test (README)) | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Open-Unmix umxl](#open-unmix-umxl) | Vocal / instrumental separation | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | vocals SDR (median of frames, median of tracks) 7.21 dB (MUSDB18 test (README)) | MIT / CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [UVR MDX-Net Inst HQ 1-5 (and Inst Main)](#uvr-mdx-net-inst-hq) | Vocal / instrumental separation | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 33 MB | vocals SDR (as the residual) 9.71 dB for Inst HQ 4 (instrumental 16.01 dB) (MVSEP Multisong (uSDR, private 100-song set)) | MIT (UVR GUI) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [UVR MDX-Net Kim Vocal 2 (and Kim Vocal 1)](#uvr-mdx-net-kim-vocal-2) | Vocal / instrumental separation | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 67 MB | vocals SDR 9.60 dB (Kim Vocal 1 9.48 dB) (MVSEP Multisong (uSDR, private 100-song set)) | MIT (UVR GUI) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [UVR MDX-Net Voc_FT](#uvr-mdx-net-voc-ft) | Vocal / instrumental separation | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 33 MB | vocals SDR 9.64 dB (instrumental 15.95 dB) (MVSEP Multisong (uSDR, private 100-song set)) | MIT (UVR GUI) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [BS-RoFormer viperx 1297 (and 1296)](#bs-roformer-viperx-1297) | Vocal / instrumental separation | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 639 MB | vocals SDR 10.87 dB (instrumental 17.17 dB) (MVSEP Multisong (uSDR, private 100-song set)) | MIT (lucidrains BS-RoFormer, ZFTurbo MSST) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured |
| [DTTNet (vocals)](#dttnet) | Vocal / instrumental separation | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 5.0M · 20 MB | vocals cSDR 10.12 dB (MUSDB18-HQ test (cSDR, paper)) | Apache-2.0 / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured |
| [Mel-Band RoFormer (Kim vocals)](#mel-band-roformer-kim) | Vocal / instrumental separation | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 913 MB | vocals SDR 11.01 dB (instrumental 17.32 dB) (MVSEP Multisong (uSDR, private 100-song set)) | MIT (lucidrains / ZFTurbo implementations) / MIT (Hugging Face model card) | <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured |
| [Apollo (audio restoration, not a separator)](#apollo) | Speech enhancement / denoising | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 63.5 MB | — | CC-BY-SA-4.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [AudioSep (Separate Anything You Describe)](#audiosep) | Text- or query-based separation | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | SDRi 10.51 dB (MUSIC); 7.74 dB (AudioSet) (AudioSep paper benchmarks) | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Band-Split RNN (BSRNN)](#bsrnn) | Vocal / instrumental separation | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | vocals SDR 10.01 dB (MUSDB18-HQ test (paper)) | AGPL-3.0 (replication) / AGPL-3.0 (replication repo) <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [BandIt (DnR v2)](#bandit) | Dialogue / music / effects separation | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 25.7M · 310 MB | — | Apache-2.0 / CC-BY-NC-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [BandIt Plus (DnR, ZFTurbo MSST)](#bandit-plus-dnr) | Dialogue / music / effects separation | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | speech / music / effects SDR 15.64 / 9.18 / 9.69 dB (DnR v2 test (MSST pretrained list; not comparable with DnR v3)) | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Bandit v2 (DnR v3, multilingual)](#bandit-v2) | Dialogue / music / effects separation | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 447 MB | dialogue / music / effects SNR (median) 15.8 / 10.3 / 10.0 dB (multi model) (DnR v3 test, multi variant (paper, Table IV)) | Apache-2.0 / CC-BY-SA-4.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Banquet (query-bandit)](#banquet) | Text- or query-based separation | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 552 MB | — | MIT / CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [becruily Mel-Band / BS-RoFormer models (vocals, deux, karaoke, 124-band duality)](#mel-roformer-becruily) | Vocal / instrumental separation | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | vocals SDR 12.25 dB (BS-RoFormer 124-band duality; instrumental 18.47 dB); MelBand deux 11.35 dB (MVSEP Multisong (uSDR, private 100-song set)) | MIT (ZFTurbo MSST) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [BS-RoFormer anvuew (ft1)](#bs-roformer-anvuew) | Vocal / instrumental separation | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 51M · 205 MB | — | MIT (ZFTurbo MSST) / GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Facebook Denoiser (dns48 / dns64 / master64)](#facebook-denoiser) | Speech enhancement / denoising | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | CC-BY-NC-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Gabox Mel-Band RoFormer models (Vocals FV1-FV7, Inst v1-v10, small_inst)](#mel-roformer-gabox) | Vocal / instrumental separation | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 203 MB | instrumental SDR 16.63 dB, vocals 10.32 dB (Inst v7) (MVSEP Multisong (uSDR, private 100-song set)) | MIT (ZFTurbo MSST) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Kim Mel-Band RoFormer fine-tunes by unwa (FT, Big Beta, InstVoc Duality, BS HyperACE…)](#mel-roformer-unwa) | Vocal / instrumental separation | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 913 MB | vocals SDR 11.39 dB (BS HyperACE v2); Big Beta 5e 10.59 dB (MVSEP Multisong (uSDR, private 100-song set)) | MIT (ZFTurbo MSST) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [MDX23C-8KFFT-InstVoc HQ](#mdx23c) | Vocal / instrumental separation | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 448 MB | vocals SDR 10.36 dB (instrumental 16.66 dB) for 8K FFT v2 (MVSEP Multisong (uSDR, private 100-song set)) | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Mini-BS-RoFormer V2 (46.8M)](#mini-bs-roformer-v2) | Vocal / instrumental separation | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 46.8M · 94 MB | vocals SDR 10.86 dB (mean of 4 stems 10.03 dB) (MUSDB18-HQ validation (model card)) | CC-BY-NC-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [MRX (Cocktail Fork)](#mrx-cocktail-fork) | Dialogue / music / effects separation | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | speech / music / effects SI-SDR 12.5 / 4.2 / 5.7 dB (DnR test (paper)) | MIT | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [SCNet large / XL / XL IHF](#scnet-xl) | Vocal / instrumental separation | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 41.2M | vocals SDR 11.11 dB (XL IHF); XL 10.96 dB (MVSEP Multisong (uSDR, private 100-song set)) | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Demucs MDX models (mdx, mdx_extra, mdx_q, mdx_extra_q)](#demucs-mdx-extra) | Vocal / instrumental separation | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | — | MIT / research only (maintainer statement) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [HT-Demucs v4 fine-tuned (htdemucs_ft)](#htdemucs-ft) | Vocal / instrumental separation | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 168M · 324 MB | vocals SDR 8.33 dB (instrumental 14.63 dB) (MVSEP Multisong (uSDR, private 100-song set)) | MIT / research only (maintainer statement) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [Hybrid Demucs v3 (hdemucs_mmi)](#hdemucs-mmi) | Vocal / instrumental separation | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 160 MB | SDR vs htdemucs -0.45 dB (published comparison, as cited by Naqi) | MIT / research only (maintainer statement) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> | <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected |
| [MVSEP DnR v3 models (SCNet Large, Mel-Band, ensemble)](#mvsep-dnr-v3) | Dialogue / music / effects separation | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | speech / music / effects SDR 12.81 / 10.15 / 11.67 dB (ensemble); SCNet Large speech 12.59 dB (DnR v3 test (MVSEP leaderboard)) | proprietary service / not released <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [MVSEP hosted separation (ensembles, BS-RoFormer 124-band, SubRoformer…)](#mvsep-hosted) | Vocal / instrumental separation | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | — | vocals SDR 12.48 dB (instrumental 18.79 dB), MVSep Ensemble 2026.11.20; single BS-RoFormer 124-band model 12.33 dB (MVSEP Multisong (uSDR, private 100-song set)) | proprietary service / mostly not released <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [SAM Audio (small / base / large)](#sam-audio) | Text- or query-based separation | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | 4860 MB | subjective score, speech / music (large) 4.03 / 4.22 (SAM Audio paper, subjective evaluation) | SAM License / SAM License (gated) <img src="../../site/icons/file-text.svg" width="16" height="16" alt="Custom terms" title="Custom terms"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [Band-SCNet (streaming)](#band-scnet) | Vocal / instrumental separation | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | — | SDR, mean of 4 stems 7.79 dB at 92 ms latency (MUSDB18-HQ test (paper)) | none found <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |
| [HS-TasNet (real-time, low latency)](#hs-tasnet) | Vocal / instrumental separation | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | — | SDR, mean of 4 stems 4.65 dB (5.55 dB with extra data) at 23 ms latency (MUSDB18-HQ test (paper)) | MIT (community implementation) / none released <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> | <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate |

<sub>Generated from `data/models/` by `scripts/build.py`. <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> <img src="../../site/icons/android.svg" width="16" height="16" alt="Android" title="Android"> <img src="../../site/icons/compass.svg" width="16" height="16" alt="Browser built-in" title="Browser built-in"> <img src="../../site/icons/windows.svg" width="16" height="16" alt="Windows" title="Windows"> built into Apple / Android / the browser / Windows. <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> Practical · <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> Works with caveats · <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> Not practical · <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> Unknown. Licence: <img src="../../site/icons/file-text.svg" width="16" height="16" alt="Custom terms" title="Custom terms"> Custom terms · <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> Copyleft · <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> Non-commercial · <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> Unclear · <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> Proprietary.</sub>
<!-- END GENERATED: table -->

Numbers come from each model's paper, model card or from our sibling projects, on different datasets and devices,
so compare within a row's source, not across rows. Our own like-for-like benchmark is planned: see
[the test queue](../../docs/test-queue.md).

## How to choose

**By device** (the generated "Quick picks" table above lists the picks):

- <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> **Phone, offline: htdemucs.** It is what Naqi ships on Android and iOS: an ONNX build with 2.6 s chunks
  and fp16 weights, about 88 MB. On a Galaxy S23 it takes about 0.6–1.1 s per second of audio and needs about
  1.2 GB of RAM, so process the file first; do not try it live.
  - **For speed, Spleeter 2-stem.** It is Naqi's "Fast" mode: 39 MB, about 23 ms per second of audio on the S23,
    and a 4.5-minute vlog in about 25 s. It costs about 5 dB of speech quality and removes less music (about 4 dB less on a loud bed in Naqi's test).
  - **Best untested-in-product candidate: UVR MDX-Net 3_9662.** It scored better than htdemucs on speech at about
    0.6× the cost on the S23, but it keeps more singing and residual music.
  - RoFormers do not fit on phones: the S23 crashed while loading a 645 MB model.
- <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> **Browser: Spleeter 2-stem** on ONNX Runtime Web (WASM, one thread). Musicless ships it on desktop Chrome,
  Firefox and Safari, on iPhone Safari and on Android Firefox, Brave and Vivaldi. It runs about 5× faster than
  playback on one laptop core. If you can require WebGPU, htdemucs has working 126 MB WebGPU builds.
- <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> **Desktop CPU: htdemucs.** Naqi's Windows app uses it, and it runs at RTF 0.17 on an M3 CPU. MDX-Net ONNX
  models (Kim Vocal 2, Voc_FT) are smaller, but in Naqi's Apple tests they left about 40 dB more instrument sound
  on an instruments-only clip.
- <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> **GPU / Apple silicon: htdemucs** is the easy default; Sitr and Mubah run it at about 5× real time on an M3.
  For the best speech, choose **Mel-Band RoFormer (Kim)**. It scored about 6 dB better speech than htdemucs in
  Naqi's mixes, and its card says MIT. It is comfortable on an NVIDIA card but slower than real time on M3 MPS.
- <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> **Server: Mel-Band RoFormer (Kim)** for vocals. **Bandit v2** is a *candidate* pick for films and TV when
  songs must go too: keep its dialogue stem, or dialogue + effects. Test it on Arabic, nasheeds and recitation
  first.

**By job:**

| Job | Start with | Why |
|---|---|---|
| Lecture, podcast or vlog with background music | htdemucs, with a music gate | It is clean on speech, and the gate saves time and leaves speech-only parts untouched |
| Watching live in a browser | Spleeter 2-stem | The only separator proven in browsers, including on phones |
| Best quality, offline, with a GPU | Mel-Band RoFormer (Kim) or BS-RoFormer viperx | The cleanest speech in Naqi's tests |
| Films or cartoons with songs | Bandit v2 (dialogue stem), or a vocal separator if you accept the songs staying | Vocal separators keep songs as a-cappella |
| Nasheeds with a daf or other instruments | any vocal separator | The voice stays and the instruments go. Vocal percussion and beatboxing count as voice and stay |

**Licences.** Demucs code is MIT, but its maintainer says the **pretrained weights are for scientific purposes
only** ([issue #327](https://github.com/facebookresearch/demucs/issues/327)). Our htdemucs picks therefore assume
non-commercial use, like this catalogue. Most community checkpoints (UVR, viperx, unwa, becruily, Gabox) state no
licence at all. Kim's Mel-Band RoFormer (MIT card), Spleeter, MRX, DeepFilterNet, GTCRN and RNNoise are the
permissive options. Many models are trained on MUSDB18, which is licensed for non-commercial research only.

## Known limits

- **Singing stays.** No vocal separator can tell singing from speech. Naqi accepts this on purpose. Dialogue
  separators are trained on data where songs are rare or have no vocals, so where they put singing is not
  predictable. "Facing the Music" (2024) is the only work we found that gives singing its own stem, and it has no
  released weights.
- **Quiet music under speech leaks the most.** Spleeter leaves about −7 dB of a bed that sits 20 dB under the voice.
  A gate that misses a quiet bed leaves it in completely: Naqi's YAMNet gate scored one such bed at 0.000–0.018,
  skipped it, and took only 6 dB off it instead of 13. No threshold catches a bed that scores this low.
- **"Vocals + other" leaks music.** Keeping effects through htdemucs's `other` stem brings back melodic instruments.
- **Gates misfire on recitation.** YAMNet labels Qur'an recitation and the adhan as "Chant" or "Music". In Naqi's
  test it sent 100% of recitation chunks to the separator. That is harmless to the audio, because the separator
  keeps recitation as voice (htdemucs changed clean recitation by −0.03 dB), but it costs time. The opposite error is
  worse: a gate or speech enhancer that treats recitation as noise. Apple's Voice Isolation cut recitation by about
  2.7 dB. See [Music detection](../02-music-detection/README.md) for gate choices.
- **Speech enhancers are not music removers.** GTCRN left 29 s of music in a 4.5-minute vlog, against 5.9 s for
  htdemucs. These models also delete sound effects.
- **Artefacts:** Spleeter cuts everything above about 11 kHz and dulls voices. MDX-Net models output a faint signal
  from pure silence. Musicless's website model sometimes wipes the voice along with a full arrangement.
- **The numbers are not on one scale.** "MUSDB18-HQ" is the paper metric (cSDR on 50 public songs; some models saw
  the test set). "MVSEP Multisong" is a private 100-song set (uSDR) that is good for ranking community checkpoints.
  "Naqi speech SI-SDR" is measured on synthetic speech-over-music mixes and tracks our goal most closely, but it
  covers few clips. Compare within one dataset only.
- **Thin device evidence.** The only phone measured is a Galaxy S23 (a flagship). Apple numbers come from an M3
  Mac, not an iPhone, and browser numbers come from desktops. Expect a mid-range phone to be slower.
- **Arabic is barely tested.** Most quality data is English. DnR v3, the multilingual dialogue dataset, has about
  4 hours of Arabic from one male speaker. Nobody has measured Arabic WER after separation.

## Models in detail

<!-- BEGIN GENERATED: details -->
<a id="spleeter-2stems"></a>

### Spleeter 2-stem (also 4- and 5-stem)

Vocal / instrumental separation · Deezer (Hennequin et al.) · 2019 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped

Deezer's U-Net separator, the lightest proven option: Musicless ships it in the browser (including Android browsers and iPhone Safari), and Naqi ships it as its 'Fast' mode and in its web app. Choose it for live playback, browsers and low-end phones, where htdemucs is too slow.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 19.6M · 39 MB (Two 9.8M-param U-Nets (vocals and accompaniment). Musicless merges them into one mask graph with fp16 storage: 39.4 MB. sherpa-onnx also ships fp32, fp16 (2 x 19 MB) and int8 builds. The 4- and 5-stem models add drums, bass and piano and give nothing extra for music removal.) |
| Input | 44.1 kHz stereo magnitude spectrogram, 11.9 s windows (n_fft 4096); only bins up to about 11 kHz |
| Formats | tensorflow, onnx, tflite, coreml |
| Licence | MIT / MIT (released with the MIT repo) — The pretrained models are release assets of the MIT-licensed deezer/spleeter repo, with no separate weights notice. Musicless and Naqi ship them under that MIT licence. The ONNX export comes from sherpa-onnx (Apache-2.0). Trained on Deezer's internal catalogue. |
| Links | [code](https://github.com/deezer/spleeter) · [paper](https://doi.org/10.21105/joss.02154) · [onnx](https://k2-fsa.github.io/sherpa/onnx/source-separation/models.html) · [web](https://github.com/ieasybooks/musicless) |

**Reported results**

- speech SI-SDR vs htdemucs -4.85 dB (SIR -4.06 dB) (Naqi, 8 speech-over-music mixes at -5 to +10 dB (speech SI-SDR)) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)
- vocal SDR, median 6.1 dB; voice wiped in 4% of clips (MUSDB18, 144 seven-second clips with voice (Musicless)) · [source](https://github.com/ieasybooks/musicless/pull/73)
- vocals SDR (4-stem model, with Wiener filter) 6.86 dB (MUSDB18 test (Spleeter paper)) · [source](https://github.com/deezer/spleeter/wiki/Separation-Performances)
- speech SDR / music left under speech, music 20 dB below 21.67 dB / -7.08 dB (medians) (Musicless, FLEURS speech over 10 held-out tracks) · [source](https://github.com/ieasybooks/musicless/pull/79)
- loud / quiet music bed left under speech -18.3 / -13.8 dB (htdemucs -22.3 / -13.4 dB) (Naqi 140 s fixture) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/music-modes.md)

**Speed**

- Galaxy S23, ORT CPU EP 6 threads, screen on: 23 ms per second of audio (about 29x cheaper than htdemucs); 0.38 GB peak · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)
- Galaxy S23, whole music-only job: 4:29 vlog in 24.4-25.1 s (htdemucs 125.5-271.9 s) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/music-modes.md)
- Apple M3, Chrome, ONNX Runtime Web WASM, 1 thread: about 0.7 s of model time per 11.9 s window; about 12-15x real time per chunk · [source](https://github.com/ieasybooks/musicless/pull/68)
- Intel i5-8500 (busy), Chrome WASM: 1.3 s per 11.9 s window · [source](https://github.com/ieasybooks/musicless/pull/52)
- Rockchip RK3588 (4x Cortex-A76), sherpa-onnx fp16: RTF 0.127 at 4 threads, 0.258 at 1 thread · [source](https://k2-fsa.github.io/sherpa/onnx/source-separation/models.html)

**Used in**: [Musicless](https://github.com/ieasybooks/musicless) (Shipped), [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Shipped), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Shipped), [Naqi (web)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Shipped)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: It loses about 5 dB of speech quality against htdemucs and removes less music (about 4 dB less on a loud bed in Naqi's test); a bed under speech leaks most, because the voice opens the mask. Voices sound a little duller, and everything above about 11 kHz is dropped. It keeps singing. Musicless rejected INT8 QDQ (slower in WASM and much worse quality), mono, other mask weights, a 256-frame window and the WebGPU EP (4.98x faster, but seek bugs). It kept int8 weight-only storage as an open option. A distilled single-U-Net student about 2x faster is research only, with no public weights.

<a id="apple-auaudiomix"></a>

### Apple AUAudioMix (system audio unit)

Dialogue / music / effects separation · Apple · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Apple's on-device 'Audio Mix' separator (the Cinematic, Studio and In-Frame styles in the Photos app), exposed as an audio unit with foreground and background stem outputs and a remix amount. A zero-download option to test on iPhone and Mac.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (Built into the OS.) |
| Built in | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> Apple (iOS, iPadOS, macOS) — In the OS; iOS 26+, macOS 26+ |
| Input | system audio unit; may need spatial-capture metadata |
| Formats | api |
| Licence | proprietary OS API / proprietary, built into the OS <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — Ships in iOS 26 and macOS 26 as kAudioUnitSubType_AUAudioMix. There is nothing to download or redistribute. |
| Links | [docs](https://developer.apple.com/documentation/audiotoolbox) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: It takes a SpatialAudioMixMetadata property and may only work on iPhone recordings that carry spatial-capture metadata. Nobody we know has tested it on ordinary videos. It is Apple-only and undocumented in quality.

<a id="deepfilternet"></a>

### DeepFilterNet 2 / 3

Speech enhancement / denoising · Schröter et al. (FAU Erlangen) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A real-time, full-band (48 kHz) speech enhancer with permissive code and weights, shipped as a Rust binary, a LADSPA plug-in and Python. Try it for live noise reduction on speech; it is not a music remover.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | 48 kHz mono, streaming |
| Formats | pytorch, onnx, cpp |
| Licence | MIT OR Apache-2.0 — The README says all code and model weights in the repo are dual-licensed MIT or Apache-2.0. Trained on speech and noise datasets, not music. |
| Links | [code](https://github.com/Rikorose/DeepFilterNet) · [paper](https://arxiv.org/abs/2305.08227) · [onnx](https://huggingface.co/kimtos-labs/denoiser-dfn3) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: It is trained to treat everything that is not speech as noise. So it also removes sound effects, its behaviour on music and singing is uncharacterised, and Naqi rejected this class of model for music removal. Community ONNX builds keep the STFT outside the graph.

<a id="rnnoise"></a>

### RNNoise

Speech enhancement / denoising · Jean-Marc Valin (Xiph.Org / Mozilla) · 2017 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A tiny C noise suppressor that runs anywhere, including WASM, and was updated with new models in 2024. Use it only against steady background noise; it is not a music remover.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | 48 kHz mono, 10 ms frames |
| Formats | cpp, wasm |
| Licence | BSD-3-Clause |
| Links | [code](https://github.com/xiph/rnnoise) · [paper](https://arxiv.org/abs/1709.08243) |

**Reported results**

- PESQ 2.29 (VCTK-DEMAND (as reported in the GTCRN comparison)) · [source](https://github.com/Xiaobin-Rong/gtcrn)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: It is weakest on music and other non-stationary sounds.

<a id="apple-ausoundisolation"></a>

### Apple AUSoundIsolation (Voice Isolation)

Speech enhancement / denoising · Apple · 2022 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

Apple's built-in Voice Isolation (the engine behind Voice Isolation in calls and in Final Cut Pro), with Voice and HighQualityVoice modes and a wet/dry mix. It is fast and needs no download, but it is a speech enhancer, not a music separator.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> |
| Size | 0 MB (Built into the OS.) |
| Built in | <img src="../../site/icons/apple.svg" width="16" height="16" alt="Apple (iOS, iPadOS, macOS)" title="Apple (iOS, iPadOS, macOS)"> Apple (iOS, iPadOS, macOS) — In the OS; iOS 16+, macOS 13+ (HighQualityVoice: iOS 18+, macOS 15+) |
| Input | system audio unit, real time |
| Formats | api |
| Licence | proprietary OS API / proprietary, built into the OS <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — Built into iOS 16+ and macOS 13+; the HighQualityVoice mode needs iOS 18 or macOS 15. |
| Links | [docs](https://developer.apple.com/documentation/audiotoolbox/kaudiounitsubtype_ausoundisolation) |

**Reported results**

- SI-SDR on English / recitation / singing mixes 8.28 / 5.60 / 6.51 dB (htdemucs 15.00 / 14.03 / 14.01 dB) (Naqi Apple reference controls (speech SI-SDR)) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)
- level change on recitation / singing about -2.7 / -2.3 dB (Naqi Apple reference controls) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)

**Speed**

- Apple M3, offline render, HighQualityVoice: RTF 0.027, about 100 MB peak memory · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)

**Used in**: [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Naqi rejected it: it damaged singing and Qur'an recitation (about 2.7 dB cut on recitation) and scored about half the SI-SDR of htdemucs. The Voice Isolation microphone mode in Control Center is a separate, live-microphone feature: apps can only read the user's choice (AVCaptureDevice.preferredMicrophoneMode), not apply it to files.

<a id="gtcrn"></a>

### GTCRN

Speech enhancement / denoising · Rong et al. · 2024 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

An ultra-light (48K-parameter) streaming speech enhancer. Naqi tried it as a 'fast music removal' mode and turned it down, so consider it only for live denoising of speech.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 0.048M · 0.54 MB (48.2K params, 33 MMACs per second of audio; 536 KB ONNX (gtcrn_simple.onnx).) |
| Input | 16 kHz mono, streaming |
| Formats | pytorch, onnx |
| Licence | MIT — Weights are in the MIT repo; sherpa-onnx (Apache-2.0) ships an ONNX build. |
| Links | [code](https://github.com/Xiaobin-Rong/gtcrn) · [onnx](https://github.com/k2-fsa/sherpa-onnx/releases/tag/speech-enhancement-models) |

**Reported results**

- speech SI-SDR, music 0 dB under speech 5.96 dB mean (htdemucs 8.87 dB) (Naqi, 96 speech-over-music mixes (speech SI-SDR)) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-t0.md)
- music left in a 4.5-minute vlog 29.25 s (htdemucs 5.85 s) (Naqi vlog, YAMNet as judge) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-t0.md)
- PESQ 2.87 (VCTK-DEMAND (paper)) · [source](https://github.com/Xiaobin-Rong/gtcrn)

**Speed**

- Mac arm64, ORT CPU: 36 ms per second of audio (0.09x htdemucs) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-t0.md)
- Intel i5-12400, streaming: RTF 0.07 · [source](https://github.com/Xiaobin-Rong/gtcrn)

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: It left 29 s of music in a 4.5-minute vlog, five times what htdemucs left, and it lowers speech quality. It runs at 16 kHz only.

<a id="musicless-website-model"></a>

### Musicless website model (band-split GRU)

Vocal / instrumental separation · ieasybooks (Musicless) · 2026 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped

The model behind the Musicless website's audio-file tool: it keeps speech, recitation and a-cappella singing with very little music left and the full frequency band. Choose it for speech-heavy files in the browser, not for songs.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 12.0M · 49.6 MB (47.3 MiB fp32 ONNX: 12 GRU layers over band-split full-band complex spectra.) |
| Input | 44.1 kHz stereo complex STFT (all 2049 bins), 11.9 s windows |
| Formats | onnx |
| Licence | MIT (website) / not stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — The website code is MIT. The weights are downloaded from files.ieasybooks.com with a pinned hash, but the repo does not document their origin, training data or licence. |
| Links | [code](https://github.com/ieasybooks/musicless/tree/main/landing) · [web](https://musicless.ieasybooks.com) · [docs](https://github.com/ieasybooks/musicless/blob/main/landing/README.md) |

**Reported results**

- music removed alone / under loud / under quiet speech 57 / 16.5 / 11.2 dB (Spleeter 40 / 12.7 / 6.2 dB) (Musicless, English and Arabic voice-over and a recitation over 4 music tracks) · [source](https://github.com/ieasybooks/musicless/pull/52)
- vocal SDR, median 0.0 dB; the voice was wiped in 65% of clips (Spleeter 4%) (MUSDB18, 144 seven-second clips with voice (Musicless)) · [source](https://github.com/ieasybooks/musicless/pull/73)

**Speed**

- Intel i5-8500 (busy), Chrome WASM, 1 thread: 4.2 s per 11.9 s window (Spleeter 1.3 s) · [source](https://github.com/ieasybooks/musicless/pull/52)
- mid-range desktop, ORT Web WASM, 1 thread: about 4 s per 11.9 s window, about 3x Spleeter's CPU time; a 10-minute file takes a few minutes · [source](https://github.com/ieasybooks/musicless/blob/main/landing/README.md)

**Used in**: [Musicless](https://github.com/ieasybooks/musicless) (Shipped)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: When a full arrangement plays under a voice, it often wipes the whole window, voice included (65% of MUSDB clips). It sometimes removes plain speech. It is about 3x slower than Spleeter. Its origin and licence are undocumented. Musicless proposes a Spleeter fallback in an open PR (#78).

<a id="htdemucs"></a>

### HT-Demucs v4

Vocal / instrumental separation · Meta AI (Rouard, Massa, Défossez) · 2022 · <img src="../../site/icons/package-check.svg" width="16" height="16" alt="Shipped" title="Shipped"> Shipped

Meta's hybrid transformer separator and the workhorse of our sibling projects: Naqi ships it on Android, iOS, Windows and its server, and Sitr and Mubah ship it on the Mac. Choose it when you want proven quality that runs offline on a phone and comfortably on any computer.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 42M · 88 MB (Naqi's ONNX export (2.6 s segment, fp16 weights, fp32 maths) is 87.9 MB. Other sizes: the PyTorch checkpoint is about 80 MB, the demucs.cpp ggml f16 file is 81 MB, the fp32 ONNX is 173 MB, and the mixed-precision WebGPU build is 126 MB.) |
| Input | 44.1 kHz stereo; trained on 7.8 s segments (Naqi ships a 2.6 s re-export to fit phone RAM) |
| Formats | pytorch, onnx, coreml, ggml, cpp |
| Licence | MIT / research only (maintainer statement) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — The repo and README say only that Demucs is MIT. They carry no separate weights notice. In issue #327 (https://github.com/facebookresearch/demucs/issues/327) the maintainer wrote that 'the model weights are not covered by the MIT license, and are provided only for scientific purposes'. Some sibling-project notices that list the weights as MIT are wrong on this point. Training data: MUSDB18-HQ, which is licensed for non-commercial research only, plus 800 undisclosed extra songs. The upstream repo was archived on 2025-01-01. |
| Links | [code](https://github.com/facebookresearch/demucs) · [paper](https://arxiv.org/abs/2211.08553) · [weights](https://huggingface.co/adefossez/HTDemucs) · [onnx](https://github.com/sevagh/demucs.onnx) · [web](https://huggingface.co/monteslu/htdemucs-web-onnx) |

**Reported results**

- vocals SDR 8.18 dB (instrumental 14.49 dB) (MVSEP Multisong (uSDR, private 100-song set)) · [source](https://mvsep.com/en/algorithms)
- SDR, mean of 4 stems 9.00 dB (MUSDB18-HQ test (cSDR, paper)) · [source](https://github.com/facebookresearch/demucs)
- speech SI-SDR, music 0 dB under speech 8.87 dB mean (Naqi, 96 speech-over-music mixes (speech SI-SDR)) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-t0.md)
- SI-SDR on English / recitation / singing mixes 15.00 / 14.03 / 14.01 dB; clean singing kept at 38.08 dB (Naqi Apple reference controls (speech SI-SDR)) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)
- instruments-only clip, output vs input level -58.98 dB (Naqi Apple reference controls) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)
- music left in a 4.5-minute vlog 5.85 s (87.75 s before separation) (Naqi vlog, YAMNet as judge) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-t0.md)

**Speed**

- Galaxy S23, ORT CPU EP 6 threads, screen on: 673 ms per second of audio (2.6 s segment); 1.21 GB peak RSS · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)
- Galaxy S23, whole music-only job, YAMNet gate on: 4:29 vlog in 125.5 s (271.9 s with no gate) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/music-modes.md)
- Apple M3, ORT CPU 4 threads: RTF 0.17 (54 s clip in 9.4 s), about 1.6 GiB peak · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/apple-baseline-2026-10-02.md)
- Apple M3, ORT Core ML EP (CPU+GPU), cached: RTF 0.07, about 2.5 GiB peak; first compile 26 s · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/apple-baseline-2026-10-02.md)
- Apple M3, PyTorch MPS: about 5.2x real time (25 s clip in 5.7 s, warm) · [source](https://github.com/haithamassoli/mubah/blob/main/docs/spikes/notes.md)
- AMD RX 7600, WebGPU in the browser (126 MB build): about 8x real time paced, 22x back to back · [source](https://huggingface.co/monteslu/htdemucs-web-onnx)

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Shipped), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Shipped), [Naqi (Windows)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Shipped), [Naqi (server)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Shipped), [Sitr (macOS)](https://github.com/haithamassoli/Sitr) (Shipped), [Mubah](https://github.com/haithamassoli/mubah) (Shipped), [Musicless](https://github.com/ieasybooks/musicless) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: It keeps singing, because singing is in the vocals stem. Keeping 'vocals + other' to save sound effects lets most melodic music through, so every sibling project keeps vocals only. The weights are research-only. On a Galaxy S23 it needs about 1.2 GB of RAM and 0.6-1.1 s of processing per second of audio, close to real time, so use it offline, not live. XNNPACK fp16 and INT8 conv quantisation corrupt its spectral branch. Musicless replaced its htdemucs backend with in-browser Spleeter because the backend needed a local Python/GPU helper.

<a id="scnet"></a>

### SCNet (small / base)

Vocal / instrumental separation · Tong et al. · 2024 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured

A 10M-parameter band-split model that matches htdemucs's 9.0 dB MUSDB score without htdemucs's 800 extra training songs, at about half its CPU cost in the paper. It is the best quality-per-compute open model, and Naqi's Apple tests called it the strongest next candidate.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 10.1M · 42 MB (The official small checkpoint is 42.4 MB (.th); the community SCNet-tran ONNX is about 42 MB.) |
| Input | 44.1 kHz stereo, 11 s segments (Naqi's ONNX uses 2.75 s) |
| Formats | pytorch, onnx |
| Licence | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — The official checkpoint is a Google Drive link in the MIT repo, with no separate weights licence. The README says it was trained on MUSDB only, which is licensed for non-commercial research. Naqi's Android test used a community 'SCNet-tran' checkpoint (model_scnet_tran_sdr_8.9272). |
| Links | [code](https://github.com/starrytong/SCNet) · [paper](https://arxiv.org/abs/2401.13276) · [onnx](https://huggingface.co/t4t2k1m/yt-precount-scnet-tran-onnx) |

**Reported results**

- vocals SDR 10.25 dB (instrumental 16.56 dB) (MVSEP Multisong (uSDR, private 100-song set)) · [source](https://mvsep.com/en/algorithms)
- vocals SDR / mean of 4 stems 9.89 / 9.00 dB (MUSDB18-HQ test (cSDR, paper, no extra data)) · [source](https://arxiv.org/abs/2401.13276)
- speech SI-SDR vs htdemucs +3.35 dB (SIR +1.55 dB) (Naqi, 8 speech-over-music mixes at -5 to +10 dB (speech SI-SDR)) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)
- SI-SDR on English / recitation mixes; instruments-only clip level 15.54 / 15.17 dB; -47.85 dB (Naqi Apple reference controls) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)

**Speed**

- Intel Xeon Platinum 8372HC, 1 thread (paper): RTF 0.669 vs 1.38 for HT Demucs (48%) · [source](https://arxiv.org/abs/2401.13276)
- Galaxy S23, ORT CPU EP 6 threads, screen on: 1,261 ms per second of audio with overlap 2 (630 ms with no overlap); 1.32 GB peak · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)
- Apple M3, PyTorch MPS: RTF 0.096 (separator only) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Measured), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Measured)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Core ML export failed (view_as_complex is not supported), so there is no iOS build yet. With overlap, its S23 cost was 1.9x htdemucs. It keeps singing. Its weights are MUSDB-only and have no licence.

<a id="uvr-mdx-net-3-9662"></a>

### UVR MDX-Net 3_9662 (and 9482, 1_9703, 2_9682)

Vocal / instrumental separation · UVR team (KUIELab MDX-Net architecture) · 2022 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured

The smallest MDX-Net vocal models (30 MB, 7.4M params): on a Galaxy S23 it is about 1.6x faster than htdemucs and scores better on speech. Choose it as the next phone model to try after htdemucs; Naqi still owes it a listening test.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 7.4M · 30 MB (29.7 MB ONNX fp32. 9482 is a 30 MB twin; its Core ML fp16 port is about 15 MB.) |
| Input | 44.1 kHz stereo spectrogram, 5.92 s windows (n_fft 6144, STFT outside the graph) |
| Formats | onnx, coreml |
| Licence | MIT (UVR GUI) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — TRvlvr/model_repo has no licence file; the UVR authors ask for credit. The training data is not disclosed. |
| Links | [code](https://github.com/Anjok07/ultimatevocalremovergui) · [weights](https://github.com/TRvlvr/model_repo/releases/tag/all_public_uvr_models) · [paper](https://arxiv.org/abs/2111.12203) · [onnx](https://k2-fsa.github.io/sherpa/onnx/source-separation/models.html) · [coreml](https://huggingface.co/gyoom/UVR-MDX-CoreML) |

**Reported results**

- speech SI-SDR vs htdemucs +1.80 dB (SIR +2.46 dB) (Naqi, 8 speech-over-music mixes at -5 to +10 dB (speech SI-SDR)) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)
- music left in a 4.5-minute vlog 32.2 s (htdemucs 5.85 s), mostly singing (Naqi vlog, YAMNet as judge) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-t0.md)
- singing kept (projection fraction, mean) 0.456 (htdemucs 0.347) (Naqi, 48 sung mixes) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-t0.md)

**Speed**

- Galaxy S23, ORT CPU EP 6 threads, screen on: 418 ms per second of audio (htdemucs 673); 0.79 GB peak RSS · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)
- Apple M3, ORT CPU, full 191 s song: 37.5 s, the same as htdemucs, with about 18% less memory · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-EnBXjdgQ9X0.md)

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Measured)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: It narrowly failed Naqi's bar: 0.59 dB worse than htdemucs when the music is quiet (+10 dB speech), and 5.5x more residual music on a real vlog, mostly singing. Mac timings did not predict the phone: there it cost 2.6x htdemucs, while on the S23 it cost 0.4-0.6x. The sibling 9482 model was rejected.

<a id="htdemucs-6s"></a>

### HT-Demucs v4 six-stem (htdemucs_6s)

Vocal / instrumental separation · Meta AI · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

htdemucs with two extra stems, guitar and piano; upstream says the piano stem does not work well. For removing music it gives nothing over htdemucs, so choose it only if you already need six stems.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 53 MB (53 MB as ggml f16 (demucs.cpp); 258 MB as fp32 ONNX.) |
| Input | 44.1 kHz stereo, 7.8 s segments |
| Formats | pytorch, onnx, ggml, cpp |
| Licence | MIT / research only (maintainer statement) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — The same terms as htdemucs (demucs issue #327). Trained on MUSDB18-HQ plus extra songs. |
| Links | [code](https://github.com/facebookresearch/demucs) · [paper](https://arxiv.org/abs/2211.08553) · [web](https://huggingface.co/kramp/htdemucs-6s-webgpu-onnx) |

**Reported results**

- vocals SDR 8.17 dB (instrumental 14.48 dB) (MVSEP Multisong (uSDR, private 100-song set)) · [source](https://mvsep.com/en/algorithms)

<a id="open-unmix-umxhq"></a>

### Open-Unmix umxhq / umx

Vocal / instrumental separation · Inria / Sony · 2019 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The MUSDB-only Open-Unmix models: the pretrained weights are a weak baseline. Choose the recipe, not the weights, if you want to train a custom live model, since upstream notes a unidirectional variant can be trained for streaming.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | 44.1 kHz stereo magnitude spectrogram |
| Formats | pytorch |
| Licence | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — No separate weights licence is stated (only umxl is marked non-commercial). Trained on MUSDB18-HQ (umxhq) or MUSDB18 (umx), which are licensed for non-commercial research. |
| Links | [code](https://github.com/sigsep/open-unmix-pytorch) · [paper](https://doi.org/10.21105/joss.01667) |

**Reported results**

- vocals SDR (median of frames, median of tracks) 6.25 dB (umx 6.32 dB) (MUSDB18 test (README)) · [source](https://github.com/sigsep/open-unmix-pytorch)

<a id="open-unmix-umxl"></a>

### Open-Unmix umxl

Vocal / instrumental separation · Inria / Sony (Stöter, Uhlich, Liutkus, Mitsufuji) · 2021 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The classic open baseline: a light BiLSTM spectrogram model that runs easily on a CPU and once ran in a WASM demixer. Choose it only as a reference point; newer models are much cleaner.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | 44.1 kHz stereo magnitude spectrogram |
| Formats | pytorch |
| Licence | MIT / CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — The README says the umxl weights are 'only licensed for non-commercial use (CC BY-NC-SA 4.0)'. Trained on a private dataset of compressed stems. |
| Links | [code](https://github.com/sigsep/open-unmix-pytorch) · [paper](https://doi.org/10.21105/joss.01667) |

**Reported results**

- vocals SDR (median of frames, median of tracks) 7.21 dB (MUSDB18 test (README)) · [source](https://github.com/sigsep/open-unmix-pytorch)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Its bidirectional LSTM cannot stream or run live. The weights are non-commercial (NC-SA), which is why Naqi dropped it.

<a id="uvr-mdx-net-inst-hq"></a>

### UVR MDX-Net Inst HQ 1-5 (and Inst Main)

Vocal / instrumental separation · UVR team · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

MDX-Net models trained to predict the instrumental, so the vocals are the mix minus that prediction; they are as small and fast as Voc_FT. Try one only if vocal-target MDX models leave too much music.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 33 MB (Inst_HQ_3 as Core ML fp16 is about 33 MB. As ONNX, HQ 1-3 are 66.8 MB, HQ 4-5 are 59 MB and Inst_Main is 53 MB.) |
| Input | 44.1 kHz stereo spectrogram (STFT outside the graph) |
| Formats | onnx, coreml |
| Licence | MIT (UVR GUI) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — TRvlvr/model_repo has no licence file. The training data is not disclosed. |
| Links | [code](https://github.com/Anjok07/ultimatevocalremovergui) · [weights](https://github.com/TRvlvr/model_repo/releases/tag/all_public_uvr_models) · [coreml](https://huggingface.co/gyoom/UVR-MDX-CoreML) |

**Reported results**

- vocals SDR (as the residual) 9.71 dB for Inst HQ 4 (instrumental 16.01 dB) (MVSEP Multisong (uSDR, private 100-song set)) · [source](https://mvsep.com/en/algorithms)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: With a residual, anything the model misses, such as reverb tails, noise and sound effects, stays with the voice.

<a id="uvr-mdx-net-kim-vocal-2"></a>

### UVR MDX-Net Kim Vocal 2 (and Kim Vocal 1)

Vocal / instrumental separation · Kimberley Jensen (UVR community) · 2023 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

A 67 MB MDX-Net vocal model that was a community favourite before RoFormers. Its speech quality is close to htdemucs at a third of the size, but it leaves far more instrument sound behind.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 67 MB (66.8 MB fp32 ONNX for Kim Vocal 2; Kim Vocal 1 is the same size.) |
| Input | 44.1 kHz stereo spectrogram, about 5.9 s windows (STFT outside the graph) |
| Formats | onnx |
| Licence | MIT (UVR GUI) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — TRvlvr/model_repo, which hosts the checkpoints, has no licence file. The training data is not disclosed. |
| Links | [code](https://github.com/Anjok07/ultimatevocalremovergui) · [weights](https://github.com/TRvlvr/model_repo/releases/tag/all_public_uvr_models) · [paper](https://arxiv.org/abs/2111.12203) |

**Reported results**

- vocals SDR 9.60 dB (Kim Vocal 1 9.48 dB) (MVSEP Multisong (uSDR, private 100-song set)) · [source](https://mvsep.com/en/algorithms)
- SI-SDR on English / recitation mixes 14.97 / 15.15 dB (Naqi Apple reference controls (speech SI-SDR)) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)
- instruments-only clip, output vs input level -19.75 dB (htdemucs -58.98 dB) (Naqi Apple reference controls) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)

**Speed**

- Apple M3, ONNX Runtime CPU (Python): RTF 0.63-0.68 · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)

**Used in**: [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Naqi's Apple tests rejected it: on an instruments-only clip it left about 39 dB more sound than htdemucs.

<a id="uvr-mdx-net-voc-ft"></a>

### UVR MDX-Net Voc_FT

Vocal / instrumental separation · UVR team (Anjok07, aufr33) · 2023 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

The UVR team's fine-tuned MDX-Net vocal model, with the best-documented phone path of any strong separator (Core ML and TFLite ports) and about 30x real time on Apple's Neural Engine. Naqi turned it down for the music it leaves, so consider it only where Neural Engine speed matters more than clean removal.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 33 MB (Core ML fp16 mlpackage 33 MB; ONNX fp32 66.8 MB; TFLite fp32 66.8 MB.) |
| Input | 44.1 kHz stereo spectrogram, about 5.9 s windows (n_fft 7680, STFT outside the graph) |
| Formats | onnx, coreml, tflite |
| Licence | MIT (UVR GUI) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — TRvlvr/model_repo has no licence file. The Core ML and TFLite ports are tagged MIT by their porters, but that does not license the original weights. The training data is not disclosed. |
| Links | [code](https://github.com/Anjok07/ultimatevocalremovergui) · [weights](https://github.com/TRvlvr/model_repo/releases/tag/all_public_uvr_models) · [coreml](https://huggingface.co/gyoom/UVR-MDX-CoreML) · [tflite](https://huggingface.co/skytrix/kirexa-mdx-tflite) |

**Reported results**

- vocals SDR 9.64 dB (instrumental 15.95 dB) (MVSEP Multisong (uSDR, private 100-song set)) · [source](https://mvsep.com/en/algorithms)
- SI-SDR on English / recitation / singing mixes 14.95 / 15.13 / 13.75 dB (Naqi Apple reference controls (speech SI-SDR)) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)
- instruments-only clip, output vs input level -19.44 dB (htdemucs -58.98 dB) (Naqi Apple reference controls) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)

**Speed**

- Apple M3, native Core ML fp16 on the Neural Engine (ALL): separator RTF 0.035, about 80 ms per window, 237 MiB peak · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/apple-baseline-mdx-stage-2026-10-02.md)
- Mac arm64, ORT CPU EP 6 threads: 375 ms per second of audio, 2.46x slower than htdemucs on the same host · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/perf-plan-v4.md)

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Rejected), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Naqi rejected it twice. On Android it ran 2.46x slower than htdemucs on the CPU. On Apple it left about 40 dB more instrument sound on an instruments-only clip, and it outputs a faint signal (-73.5 dBFS) from pure silence.

<a id="bs-roformer-viperx-1297"></a>

### BS-RoFormer viperx 1297 (and 1296)

Vocal / instrumental separation · viperx (community), on ByteDance's BS-RoFormer architecture · 2024 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured

viperx's BS-RoFormer vocal model, the checkpoint that made RoFormers the community standard, and the cleanest on speech in Naqi's speech-over-music test. Choose it on a GPU when quality matters most and the weights' unclear licence is acceptable.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 639 MB (About 610 MiB .ckpt (Naqi measured 645 MB loaded). Community ONNX exports keep the STFT outside the graph.) |
| Input | 44.1 kHz stereo, about 8 s chunks |
| Formats | pytorch, onnx |
| Licence | MIT (lucidrains BS-RoFormer, ZFTurbo MSST) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — The checkpoints model_bs_roformer_ep_317_sdr_12.9755 (1297) and ep_368_sdr_12.9628 (1296) are hosted in TRvlvr/model_repo with no licence. The training data is not disclosed. The '12.97' in the file name is the author's own validation score, not a public benchmark. |
| Links | [code](https://github.com/ZFTurbo/Music-Source-Separation-Training) · [weights](https://github.com/TRvlvr/model_repo/releases/tag/all_public_uvr_models) · [paper](https://arxiv.org/abs/2309.02612) |

**Reported results**

- vocals SDR 10.87 dB (instrumental 17.17 dB) (MVSEP Multisong (uSDR, private 100-song set)) · [source](https://mvsep.com/en/algorithms)
- speech SI-SDR vs htdemucs +6.93 dB (SIR +12.07 dB), the best of all models Naqi ran (Naqi, 8 speech-over-music mixes at -5 to +10 dB (speech SI-SDR)) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)

**Speed**

- Mac arm64, ONNX Runtime CPU: 201.7 s per 10 s mix (about 94x htdemucs) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)
- Galaxy S23: not measured: the phone crashed while loading the 645 MB model · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Measured)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Too heavy for phones, browsers and CPUs. Naqi called RoFormers a quality ceiling and a distillation teacher: 'on the phone they would process a film in days'. It keeps singing like every vocal separator.

<a id="dttnet"></a>

### DTTNet (vocals)

Vocal / instrumental separation · Chen, Vekkot, Shukla (Imperial College London) · 2024 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured

A tiny (5M-parameter, 20 MB) vocals-only model with RoFormer-like music rejection in Naqi's mixes. Choose it to test a small, high-quality vocal model, but only after cutting its window overlap, since that is what makes it slow.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 5.0M · 20 MB (4.96M params; 20 MB as Naqi's ONNX (dttnet_vocals_spec.onnx).) |
| Input | 44.1 kHz stereo spectrogram |
| Formats | pytorch, onnx |
| Licence | Apache-2.0 / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — The repo is Apache-2.0, with no separate weights licence. Trained on MUSDB18-HQ only, which is licensed for non-commercial research. |
| Links | [code](https://github.com/junyuchen-cjy/DTTNet-Pytorch) · [paper](https://arxiv.org/abs/2309.08684) |

**Reported results**

- vocals cSDR 10.12 dB (MUSDB18-HQ test (cSDR, paper)) · [source](https://arxiv.org/abs/2309.08684)
- speech SI-SDR vs htdemucs +3.05 dB (SIR +6.25 dB) (Naqi, 8 speech-over-music mixes at -5 to +10 dB (speech SI-SDR)) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)

**Speed**

- Galaxy S23, ORT CPU EP 6 threads, screen on: 3,056 ms per second of audio with overlap 4 (1,019 ms at 0.25 overlap); 1.55 GB peak · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)
- Mac arm64, ORT CPU: 31.8 s per 10 s mix with overlap 4 · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Measured)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: On the S23 it cost 4.5x htdemucs at the default overlap. Naqi never tested the 0.25 overlap for quality. Its weights are MUSDB-only and have no licence.

<a id="mel-band-roformer-kim"></a>

### Mel-Band RoFormer (Kim vocals)

Vocal / instrumental separation · Kimberley Jensen, on ByteDance's Mel-Band RoFormer architecture · 2024 · <img src="../../site/icons/gauge.svg" width="16" height="16" alt="Measured" title="Measured"> Measured

The most widely used open vocal model, the base of most community fine-tunes, and the only top-tier checkpoint with an MIT-tagged card. It gave the best speech on Naqi's English, recitation and singing mixes, and is our pick on an NVIDIA GPU or a server.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 913 MB (913 MB PyTorch .ckpt. A community ONNX (fp16 weights, fp32 compute) is about 464 MB, and an Apple bundle with fixed 8 s chunks is about 470 MB.) |
| Input | 44.1 kHz stereo, 8 s chunks |
| Formats | pytorch, onnx, coreml |
| Licence | MIT (lucidrains / ZFTurbo implementations) / MIT (Hugging Face model card) — The Hugging Face card is tagged MIT. The GitHub inference repo has no licence file. One unverified search snippet claimed CC BY-NC-SA metadata; the primary card says MIT. The training data is not disclosed. |
| Links | [code](https://github.com/KimberleyJensen/Mel-Band-Roformer-Vocal-Model) · [weights](https://huggingface.co/KimberleyJSN/melbandroformer) · [paper](https://arxiv.org/abs/2310.01809) · [onnx](https://huggingface.co/audiojs/mel-roformer) · [coreml](https://huggingface.co/mlboydaisuke/MelBandRoformer-Vocal-CoreAI) |

**Reported results**

- vocals SDR 11.01 dB (instrumental 17.32 dB) (MVSEP Multisong (uSDR, private 100-song set)) · [source](https://mvsep.com/en/algorithms)
- speech SI-SDR vs htdemucs +6.12 dB (SIR +11.33 dB) (Naqi, 8 speech-over-music mixes at -5 to +10 dB (speech SI-SDR)) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)
- SI-SDR on English / recitation / singing mixes 17.02 / 16.01 / 14.98 dB (best of all models tested) (Naqi Apple reference controls (speech SI-SDR)) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)
- instruments-only clip, output vs input level -43.36 dB (htdemucs -58.98 dB) (Naqi Apple reference controls) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)

**Speed**

- Apple M3, PyTorch MPS: RTF 1.33-1.40 (slower than real time) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/apple/docs/benchmarks/audio-ios-comparison.md)
- Mac arm64, ONNX Runtime CPU: 81.8 s per 10 s mix (about 38x htdemucs) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/bench/sep-more.md)

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Measured), [Naqi (Apple)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Measured)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Slow on Apple silicon (slower than real time on M3 MPS) and impractical on a CPU. It leaves more instrument sound than htdemucs on an instruments-only clip (-43 vs -59 dB), so test it on quiet beds. It keeps singing.

<a id="apollo"></a>

### Apollo (audio restoration, not a separator)

Speech enhancement / denoising · Kai Li et al. (Tsinghua University) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A band-sequence model that restores audio damaged by lossy compression. It does not remove music; use it after separation to repair artefacts in the kept vocals.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 63.5 MB (63.5 MB pytorch_model.bin.) |
| Input | 44.1 kHz music or vocals (chunked) |
| Formats | pytorch |
| Licence | CC-BY-SA-4.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — The repo LICENSE and the Hugging Face tag are both CC BY-SA 4.0 (share-alike). |
| Links | [code](https://github.com/JusperLee/Apollo) · [weights](https://huggingface.co/JusperLee/Apollo) · [paper](https://arxiv.org/abs/2409.08514) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Naqi rejected it as the wrong task. Restoring a separated stem has not been tested by anyone we know.

<a id="audiosep"></a>

### AudioSep (Separate Anything You Describe)

Text- or query-based separation · Liu et al. (University of Surrey / ByteDance) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A text-queried universal separator. It is a lighter, open alternative to SAM Audio for experiments with prompts like 'speech' or 'music'.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | 32 kHz mono audio plus a text query |
| Formats | pytorch |
| Licence | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — The repo is MIT; the Hugging Face weights carry no licence tag. |
| Links | [code](https://github.com/Audio-AGI/AudioSep) · [weights](https://huggingface.co/Audio-AGI/AudioSep) · [paper](https://arxiv.org/abs/2308.05037) |

**Reported results**

- SDRi 10.51 dB (MUSIC); 7.74 dB (AudioSet) (AudioSep paper benchmarks) · [source](https://github.com/Audio-AGI/AudioSep)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: It runs at 32 kHz mono, and its quality on speech-over-music is untested by us. Naqi dropped it from its plan.

<a id="bsrnn"></a>

### Band-Split RNN (BSRNN)

Vocal / instrumental separation · Luo & Yu (Tencent); replication by Magron et al. · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The band-split recurrent model that BS-RoFormer and BandIt grew out of. Choose it only for research: RoFormers have superseded it, and the usable weights are AGPL.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | 44.1 kHz stereo |
| Formats | pytorch |
| Licence | AGPL-3.0 (replication) / AGPL-3.0 (replication repo) <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — The original paper released no weights. The pretrained models come from the AGPL-3.0 replication; amanteur/BandSplitRNN-PyTorch has no licence. Trained on MUSDB18-HQ (non-commercial research). |
| Links | [paper](https://arxiv.org/abs/2209.15174) · [code](https://github.com/magronp/bsrnn) |

**Reported results**

- vocals SDR 10.01 dB (MUSDB18-HQ test (paper)) — from a secondary listing, not re-checked in the paper · [source](https://arxiv.org/abs/2209.15174)

<a id="bandit"></a>

### BandIt (DnR v2)

Dialogue / music / effects separation · Watcharasupat, Wu, Kumar, Orife, Lerch (Georgia Tech / Netflix) · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The first BandIt dialogue/music/effects separator, English-only. Bandit v2 supersedes it with multilingual training and a less restrictive licence.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 25.7M · 310 MB (25.7M-82.6M params depending on the band layout; checkpoints are 310-776 MB.) |
| Input | 44.1 kHz |
| Formats | pytorch |
| Licence | Apache-2.0 / CC-BY-NC-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — The Zenodo weights are CC BY-NC 4.0. Trained on DnR v2: English LibriSpeech speech, FMA music and FSD50K effects. |
| Links | [code](https://github.com/kwatcharasupat/bandit) · [weights](https://zenodo.org/records/10160698) · [paper](https://arxiv.org/abs/2309.02539) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Naqi rejected the family on analysis: about 364 GFLOPs against 85 for Hybrid Demucs, about 3.7x slower on a CPU. It reportedly struggles with non-English dialogue. Non-commercial weights.

<a id="bandit-plus-dnr"></a>

### BandIt Plus (DnR, ZFTurbo MSST)

Dialogue / music / effects separation · ZFTurbo · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

ZFTurbo's improved BandIt for dialogue, music and effects, inside the popular MSST toolkit. An easy-to-run alternative to Bandit v2 for English content.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | 44.1 kHz |
| Formats | pytorch |
| Licence | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — Checkpoint model_bandit_plus_dnr_sdr_11.47.chpt from MSST release v.1.0.3, with no weights licence. Trained on DnR v2 (LibriSpeech, FMA, FSD50K). |
| Links | [code](https://github.com/ZFTurbo/Music-Source-Separation-Training) · [weights](https://github.com/ZFTurbo/Music-Source-Separation-Training/blob/main/docs/pretrained_models.md) |

**Reported results**

- speech / music / effects SDR 15.64 / 9.18 / 9.69 dB (DnR v2 test (MSST pretrained list; not comparable with DnR v3)) · [source](https://github.com/ZFTurbo/Music-Source-Separation-Training/blob/main/docs/pretrained_models.md)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: It is trained on English DnR v2, where music (FMA) includes songs, so singing tends to go to the music stem. That is good for removing songs but untested on nasheeds and recitation.

<a id="bandit-v2"></a>

### Bandit v2 (DnR v3, multilingual)

Dialogue / music / effects separation · Watcharasupat, Wu, Orife (Netflix / Georgia Tech) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A cinematic separator that splits a soundtrack into dialogue, music and effects. It is the closest open model to 'keep the talking and the sound effects, drop the music', songs included, and our candidate server pick for films and TV, to test first.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 447 MB (446.7 MB per checkpoint. There are language-specific checkpoints (eng, fra, deu, spa, cmn, fao) and one 'multi' checkpoint.) |
| Input | 48 kHz mono |
| Formats | pytorch |
| Licence | Apache-2.0 / CC-BY-SA-4.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — The Zenodo weights are CC BY-SA 4.0 (share-alike). Trained on DnR v3: speech from 30+ languages, music and sound effects. |
| Links | [code](https://github.com/kwatcharasupat/bandit-v2) · [weights](https://zenodo.org/records/12701995) · [paper](https://arxiv.org/abs/2407.07275) |

**Reported results**

- dialogue / music / effects SNR (median) 15.8 / 10.3 / 10.0 dB (multi model) (DnR v3 test, multi variant (paper, Table IV)) · [source](https://arxiv.org/abs/2407.07275)
- speech / music / effects SDR 12.29 / 9.06 / 10.82 dB (DnR v3 test (MVSEP leaderboard)) · [source](https://mvsep.com/algorithms/64)

**Speed**

- Intel Xeon CPU (cited in Naqi's plan): RTF 1.34 · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/docs/model-benchmark-plan.md)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Arabic is thin in DnR v3: about 4 hours of Levantine Arabic from one male speaker. DnR v3 removes vocals from its music stem, so a sung song is out of distribution, and singing may land in either stem. Test it on nasheeds, songs and Qur'an recitation before relying on it. It is mono only.

<a id="banquet"></a>

### Banquet (query-bandit)

Text- or query-based separation · Watcharasupat & Lerch (Georgia Tech) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A stem-agnostic single-decoder separator queried with an example of the stem you want, reported to approach htdemucs_6s on the standard stems. It is a research option, not a practical pick.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 552 MB (552-645 MB per checkpoint.) |
| Input | 44.1 kHz stereo plus a query clip of the wanted stem |
| Formats | pytorch |
| Licence | MIT / CC-BY-NC-SA-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — The Zenodo weights are CC BY-NC-SA 4.0. |
| Links | [code](https://github.com/kwatcharasupat/query-bandit) · [weights](https://zenodo.org/records/13694558) · [paper](https://arxiv.org/abs/2406.18747) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Naqi rejected the BandIt/Banquet family on cost and licence. Non-commercial weights.

<a id="mel-roformer-becruily"></a>

### becruily Mel-Band / BS-RoFormer models (vocals, deux, karaoke, 124-band duality)

Vocal / instrumental separation · becruily (community) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Community RoFormer checkpoints that sit near the top of the Multisong leaderboard among downloadable models. Try them on a GPU if Kim's model is not clean enough.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — (The karaoke checkpoint is about 1.7 GB; the other sizes are not published.) |
| Input | 44.1 kHz stereo |
| Formats | pytorch |
| Licence | MIT (ZFTurbo MSST) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — The becruily Hugging Face repos carry no licence tag. The training data is not disclosed. |
| Links | [weights](https://huggingface.co/becruily/mel-band-roformer-karaoke) · [code](https://github.com/ZFTurbo/Music-Source-Separation-Training) |

**Reported results**

- vocals SDR 12.25 dB (BS-RoFormer 124-band duality; instrumental 18.47 dB); MelBand deux 11.35 dB (MVSEP Multisong (uSDR, private 100-song set)) · [source](https://mvsep.com/en/algorithms)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: The karaoke models split lead from backing vocals; they do not remove music better. There is no weights licence.

<a id="bs-roformer-anvuew"></a>

### BS-RoFormer anvuew (ft1)

Vocal / instrumental separation · anvuew (community) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A mid-sized community BS-RoFormer (about 205 MB) with a declared copyleft licence. A candidate if you want RoFormer quality from openly licensed weights and a smaller download than Kim's.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 51M · 205 MB (Figures from Naqi's plan for bs_roformer_ft1_anvuew_sdr_12.55.ckpt; 21.8 s window.) |
| Input | 44.1 kHz stereo, 21.8 s window |
| Formats | pytorch, onnx |
| Licence | MIT (ZFTurbo MSST) / GPL-3.0 <img src="../../site/icons/copyleft.svg" width="16" height="16" alt="Copyleft" title="Copyleft"> — The Hugging Face model card declares GPL-3.0 for the weights. The training data is not disclosed. |
| Links | [weights](https://huggingface.co/anvuew/BS-RoFormer) · [code](https://github.com/ZFTurbo/Music-Source-Separation-Training) |

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Naqi planned it but could not export it on the Mac (too heavy). There is no public score on a standard test set: '12.55' in the file name is the author's own validation score.

<a id="facebook-denoiser"></a>

### Facebook Denoiser (dns48 / dns64 / master64)

Speech enhancement / denoising · Meta AI (Défossez et al.) · 2020 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A causal waveform speech enhancer from Meta. It is a research baseline for live denoising, but newer permissive models (DeepFilterNet, GTCRN) are lighter.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | 16 kHz mono, causal |
| Formats | pytorch |
| Licence | CC-BY-NC-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — The whole repo is CC BY-NC 4.0 and was archived in 2023. |
| Links | [code](https://github.com/facebookresearch/denoiser) · [paper](https://arxiv.org/abs/2006.12847) |

**Speed**

- quad-core Intel i5 CPU: RTF 0.6-1.2 · [source](https://github.com/facebookresearch/denoiser)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Non-commercial, 16 kHz only, and not trained on music.

<a id="mel-roformer-gabox"></a>

### Gabox Mel-Band RoFormer models (Vocals FV1-FV7, Inst v1-v10, small_inst)

Vocal / instrumental separation · GaboxR67 (community) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A large family of community Mel-Band RoFormer vocal and instrumental fine-tunes. Its roughly 200 MB variants are the only RoFormers small enough to be worth a desktop-CPU test.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 203 MB (The small_inst and BS-RoFormer variants are 193-195 MiB, the smallest RoFormers seen. The usual Mel-Band checkpoints are about 913 MB.) |
| Input | 44.1 kHz stereo |
| Formats | pytorch |
| Licence | MIT (ZFTurbo MSST) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — The GaboxR67 Hugging Face repo carries no licence tag. The training data is not disclosed. |
| Links | [weights](https://huggingface.co/GaboxR67/MelBandRoformers) · [code](https://github.com/ZFTurbo/Music-Source-Separation-Training) |

**Reported results**

- instrumental SDR 16.63 dB, vocals 10.32 dB (Inst v7) (MVSEP Multisong (uSDR, private 100-song set)) · [source](https://mvsep.com/en/algorithms)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Many near-duplicate versions with little documentation. There is no weights licence.

<a id="mel-roformer-unwa"></a>

### Kim Mel-Band RoFormer fine-tunes by unwa (FT, Big Beta, InstVoc Duality, BS HyperACE…)

Vocal / instrumental separation · pcunwa (community) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A family of community fine-tunes of Kim's Mel-Band RoFormer, some tuned for 'fullness' (more vocal air) and some 'bleedless' (less instrument bleed). For music removal prefer the bleedless or vocals-target versions.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 913 MB (About 913 MB per Mel-Band checkpoint (Kim-FT size). The family spans FT, FT2, FT2 bleedless and FT3, Big Beta 4/5e/6/6X, InstVoc Duality v1/v2, Inst v1/v1e/v1e+/v2, and the BS-RoFormer Revive, Resurrection and HyperACE models.) |
| Input | 44.1 kHz stereo |
| Formats | pytorch |
| Licence | MIT (ZFTurbo MSST) / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — The pcunwa Hugging Face repos carry no licence tag. They are fine-tunes of Kim's MIT-tagged checkpoint, on undisclosed data. |
| Links | [weights](https://huggingface.co/pcunwa/Kim-Mel-Band-Roformer-FT) · [code](https://github.com/ZFTurbo/Music-Source-Separation-Training) · [paper](https://arxiv.org/abs/2310.01809) |

**Reported results**

- vocals SDR 11.39 dB (BS HyperACE v2); Big Beta 5e 10.59 dB (MVSEP Multisong (uSDR, private 100-song set)) · [source](https://mvsep.com/en/algorithms)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: 'Fullness' versions keep more of the voice but also more instrument bleed. There is no weights licence.

<a id="mdx23c"></a>

### MDX23C-8KFFT-InstVoc HQ

Vocal / instrumental separation · UVR team, on ZFTurbo's MDX23C (TFC-TDF-UNet v3) architecture · 2023 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A large convolutional (TFC-TDF-UNet v3) vocal/instrumental model, between MDX-Net and the RoFormers in quality. Choose it on a GPU if you want no attention layers and better vocals than htdemucs.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 448 MB (448 MB PyTorch .ckpt (InstVoc HQ and HQ_2). No ONNX build found.) |
| Input | 44.1 kHz stereo, 8K FFT |
| Formats | pytorch |
| Licence | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — The weights are hosted in TRvlvr/model_repo, which has no licence file. The training data is not disclosed. ZFTurbo's own MDX23C vocal checkpoint (Multisong vocals 10.17 dB) is in the MSST pretrained list, also with no weights licence. |
| Links | [code](https://github.com/ZFTurbo/Music-Source-Separation-Training) · [weights](https://github.com/TRvlvr/model_repo/releases/tag/all_public_uvr_models) · [paper](https://arxiv.org/abs/2306.09382) |

**Reported results**

- vocals SDR 10.36 dB (instrumental 16.66 dB) for 8K FFT v2 (MVSEP Multisong (uSDR, private 100-song set)) · [source](https://mvsep.com/en/algorithms)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: At 448 MB it is too big for phones and browsers. Naqi dropped it from its phone plan for that reason.

<a id="mini-bs-roformer-v2"></a>

### Mini-BS-RoFormer V2 (46.8M)

Vocal / instrumental separation · HiDolen (community) · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A small BS-RoFormer (94 MB) with strong vocals. It is the RoFormer most likely to run on a desktop CPU, so choose it to test RoFormer-class quality without a GPU.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 46.8M · 94 MB (94 MB safetensors.) |
| Input | 44.1 kHz stereo |
| Formats | pytorch, safetensors |
| Licence | CC-BY-NC-4.0 <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — The whole Hugging Face repo is tagged CC BY-NC 4.0. |
| Links | [weights](https://huggingface.co/HiDolen/Mini-BS-RoFormer-V2-46.8M) |

**Reported results**

- vocals SDR 10.86 dB (mean of 4 stems 10.03 dB) (MUSDB18-HQ validation (model card)) · [source](https://huggingface.co/HiDolen/Mini-BS-RoFormer-V2-46.8M)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: The score is on the MUSDB18-HQ validation split, not the test set, so it is not comparable with paper numbers. It needs about 8.3 TFLOPs per 30 s of audio, many times htdemucs. Non-commercial.

<a id="mrx-cocktail-fork"></a>

### MRX (Cocktail Fork)

Dialogue / music / effects separation · MERL (Petermann, Wichern, Wang, Le Roux) · 2022 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The lightest cinematic dialogue/music/effects separator with released weights, and the only one under a permissive licence. Choose it to try dialogue separation on a CPU.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | 44.1 kHz |
| Formats | pytorch |
| Licence | MIT — The repo, including its 4 checkpoints, is MIT. Trained on DnR (English LibriSpeech, FMA music, FSD50K effects). |
| Links | [code](https://github.com/merlresearch/cocktail-fork-separation) · [paper](https://arxiv.org/abs/2110.09958) |

**Reported results**

- speech / music / effects SI-SDR 12.5 / 4.2 / 5.7 dB (DnR test (paper)) · [source](https://github.com/merlresearch/cocktail-fork-separation)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Its music stem is weak (4.2 dB SI-SDR), and it scored -2.49 dB on real film audio at the CDX'23 challenge, as noted by Naqi. Trained on English only.

<a id="scnet-xl"></a>

### SCNet large / XL / XL IHF

Vocal / instrumental separation · Tong et al. (large); MVSEP / ZFTurbo (XL); becruily (XL IHF) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Larger SCNet versions that reach RoFormer-level vocals at a fraction of the size. They are a good GPU or desktop candidate between htdemucs and the RoFormers.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 41.2M (41.2M is SCNet-large; the XL size is not published.) |
| Input | 44.1 kHz stereo |
| Formats | pytorch, onnx |
| Licence | MIT / none stated <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — SCNet-large is a Google Drive link in the MIT repo. The XL checkpoints come through MVSEP and MSST. No weights licence is stated, and the training data is MUSDB18-HQ or undisclosed. |
| Links | [code](https://github.com/starrytong/SCNet) · [paper](https://arxiv.org/abs/2401.13276) · [weights](https://github.com/ZFTurbo/Music-Source-Separation-Training/blob/main/docs/pretrained_models.md) |

**Reported results**

- vocals SDR 11.11 dB (XL IHF); XL 10.96 dB (MVSEP Multisong (uSDR, private 100-song set)) · [source](https://mvsep.com/en/algorithms)
- vocals SDR / mean of 4 stems 10.86 / 9.69 dB (SCNet-large) (MUSDB18-HQ test (cSDR, paper, no extra data)) · [source](https://arxiv.org/abs/2401.13276)

<a id="demucs-mdx-extra"></a>

### Demucs MDX models (mdx, mdx_extra, mdx_q, mdx_extra_q)

Vocal / instrumental separation · Meta AI · 2021 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

Demucs models from the 2021 Music Demixing Challenge: mdx won track A, and the _q variants are quantised and smaller. They are legacy now, and htdemucs is better.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | 44.1 kHz stereo |
| Formats | pytorch |
| Licence | MIT / research only (maintainer statement) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — The same terms as htdemucs (demucs issue #327). mdx_extra was trained with extra data that includes the MUSDB18 test set, so its MUSDB scores are not a fair test. |
| Links | [code](https://github.com/facebookresearch/demucs) · [paper](https://arxiv.org/abs/2111.03600) |

**Used in**: [Musicless](https://github.com/ieasybooks/musicless) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: nomusic, the predecessor of Musicless, removed them in June 2026 as 'slower (or merely compact), not better'. mdx_extra_q also needs the extra diffq dependency.

<a id="htdemucs-ft"></a>

### HT-Demucs v4 fine-tuned (htdemucs_ft)

Vocal / instrumental separation · Meta AI · 2022 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

Four fine-tuned htdemucs models, one per stem, which upstream calls slightly better and about 4x slower. For music removal, try only its vocals specialist: it costs the same as one htdemucs.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 168M · 324 MB (A bag of 4 fine-tuned specialists of about 42M params each, one per stem, at 81 MB each as ggml f16. Keeping vocals only needs just the vocals specialist (about 81 MB), at the cost of one htdemucs. The fp32 ONNX bag is 1.26 GB.) |
| Input | 44.1 kHz stereo, 7.8 s segments |
| Formats | pytorch, onnx, ggml, cpp |
| Licence | MIT / research only (maintainer statement) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — The same terms as htdemucs: in demucs issue #327 the maintainer says the weights are 'provided only for scientific purposes'. Trained on MUSDB18-HQ (non-commercial research licence) plus 800 extra songs. |
| Links | [code](https://github.com/facebookresearch/demucs) · [paper](https://arxiv.org/abs/2211.08553) · [weights](https://huggingface.co/adefossez/HTDemucs-ft) · [onnx](https://huggingface.co/StemSplitio/htdemucs-ft-vocals-onnx) |

**Reported results**

- vocals SDR 8.33 dB (instrumental 14.63 dB) (MVSEP Multisong (uSDR, private 100-song set)) · [source](https://mvsep.com/en/algorithms)

**Speed**

- Apple M4 Pro, ONNX Runtime CPU, full bag: RTF 0.49 (single htdemucs 0.20) · [source](https://pypi.org/project/demucs-onnx/)
- Apple M4 Pro, PyTorch MPS, full bag: RTF 0.07 · [source](https://pypi.org/project/demucs-onnx/)

**Used in**: [Mubah](https://github.com/haithamassoli/mubah) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Mubah turned it down on paper, with no A/B listening run: about 4x slower and a 1.2 GB extra download for no decision-relevant gain. Naqi listed its vocals specialist as a candidate but never tested it. On MVSEP Multisong it beats htdemucs by only 0.15 dB on vocals.

<a id="hdemucs-mmi"></a>

### Hybrid Demucs v3 (hdemucs_mmi)

Vocal / instrumental separation · Meta AI · 2021 · <img src="../../site/icons/ban.svg" width="16" height="16" alt="Rejected" title="Rejected"> Rejected

The previous Demucs generation (v3), retrained with extra data. Superseded by htdemucs, so there is little reason to choose it today.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 160 MB (About 160 MB as ggml f16 (demucs.cpp).) |
| Input | 44.1 kHz stereo |
| Formats | pytorch, ggml, cpp |
| Licence | MIT / research only (maintainer statement) <img src="../../site/icons/no-commercial.svg" width="16" height="16" alt="Non-commercial" title="Non-commercial"> — The same terms as htdemucs (demucs issue #327). Retrained on MUSDB18-HQ plus 800 songs. |
| Links | [code](https://github.com/facebookresearch/demucs) · [paper](https://arxiv.org/abs/2111.03600) |

**Reported results**

- SDR vs htdemucs -0.45 dB (published comparison, as cited by Naqi) · [source](https://github.com/haithamassoli/NaqiHalalVideoFilter/blob/main/apps/android/docs/perf-plan-v4.md)

**Used in**: [Naqi (Android)](https://github.com/haithamassoli/NaqiHalalVideoFilter) (Rejected)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: Naqi rejected it on analysis: dropping the transformer gives at most 1.5x speed for 0.45 dB less SDR, and its BiLSTM runs serially on a phone CPU.

<a id="mvsep-dnr-v3"></a>

### MVSEP DnR v3 models (SCNet Large, Mel-Band, ensemble)

Dialogue / music / effects separation · MVSEP team · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The best published dialogue-separation scores on DnR v3, as a hosted service. Use it as the quality reference for dialogue separation.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | uploaded audio files |
| Formats | api |
| Licence | proprietary service / not released <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — A hosted service: your audio is uploaded to a third party. |
| Links | [web](https://mvsep.com/algorithms/64) |

**Reported results**

- speech / music / effects SDR 12.81 / 10.15 / 11.67 dB (ensemble); SCNet Large speech 12.59 dB (DnR v3 test (MVSEP leaderboard)) · [source](https://mvsep.com/algorithms/64)

<a id="mvsep-hosted"></a>

### MVSEP hosted separation (ensembles, BS-RoFormer 124-band, SubRoformer…)

Vocal / instrumental separation · ZFTurbo and the MVSEP team · 2026 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

The current quality ceiling for vocal separation, as a hosted service. Use it as a reference to judge local models, or for one-off files you are willing to upload.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | — |
| Input | uploaded audio files |
| Formats | api |
| Licence | proprietary service / mostly not released <img src="../../site/icons/lock.svg" width="16" height="16" alt="Proprietary" title="Proprietary"> — A web service with an API. Your audio is uploaded to a third party. Some of the team's architectures and checkpoints are published separately through ZFTurbo's MIT-licensed Music-Source-Separation-Training. |
| Links | [web](https://mvsep.com) · [docs](https://mvsep.com/en/algorithms) |

**Reported results**

- vocals SDR 12.48 dB (instrumental 18.79 dB), MVSep Ensemble 2026.11.20; single BS-RoFormer 124-band model 12.33 dB (MVSEP Multisong (uSDR, private 100-song set)) · [source](https://mvsep.com/quality_checker/multisong_leaderboard?sort=vocals)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: It is not self-hostable and sends your audio off the device. The Multisong set is private, so its scores cannot be reproduced independently.

<a id="sam-audio"></a>

### SAM Audio (small / base / large)

Text- or query-based separation · Meta AI · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

Meta's promptable separator: describe the sound to keep or remove in text, so in principle it could isolate 'speech' or even 'singing'. It is a server-tier experiment for cases that stem separators cannot express.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> |
| Size | 4860 MB (Checkpoints: small 4.86 GB, base 7.37 GB, large 14.17 GB (plus -tv variants and a sam-audio-judge model).) |
| Input | audio plus a prompt: text ('man speaking'), a visual click, or a time span |
| Formats | pytorch |
| Licence | SAM License / SAM License (gated) <img src="../../site/icons/file-text.svg" width="16" height="16" alt="Custom terms" title="Custom terms"> — A custom Meta licence (not OSI): royalty-free, and it allows use, redistribution and derivatives, including commercial use. It adds trade-control and military-use restrictions, and downloads are gated behind manual approval. |
| Links | [code](https://github.com/facebookresearch/sam-audio) · [weights](https://huggingface.co/facebook/sam-audio-large) · [paper](https://arxiv.org/abs/2512.18099) |

**Reported results**

- subjective score, speech / music (large) 4.03 / 4.22 (SAM Audio paper, subjective evaluation) · [source](https://arxiv.org/abs/2512.18099)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: The checkpoints are 4.9-14 GB and need a large GPU, Python 3.11+ and CUDA. Nobody we know has tested it on recitation, nasheeds or Arabic speech. Downloads are gated.

<a id="band-scnet"></a>

### Band-SCNet (streaming)

Vocal / instrumental separation · Yang et al. · 2025 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A small streaming SCNet variant (Interspeech 2025) that narrows the gap between live and offline separation. Watch it: it would suit live muting if weights appear.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> |
| Size | — |
| Input | 44.1 kHz, streaming |
| Licence | none found <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> |
| Links | [paper](https://www.isca-archive.org/interspeech_2025/yang25d_interspeech.html) |

**Reported results**

- SDR, mean of 4 stems 7.79 dB at 92 ms latency (MUSDB18-HQ test (paper)) — from a secondary summary, not re-checked in the paper · [source](https://www.isca-archive.org/interspeech_2025/yang25d_interspeech.html)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: We found no public code or weights.

<a id="hs-tasnet"></a>

### HS-TasNet (real-time, low latency)

Vocal / instrumental separation · L-Acoustics (Venkatesh et al.) · 2024 · <img src="../../site/icons/circle-dashed.svg" width="16" height="16" alt="Candidate" title="Candidate"> Candidate

A causal hybrid separator built for live use with about 23 ms of latency. Choose its recipe (or the similar RT-STT, 2025) if you must remove music truly live, such as in a call.

| | |
|---|---|
| Runs on | <img src="../../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> · <img src="../../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> <img src="../../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> |
| Size | — |
| Input | 44.1 kHz stereo, streaming |
| Formats | pytorch |
| Licence | MIT (community implementation) / none released <img src="../../site/icons/file-question.svg" width="16" height="16" alt="Unclear" title="Unclear"> — The paper released no weights. The lucidrains implementation is MIT but you have to train it yourself. |
| Links | [paper](https://arxiv.org/abs/2402.17701) · [code](https://github.com/lucidrains/hs-tasnet) |

**Reported results**

- SDR, mean of 4 stems 4.65 dB (5.55 dB with extra data) at 23 ms latency (MUSDB18-HQ test (paper)) · [source](https://arxiv.org/abs/2402.17701)

> <img src="../../site/icons/triangle-alert.svg" width="16" height="16" alt="Caveats" title="Caveats"> **Caveats**: There are no pretrained weights, and quality is far below offline models (about half the SDR of htdemucs). Naqi dropped it for having no weights.
<!-- END GENERATED: details -->
