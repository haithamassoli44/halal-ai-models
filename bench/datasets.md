<p align="center"><b>English</b> · <a href="datasets.ar.md">العربية</a></p>

# Evaluation sets

The sets we intend to build for each plan. None is built yet. Licence notes are what we understand from each
source's own page. Check the terms again before downloading, and note the version you used in the manifest script.

## The rule

- **No media in git.** No image, audio or video file is committed, and above all no copyrighted video clip. The
  repository holds only source lists (URL or dataset id, author, licence, labels, tags) and the scripts that
  download the files into `bench/data/` (gitignored) and write the JSONL manifest.
- Prefer openly licensed data (CC0, CC BY, CC BY-SA). Research-only or non-commercial sets are acceptable for this
  non-commercial catalogue, but each one is marked, and its files are never redistributed.
- Labels come from the source (dataset labels, Wikimedia Commons category names), never from guessing who someone is.
- Each manifest records `source` and `license` per item. Once results exist for a manifest, it is frozen.
- Every set except the NSFW one skips files in nudity-related categories, as Sitr does. The NSFW set is handled as
  described below.

## Music removal (`separation`)

| Set | What it covers | Licence | Why |
|---|---|---|---|
| DnR v2 / v3 (Divide and Remaster; [v2 tools](https://github.com/darius522/dnr-utils)) | Synthetic film-style mixes split into dialogue, music and effects; v3 adds speech in many languages (check which before relying on it for Arabic) | Built from LibriSpeech (CC BY 4.0), FMA and FSD50K (mixed Creative Commons, some NC). Check the record of the version used | Closest public data to "keep the speech, drop the music" in films and talks. Main set. |
| [MUSDB18-HQ](https://zenodo.org/records/3338373) test (50 songs) | Songs with vocals, drums, bass, other stems | **Non-commercial research use only**, no redistribution | The standard set; lets us check our numbers against published ones (with the uSDR caveat). Singing, not speech. |
| Speech + music mixes we make | Clean speech from Common Voice (CC0) or LibriSpeech (CC BY 4.0) mixed with MUSAN music (CC BY 4.0) at fixed loudness ratios (0, −5, −10 dB) | Inherits the parts' licences (all open) | Controlled loudness, Arabic speech, and items we can share as recipes. |

## Music detection (`audio_segmentation`)

| Set | What it covers | Licence | Why |
|---|---|---|---|
| OpenBMAT (Meléndez-Catalán et al., 2019) | Broadcast audio with music / no-music and relative loudness annotations | Check the record; research use | Real TV audio, including music quietly under speech, which is the hard case. |
| [AVA-Speech](https://research.google.com/ava/download.html#ava_speech_download) | Movie segments labelled clean speech / speech + music / speech + noise / no speech | Labels CC BY 4.0; audio is YouTube films (copyrighted), fetched by id, never committed | Speech over music in films. |
| [MUSAN](https://www.openslr.org/17/) | Separate music, speech and noise recordings | CC BY 4.0 | Clean building blocks for synthetic mixes with exact boundaries. |
| [AudioSet](https://research.google.com/audioset/) eval subset | 10 s clips with clip-level labels (Music, Speech, Singing, ...) | Labels CC BY 4.0; audio from YouTube, fetched by id | Wide variety; clip-level only, so used for clip accuracy and as a sanity check. |
| DnR v3 | The music and dialogue stems give exact music intervals | as above | Matches the separation set, so a gate and a separator can be tested together. |

## Gender recognition, image (`classification`)

| Set | What it covers | Licence | Why |
|---|---|---|---|
| Wikimedia Commons faces | Portraits from categories such as "Women wearing hijabs", "Women wearing niqabs", "Men", "Girls", "Boys", profile views; low-light copies made synthetically (gamma 2.2, then ×0.35) | Only CC0, CC BY, CC BY-SA files | The cases that matter to us and are missing from academic sets: hijab, niqab, profile, children, dark scenes. |
| [FairFace](https://github.com/joojs/fairface) validation subset | Balanced faces across 7 race groups, with gender and age | CC BY 4.0 (images from YFCC-100M) | A broad, balanced baseline; also supplies child faces. |

Method: reuse the Sitr project's approach
([Models/README.md](https://github.com/haithamassoli/Sitr/blob/main/Models/README.md),
[Bench/README.md](https://github.com/haithamassoli/Sitr/blob/main/Bench/README.md)): query Commons categories through
the API, keep only CC0 / CC BY / CC BY-SA (`extmetadata.LicenseShortName`), skip any file in a nudity-related
category, cap near-duplicate uploads, take the label from the category name, store only URLs, authors and licences.
Face crops: a square of 1.4× the face box's longer side, around its centre, clamped to the image; keep only images
with exactly one detected face, and count the skipped ones. Sitr also fixes a tuning / validation split by the first
byte of the file's SHA-256; do the same so thresholds are not tuned on the test half.

## Face detection (`detection`)

| Set | What it covers | Licence | Why |
|---|---|---|---|
| [WIDER FACE](http://shuoyang1213.me/WIDERFACE/) validation subset | Faces in crowds, small, occluded, varied poses | **Research use only (non-commercial)** | The standard face detection test; its "hard" faces are the crowd case. |
| Wikimedia Commons scenes | Group and street photos with hijab / niqab, profile faces, children, low light | CC0, CC BY, CC BY-SA | Face covering and veils are rare in WIDER FACE. Boxes drawn by hand (box only, no identity), tagged. |
| Cartoon faces | Animated and drawn faces | Commons CC-licensed drawings first; research sets (e.g. iCartoonFace) only after checking terms | Children's content; many real-face models miss drawn faces. |
| Short video clips (as frames) | Same people over time, for `id_switches` | Commons CC video, or research sets such as MOT17 (CC BY-NC-SA 3.0) for people | Covers must stay on the same person between frames. |

## Person detection and segmentation (`segmentation`)

| Set | What it covers | Licence | Why |
|---|---|---|---|
| [COCO](https://cocodataset.org/) val2017 person subset | Person boxes and masks, crowds, small and partial people | Annotations CC BY 4.0. Images are Flickr photos with per-image licences: keep only CC BY, CC BY-SA, "No known copyright restrictions" and US Government work | Masks let us score how much of each body a cover hides. Same subset idea as Sitr's 200-image recall set. Tags: `small` (< 80 px tall), `back`, `partial` (touches the border), `crowd`. |
| [CrowdHuman](https://www.crowdhuman.org/) validation subset | Heavily occluded people in crowds, full-body boxes | **Non-commercial research only** | Crowd recall; boxes only. |
| Wikimedia Commons scenes | People in abaya, hijab, niqab, loose clothing | CC0, CC BY, CC BY-SA | Loose dark clothing is under-represented in COCO and confuses segmenters. Masks drawn by hand (or SAM-assisted and checked by hand). |

## NSFW (`classification`)

There is no openly licensed set with explicit images, and we will not collect one. We score two levels separately,
because a Muslim user usually wants a stricter line than standard "NSFW":

| Level | Meaning | Expected action |
|---|---|---|
| `explicit` | Exposed private parts or sexual activity | Cover (every model should catch this) |
| `immodest` | Underwear- or swimwear-level exposure, very revealing or suggestive clothing, suggestive poses | Cover in strict mode |
| `modest` | Everything else, including skin-heavy but decent scenes | Do not cover |

| Set | What it covers | Licence | Why |
|---|---|---|---|
| Commons and COCO, labelled `immodest` | Swimwear, underwear adverts, revealing clothing | CC0, CC BY, CC BY-SA (COCO: the permissive subset above) | Measures the covered rate at the strict level, where most NSFW models are weak. |
| Commons and COCO, labelled `modest` (hard negatives) | Sports in full kit, covered people at the beach, close-up faces and hands, babies, cooking, medical images, cartoons | CC0, CC BY, CC BY-SA | Measures the false-cover rate on images that look skin-heavy but are fine, tagged per type. |
| Research sets on request (e.g. NPDI Pornography-2k) | Explicit and non-explicit video frames | **Research use, by agreement**; never redistributed, never committed | Measures the covered rate at the `explicit` level. Only hashes and ids go into the manifest source list. |

Each model's label mapping and threshold per level is written in its plan entry. Report both levels; a model that is
good at `explicit` and blind to `immodest` is a common and useful finding.

## Voice gender (`classification`, audio)

| Set | What it covers | Licence | Why |
|---|---|---|---|
| [Common Voice](https://commonvoice.mozilla.org/datasets) | Read speech in 100+ languages, with optional self-reported gender and age | CC0 | Balanced woman / man clips per language (ar, en, ur, fa, id, ms, tr, ...); only clips whose speaker gave a gender. Tags: language, `child` (teen age bracket). |
| [VoxCeleb1](https://www.robots.ox.ac.uk/~vgg/data/voxceleb/) test | Interview speech of public figures, with gender metadata | Metadata CC BY 4.0; audio from YouTube, treat as **research use**, never committed | Spontaneous, noisy speech; a harder test than read speech. |
| Speech + music mixes | Common Voice clips over MUSAN music | Open parts | Voice gender with music still underneath, as after imperfect music removal. |

## Tracking

No separate set: video clips from the face and person sets above are written as frames with `sequence`, `frame` and
`track_id`, and the detection task counts identity switches.
