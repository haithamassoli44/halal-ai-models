#!/usr/bin/env python3
"""Validate data/models/**.yaml and regenerate every generated section.

    python scripts/build.py           # validate + write
    python scripts/build.py --check   # validate + fail if any generated file is stale (CI)

Generated text lives between `<!-- BEGIN GENERATED: name -->` and `<!-- END GENERATED: name -->`.
Only PyYAML is needed.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

ICON_DIR = ROOT / "site" / "icons"
ICON_ROOT = "@icons@/"  # replaced by the path from each generated file to site/icons/

TIERS = ["phone", "browser", "cpu", "gpu", "server"]
TIER_ICON = {"phone": "smartphone", "browser": "globe", "cpu": "cpu", "gpu": "gpu", "server": "server"}
TIER_NAME = {
    "en": {"phone": "Phone", "browser": "Browser", "cpu": "Desktop CPU", "gpu": "GPU / Apple silicon", "server": "Server GPU"},
    "ar": {"phone": "الهاتف", "browser": "المتصفح", "cpu": "معالج الحاسوب", "gpu": "بطاقة رسوميات / Apple silicon", "server": "خادم"},
}
LEVELS = {"good": "circle-check", "ok": "circle-alert", "no": "circle-x", "?": "circle-help"}
LEVEL_NAME = {
    "en": {"good": "Practical", "ok": "Works with caveats", "no": "Not practical", "?": "Unknown"},
    "ar": {"good": "عملي", "ok": "يعمل مع قيود", "no": "غير عملي", "?": "غير معروف"},
}
STATUSES = ["shipped", "measured", "candidate", "rejected"]
STATUS_NAME = {
    "en": {"shipped": "Shipped", "measured": "Measured", "candidate": "Candidate", "rejected": "Rejected"},
    "ar": {"shipped": "مستخدم فعليًا", "measured": "مُقاس", "candidate": "مرشّح", "rejected": "مرفوض"},
}
STATUS_ICON = {"shipped": "package-check", "measured": "gauge", "candidate": "circle-dashed", "rejected": "ban"}
PRIORITIES = ["high", "medium", "low"]
PRIORITY_NAME = {"en": {"high": "High", "medium": "Medium", "low": "Low"}, "ar": {"high": "عالية", "medium": "متوسطة", "low": "منخفضة"}}
LICENSE_CLASSES = ["permissive", "custom", "copyleft", "non-commercial", "unclear", "proprietary"]
LICENSE_ICON = {"permissive": None, "custom": "file-text", "copyleft": "copyleft", "non-commercial": "no-commercial",
                "unclear": "file-question", "proprietary": "lock"}
LICENSE_NAME = {
    "en": {"permissive": "Permissive", "custom": "Custom terms", "copyleft": "Copyleft", "non-commercial": "Non-commercial",
           "unclear": "Unclear", "proprietary": "Proprietary"},
    "ar": {"permissive": "متساهل", "custom": "شروط خاصة", "copyleft": "حقوق متروكة (copyleft)", "non-commercial": "غير تجاري",
           "unclear": "غير واضح", "proprietary": "مغلق"},
}
CAVEAT_ICON = "triangle-alert"
FORMATS = {
    "pytorch", "onnx", "tflite", "coreml", "tfjs", "transformers-js", "mediapipe", "openvino", "ncnn", "mnn",
    "ggml", "mlx", "caffe", "tensorflow", "paddle", "api", "cpp", "safetensors", "jax", "keras", "wasm",
}
LINK_KEYS = {"code", "weights", "paper", "demo", "onnx", "tflite", "coreml", "web", "docs"}
PLATFORMS = ["apple", "android", "web", "windows"]
PLATFORM_ICON = {"apple": "apple", "android": "android", "web": "compass", "windows": "windows"}
PLATFORM_NAME = {
    "en": {"apple": "Apple (iOS, iPadOS, macOS)", "android": "Android", "web": "Browser built-in", "windows": "Windows"},
    "ar": {"apple": "Apple (iOS وiPadOS وmacOS)", "android": "أندرويد", "web": "مدمج في المتصفح", "windows": "ويندوز"},
}
DELIVERIES = ["os", "play-services", "sdk", "browser"]
DELIVERY_NAME = {
    "en": {"os": "In the OS", "play-services": "Google Play services", "sdk": "Bundled by the vendor SDK", "browser": "In the browser"},
    "ar": {"os": "داخل نظام التشغيل", "play-services": "خدمات Google Play", "sdk": "مضمَّن في حزمة المطوّر", "browser": "داخل المتصفح"},
}
ID_RE = re.compile(r"^[a-z0-9][a-z0-9.-]*[a-z0-9]$")

T = {
    "en": {
        "model": "Model", "type": "Type", "size": "Size", "quality": "Headline result", "license": "Licence",
        "status": "Status", "tier": "Device", "pick": "Recommended", "none": "—", "links": "Links",
        "results": "Reported results", "speed": "Speed", "used_in": "Used in", "caveats": "Caveats",
        "params": "M params", "category": "Category", "models": "Models", "priority": "Priority",
        "why": "Runs on", "input": "Input", "formats": "Formats", "builtin": "Built in", "requires": "Requires",
        "delivery": "Delivery",
    },
    "ar": {
        "model": "النموذج", "type": "النوع", "size": "الحجم", "quality": "أبرز نتيجة", "license": "الترخيص",
        "status": "الحالة", "tier": "الجهاز", "pick": "المقترح", "none": "—", "links": "روابط",
        "results": "نتائج منشورة", "speed": "السرعة", "used_in": "استُخدم في", "caveats": "تنبيهات",
        "params": "مليون معامل", "category": "الفئة", "models": "النماذج", "priority": "الأولوية",
        "why": "يعمل على", "input": "المدخلات", "formats": "الصيغ", "builtin": "مدمج", "requires": "يتطلب",
        "delivery": "مصدره",
    },
}


class Invalid(Exception):
    pass


# ---------------------------------------------------------------- loading

def load_categories() -> list[dict]:
    cats = yaml.safe_load((DATA / "categories.yaml").read_text(encoding="utf-8"))
    for c in cats:
        if not (ROOT / "categories" / c["dir"]).is_dir():
            raise Invalid(f"categories/{c['dir']} is missing")
        if not (ICON_DIR / f"{c['icon']}.svg").is_file():
            raise Invalid(f"category {c['id']}: icon site/icons/{c['icon']}.svg is missing")
    return cats


def load_models(cats: list[dict]) -> list[dict]:
    by_id = {c["id"]: c for c in cats}
    models, errors, seen = [], [], set()
    for path in sorted((DATA / "models").glob("*/*.yaml")):
        rel = path.relative_to(ROOT)
        try:
            m = yaml.safe_load(path.read_text(encoding="utf-8"))
            validate(m, path, by_id)
            if m["id"] in seen:
                raise Invalid(f"duplicate id {m['id']}")
            seen.add(m["id"])
            models.append(m)
        except (Invalid, yaml.YAMLError) as e:
            errors.append(f"{rel}: {e}")
    if errors:
        raise Invalid("\n".join(errors))
    return models


def validate(m: dict, path: Path, cats: dict) -> None:
    if not isinstance(m, dict):
        raise Invalid("not a mapping")
    for key in ["id", "name", "category", "subtask", "links", "license", "runs_on", "status", "test_priority", "summary"]:
        if key not in m or m[key] in (None, "", [], {}):
            raise Invalid(f"missing `{key}`")
    if not ID_RE.match(m["id"]) or path.stem != m["id"]:
        raise Invalid(f"id `{m['id']}` must be lowercase letters, digits, dots and dashes, and equal the file name")
    if path.parent.name != m["category"] or m["category"] not in cats:
        raise Invalid(f"category `{m['category']}` must exist and match the folder")
    if m["subtask"] not in cats[m["category"]]["subtasks"]:
        raise Invalid(f"subtask `{m['subtask']}` is not one of {list(cats[m['category']]['subtasks'])}")
    if not isinstance(m["links"], dict) or not set(m["links"]) <= LINK_KEYS:
        raise Invalid(f"links keys must be from {sorted(LINK_KEYS)}")
    for k, v in m["links"].items():
        if not str(v).startswith("http"):
            raise Invalid(f"links.{k} is not a URL")
    lic = m["license"]
    if lic.get("class") not in LICENSE_CLASSES:
        raise Invalid(f"license.class must be one of {LICENSE_CLASSES}")
    ro = m["runs_on"]
    for t in TIERS:
        if ro.get(t) is False:  # YAML 1.1 reads a bare `no` as false
            ro[t] = "no"
        if str(ro.get(t)) not in LEVELS:
            raise Invalid(f"runs_on.{t} must be one of {list(LEVELS)}")
    if m["status"] not in STATUSES:
        raise Invalid(f"status must be one of {STATUSES}")
    if m["test_priority"] not in PRIORITIES:
        raise Invalid(f"test_priority must be one of {PRIORITIES}")
    for f in m.get("formats") or []:
        if f not in FORMATS:
            raise Invalid(f"unknown format `{f}`")
    for t in m.get("pick") or []:
        if t not in TIERS:
            raise Invalid(f"pick tier `{t}` unknown")
    for key in ["summary", "caveats"]:
        if key in m and m[key] is not None:
            if not (m[key].get("en") and m[key].get("ar")):
                raise Invalid(f"`{key}` needs both en and ar")
    for key in ["quality", "speed"]:
        for q in m.get(key) or []:
            if "value" not in q:
                raise Invalid(f"{key} entry without value")
    if "builtin" in m:
        b = m["builtin"]
        if not isinstance(b, dict) or not b.get("platforms") or not set(b["platforms"]) <= set(PLATFORMS):
            raise Invalid(f"builtin.platforms must be a list from {PLATFORMS}")
        if b.get("delivery") not in DELIVERIES:
            raise Invalid(f"builtin.delivery must be one of {DELIVERIES}")
        if not b.get("requires"):
            raise Invalid("builtin.requires is missing")
    for u in m.get("used_in") or []:
        if u.get("role") not in ("shipped", "measured", "rejected"):
            raise Invalid("used_in.role must be shipped | measured | rejected")


# ---------------------------------------------------------------- helpers

def lightest(m: dict) -> str | None:
    """First tier rated good, else first rated ok, else None (unknown everywhere)."""
    for level in ("good", "ok"):
        for t in TIERS:
            if str(m["runs_on"].get(t)) == level:
                return t
    return None


def sort_key(m: dict):
    tier = lightest(m)
    return (TIERS.index(tier) if tier else len(TIERS), STATUSES.index(m["status"]), m["name"].lower())


def cell(s) -> str:
    return str(s).replace("|", "\\|").replace("\n", " ").strip()


def icon(name: str, label: str) -> str:
    """An <img> for site/icons/<name>.svg; `label` is its alt text and tooltip."""
    return f'<img src="{ICON_ROOT}{name}.svg" width="16" height="16" alt="{label}" title="{label}">'


def tier_icon(t: str, lang: str) -> str:
    return icon(TIER_ICON[t], TIER_NAME[lang][t])


def level_icon(level: str, lang: str) -> str:
    return icon(LEVELS[level], LEVEL_NAME[lang][level])


def status_text(status: str, lang: str) -> str:
    return f"{icon(STATUS_ICON[status], STATUS_NAME[lang][status])} {STATUS_NAME[lang][status]}"


def platform_icon(p: str, lang: str) -> str:
    return icon(PLATFORM_ICON[p], PLATFORM_NAME[lang][p])


def cat_icon(c: dict, lang: str) -> str:
    return icon(c["icon"], c["name"][lang])


def fmt_size(m: dict) -> str:
    s = m.get("size") or {}
    parts = []
    if s.get("params_m") is not None:
        parts.append(f"{s['params_m']}M")
    if s.get("file_mb") is not None:
        parts.append(f"{s['file_mb']} MB")
    return " · ".join(parts) or "—"


def fmt_quality(q: dict | None) -> str:
    if not q:
        return "—"
    out = f"{q.get('metric', '')} {q['value']}".strip()
    if q.get("dataset"):
        out += f" ({q['dataset']})"
    return out


def fmt_license(m: dict, lang: str) -> str:
    lic = m["license"]
    code, weights = lic.get("code"), lic.get("weights")
    text = code if (not weights or weights == code) else f"{code} / {weights}"
    flag = LICENSE_ICON[lic["class"]]
    return f"{text or '?'}" + (f" {icon(flag, LICENSE_NAME[lang][lic['class']])}" if flag else "")


def badges(m: dict, lang: str) -> str:
    """Platform icons for built-in APIs, after the model name."""
    b = m.get("builtin")
    return " " + "".join(platform_icon(x, lang) for x in b["platforms"]) if b else ""


def name_link(m: dict, lang: str) -> str:
    return f"[{cell(m['name'])}](#{m['id']}){badges(m, lang)}"


def tier_cells(m: dict, lang: str) -> str:
    return " | ".join(level_icon(str(m["runs_on"][t]), lang) for t in TIERS)


def link_md(url: str) -> str:
    return url if url.startswith("http") else url


# ---------------------------------------------------------------- generators

def category_table(models: list[dict], cat: dict, lang: str) -> str:
    t = T[lang]
    head = [t["model"], t["type"], *[tier_icon(x, lang) for x in TIERS], t["size"], t["quality"], t["license"], t["status"]]
    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    for m in sorted(models, key=sort_key):
        row = [
            name_link(m, lang),
            cell(cat["subtasks"][m["subtask"]][lang]),
            tier_cells(m, lang),
            cell(fmt_size(m)),
            cell(fmt_quality((m.get("quality") or [None])[0])),
            cell(fmt_license(m, lang)),
            status_text(m["status"], lang),
        ]
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)


def by_tier_lists(models: list[dict], lang: str) -> str:
    """Models grouped by the lightest device they run well on."""
    out = []
    for tier in TIERS:
        group = [m for m in sorted(models, key=sort_key) if lightest(m) == tier]
        if not group:
            continue
        names = ", ".join(name_link(m, lang) for m in group)
        out.append(f"- {tier_icon(tier, lang)} **{TIER_NAME[lang][tier]}**: {names}")
    unknown = [m for m in sorted(models, key=sort_key) if lightest(m) is None]
    if unknown:
        label = "Unknown (no released weights or no reports yet)" if lang == "en" else "غير معروف (لا أوزان منشورة أو لا تقارير بعد)"
        out.append(f"- {level_icon('?', lang)} **{label}**: " + ", ".join(name_link(m, lang) for m in unknown))
    return "\n".join(out)


def picks_table(models: list[dict], lang: str) -> str:
    t = T[lang]
    lines = [f"| {t['tier']} | {t['pick']} |", "|---|---|"]
    for tier in TIERS:
        chosen = [m for m in models if tier in (m.get("pick") or [])]
        names = ", ".join(name_link(m, lang) for m in chosen) or t["none"]
        lines.append(f"| {tier_icon(tier, lang)} {TIER_NAME[lang][tier]} | {names} |")
    return "\n".join(lines)


def details(models: list[dict], cat: dict, lang: str) -> str:
    t = T[lang]
    blocks = []
    for m in sorted(models, key=sort_key):
        b = [f'<a id="{m["id"]}"></a>', "", f"### {m['name']}", ""]
        meta = [cat["subtasks"][m["subtask"]][lang]]
        if m.get("org"):
            meta.append(cell(m["org"]))
        if m.get("year"):
            meta.append(str(m["year"]))
        meta.append(status_text(m["status"], lang))
        b.append(" · ".join(meta))
        b.append("")
        b.append(m["summary"][lang].strip())
        b.append("")
        runs = " · ".join(f"{tier_icon(x, lang)} {level_icon(str(m['runs_on'][x]), lang)}" for x in TIERS)
        rows = [(t["why"], runs), (t["size"], fmt_size(m) + (f" ({m['size']['note']})" if (m.get('size') or {}).get('note') else ""))]
        if m.get("builtin"):
            bi = m["builtin"]
            rows.append((t["builtin"], " · ".join(f"{platform_icon(x, lang)} {PLATFORM_NAME[lang][x]}" for x in bi["platforms"])
                         + f" — {DELIVERY_NAME[lang][bi['delivery']]}; {bi['requires']}"))
        if m.get("input"):
            rows.append((t["input"], m["input"]))
        if m.get("formats"):
            rows.append((t["formats"], ", ".join(m["formats"])))
        lic = fmt_license(m, lang) + (f" — {m['license']['note']}" if m["license"].get("note") else "")
        rows.append((t["license"], lic))
        rows.append((t["links"], " · ".join(f"[{k}]({v})" for k, v in m["links"].items())))
        b.append(f"| | |\n|---|---|")
        for k, v in rows:
            b.append(f"| {k} | {cell(v)} |")
        b.append("")
        for key, label in (("quality", t["results"]), ("speed", t["speed"])):
            items = m.get(key) or []
            if not items:
                continue
            b.append(f"**{label}**")
            b.append("")
            for q in items:
                if key == "quality":
                    line = fmt_quality(q)
                else:
                    line = f"{q.get('device', '?')}: {q['value']}"
                if q.get("note"):
                    line += f" — {q['note']}"
                if q.get("source"):
                    line += f" · [source]({q['source']})" if lang == "en" else f" · [المصدر]({q['source']})"
                b.append(f"- {line}")
            b.append("")
        if m.get("used_in"):
            b.append(f"**{t['used_in']}**: " + ", ".join(
                (f"[{u['project']}]({u['link']})" if u.get("link") else u["project"]) + f" ({STATUS_NAME[lang].get(u['role'], u['role'])})"
                for u in m["used_in"]))
            b.append("")
        if m.get("caveats"):
            b.append(f"> {icon(CAVEAT_ICON, t['caveats'])} **{t['caveats']}**: {m['caveats'][lang].strip()}")
            b.append("")
        blocks.append("\n".join(b))
    return "\n".join(blocks).rstrip()


def root_overview(models: list[dict], cats: list[dict], lang: str) -> str:
    t = T[lang]
    head = [t["category"], t["models"], *[tier_icon(x, lang) for x in TIERS]]
    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    for c in cats:
        ms = [m for m in models if m["category"] == c["id"]]
        counts = [str(sum(1 for m in ms if m["runs_on"][x] == "good")) for x in TIERS]
        readme = "README.md" if lang == "en" else "README.ar.md"
        lines.append(f"| {cat_icon(c, lang)} [{c['name'][lang]}](categories/{c['dir']}/{readme}) | {len(ms)} | " + " | ".join(counts) + " |")
    total = len(models)
    lines.append(f"| **{'Total' if lang == 'en' else 'المجموع'}** | **{total}** |" + " |" * len(TIERS))
    return "\n".join(lines)


def root_picks(models: list[dict], cats: list[dict], lang: str) -> str:
    t = T[lang]
    head = [t["category"], *[f"{tier_icon(x, lang)} {TIER_NAME[lang][x]}" for x in TIERS]]
    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    readme = "README.md" if lang == "en" else "README.ar.md"
    for c in cats:
        row = [f"{cat_icon(c, lang)} {c['name'][lang]}"]
        for x in TIERS:
            chosen = [m for m in models if m["category"] == c["id"] and x in (m.get("pick") or [])]
            row.append(", ".join(f"[{cell(m['name'])}](categories/{c['dir']}/{readme}#{m['id']}){badges(m, lang)}" for m in chosen) or "—")
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)


def test_queue(models: list[dict], cats: list[dict], lang: str) -> str:
    t = T[lang]
    readme = "README.md" if lang == "en" else "README.ar.md"
    cat_by = {c["id"]: c for c in cats}
    out = []
    for p in PRIORITIES:
        group = [m for m in models if m["test_priority"] == p]
        if not group:
            continue
        out.append(f"### {t['priority']}: {PRIORITY_NAME[lang][p]} ({len(group)})")
        out.append("")
        out.append(f"| {t['category']} | {t['model']} | {t['status']} | " + " | ".join(tier_icon(x, lang) for x in TIERS) + f" | {t['license']} |")
        out.append("|" + "---|" * (4 + len(TIERS)))
        for m in sorted(group, key=lambda m: ([c["id"] for c in cats].index(m["category"]), sort_key(m))):
            c = cat_by[m["category"]]
            out.append(
                f"| {cat_icon(c, lang)} {c['name'][lang]} | [{cell(m['name'])}](../categories/{c['dir']}/{readme}#{m['id']}){badges(m, lang)} | "
                f"{status_text(m['status'], lang)} | {tier_cells(m, lang)} | {cell(fmt_license(m, lang))} |")
        out.append("")
    return "\n".join(out).rstrip()


def builtin_lists(models: list[dict], cats: list[dict], lang: str) -> str:
    t = T[lang]
    readme = "README.md" if lang == "en" else "README.ar.md"
    order = [c["id"] for c in cats]
    cat_by = {c["id"]: c for c in cats}
    out = []
    for pf in PLATFORMS:
        group = [m for m in models if pf in ((m.get("builtin") or {}).get("platforms") or [])]
        if not group:
            continue
        out.append(f'<a id="{pf}"></a>')
        out.append("")
        out.append(f"### {platform_icon(pf, lang)} {PLATFORM_NAME[lang][pf]} ({len(group)})")
        out.append("")
        out.append(f"| {t['category']} | {t['model']} | {t['delivery']} | {t['requires']} | " + " | ".join(tier_icon(x, lang) for x in TIERS)
                   + f" | {t['status']} |")
        out.append("|" + "---|" * (5 + len(TIERS)))
        for m in sorted(group, key=lambda m: (order.index(m["category"]), sort_key(m))):
            c = cat_by[m["category"]]
            bi = m["builtin"]
            out.append(f"| {cat_icon(c, lang)} {c['name'][lang]} | [{cell(m['name'])}](../categories/{c['dir']}/{readme}#{m['id']}) | "
                       f"{DELIVERY_NAME[lang][bi['delivery']]} | {cell(bi['requires'])} | {tier_cells(m, lang)} | "
                       f"{status_text(m['status'], lang)} |")
        out.append("")
    return "\n".join(out).rstrip()


def builtin_coverage(models: list[dict], cats: list[dict], lang: str) -> str:
    """Category x platform grid: links to the built-in models, or — when the platform ships nothing."""
    t = T[lang]
    readme = "README.md" if lang == "en" else "README.ar.md"
    head = [t["category"], *[f"{platform_icon(x, lang)} {PLATFORM_NAME[lang][x]}" for x in PLATFORMS]]
    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    for c in cats:
        row = [f"{cat_icon(c, lang)} {c['name'][lang]}"]
        for pf in PLATFORMS:
            ms = sorted((m for m in models if m["category"] == c["id"] and pf in ((m.get("builtin") or {}).get("platforms") or [])),
                        key=sort_key)
            row.append(", ".join(f"[{cell(m['name'])}](../categories/{c['dir']}/{readme}#{m['id']})" for m in ms) or "—")
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)


def license_flags(models: list[dict], cats: list[dict], lang: str) -> str:
    t = T[lang]
    readme = "README.md" if lang == "en" else "README.ar.md"
    cat_by = {c["id"]: c for c in cats}
    order = [c["id"] for c in cats]
    flagged = [m for m in models if m["license"]["class"] != "permissive"]
    if not flagged:
        return t["none"]
    lines = [f"| {t['model']} | {t['category']} | {t['license']} | {'Note' if lang == 'en' else 'ملاحظة'} |", "|---|---|---|---|"]
    for m in sorted(flagged, key=lambda m: (LICENSE_CLASSES.index(m["license"]["class"]), order.index(m["category"]), m["name"].lower())):
        c = cat_by[m["category"]]
        lines.append(f"| [{cell(m['name'])}](../categories/{c['dir']}/{readme}#{m['id']}) | {cat_icon(c, lang)} {c['name'][lang]} | "
                     f"{cell(fmt_license(m, lang))} | {cell(m['license'].get('note') or '')} |")
    return "\n".join(lines)


# ---------------------------------------------------------------- writing

MARK = re.compile(r"(<!-- BEGIN GENERATED: (?P<name>[\w-]+) -->\n)(.*?)(<!-- END GENERATED: (?P=name) -->)", re.S)


def fill(text: str, sections: dict[str, str], path: Path) -> str:
    found = set()

    def repl(mo):
        name = mo.group("name")
        if name not in sections:
            raise Invalid(f"{path.relative_to(ROOT)}: unknown generated section `{name}`")
        found.add(name)
        return mo.group(1) + sections[name].replace(ICON_ROOT, icons) + "\n" + mo.group(4)

    icons = os.path.relpath(ICON_DIR, path.parent).replace(os.sep, "/") + "/"

    new = MARK.sub(repl, text)
    missing = set(sections) - found
    if missing:
        raise Invalid(f"{path.relative_to(ROOT)}: missing markers for {sorted(missing)}")
    return new


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="fail if generated files are out of date")
    args = ap.parse_args()
    try:
        cats = load_categories()
        models = load_models(cats)
    except Invalid as e:
        print(f"invalid data:\n{e}", file=sys.stderr)
        return 1

    known = {m["id"] for m in models}
    missing = []
    for plan in sorted((ROOT / "bench" / "plans").glob("*.yaml")):
        for entry in (yaml.safe_load(plan.read_text(encoding="utf-8")) or {}).get("models") or []:
            if entry.get("id") not in known:
                missing.append(f"{plan.relative_to(ROOT)}: model `{entry.get('id')}` has no file in data/models/")
    if missing:
        print("bench plans reference unknown models:\n" + "\n".join(missing), file=sys.stderr)
        return 1

    outputs: dict[Path, str] = {}
    note = {lang: "<sub>" + ("Generated from `data/models/` by `scripts/build.py`. " if lang == "en" else "مولَّد من `data/models/` بواسطة `scripts/build.py`. ")
            + " ".join(platform_icon(x, lang) for x in PLATFORMS)
            + (" built into Apple / Android / the browser / Windows. " if lang == "en" else " مدمج في Apple / أندرويد / المتصفح / ويندوز. ")
            + " · ".join(f"{level_icon(x, lang)} {LEVEL_NAME[lang][x]}" for x in LEVELS)
            + (". Licence: " if lang == "en" else ". الترخيص: ")
            + " · ".join(f"{icon(LICENSE_ICON[x], LICENSE_NAME[lang][x])} {LICENSE_NAME[lang][x]}" for x in LICENSE_CLASSES if LICENSE_ICON[x])
            + ".</sub>" for lang in ("en", "ar")}
    try:
        for c in cats:
            ms = [m for m in models if m["category"] == c["id"]]
            for lang, fname in (("en", "README.md"), ("ar", "README.ar.md")):
                p = ROOT / "categories" / c["dir"] / fname
                outputs[p] = fill(p.read_text(encoding="utf-8"), {
                    "picks": picks_table(ms, lang),
                    "by-tier": by_tier_lists(ms, lang),
                    "table": category_table(ms, c, lang) + "\n\n" + note[lang],
                    "details": details(ms, c, lang),
                }, p)
        for lang, fname in (("en", "README.md"), ("ar", "README.ar.md")):
            p = ROOT / fname
            outputs[p] = fill(p.read_text(encoding="utf-8"), {
                "overview": root_overview(models, cats, lang),
                "picks": root_picks(models, cats, lang),
            }, p)
        for lang, fname in (("en", "test-queue.md"), ("ar", "test-queue.ar.md")):
            p = ROOT / "docs" / fname
            outputs[p] = fill(p.read_text(encoding="utf-8"), {"queue": test_queue(models, cats, lang)}, p)
        for lang, fname in (("en", "built-in.md"), ("ar", "built-in.ar.md")):
            p = ROOT / "docs" / fname
            outputs[p] = fill(p.read_text(encoding="utf-8"), {"coverage": builtin_coverage(models, cats, lang), "platforms": builtin_lists(models, cats, lang)}, p)
        for lang, fname in (("en", "licenses.md"), ("ar", "licenses.ar.md")):
            p = ROOT / "docs" / fname
            outputs[p] = fill(p.read_text(encoding="utf-8"), {"flags": license_flags(models, cats, lang)}, p)
    except Invalid as e:
        print(e, file=sys.stderr)
        return 1

    site = {
        "categories": cats,
        "platforms": [{"id": x, "icon": PLATFORM_ICON[x], "name": {l: PLATFORM_NAME[l][x] for l in ("en", "ar")}} for x in PLATFORMS],
        "deliveries": {l: DELIVERY_NAME[l] for l in ("en", "ar")},
        "tiers": [{"id": x, "icon": TIER_ICON[x], "name": {l: TIER_NAME[l][x] for l in ("en", "ar")}} for x in TIERS],
        "levels": [{"id": x, "icon": LEVELS[x], "name": {l: LEVEL_NAME[l][x] for l in ("en", "ar")}} for x in LEVELS],
        "statuses": [{"id": x, "icon": STATUS_ICON[x], "name": {l: STATUS_NAME[l][x] for l in ("en", "ar")}} for x in STATUSES],
        "licenses": [{"id": x, "icon": LICENSE_ICON[x], "name": {l: LICENSE_NAME[l][x] for l in ("en", "ar")}} for x in LICENSE_CLASSES],
        "caveat_icon": CAVEAT_ICON,
        "models": [dict(m, lightest=lightest(m)) for m in sorted(models, key=lambda m: (m["category"], sort_key(m)))],
    }
    outputs[ROOT / "site" / "models.json"] = json.dumps(site, ensure_ascii=False, indent=1, default=str) + "\n"

    stale = []
    for p, text in outputs.items():
        old = p.read_text(encoding="utf-8") if p.exists() else None
        if old != text:
            stale.append(p.relative_to(ROOT))
            if not args.check:
                p.write_text(text, encoding="utf-8")
    if args.check and stale:
        print("out of date, run `python scripts/build.py`:\n  " + "\n  ".join(map(str, stale)), file=sys.stderr)
        return 1
    print(f"{len(models)} models in {len(cats)} categories; {'checked' if args.check else 'wrote'} {len(outputs)} files"
          + (f" ({len(stale)} changed)" if not args.check else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
