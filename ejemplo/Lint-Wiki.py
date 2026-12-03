"""Structural lint for a wiki (read-only).

Checks: encoding, BOM, mixed line endings, broken links and anchors, broken
wikilinks, links outside the vault, frontmatter of Entities/Concepts pages
(tags, updated, fuentes), '## Cross-references' and '## Fuentes' sections,
one-way links between pages, index.md coverage and RAW documents that no page
links to.

Usage:  python -X utf8 Lint-Wiki.py <wiki_root> <out_json>
"""
import datetime
import json
import os
import re
import sys
from collections import Counter
from urllib.parse import unquote

ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[2] if len(sys.argv) > 2 else "lint.json"
TODAY = datetime.date.today()
KNOWLEDGE = ("Entities", "Concepts")
F = []  # findings


def add(kind, file, detail, sev="media"):
    F.append({"tipo": kind, "fichero": file, "detalle": detail, "severidad": sev})


def rel(p):
    return os.path.relpath(p, ROOT).replace("\\", "/")


def read(p):
    b = open(p, "rb").read()
    return b, b.decode("utf-8", errors="replace")


def inside(path):
    return os.path.normcase(os.path.abspath(path)).startswith(os.path.normcase(ROOT) + os.sep) \
        or os.path.normcase(os.path.abspath(path)) == os.path.normcase(ROOT)


# collect files
all_paths = []
for d, _, fs in os.walk(ROOT):
    if ".obsidian" in d:
        continue
    for f in fs:
        all_paths.append(os.path.join(d, f))
all_files = set(os.path.normcase(os.path.abspath(p)) for p in all_paths)
notes = [p for p in all_paths if p.endswith(".md")]
know = [p for p in notes if rel(p).split("/")[0] in KNOWLEDGE]


def slug(h):
    h = h.strip().lower()
    h = re.sub(r"[`*_~]", "", h)
    h = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", h)
    return "".join(ch for ch in h if ch.isalnum() or ch in "-_ ").replace(" ", "-")


heads_cache = {}


def headings(p):
    if p in heads_cache:
        return heads_cache[p]
    _, t = read(p)
    t = re.sub(r"```.*?```", "", t, flags=re.S)
    hs = [m.group(2).strip() for m in re.finditer(r"^(#{1,6})\s+(.*?)\s*#*\s*$", t, re.M)]
    s, cnt = set(), {}
    for h in hs:
        b = slug(h)
        n = cnt.get(b, 0)
        cnt[b] = n + 1
        s.add(b if n == 0 else f"{b}-{n}")
        s.add(h.lower())
    heads_cache[p] = s
    return s


LINK = re.compile(r"(?<!!)\[([^\]\n]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
WIKI = re.compile(r"(?<!\\)\[\[([^\]\n]+?)\]\]")
graph = {}
names = {}
for p in notes:
    names.setdefault(os.path.splitext(os.path.basename(p))[0].lower(), []).append(p)

for p in notes:
    b, t = read(p)
    r = rel(p)
    body = re.sub(r"```.*?```", "", t, flags=re.S)
    body_nocode = re.sub(r"`[^`\n]*`", "", body)
    if b"\xef\xbf\xbd" in b:
        add("encoding", r, "caracteres no UTF-8 validos", "alta")
    moj = re.findall(r"Ã[©¡³±º­\x81-\xbf]|â€[™œ\x9d“”]|Â[ ·º]", t)
    if moj:
        add("mojibake", r, f"{len(moj)} secuencias tipo mojibake, p. ej. {moj[:3]}", "alta")
    if b.startswith(b"\xef\xbb\xbf"):
        add("bom", r, "fichero con BOM UTF-8", "baja")
    if b"\r\n" in b and re.search(rb"[^\r]\n", b):
        add("eol-mixto", r, "mezcla CRLF y LF", "baja")
    targets = set()
    for m in LINK.finditer(body_nocode):
        tgt = m.group(2)
        if re.match(r"^[a-z]+://|^mailto:", tgt):
            continue
        path, _, anc = tgt.partition("#")
        path = unquote(path)
        if path == "":
            dest = p
        else:
            dest = os.path.normpath(os.path.join(os.path.dirname(p), path))
            if not inside(dest):
                add("enlace-fuera-vault", r, tgt, "alta")
                continue
            if os.path.normcase(os.path.abspath(dest)) not in all_files and not os.path.isdir(dest):
                add("enlace-roto", r, tgt, "alta")
                continue
        if dest.endswith(".md"):
            targets.add(os.path.abspath(dest))
        if anc and dest.endswith(".md"):
            a = unquote(anc).lower()
            if a not in headings(dest) and slug(a) not in headings(dest):
                add("ancla-rota", r, tgt, "media")
    for m in WIKI.finditer(body_nocode):
        nm = m.group(1).split("|")[0].split("#")[0].strip()
        base = os.path.splitext(os.path.basename(nm))[0].lower()
        if base not in names:
            add("wikilink-roto", r, m.group(0), "alta")
        else:
            targets.update(os.path.abspath(x) for x in names[base])
    graph[os.path.abspath(p)] = targets

# knowledge pages
for p in know:
    r = rel(p)
    top = r.split("/")[0]
    _, t = read(p)
    t = t.lstrip("﻿")
    m = re.match(r"^---\n(.*?)\n---\n", t.replace("\r\n", "\n"), re.S)
    if not m:
        add("frontmatter-falta", r, "sin bloque YAML inicial", "alta")
    else:
        fm = m.group(1)
        for k in ("tags", "updated", "fuentes"):
            if not re.search(rf"^{k}:", fm, re.M):
                add("frontmatter-campo", r, f"falta '{k}'", "media")
        tg = re.search(r"^tags:\s*\[([^\]]*)\]", fm, re.M)
        if tg:
            tags = [x.strip() for x in tg.group(1).split(",")]
            if tags and tags[0] != top.lower():
                add("frontmatter-tag", r, f"primera tag '{tags[0]}' (esperada '{top.lower()}')", "media")
            if not (2 <= len(tags) <= 5):
                add("frontmatter-tag", r, f"{len(tags)} tags", "baja")
            bad = [x for x in tags if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", x)]
            if bad:
                add("frontmatter-tag", r, f"tags no kebab-case: {bad}", "baja")
        up = re.search(r"^updated:\s*(\S+)", fm, re.M)
        if up:
            try:
                d = datetime.date.fromisoformat(up.group(1))
                if d > TODAY:
                    add("frontmatter-fecha", r, f"fecha futura {d}", "media")
            except ValueError:
                add("frontmatter-fecha", r, f"fecha invalida {up.group(1)}", "media")
        fu = re.search(r"^fuentes:\s*\[(.*?)\]", fm, re.M | re.S)
        if fu:
            for it in re.split(r",\s*\n?\s*", fu.group(1)):
                it = it.strip().strip('"').strip("'")
                if it.startswith("RAW/") and not os.path.exists(os.path.join(ROOT, it)):
                    add("frontmatter-fuente-inexistente", r, it, "media")
    clean = re.sub(r"```.*?```", "", t, flags=re.S)
    hs = re.findall(r"^## (.+?)\s*$", clean, re.M)
    h1 = re.findall(r"^# (.+)$", clean, re.M)
    if len(h1) != 1:
        add("h1", r, f"{len(h1)} titulos H1", "baja")
    if "Cross-references" not in hs:
        add("seccion-falta", r, "## Cross-references", "alta")
    if "Fuentes" not in hs:
        add("seccion-falta", r, "## Fuentes", "alta")
    elif "Cross-references" in hs and hs.index("Fuentes") < hs.index("Cross-references"):
        add("seccion-orden", r, "## Fuentes antes de ## Cross-references", "baja")
    elif not LINK.search(t.split("\n## Fuentes", 1)[1]):
        add("fuentes-sin-enlace", r, "## Fuentes sin enlaces markdown", "media")

# links between knowledge pages must go both ways
core = [os.path.abspath(p) for p in know]
for a in core:
    for b in graph.get(a, ()):
        if b in core and b != a and a not in graph.get(b, ()):
            add("enlace-unidireccional", rel(a), f"enlaza a {rel(b)} sin vuelta", "baja")

# index coverage
idx = os.path.abspath(os.path.join(ROOT, "index.md"))
if idx not in graph:
    add("index-falta", "index.md", "la wiki no tiene index.md", "alta")
else:
    for p in core:
        if p not in graph[idx]:
            add("index-falta", "index.md", rel(p), "alta")

# every RAW note is linked from some page outside RAW
linked = set()
for p in notes:
    if rel(p).startswith("RAW/"):
        continue
    _, t = read(p)
    for m in LINK.finditer(t):
        path = unquote(m.group(2).partition("#")[0])
        if path:
            linked.add(os.path.normcase(os.path.normpath(os.path.join(os.path.dirname(p), path))))
for p in notes:
    r = rel(p)
    if r.startswith("RAW/") and os.path.normcase(os.path.normpath(p)) not in linked:
        add("raw-sin-enlace", r, "ninguna pagina de la wiki lo enlaza", "media")

json.dump(F, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
c = Counter(f["tipo"] for f in F)
print(len(notes), "notas;", len(F), "hallazgos")
for k, v in sorted(c.items(), key=lambda x: -x[1]):
    print(f"  {k}: {v}")
sys.exit(1 if F else 0)
