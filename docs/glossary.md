<p align="center"><b>English</b> · <a href="glossary.ar.md">العربية</a></p>

# Glossary

Short definitions of the terms used in the tables. Higher is better unless the entry says otherwise.

## Audio

| Term | Meaning |
|---|---|
| **Stem** | One part of a mix: vocals, drums, bass, "other". Separators split a song into stems. |
| **SDR** (signal-to-distortion ratio), dB | How close a separated stem is to the true stem. +1 dB is a clearly audible improvement. "Vocals SDR" is the number that matters for music removal. |
| **uSDR / cSDR** | Two ways to average SDR over a test set: *utterance* SDR (MVSEP, SDX23 style) and *chunk* median SDR (MUSDB18 / museval style). They are not comparable with each other. |
| **MUSDB18-HQ** | The standard 150-song music separation test set (50 test songs). Most papers report on it. |
| **Multisong (MVSEP)** | The private test set behind the [MVSEP](https://mvsep.com/quality_checker/) leaderboard, where most community models are ranked. |
| **DnR** (Divide and Remaster) | A dataset for splitting film/TV sound into *dialogue*, *music* and *effects*: closer to what we want than song separation. |
| **RTF** (real-time factor) | Processing time ÷ audio length. RTF 0.1 = a 10-minute video takes 1 minute. Lower is better. Some sources write "10× real time" for the same thing. |
| **Music leakage** | Music still audible in the "vocals" output. |
| **AudioSet / mAP** | Google's 2-million-clip, 527-class sound dataset. Tagging models report mean average precision (mAP) on it. |
| **VAD** | Voice activity detection: is someone speaking right now? It does not detect music. |
| **Gate** | A cheap detector that runs first so the expensive model (a separator) only runs where it is needed. |

## Vision

| Term | Meaning |
|---|---|
| **Detection** | A box around each object (face, person). |
| **Instance segmentation** | An outline (mask) for each object, so a cover can follow the body and leave the background visible. |
| **Matting** | A soft-edged mask, e.g. for hair. Usually for one main person. |
| **Tracking** | Linking detections across frames into one "track" per person, so a cover stays put and a gender decision can be made once per person. |
| **mAP / AP** | Average precision of a detector. COCO mAP 50–95 is the usual headline; "AP50" is a looser version. |
| **WIDER FACE easy / medium / hard** | The standard face detection test. "Hard" has the small and occluded faces that matter for crowds. |
| **Recall** | Share of real people (or faces) the model found. For covering, recall matters more than precision: a missed person is shown; an extra cover is only an inconvenience. |
| **Precision** | Share of detections that were real. |
| **Zero-shot** | Classifying with a text prompt ("a photo of a woman") instead of a model trained for that exact task. |
| **VLM** | Vision-language model: a model that reads an image and answers in text. |

## Model files

| Term | Meaning |
|---|---|
| **Params (M)** | Millions of weights. A rough size and speed indicator. |
| **fp32 / fp16 / int8** | Number precision. fp16 halves the file; int8 quarters it, usually with a small accuracy loss. |
| **ONNX** | A portable model format. ONNX Runtime runs it on every desktop OS, on phones and in browsers. |
| **LiteRT (TFLite)** | Google's on-device runtime for Android, iOS and microcontrollers. |
| **Core ML** | Apple's on-device runtime. It can use the Neural Engine (ANE). |
| **WASM / WebGPU** | Ways to run models in a browser: WASM on the CPU, WebGPU on the GPU. |
| **transformers.js** | A JavaScript library that runs many Hugging Face models in the browser through ONNX Runtime Web. |

## Licences

| Term | Meaning |
|---|---|
| **Permissive** | MIT, Apache-2.0, BSD: use, modify and ship, keep the notice. |
| **Copyleft** | GPL / AGPL: apps that ship the model must also release their source under the same licence. AGPL (e.g. Ultralytics YOLO) applies even to network services. |
| **Non-commercial** | Weights or training data that forbid commercial use (e.g. InsightFace models, UTKFace). Fine for personal and research use; check before shipping in a free app too, because "commercial" is often defined broadly. |
| **Custom** | The authors' own licence (SAM, Gemma, LFM…): often allows use but adds restrictions such as gated downloads, use policies or revenue limits. Read it. |
| **Unclear** | No licence file, or code and weights disagree. Treat as "all rights reserved" until clarified. |

See also [licences.md](licenses.md).
