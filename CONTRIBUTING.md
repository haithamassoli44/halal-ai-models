<p align="center"><b>English</b> · <a href="#ar">العربية</a></p>

# Contributing

Thank you for helping. The point of this repo is to make choosing a model easy and honest, so the main rules are about
data quality.

## Add or update a model

1. Copy an existing file in `data/models/<category>/` and rename it to the new `id` (lowercase, dashes).
2. Fill in what you can verify. **Leave a field out rather than guess.** Every number needs a `source` link.
3. Rate `runs_on` for all five tiers with the rules in [docs/device-tiers.md](docs/device-tiers.md). Use `"?"` when you
   don't know.
4. Write `summary` (and `caveats` if any) in **both English and Arabic**. If you can't write Arabic, write the English
   and put `ar: "TODO"`; a maintainer will translate before merging.
5. Run `pip install -r requirements.txt && python scripts/build.py`. It validates the file and rewrites the tables.
6. Open a pull request with both the YAML and the regenerated files. CI runs `python scripts/build.py --check`.

The full field list is in [data/SCHEMA.md](data/SCHEMA.md). Hand-written text in the category READMEs is welcome too;
just don't edit between the `BEGIN GENERATED` / `END GENERATED` markers.

## Report a measurement

Use the "Report a measurement" issue form, or run the harness in [bench/](bench/README.md) and attach the result JSON.
Always say the device, OS, runtime and data. A number without a device is not useful here.

## Ground rules

- No copyrighted media in the repo: no video clips, songs or photos of people. Manifests and URLs only.
- Respect licences. Note non-commercial or unclear terms in `license.note`.
- Be fair to models. Say what a model is bad at, but don't drop one because it is bad at our use case; the table is
  for comparing.
- Keep the tone plain. No hype.

<a id="ar"></a>

<div dir="rtl">

# المساهمة

شكرًا لمساعدتك. غاية هذا المستودع أن يجعل اختيار النموذج سهلًا وصادقًا، ولذلك فأهم القواعد تتعلق بجودة البيانات.

## إضافة نموذج أو تحديثه

1. انسخ ملفًا موجودًا في `data/models/<الفئة>/` وسمّه بالمعرّف الجديد `id` (أحرف إنجليزية صغيرة وشرطات).
2. املأ ما تستطيع التحقق منه. **اترك الحقل فارغًا ولا تخمّن.** وكل رقم يحتاج رابطًا في `source`.
3. قيّم `runs_on` للفئات الخمس حسب قواعد [فئات الأجهزة](docs/device-tiers.ar.md). واكتب `"?"` حين لا تعرف.
4. اكتب `summary` (و`caveats` إن وُجدت) **بالعربية والإنجليزية معًا**. وإن لم تستطع الكتابة بالعربية فاكتب الإنجليزية
   وضع `ar: "TODO"`، وسيترجمها أحد المشرفين قبل الدمج.
5. شغّل `pip install -r requirements.txt && python scripts/build.py`. فهو يتحقق من الملف ويعيد كتابة الجداول.
6. افتح طلب دمج يضم ملف YAML والملفات المعاد توليدها. ويشغّل التكامل المستمر `python scripts/build.py --check`.

قائمة الحقول كاملة في [data/SCHEMA.md](data/SCHEMA.md). والنص المكتوب يدويًا في صفحات الفئات مرحّب به أيضًا، لكن لا
تعدّل ما بين علامتي `BEGIN GENERATED` و`END GENERATED`.

## الإبلاغ عن قياس

استخدم نموذج «أبلغ عن قياس» في البلاغات، أو شغّل أداة القياس في [bench/](bench/README.ar.md) وأرفق ملف النتائج JSON.
واذكر دائمًا الجهاز والنظام وبيئة التشغيل والبيانات. فالرقم بلا جهاز لا يفيد هنا.

## قواعد أساسية

- لا وسائط محفوظة الحقوق في المستودع: لا مقاطع فيديو ولا أغاني ولا صور أشخاص. ملفات الفهرسة والروابط فقط.
- احترم التراخيص. وسجّل الشروط غير التجارية أو غير الواضحة في `license.note`.
- كن منصفًا للنماذج. اذكر ما يضعف فيه النموذج، لكن لا تحذفه لأنه ضعيف في حالتنا، فالجدول للمقارنة.
- اجعل الأسلوب بسيطًا. بلا مبالغة.

</div>
