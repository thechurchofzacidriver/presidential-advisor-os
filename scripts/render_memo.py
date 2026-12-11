#!/usr/bin/env python3
"""Render a Presidential Decision Memo (Markdown, §10 schema) into a styled, self-contained HTML page.

Usage: python3 scripts/render_memo.py memo.md [-o memo.html] [--fragment]
- Markdown stays the source of truth; this only dresses it. No content is added or changed.
- Fonts are embedded from assets/fonts/*.woff2 when present (falls back to Tahoma).
- --fragment emits only the <article> (for embedding in another page).
Dependency-free: a small Markdown subset (headings, bold, code, lists, tables, blockquotes).
"""
import argparse, base64, html, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FA_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
# section number -> room color (Az-No palette); text on each is ivory (contrast >= 4.5)
SEC_COLOR = {"0": "#3B1F33", "10": "#556B7A", "1": "#B3301C", "2": "#1A2B63", "3": "#33393F", "3.5": "#5E5420", "۳٫۵": "#5E5420",
             "4": "#4A4E8C", "5": "#2F5242", "6": "#7A5A2B", "7": "#3B1F33", "8": "#5A2A3F", "9": "#556B7A"}
FA2EN = str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r'<code>\1</code>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![*\w])\*([^*\n]+?)\*(?!\*)", r"<em>\1</em>", t)
    t = re.sub(r"\{\{([^}]+)\}\}", r'<span class="gap">\1</span>', t)
    return t


def faify(s):
    # Persian digits only outside tags/code
    parts = re.split(r"(<[^>]+>|<code>.*?</code>)", s)
    return "".join(p if p.startswith("<") else p.translate(FA_DIGITS) for p in parts)


def md_to_html(md):
    lines = md.splitlines()
    out, i, header, title = [], 0, [], ""
    sec_open = False
    while i < len(lines):
        l = lines[i].rstrip()
        if l.startswith("# "):
            title = l[2:].strip(); i += 1
            while i < len(lines) and lines[i].startswith("**"):
                m = re.match(r"\*\*(.+?):\*\*\s*(.*)", lines[i])
                if m: header.append((m.group(1), m.group(2)))
                i += 1
            continue
        if l.startswith("## "):
            if sec_open: out.append("</section>")
            h = l[3:].strip()
            num = re.match(r"([0-9۰-۹]+(?:[.٫][0-9۰-۹]+)?)", h)
            key = num.group(1).translate(FA2EN).replace("٫", ".") if num else ""
            col = SEC_COLOR.get(key, "#3B1F33")
            kind = {"0": " plain", "1": " bl", "10": " gl"}.get(key, "")
            out.append(f'<section class="ms{kind}" style="--c:{col}"><h2>{inline(h)}</h2>'); sec_open = True
            i += 1; continue
        if l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            if len(rows) > 1 and set("".join(rows[1])) <= set("-: "):
                head, body = rows[0], rows[2:]
            else:
                head, body = None, rows
            t = ['<div class="tw"><table>']
            if head: t.append("<thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead>")
            t.append("<tbody>" + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body) + "</tbody></table></div>")
            out.append("".join(t)); continue
        if l.startswith(">"):
            q = []
            while i < len(lines) and lines[i].startswith(">"):
                q.append(inline(lines[i].lstrip("> ").strip())); i += 1
            out.append("<blockquote>" + "<br>".join(q) + "</blockquote>"); continue
        if re.match(r"^\s*[-*] ", l):
            items = []
            while i < len(lines) and re.match(r"^\s*[-*] ", lines[i]):
                item_text = re.sub(r"^\s*[-*] ", "", lines[i])
                items.append(f"<li>{inline(item_text)}</li>"); i += 1
            out.append("<ul>" + "".join(items) + "</ul>"); continue
        if l.strip():
            out.append(f"<p>{inline(l)}</p>")
        i += 1
    if sec_open: out.append("</section>")
    return title, header, "\n".join(out)


CONF_KEYS = ("اطمینان کل", "OVERALL CONFIDENCE")
CLS_KEYS = ("طبقه‌بندی", "CLASSIFICATION")


def verdict_class(header):
    conf = next((v for k, v in header if k in CONF_KEYS), "")
    for word, cls in (("بالا", "hi"), ("متوسط", "md"), ("پایین", "lo"), ("HIGH", "hi"), ("MEDIUM", "md"), ("LOW", "lo")):
        if conf.startswith(word): return cls
    return "md"


CSS = """
@font-face{font-family:Vz;src:url(data:font/woff2;base64,__R__) format("woff2");font-weight:400}
@font-face{font-family:Vz;src:url(data:font/woff2;base64,__B__) format("woff2");font-weight:700}
@font-face{font-family:Vz;src:url(data:font/woff2;base64,__K__) format("woff2");font-weight:900}
.memo{--plum:#3B1F33;--ivory:#F7F2EA;--gold:#C9A465;--goldl:#E9D3A6;--orange:#F2531D;--aub:#241020;
 font-family:Vz,Tahoma,sans-serif;direction:rtl;background:var(--ivory);color:var(--plum);line-height:1.9;font-size:16px;max-width:900px;margin:0 auto}
.memo *{box-sizing:border-box}
.mh{background:var(--plum);color:var(--ivory);padding:36px 36px 28px;border-bottom:4px solid var(--gold)}
.mh .cls{display:inline-block;border:1px solid var(--goldl);color:var(--goldl);font-size:13px;font-weight:700;padding:0 10px;border-radius:2px}
.mh h1{font-size:clamp(26px,4vw,38px);font-weight:900;line-height:1.3;margin:14px 0 18px}
.mh dl{display:grid;grid-template-columns:max-content 1fr;gap:4px 18px;font-size:14px;margin:0}
.mh dt{color:var(--goldl);font-weight:700}.mh dd{margin:0}
.badge{display:inline-block;padding:2px 12px;border-radius:2px;font-weight:900}
.badge.lo{background:var(--orange);color:var(--aub)}.badge.md{background:var(--goldl);color:var(--aub)}.badge.hi{background:#2F5242;color:var(--ivory)}
.ms{border-inline-start:8px solid var(--c);padding:24px 30px;margin:0;background:#fff;border-bottom:1px solid #E6DCCF}
.ms h2{font-size:20px;font-weight:900;color:var(--c);margin:0 0 12px}
.ms.bl{background:var(--c);color:var(--ivory)}.ms.bl h2{color:var(--goldl)}.ms.bl li{font-size:17px}
.ms.plain{background:var(--ivory);border:3px solid var(--gold);border-inline-start-width:8px;font-size:18px;line-height:2.1}
.ms.plain h2{font-size:24px}.ms.plain li{margin-bottom:6px}
.ms.gl{background:#F4F1EC;font-size:14px}
.ms em{color:#5A4E46}.ms.bl em{color:var(--goldl)}
.ms ul{margin:0;padding-inline-start:20px}.ms p{margin:0 0 10px}
.tw{overflow-x:auto;margin:10px 0}
.ms table{width:100%;border-collapse:collapse;font-size:14px}
.ms th{text-align:start;background:var(--c);color:var(--ivory);padding:8px 10px;font-weight:700}
.ms td{padding:8px 10px;border-bottom:1px solid #E6DCCF;vertical-align:top}
.ms code{font-family:ui-monospace,Consolas,monospace;font-size:12px;direction:ltr;unicode-bidi:isolate;border:1px solid currentColor;padding:0 5px;border-radius:2px}
.ms blockquote{margin:0;padding:12px 18px;border-inline-start:4px solid var(--gold);background:var(--ivory)}
.gap{background:#FBE3D8;color:#7A2410;padding:0 6px;border-radius:2px;font-weight:700}
.mf{background:var(--plum);color:var(--goldl);font-size:12px;padding:14px 30px}
@media print{.memo{max-width:none}.ms{break-inside:avoid}.mh,.ms.bl,.ms.plain,.ms th,.badge{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
"""


def font_b64(name):
    p = os.path.join(ROOT, "assets", "fonts", f"Vazirmatn-{name}.woff2")
    return base64.b64encode(open(p, "rb").read()).decode() if os.path.exists(p) else ""


def is_persian(md):
    """v6: a memo is RTL/Persian-digit only when Persian letters outnumber Latin ones."""
    fa = len(re.findall(r"[\u0600-\u06FF]", md))
    return fa >= len(re.findall(r"[A-Za-z]", md))


def render(md, fragment=False):
    fa = is_persian(md)
    title, header, body = md_to_html(md)
    vc = verdict_class(header)
    rows = []
    cls = ""
    for k, v in header:
        if k in CLS_KEYS: cls = v; continue
        val = inline(v)
        if k in CONF_KEYS:
            word, _, rest = v.partition("—")
            val = f'<span class="badge {vc}">{inline(word.strip())}</span> {inline(rest.strip())}'
        rows.append(f"<dt>{inline(k)}</dt><dd>{val}</dd>")
    art = (f'<article class="memo"><header class="mh"><span class="cls">{inline(cls)}</span>'
           f'<h1>{inline(title)}</h1><dl>{"".join(rows)}</dl></header>{body}'
           f'<footer class="mf">Sovereign Governance OS · render_memo.py · متن منبع: Markdown</footer></article>')
    if fa:
        art = faify(art)
    else:
        art = art.replace("متن منبع: Markdown", "source: Markdown")
    css = (CSS if fa else CSS.replace("direction:rtl", "direction:ltr")).replace("__R__", font_b64("Regular")).replace("__B__", font_b64("Bold")).replace("__K__", font_b64("Black"))
    if fragment:
        return f"<style>{css}</style>{art}"
    lang, direction = ("fa", "rtl") if fa else ("en", "ltr")
    return (f'<!DOCTYPE html><html lang="{lang}" dir="{direction}"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1"><title>{html.escape(title)}</title>'
            f'<style>body{{margin:0;background:#E9E1D6}}{css}</style></head><body>{art}</body></html>')


FORMATS = ("html", "md", "checklist", "pdf", "docx", "pptx")
OPTIONAL_DEPS = {"pdf": ("weasyprint", "weasyprint"), "docx": ("docx", "python-docx"), "pptx": ("pptx", "python-pptx")}


class MissingDependency(Exception):
    pass


def _need(fmt):
    mod, pkg = OPTIONAL_DEPS[fmt]
    try:
        return __import__(mod)
    except Exception:
        raise MissingDependency(f"وابستگی نصب نیست: فرمت «{fmt}» به بستهٔ `{pkg}` نیاز دارد "
                                f"(pip install {pkg}). فرمت‌های بدون وابستگی: html, md, checklist.")


def _sections(md):
    """[(heading, [lines])] for every '## ' section."""
    out, cur = [], None
    for ln in md.splitlines():
        if ln.startswith("## "):
            cur = (ln[3:].strip(), []); out.append(cur)
        elif cur:
            cur[1].append(ln)
    return out


def _num(h):
    m = re.match(r"\s*([0-9۰-۹]+(?:\.[0-9۰-۹]+)?)", h)
    return m.group(1).translate(str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")) if m else None


def _rows(lines):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines if l.strip().startswith("|")]
    return [r for r in rows[1:] if not all(set(c) <= set("-: ") for c in r)]


def to_checklist(md):
    """5-10 actionable items: explicit checklist section first, then Section 7 directives, then info requests."""
    title = next((l[2:].strip() for l in md.splitlines() if l.startswith("# ")), "Memo")
    items = []
    secs = _sections(md)
    for h, ls in secs:
        if re.search(r"checklist|چک‌?لیست", h, re.I):
            items += [re.sub(r"^\s*(?:[-*]|\d+[.)])\s*(?:\[.\]\s*)?", "", l).strip() for l in ls
                      if re.match(r"^\s*(?:[-*]|\d+[.)])\s", l)]
    for h, ls in secs:
        if _num(h) == "7":
            for r in _rows(ls):
                if len(r) >= 4 and r[1]:
                    items.append(f"{r[1]} — مسئول: {r[2]} · مهلت: {r[3]}")
    for h, ls in secs:
        if _num(h) == "9":
            for l in ls:
                if re.search(r"Requests to Ministries|درخواست", l):
                    items += [x.strip() for x in re.split(r"[;؛]", l.split(":", 1)[-1].replace("**", "")) if x.strip()]
    seen, uniq = set(), []
    for it in items:
        it = re.sub(r"\{\{[^}]*\}\}", "⚠ تعیین نشده", it.replace("**", "")).strip()
        if it and it not in seen:
            seen.add(it); uniq.append(it)
    if len(uniq) < 5:
        raise ValueError(f"چک‌لیست ساخته نشد: فقط {len(uniq)} اقدام در ممو پیدا شد (حداقل ۵). "
                         "بخش ۷ (Directives) یا بخش CHECKLIST را کامل کنید.")
    uniq = uniq[:10]
    return f"# چک‌لیست اقدام — {title.lstrip('# 🚨').strip()}\n\n" + "\n".join(f"- [ ] {x}" for x in uniq) + "\n"


def to_docx(md, out):
    docx = _need("docx")
    d = docx.Document()
    for ln in md.splitlines():
        t = ln.strip()
        if not t or set(t) <= set("|-: "):
            continue
        if t.startswith("#"):
            d.add_heading(t.lstrip("#").strip().replace("**", ""), min(t.count("#", 0, 4), 3))
        else:
            d.add_paragraph(t.replace("**", "").strip("|").replace("|", " · "))
    d.save(out)


def to_pptx(md, out):
    pptx = _need("pptx")
    prs = pptx.Presentation()
    title = next((l[2:].strip() for l in md.splitlines() if l.startswith("# ")), "Memo")
    s = prs.slides.add_slide(prs.slide_layouts[0]); s.shapes.title.text = title
    for h, ls in _sections(md):
        s = prs.slides.add_slide(prs.slide_layouts[1]); s.shapes.title.text = h
        body = [l.strip().replace("**", "") for l in ls if l.strip() and not set(l.strip()) <= set("|-: ")][:8]
        s.placeholders[1].text = "\n".join(b.strip("|").replace("|", " · ")[:160] for b in body)
    prs.save(out)


def convert(md, fmt, out, fragment=False):
    if fmt == "html":
        open(out, "w", encoding="utf-8").write(render(md, fragment))
    elif fmt == "md":
        open(out, "w", encoding="utf-8").write(md)
    elif fmt == "checklist":
        open(out, "w", encoding="utf-8").write(to_checklist(md))
    elif fmt == "pdf":
        _need("pdf").HTML(string=render(md)).write_pdf(out)
    elif fmt == "docx":
        to_docx(md, out)
    elif fmt == "pptx":
        to_pptx(md, out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Render a Presidential Decision Memo (Markdown source of truth).")
    ap.add_argument("memo", nargs="?", help="memo.md (legacy positional form)")
    ap.add_argument("--input", "-i", help="memo.md (same as the positional argument)")
    ap.add_argument("-o", "--out")
    ap.add_argument("--format", "-f", choices=FORMATS, default="html",
                    help="html (default, no deps) | md (copy) | checklist (5-10 action items, no deps) | "
                         "pdf (needs weasyprint) | docx (needs python-docx) | pptx (needs python-pptx)")
    ap.add_argument("--fragment", action="store_true", help="html only: emit <style>+<article> without <html>")
    a = ap.parse_args()
    src = a.input or a.memo
    if not src:
        ap.error("an input memo is required (positional or --input)")
    ext = {"checklist": ".checklist.md", "md": ".copy.md"}.get(a.format, "." + a.format)
    out = a.out or os.path.splitext(src)[0] + ext
    try:
        convert(open(src, encoding="utf-8").read(), a.format, out, a.fragment)
    except MissingDependency as e:
        print(f"error: {e}", file=sys.stderr); sys.exit(3)
    except (ValueError, OSError) as e:
        print(f"error: {e}", file=sys.stderr); sys.exit(2)
    print(out)
