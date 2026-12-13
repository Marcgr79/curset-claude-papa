#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Genera 06-web-curs/index.html (autocontingut) a partir de les lliçons Markdown.

Ús:
    python build.py            # lliçons reals (si no n'hi ha cap, fa servir mostra/)
    python build.py --mostra   # inclou també les lliçons de mostra/

Sense dependències externes: només Python 3.8+.
"""
import argparse
import html
import json
import re
import sys
import unicodedata
from datetime import datetime
from pathlib import Path
from urllib.parse import quote

WEB = Path(__file__).resolve().parent
ROOT = WEB.parent
PLANTILLA = WEB / "plantilla"

BLOCS = [
    {"num": 1, "dir": "01-fonaments", "titol": "Fonaments", "rang": (0, 5)},
    {"num": 2, "dir": "02-feina-diaria", "titol": "Feina diària", "rang": (6, 9)},
    {"num": 3, "dir": "03-artifacts-i-cowork", "titol": "Artifacts i Cowork", "rang": (10, 11)},
    {"num": 4, "dir": "04-skills-i-automatitzacio", "titol": "Skills i automatització", "rang": (12, 99)},
]
EXTRES_DIR = "07-xuleta-i-extres"

TITOLS_MODUL = {
    0: "Benvinguda i mentalitat", 1: "Instal·lació i primers passos",
    2: "Com demanar bé les coses", 3: "Seguretat i dades de l'empresa",
    4: "Claude al mòbil per a viatges", 5: "Projectes i memòria",
    6: "Mails", 7: "Excels i dades", 8: "Presentacions",
    9: "Estudis de mercat i recerca", 10: "Artifacts", 11: "Cowork",
    12: "Skills (rutines)", 13: "Tasques programades",
    14: "Claude Code i control remot", 15: "Projecte final",
}

NIVELLS = {"basic": "Bàsic", "bàsic": "Bàsic", "intermedi": "Intermedi",
           "avancat": "Avançat", "avançat": "Avançat"}

BLOC_CAPS = {
    "perque": ("perque", "Per què t'importa"),
    "prompt": ("prompt", "Prova-ho ara"),
    "exercici": ("exercici", "Exercici pràctic"),
    "consell": ("consell", "Consell"),
    "compte": ("compte", "Compte!"),
    "quiz": ("quiz", "Mini-test"),
}

AVISOS = []
CONTEXT = {}


def avis(fitxer, msg):
    AVISOS.append("%s: %s" % (fitxer, msg))


def esc(t):
    return html.escape(t, quote=True)


# ---------------------------------------------------------------- capçalera YAML

def split_items(s):
    items, cur, q = [], "", None
    for ch in s:
        if q:
            if ch == q:
                q = None
            else:
                cur += ch
        elif ch in "\"'" and not cur.strip():
            q = ch
        elif ch == ",":
            items.append(cur.strip())
            cur = ""
        else:
            cur += ch
    if cur.strip():
        items.append(cur.strip())
    return items


def scalar(v):
    v = v.strip()
    if v.startswith("[") and v.endswith("]"):
        return [scalar(x) for x in split_items(v[1:-1])]
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    return v


def parse_front(text):
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return {}, text
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return {}, text
    meta, key = {}, None
    for ln in lines[1:end]:
        if not ln.strip() or ln.strip().startswith("#"):
            continue
        m = re.match(r"^([A-Za-zÀ-ÿ_][\wÀ-ÿ·-]*)\s*:\s*(.*)$", ln)
        if m and not ln[0].isspace():
            key = m.group(1)
            meta[key] = scalar(m.group(2)) if m.group(2).strip() else []
        elif ln.strip().startswith("- ") and key:
            if not isinstance(meta.get(key), list):
                meta[key] = []
            meta[key].append(scalar(ln.strip()[2:]))
    return meta, "\n".join(lines[end + 1:])


# ---------------------------------------------------------------- enllaços

def resolve_href(h):
    """Converteix un enllaç del Markdown en un href vàlid des de 06-web-curs/index.html."""
    h = h.strip()
    if re.match(r"^(https?:|mailto:|#)", h):
        return h, True if h.startswith("http") else False
    m = re.search(r"(M\d{1,2})-(L\d{1,2})[^/]*\.md$", h)
    if m:
        return "#/l/%s-%s" % (norm_mod(m.group(1)), norm_lec(m.group(2))), False
    m = re.search(r"(M\d{1,2})-00[^/]*\.md$", h)
    if m:
        return "#/m/%s" % norm_mod(m.group(1)), False
    p = h
    while p.startswith("../"):
        p = p[3:]
    if p.startswith("./"):
        p = p[2:]
    if p.startswith(EXTRES_DIR + "/") and p.endswith(".md"):
        return "#/x/" + slug(Path(p).stem), False
    if re.match(r"^0\d-", p):
        return "../" + quote(p, safe="/#"), False
    return h, False


def is_material_path(t):
    return bool(re.match(r"^(\.\./)?0[0-7]-[\w-]+/\S*$", t.strip()))


def norm_mod(s):
    d = re.sub(r"\D", "", str(s))
    return "M%02d" % int(d) if d else str(s)


def norm_lec(s):
    d = re.sub(r"\D", "", str(s))
    return "L%02d" % int(d) if d else str(s)


def slug(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


# ---------------------------------------------------------------- Markdown inline

def inline(t):
    codes, links = [], []

    def code_sub(m):
        codes.append(m.group(1))
        return "\x00%d\x00" % (len(codes) - 1)

    def link_sub(m):
        links.append((m.group(1), m.group(2)))
        return "\x01%d\x01" % (len(links) - 1)

    t = re.sub(r"`([^`]+)`", code_sub, t)
    imgs = []

    def img_sub(m):
        imgs.append((m.group(1), m.group(2)))
        return "\x02%d\x02" % (len(imgs) - 1)

    t = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", img_sub, t)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", link_sub, t)
    t = esc(t)
    t = re.sub(r"\[CAPTURA:\s*([^\]]*)\]",
               r'<span class="captura">📷 Aquí anirà una captura: \1</span>', t, flags=re.I)
    t = emph(t)

    def auto(m):
        u = m.group(1)
        return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (u, u)

    t = re.sub(r"(?<![\"'=])(https?://[^\s<]*[^\s<.,;:!?)»])", auto, t)

    def link_back(m):
        txt, href = links[int(m.group(1))]
        h, ext = resolve_href(href)
        tgt = ' target="_blank" rel="noopener"' if ext or h.startswith("../") else ""
        return '<a href="%s"%s>%s</a>' % (esc(h), tgt, emph(esc(txt)))

    t = re.sub(r"\x01(\d+)\x01", link_back, t)

    def code_back(m):
        c = codes[int(m.group(1))]
        if is_material_path(c) and (c.startswith("#") or (ROOT / re.sub(r"^(\.\./)+", "", c)).exists()
                                    or re.search(r"M\d{1,2}-(L\d{1,2}|00)[^/]*\.md$", c)):
            h, _ = resolve_href(c)
            if h.startswith("#"):
                return '<a href="%s"><code>%s</code></a>' % (esc(h), esc(c))
            return '<a class="fitxer" href="%s" target="_blank" rel="noopener"><code>%s</code></a>' % (esc(h), esc(c))
        return "<code>%s</code>" % esc(c)

    t = re.sub(r"\x00(\d+)\x00", code_back, t)
    t = re.sub(r"\x02(\d+)\x02", lambda m: imatge(*imgs[int(m.group(1))]), t)
    return t


MIMES = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".gif": "image/gif",
         ".webp": "image/webp", ".svg": "image/svg+xml"}


def imatge(alt, src):
    """Incrusta la imatge (data URI) perquè index.html continuï sent autocontingut."""
    if re.match(r"^(https?:|data:)", src):
        url = src
    else:
        base = ROOT / CONTEXT["dir"] if CONTEXT.get("dir") else ROOT
        p = (base / src).resolve()
        if not p.exists():
            p2 = (ROOT / src.lstrip("./")).resolve()
            p = p2 if p2.exists() else p
        if p.exists() and p.suffix.lower() in MIMES:
            import base64
            url = "data:%s;base64,%s" % (MIMES[p.suffix.lower()], base64.b64encode(p.read_bytes()).decode("ascii"))
            if p.stat().st_size > 1500000:
                avis(CONTEXT.get("fitxer", "?"), "imatge gran (%d KB): %s" % (p.stat().st_size // 1024, src))
        else:
            avis(CONTEXT.get("fitxer", "?"), "imatge no trobada: %s" % src)
            return '<span class="captura">📷 Imatge no trobada: %s</span>' % esc(src)
    return '<img class="imatge" src="%s" alt="%s" loading="lazy">' % (esc(url), esc(alt))


def emph(t):
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"__(.+?)__", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\*\w])\*(?![\s*])(.+?)(?<![\s*])\*(?![\*\w])", r"<em>\1</em>", t)
    return t


# ---------------------------------------------------------------- Markdown blocs

LIST_RE = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$")


def is_block_start(ln):
    s = ln.strip()
    return bool(
        not s or s.startswith("#") or s.startswith("```") or s.startswith(">")
        or s.startswith("|") or LIST_RE.match(ln) or re.match(r"^(-{3,}|\*{3,}|_{3,})$", s)
    )


def md(text, base_h=2):
    lines = text.split("\n")
    out, i = [], 0
    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if not s:
            i += 1
            continue
        if s.startswith("```"):
            j, code = i + 1, []
            while j < len(lines) and not lines[j].strip().startswith("```"):
                code.append(lines[j])
                j += 1
            out.append('<pre class="codi"><code>%s</code></pre>' % esc("\n".join(code)))
            i = j + 1
            continue
        m = re.match(r"^(#{1,6})\s+(.*?)\s*#*$", s)
        if m:
            lvl = min(6, max(base_h, len(m.group(1)) + base_h - 2))
            out.append("<h%d>%s</h%d>" % (lvl, inline(m.group(2)), lvl))
            i += 1
            continue
        if re.match(r"^(-{3,}|\*{3,}|_{3,})$", s):
            out.append("<hr>")
            i += 1
            continue
        if re.match(r"^\[CAPTURA:.*\]$", s, re.I):
            out.append('<div class="captura-bloc">%s</div>' % inline(s))
            i += 1
            continue
        if s.startswith(">"):
            q = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                q.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            out.append("<blockquote>%s</blockquote>" % md("\n".join(q), base_h))
            continue
        if s.startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?\s*:?-{2,}", lines[i + 1]):
            i, h = table(lines, i)
            out.append(h)
            continue
        if LIST_RE.match(ln):
            i, h = parse_list(lines, i)
            out.append(h)
            continue
        para = [s]
        j = i + 1
        while j < len(lines) and not is_block_start(lines[j]):
            para.append(lines[j].strip())
            j += 1
        out.append("<p>%s</p>" % inline(" ".join(para)))
        i = j
    return "\n".join(out)


def cells(row):
    row = row.strip()
    if row.startswith("|"):
        row = row[1:]
    if row.endswith("|"):
        row = row[:-1]
    return [c.strip() for c in row.split("|")]


def table(lines, i):
    head = cells(lines[i])
    i += 2
    rows = []
    while i < len(lines) and lines[i].strip().startswith("|"):
        rows.append(cells(lines[i]))
        i += 1
    h = ['<div class="taula-wrap"><table><thead><tr>']
    h += ["<th>%s</th>" % inline(c) for c in head]
    h.append("</tr></thead><tbody>")
    for r in rows:
        h.append("<tr>" + "".join("<td>%s</td>" % inline(c) for c in r) + "</tr>")
    h.append("</tbody></table></div>")
    return i, "".join(h)


def parse_list(lines, i):
    items = []
    while i < len(lines):
        ln = lines[i]
        m = LIST_RE.match(ln)
        if m:
            items.append([len(m.group(1).expandtabs(4)), m.group(2)[0].isdigit(), m.group(3), m.group(2)])
            i += 1
            continue
        if not ln.strip():
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j < len(lines) and (LIST_RE.match(lines[j]) or (lines[j][:1].isspace() and items)):
                i = j
                continue
            break
        if items and (ln[:1].isspace() or not is_block_start(ln)):
            items[-1][2] += " " + ln.strip()
            i += 1
            continue
        break
    out, stack = [], []
    for indent, ordered, text, marker in items:
        tag = "ol" if ordered else "ul"
        if not stack or indent > stack[-1][0]:
            start = ""
            if ordered:
                n = int(re.sub(r"\D", "", marker))
                if n != 1:
                    start = ' start="%d"' % n
            out.append("<%s%s>" % (tag, start))
            stack.append([indent, tag])
        else:
            while len(stack) > 1 and indent < stack[-1][0]:
                out.append("</li></%s>" % stack.pop()[1])
            out.append("</li>")
        cb = re.match(r"^\[( |x|X)\]\s+(.*)$", text)
        if cb:
            text = ("☑ " if cb.group(1).lower() == "x" else "☐ ") + cb.group(2)
        out.append("<li>" + inline(text))
    while stack:
        out.append("</li></%s>" % stack.pop()[1])
    return i, "".join(out)


# ---------------------------------------------------------------- blocs :::

def split_segments(body, fitxer):
    segs, buf = [], []
    lines = body.split("\n")
    i, in_code = 0, False
    opener = re.compile(r"^\s*:::\s*([^\s:]+)\s*$")
    while i < len(lines):
        ln = lines[i]
        if ln.strip().startswith("```"):
            in_code = not in_code
        m = None if in_code else opener.match(ln)
        if m:
            if buf:
                segs.append(("md", "\n".join(buf)))
                buf = []
            kind = slug(m.group(1))
            content = []
            i += 1
            while i < len(lines) and lines[i].strip() != ":::":
                if opener.match(lines[i]):
                    avis(fitxer, "bloc :::%s sense tancar (s'ha tancat automàticament)" % kind)
                    i -= 1
                    break
                content.append(lines[i])
                i += 1
            else:
                if i >= len(lines):
                    avis(fitxer, "bloc :::%s sense tancar al final del fitxer" % kind)
            segs.append((kind, "\n".join(content)))
            i += 1
            continue
        if ln.strip() == ":::" and not in_code:
            avis(fitxer, "':::' de tancament sobrer")
            i += 1
            continue
        buf.append(ln)
        i += 1
    if buf:
        segs.append(("md", "\n".join(buf)))
    return segs


def dedent_block(t):
    lines = t.split("\n")
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    ind = [len(l) - len(l.lstrip()) for l in lines if l.strip()]
    n = min(ind) if ind else 0
    return "\n".join(l[n:] for l in lines)


def render_prompt(t):
    t = dedent_block(t)
    h = esc(t)
    h = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", h)
    h = re.sub(r"(\[[^\]\n]{1,80}\])", r'<mark class="omple" title="Canvia això per la teva informació">\1</mark>', h)
    return (
        '<div class="bloc prompt"><div class="bloc-cap"><span class="bloc-titol">💬 Prova-ho ara</span>'
        '<button type="button" class="copiar" aria-label="Copiar el prompt">📋 Copiar</button></div>'
        '<pre class="prompt-text">%s</pre>'
        '<p class="prompt-ajuda">Clica <strong>Copiar</strong> i enganxa\'l a Claude amb <kbd>Ctrl</kbd>+<kbd>V</kbd>.%s</p></div>'
        % (h, " Canvia el que surt <mark class=\"omple\">[entre claudàtors]</mark> per les teves dades." if "omple" in h else "")
    )


def parse_quiz(t, fitxer):
    qs, cur, in_exp = [], None, False
    for ln in t.split("\n"):
        s = ln.strip()
        if not s:
            continue
        m = re.match(r"^(P|Pregunta)\s*[:.]\s*(.*)$", s)
        if m:
            cur = {"q": m.group(2), "opts": [], "exp": ""}
            qs.append(cur)
            in_exp = False
            continue
        m = re.match(r"^[-*]\s*\[( |x|X)\]\s*(.*)$", s)
        if m:
            if cur is None:
                cur = {"q": "", "opts": [], "exp": ""}
                qs.append(cur)
            cur["opts"].append((m.group(2), m.group(1).lower() == "x"))
            in_exp = False
            continue
        m = re.match(r"^Explicaci[oó]\s*:\s*(.*)$", s, re.I)
        if m and cur:
            cur["exp"] = m.group(1)
            in_exp = True
            continue
        if cur:
            if in_exp:
                cur["exp"] += " " + s
            elif not cur["opts"]:
                cur["q"] += " " + s
    for q in qs:
        if not q["opts"]:
            avis(fitxer, "quiz sense opcions: %r" % q["q"][:50])
        elif not any(ok for _, ok in q["opts"]):
            avis(fitxer, "quiz sense cap resposta marcada [x]: %r" % q["q"][:50])
    return qs


def render_quiz(t, lid, counter, fitxer):
    out = []
    for q in parse_quiz(t, fitxer):
        counter[0] += 1
        qid = "%s-q%d" % (lid, counter[0])
        opts = "".join(
            '<button type="button" class="opcio" data-i="%d" data-ok="%d"><span class="marca"></span><span>%s</span></button>'
            % (n, 1 if ok else 0, inline(txt)) for n, (txt, ok) in enumerate(q["opts"])
        )
        out.append(
            '<div class="bloc quiz" data-qid="%s"><div class="bloc-cap"><span class="bloc-titol">❓ Mini-test</span></div>'
            '<p class="quiz-preg">%s</p><div class="opcions">%s</div>'
            '<div class="quiz-resultat" hidden><p class="quiz-veredicte"></p><p class="quiz-exp">%s</p>'
            '<button type="button" class="quiz-reset">↺ Torna-ho a provar</button></div></div>'
            % (qid, inline(q["q"]), opts, inline(q["exp"]))
        )
    return "\n".join(out)


def render_body(body, lid, fitxer):
    CONTEXT["fitxer"] = fitxer
    CONTEXT["dir"] = str(Path(fitxer).parent)
    segs = split_segments(body, fitxer)
    out, counter = [], [0]
    for kind, content in segs:
        if kind == "md":
            out.append(md(content))
        elif kind == "prompt":
            out.append(render_prompt(content))
        elif kind == "quiz":
            out.append(render_quiz(content, lid, counter, fitxer))
        else:
            cls, cap = BLOC_CAPS.get(kind, ("nota", kind.capitalize()))
            if kind not in BLOC_CAPS:
                avis(fitxer, "bloc desconegut :::%s (es mostra com a nota)" % kind)
            icones = {"perque": "🎯", "exercici": "✍️", "consell": "💡", "compte": "⚠️"}
            out.append(
                '<div class="bloc %s"><div class="bloc-cap"><span class="bloc-titol">%s %s</span></div>%s</div>'
                % (cls, icones.get(kind, "📌"), cap, md(dedent_block(content), 3))
            )
    return "\n".join(out)


def strip_first_h1(body):
    lines = body.split("\n")
    for n, ln in enumerate(lines):
        if not ln.strip():
            continue
        if re.match(r"^#\s+", ln):
            return "\n".join(lines[:n] + lines[n + 1:])
        break
    return body


def strip_section(body, titol_re):
    """Treu una secció '## Lliçons' (la web ja en mostra una llista amb targetes)."""
    lines, out, skip, lvl = body.split("\n"), [], False, 0
    for ln in lines:
        m = re.match(r"^(#{1,6})\s+(.*)$", ln.strip())
        if m:
            if skip and len(m.group(1)) <= lvl:
                skip = False
            if not skip and re.match(titol_re, m.group(2).strip(), re.I):
                skip, lvl = True, len(m.group(1))
                continue
        if not skip:
            out.append(ln)
    return "\n".join(out)


def plain(h):
    t = re.sub(r"<[^>]+>", " ", h)
    t = html.unescape(t)
    return unicodedata.normalize("NFC", re.sub(r"\s+", " ", t).strip())


def as_list(v):
    if v is None or v == "":
        return []
    return v if isinstance(v, list) else [v]


def as_int(v):
    try:
        return int(re.sub(r"[^\d]", "", str(v)) or 0)
    except ValueError:
        return 0


def material(paths, fitxer):
    res = []
    for p in as_list(paths):
        p = str(p).strip()
        if not p:
            continue
        rel = p[3:] if p.startswith("../") else p
        exists = (ROOT / rel).exists()
        if not exists:
            avis(fitxer, "material no trobat (encara): %s" % rel)
        res.append({"path": rel, "name": Path(rel).name or rel, "href": "../" + quote(rel, safe="/"),
                    "exists": exists, "dir": (ROOT / rel).is_dir()})
    return res


# ---------------------------------------------------------------- recollida

def bloc_per_modul(num):
    for b in BLOCS:
        if b["rang"][0] <= num <= b["rang"][1]:
            return b["num"]
    return BLOCS[-1]["num"]


def llegir(path):
    t = path.read_text(encoding="utf-8-sig")
    return unicodedata.normalize("NFC", t.replace("\r\n", "\n").replace("\r", "\n"))


def recull(fonts):
    moduls, lliçons = {}, {}
    for path, es_mostra in fonts:
        nom = path.name
        rel = str(path.relative_to(ROOT))
        m = re.match(r"^M(\d{1,2})-(00|L\d{1,2})", nom)
        if not m:
            continue
        meta, body = parse_front(llegir(path))
        num = int(m.group(1))
        mid = "M%02d" % num
        if not meta:
            avis(rel, "no té capçalera YAML (---)")
        if m.group(2) == "00":
            body = strip_section(strip_first_h1(body), r"^lli[çc]ons$")
            moduls[mid] = {
                "id": mid, "num": num, "bloc": bloc_per_modul(num),
                "titol": str(meta.get("titol") or TITOLS_MODUL.get(num, mid)),
                "durada": as_int(meta.get("durada_min")),
                "objectius": [str(x) for x in as_list(meta.get("objectius"))],
                "html": render_body(body, mid, rel), "mostra": es_mostra, "fitxer": rel,
            }
        else:
            lid = "%s-%s" % (mid, norm_lec(m.group(2)))
            if lid in lliçons:
                avis(rel, "lliçó %s duplicada (es fa servir l'última)" % lid)
            for camp in ("titol", "durada_min", "nivell", "objectius"):
                if camp not in meta:
                    avis(rel, "falta el camp '%s' a la capçalera" % camp)
            h = render_body(strip_first_h1(body), lid, rel)
            nivell = str(meta.get("nivell") or "").strip().lower()
            lliçons[lid] = {
                "id": lid, "modul": mid, "num": int(m.group(2)[1:]),
                "titol": str(meta.get("titol") or nom), "durada": as_int(meta.get("durada_min")),
                "nivell": NIVELLS.get(nivell, nivell.capitalize()),
                "objectius": [str(x) for x in as_list(meta.get("objectius"))],
                "material": material(meta.get("material"), rel),
                "html": h, "text": plain(h), "mostra": es_mostra, "fitxer": rel,
            }
    # mòduls sense índex
    for l in lliçons.values():
        if l["modul"] not in moduls:
            num = int(l["modul"][1:])
            moduls[l["modul"]] = {"id": l["modul"], "num": num, "bloc": bloc_per_modul(num),
                                  "titol": TITOLS_MODUL.get(num, l["modul"]), "durada": 0,
                                  "objectius": [], "html": "", "mostra": l["mostra"], "fitxer": ""}
            avis(l["fitxer"], "el mòdul %s no té fitxer %s-00-index.md" % (l["modul"], l["modul"]))
    for mo in moduls.values():
        mo["lliçons"] = sorted([l["id"] for l in lliçons.values() if l["modul"] == mo["id"]],
                               key=lambda x: lliçons[x]["num"])
        if not mo["durada"]:
            mo["durada"] = sum(lliçons[x]["durada"] for x in mo["lliçons"])
    return moduls, lliçons


def extres():
    d = ROOT / EXTRES_DIR
    pagines, fitxers = [], []
    if not d.is_dir():
        return pagines, fitxers
    for p in sorted(d.rglob("*")):
        if not p.is_file() or p.name.startswith("."):
            continue
        rel = str(p.relative_to(ROOT))
        if p.suffix.lower() == ".md" and p.parent == d and p.name.lower() != "readme.md":
            meta, body = parse_front(llegir(p))
            titol = meta.get("titol")
            if not titol:
                mh = re.search(r"^#\s+(.+)$", body, re.M)
                titol = mh.group(1).strip() if mh else p.stem.replace("-", " ").capitalize()
            h = render_body(strip_first_h1(body), "X-" + slug(p.stem), rel)
            pagines.append({"id": slug(p.stem), "titol": str(titol), "html": h, "text": plain(h), "fitxer": rel})
        elif p.suffix.lower() in (".pdf", ".html", ".docx", ".xlsx", ".pptx", ".txt"):
            fitxers.append({"name": p.name, "href": "../" + quote(rel, safe="/"), "path": rel})
    return pagines, fitxers


def main():
    ap = argparse.ArgumentParser(description="Genera la web del curs (index.html).")
    ap.add_argument("--mostra", action="store_true", help="inclou també les lliçons de mostra/")
    ap.add_argument("--sortida", default=str(WEB / "index.html"))
    args = ap.parse_args()

    reals = []
    for b in BLOCS:
        d = ROOT / b["dir"]
        if d.is_dir():
            reals += [(p, False) for p in sorted(d.glob("M*.md"))]
    mostra = [(p, True) for p in sorted((WEB / "mostra").glob("M*.md"))]
    te_reals = any(re.match(r"^M\d+-L\d+", p.name) for p, _ in reals)
    # Les lliçons de mostra mai trepitgen un mòdul que ja té fitxers reals.
    mods_reals = {re.match(r"^M(\d+)", p.name).group(1).zfill(2) for p, _ in reals}
    mostra = [(p, t) for p, t in mostra if re.match(r"^M(\d+)", p.name).group(1).zfill(2) not in mods_reals]
    fonts = reals + (mostra if (args.mostra or not te_reals) else [])
    if not te_reals:
        print("ℹ️  Encara no hi ha lliçons reals: faig servir les de mostra/.")

    moduls, lliçons = recull(fonts)
    pagines, fitxers = extres()

    blocs = []
    for b in BLOCS:
        mods = sorted([m for m in moduls.values() if m["bloc"] == b["num"]], key=lambda m: m["num"])
        blocs.append({"num": b["num"], "titol": b["titol"], "moduls": [m["id"] for m in mods]})
    ordre = [l for b in blocs for mid in b["moduls"] for l in moduls[mid]["lliçons"]]

    dades = {
        "generat": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "blocs": blocs, "moduls": moduls, "lliçons": lliçons, "ordre": ordre,
        "extres": pagines, "fitxersExtres": fitxers,
        "teMostra": any(l["mostra"] for l in lliçons.values()),
    }
    js_data = json.dumps(dades, ensure_ascii=False).replace("</", "<\\/").replace("<!--", "<\\!--")

    tpl = (PLANTILLA / "template.html").read_text(encoding="utf-8")
    css = (PLANTILLA / "app.css").read_text(encoding="utf-8")
    js = (PLANTILLA / "app.js").read_text(encoding="utf-8")
    out = tpl.replace("/*__CSS__*/", css).replace("/*__JS__*/", js).replace("__DADES__", js_data)
    Path(args.sortida).write_text(out, encoding="utf-8")

    print("✅ Web generada: %s" % args.sortida)
    print("   %d mòduls, %d lliçons, %d pàgines d'extres (%d KB)" % (
        len(moduls), len(lliçons), len(pagines), len(out.encode("utf-8")) // 1024))
    for mid in sorted(moduls):
        mo = moduls[mid]
        print("   %s %-40s %d lliçons%s" % (mid, mo["titol"][:40], len(mo["lliçons"]), " (mostra)" if mo["mostra"] else ""))
    if AVISOS:
        print("\n⚠️  Avisos (%d):" % len(AVISOS))
        for a in AVISOS:
            print("   - " + a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
