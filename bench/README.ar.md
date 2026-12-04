<p align="center"><a href="README.md">English</a> · <b>العربية</b></p>

<div dir="rtl">

# أداة القياس

تشغّل `halalbench` نماذج هذا الفهرس على مجموعات التقييم الخاصة بنا، وتكتب ملف JSON واحدًا لكل نموذج وجهاز.
وهذه الملفات هي مصدر أرقام `quality` و`speed` التي نقيسها بأنفسنا في `data/models/*.yaml`.

**الحالة:** هيكل أولي. لم تُبنَ أي مجموعة بيانات ولم يُشغَّل أي نموذج بعد. وبعض النماذج في الخطط مُعلَّمة بأنها
«لم تُكتب بعد»، وتُتخطى حتى يكتب أحدٌ الجزء الناقص.

</div>

```
bench/
  halalbench/          الحزمة (Python 3.10 أو أحدث)
    cli.py             list / run / report
    tasks/             وحدة لكل مهمة: صيغة البيانات وطريقة التقييم
    adapters/          وحدة لكل بيئة تشغيل: demucs_torch وonnx_* وhf_pipeline وcommand
    metrics/           audio.py وvision.py (numpy فقط)
  plans/<category>.yaml   أي النماذج، وأي بيانات، وأي مقاييس
  data/                البيانات وملفات الفهرسة (مستثناة من git ولا تُرفع أبدًا)
  work/                ملفات النماذج ومخرجات الأدوات (مستثناة من git)
  results/<plan>/      ملفات النتائج JSON (تُرفع إلى المستودع)
  datasets.ar.md       مجموعات التقييم التي ننوي بناءها وتراخيصها
```

<div dir="rtl">

## ماذا تقيس

| الفئة (الخطة) | المهمة | مقاييس الجودة | السرعة |
|---|---|---|---|
| إزالة الموسيقى (`music-removal`) | `separation` | SDR وSI-SDR للكلام المُبقى، والتحسّن في SDR مقارنةً بالمزيج، وتسرّب الموسيقى (بالديسيبل، الأقل أفضل) | معامل الزمن الحقيقي |
| كشف الموسيقى (`music-detection`) | `audio_segmentation` | الدقة (precision) والاستدعاء وF1 على مستوى الإطار (10 ملي ثانية) للموسيقى والكلام | معامل الزمن الحقيقي |
| التعرف على الذكر والأنثى (`gender-recognition`) | `classification` | الدقة (accuracy)، والدقة لكل وسم، ونسبة المرأة التي تظهر لأنها صُنّفت رجلًا، ونسبة الرجل الذي يُغطّى لأنه صُنّف امرأة، ونسبة «غير معروف» | ملي ثانية لكل صورة وجه |
| كشف الوجوه (`face-detection`) | `detection` | الاستدعاء والدقة (precision) وF1 عند IoU 0.5، والاستدعاء لكل وسم، وتبدّل الهوية في الفيديو | ملي ثانية لكل إطار |
| تقطيع الأشخاص (`person-segmentation`) | `segmentation` | نسبة التغطية (حصة بكسلات الشخص المغطاة)، والتغطية الزائدة، وIoU للقناع، والتغطية لكل وسم، واستدعاء المستطيلات ودقتها (precision) | ملي ثانية لكل إطار |
| المشاهد غير المحتشمة (`nsfw`) | `classification` | نسبة التغطية (الاستدعاء على الصور غير الآمنة)، ونسبة التغطية الخاطئة (صور آمنة غُطّيت)، والدقة | ملي ثانية لكل صورة |
| جنس الصوت (`voice-gender`) | `classification` | الدقة، والخطآن باتجاهيهما، والدقة لكل لغة | معامل الزمن الحقيقي |

الوسوم المستخدمة: `small` و`back` و`partial` و`crowd` و`hijab` و`niqab` و`profile` و`child` و`low-light`
و`cartoon` (ورموز اللغات للصوت). وفي التغطية، الاستدعاء أهم من الدقة: الشخص الذي لم يُكتشف يظهر، والتغطية الزائدة
مجرد إزعاج.

ليس للتتبع خطة مستقلة. يُقاس داخل خطتي الوجوه والأشخاص: تُضاف إطارات الفيديو إلى ملف الفهرسة مع `sequence` و`frame`
و`track_id` لكل مستطيل، فتُحسب مهمة `detection` عدد مرات تبدّل الهوية (`id_switches`) إذا أعاد المحوّل أرقام المسارات.

ملاحظة على المقارنة: SDR عندنا محسوب على المقطع كاملًا (uSDR بأسلوب MDX)، لا وسيط القطع في museval، فلا يطابق
أرقام أبحاث MUSDB18. ولا تصح المقارنة بين نتيجتين إلا إذا تطابق `sha256` لملف البيانات فيهما.

## الإعداد

</div>

```sh
python3 -m venv bench/.venv && . bench/.venv/bin/activate
pip install -r bench/requirements.txt
pip install onnxruntime            # وما تحتاجه المحوّلات التي ستشغّلها: انظر requirements-optional.txt
```

<div dir="rtl">

## التشغيل

من جذر المستودع (أو من داخل `bench/` بلا `PYTHONPATH=bench` وبلا البادئة `bench/`):

</div>

```sh
PYTHONPATH=bench python3 -m halalbench list -v
PYTHONPATH=bench python3 -m halalbench run bench/plans/face-detection.yaml \
    --model yolov8n-face --device-label "Ryzen 7 5800U, CPU" --limit 20     # تجربة سريعة على 20 عنصرًا
PYTHONPATH=bench python3 -m halalbench run bench/plans/face-detection.yaml --device-label "Ryzen 7 5800U, CPU"
PYTHONPATH=bench python3 -m halalbench report bench/results/
```

<div dir="rtl">

- `--device-label` نص حر يصف الجهاز وبيئة التشغيل، مثل `Pixel 8, CPU 4 threads` أو `RTX 3060 12 GB, CUDA`.
  ويُسجَّل أيضًا نظام التشغيل والمعالج والذاكرة وإصدار Python وtorch / CUDA / MPS ومزوّدات ONNX Runtime.
- يُشغَّل كل عنصر `timing.repeats` مرة ويُحفظ الوسيط، ويُشغَّل العنصر الأول قبلها `timing.warmup` مرة دون توقيت.
  ولا يُحسب زمن تحميل النموذج أبدًا. أغلق البرامج الثقيلة الأخرى؛ ويُسجَّل متوسط حمل النظام خلال دقيقة واحدة.
- النموذج الذي يرفع محوّله `NotImplementedError` (غلاف ناقص أو فك ترميز ناقص) يُتخطى مع رسالة. وأخطاء العناصر
  تُسجَّل في ملف النتيجة ولا توقف التشغيل.

## النتائج

يكتب `run` الملف `bench/results/<plan>/<model-id>__<device-label>__<date>.json`. وصيغته موصوفة في
[results/README.md](results/README.md). ويطبع `report` جدول markdown لكل خطة.

لنقل نتيجة إلى الفهرس، عدّل `data/models/<category>/<id>.yaml`:

</div>

```yaml
quality:
  - metric: speech SDR (global, mean)
    value: "8.1 dB"
    dataset: DnR v3 eval, 120 items (halalbench)
    source: bench/results/music-removal/htdemucs__m2-macbook-air-cpu__2026-12-10.json
speed:
  - device: "M2 MacBook Air, CPU (PyTorch 2.5)"
    value: "RTF 0.08"
    source: bench/results/music-removal/htdemucs__m2-macbook-air-cpu__2026-12-10.json
status: measured      # only if it was `candidate`; leave `shipped` and `rejected` as they are
```

<div dir="rtl">

غيّر `status` إلى `measured` فقط إن كان `candidate`، واترك `shipped` و`rejected` كما هما. أبقِ الأرقام المنشورة بجانب
أرقامنا، وضع أرقامنا أولًا فقط إن كان يجب أن تكون النتيجة الأبرز في الجداول. ثم شغّل `python3 scripts/build.py`.

## إضافة نموذج

1. أضف ملف YAML للنموذج في `data/models/` أولًا؛ ويستخدم مدخل الخطة المعرّف `id` نفسه.
2. أضف مدخلًا إلى الخطة: `{id, adapter, config}`. ومعظم النماذج تحتاج إعدادات فقط:
   - `onnx_image_classifier`: حجم المدخل، وطريقة تغيير الحجم، وscale / mean / std، وترتيب الأبعاد، والتسميات.
   - `onnx_detector`: مثل السابق، مع `postprocess` (`yolox` أو `yolo` أو `detr`) و`class_names`.
   - `hf_pipeline`: معرّف نموذج Hugging Face؛ ثبّت `revision`.
   - `demucs_torch`: اسم النموذج المدرّب والمسارات التي تُبقى.
   - `command`: أي أداة سطر أوامر. العناصر النائبة `{input}` و`{output_dir}` و`{item_id}` و`{bench}`؛ وتُقرأ
     المخرجات كمسارات صوتية، أو ملف CSV للمقاطع، أو JSON، أو قناع PNG. استخدمه مع audio-separator وspleeter
     وdemucs.cpp وسكربتات MediaPipe، ومع أدوات القياس على الهاتف أو المتصفح (ويمكنها إرسال الزمن المقيس على الجهاز
     في الحقل `elapsed_s` داخل JSON).
3. المفاتيح `label_map` و`score_threshold` و`threshold` و`box_rule` في إعدادات النموذج تقرؤها المهمة لا المحوّل.
   و`label_map` يحوّل تسميات النموذج إلى تسميات الخطة (`Female: woman` و`porn: unsafe`).
4. ضع ملفات النماذج في `bench/work/models/` (مستثناة من git)؛ والمسار `path` في الإعدادات نسبي إلى `bench/`.
5. بيئة تشغيل جديدة تحتاج محوّلًا جديدًا: صنف فرعي من `adapters/base.py:Adapter` ينفّذ `load(config)` و
   `predict(inputs) -> outputs` و`close()`، ويُسجَّل في `adapters/registry.py`. استورد المكتبات الثقيلة داخل الدوال.
   ومدخلات كل مهمة ومخرجاتها موثقة في أعلى `tasks/<task>.py`. وإن نقص جزء فارفع `NotImplementedError` مع بيان
   الناقص؛ لا تُرجع مخرجات مختلقة.

## بناء ملف فهرسة البيانات

ملف الفهرسة بصيغة JSONL: كائن JSON في كل سطر، لكل منه `id` فريد، والمسارات نسبية إلى ملف الفهرسة نفسه.
والحقول المطلوبة لكل مهمة موثقة في أعلى `tasks/<task>.py`. مثال (كشف):

</div>

```json
{"id": "coco-000000000785", "image": "coco/000000000785.jpg", "tags": ["low-light"], "license": "CC BY 2.0", "source": "http://...", "boxes": [{"box": [10, 20, 110, 300], "tags": ["small", "back"]}]}
```

<div dir="rtl">

القواعد:

- ملفات الوسائط في `bench/data/<category>/` ولا تُرفع أبدًا. لا يدخل git أي مقطع فيديو أو صوت محمي بحقوق النشر.
  يُرفع فقط ما يصف المصادر (الرابط والمؤلف والترخيص والتسمية) والسكربت الذي يبني ملف الفهرسة.
- المستطيلات بصيغة `[x1, y1, x2, y2]` بالبكسل. ويُجهَّز الصوت بمعدل العينات `sample_rate` المذكور في الخطة (الأداة
  لا تعيد التحويل؛ المحوّلات تحوّل إلى معدل نموذجها).
- سجّل `source` و`license` لكل عنصر. والتسميات تأتي من المصدر (تسميات المجموعة أو أسماء تصنيفات ويكيميديا كومنز)،
  لا من التخمين.
- جمّد ملف الفهرسة بعد وجود نتائج عليه. فالملف المعدَّل له `sha256` جديد، ولا تعود النتائج القديمة قابلة للمقارنة.

[datasets.ar.md](datasets.ar.md) يسرد المجموعات التي ننوي بناءها وتراخيصها.

</div>
