<p align="center"><b>English</b> · <a href="device-tiers.ar.md">العربية</a></p>

# Device tiers

Every model in this repo gets a rating for five kinds of device. The rating answers one question: **can a normal
person run this model there in a way that is actually useful?**

| | Tier | What we assume | Typical runtimes |
|---|---|---|---|
| <img src="../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> | **Phone** | A mid-range Android phone from the last 3 years or an iPhone 12 or newer, running the model on the device | LiteRT (TFLite) with GPU/NNAPI, Core ML on the Neural Engine, ONNX Runtime Mobile, MediaPipe, ML Kit, Apple Vision, ncnn, MNN |
| <img src="../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> | **Browser** | Desktop Chrome or Edge, model inside a web page or extension, nothing uploaded | ONNX Runtime Web (WASM, WebGPU), transformers.js, TensorFlow.js, MediaPipe Tasks for Web |
| <img src="../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> | **Desktop CPU** | A laptop or desktop with 8–16 GB RAM and no usable GPU | PyTorch CPU, ONNX Runtime, OpenVINO, ncnn, llama.cpp-style C++ ports |
| <img src="../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> | **GPU / Apple silicon** | An NVIDIA card with 6–12 GB VRAM, or an M-series Mac | PyTorch CUDA or MPS, Core ML, MLX, TensorRT |
| <img src="../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> | **Server GPU** | A data-centre GPU with more than 16 GB VRAM, rented or owned | PyTorch, vLLM, Triton |

## The rating

| Mark | Meaning |
|---|---|
| <img src="../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> | **Practical.** Fast enough for the job (real time for screens and live video; a few minutes for a typical video file), and a reasonable download. |
| <img src="../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> | **Works with caveats.** Slow, a big download, needs your own conversion, or only some devices manage it. |
| <img src="../site/icons/circle-x.svg" width="16" height="16" alt="Not practical" title="Not practical"> | **Not practical.** Too big, too slow, or no way to run it there today. |
| <img src="../site/icons/circle-help.svg" width="16" height="16" alt="Unknown" title="Unknown"> | **Unknown.** Nobody we know has tried. |

"Lightest device" in the tables is the first tier, from <img src="../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> to <img src="../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU">, rated <img src="../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical"> (or <img src="../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> when no tier is <img src="../site/icons/circle-check.svg" width="16" height="16" alt="Practical" title="Practical">).

## Rules of thumb

These are rough limits for picking a candidate, not hard rules. Our own measurements will replace them.

| | Model size that is usually fine | Notes |
|---|---|---|
| <img src="../site/icons/smartphone.svg" width="16" height="16" alt="Phone" title="Phone"> | up to ~30 MB, and up to ~100 MB for audio jobs that run offline | int8 or fp16. Per-frame vision models need about 30 ms or less per frame. |
| <img src="../site/icons/globe.svg" width="16" height="16" alt="Browser" title="Browser"> | up to ~50 MB (WASM), ~200 MB with WebGPU | The first load is a download. Cache it. WebGPU is not available everywhere yet. |
| <img src="../site/icons/cpu.svg" width="16" height="16" alt="Desktop CPU" title="Desktop CPU"> | up to ~500 MB | Real-time video needs a small model. Batch jobs can be slow but still useful. |
| <img src="../site/icons/gpu.svg" width="16" height="16" alt="GPU / Apple silicon" title="GPU / Apple silicon"> | up to ~6 GB VRAM | Most separators and segmenters are comfortable here. |
| <img src="../site/icons/server.svg" width="16" height="16" alt="Server GPU" title="Server GPU"> | anything | Large vision-language models and the biggest separators. |

## Real time or offline?

Two very different jobs share these models:

- **Live**: covering people on screen, in a video call, or in a playing video. Every frame has a deadline (33 ms at
  30 fps), so only small models fit, often with a tracker so the detector can skip frames.
- **Offline**: cleaning a video file before watching it. A model can take 5 minutes for a 10-minute video and still be
  useful. Bigger and better models fit here even on a phone.

A model rated <img src="../site/icons/circle-alert.svg" width="16" height="16" alt="Works with caveats" title="Works with caveats"> on phones is often fine offline and wrong for live use. The category pages say which.
