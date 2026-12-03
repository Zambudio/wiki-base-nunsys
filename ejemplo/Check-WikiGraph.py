"""Check a wiki vault the way Obsidian builds its graph view.

Reports, for every .md note of the vault (RAW conversions included):
- orphan notes: no other note links to them (they float alone in the graph);
- phantom targets: wikilinks [[...]] or Markdown links that resolve to nothing
  (Obsidian draws them as extra grey nodes);
- links that resolve outside the vault;
- plain-text references outside the vault: paths of your repository or of
  your computer named in the text (also inside backticks or code). A wiki is
  self-contained: what it needs from outside is brought inside with a
  descriptive citation, never a path.

Obsidian treats "[[" ... "]]" as a wikilink even when the text in between
contains single "]" characters (for example arrays such as "[[1,2],[3,4]]" in
a converted manual). Code blocks and inline code are ignored for links, as in
Obsidian, but NOT for plain-text references.

Keep a copy of this script in the root folder of each wiki and run it from
there after ANY change that adds content or relates pages:

    python Check-WikiGraph.py            -> checks the wiki the script is in
    python Check-WikiGraph.py <vault> [<vault> ...]

Expected result: 0 orphan notes, 0 phantom targets, 0 links outside the vault
and 0 plain-text references outside the vault. Exit code 1 if any problem is
found.
"""
import re
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote

# Management files, not expected to receive links
META = {"index.md", "log.md", "SCHEMA.md"}
MDLINK = re.compile(r"(?<!\\)(?<!!)\[(?:[^\]\n\\]|\\.)*\]\((<[^>\n]+>|[^)\s\n]+)(?:\s+\"[^\"]*\")?\)")
WIKILINK = re.compile(r"(?<!\\)\[\[(.+?)\]\]")

# ---- Plain-text references outside the vault --------------------------------
# Regular expressions (case-sensitive) that mean "something that is not this
# wiki". The defaults catch local paths of a computer. Add the folders of your
# own repository that the wiki must not point to, for example:
#     r"Docs_Proyecto[/\\]", r"Scripts[/\\]", r"CLAUDE\.md", r"AGENTS\.md"
# File names without a path are data and are not matched.
OUTSIDE_PATTERNS = [
    r"(?<![\w])[A-Za-z]:[\\/][\w .\-]",     # local drive paths such as C:\... or E:/...
    r"\\\\[\w.\-]+\\[\w$.\-]+",            # network shares such as \\server\share
]


def strip_code(text):
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"~~~.*?~~~", "", text, flags=re.S)
    return re.sub(r"`[^`\n]*`", "", text)


def outside_regex():
    if not OUTSIDE_PATTERNS:
        return None
    return re.compile("|".join("(?:%s)" % p for p in OUTSIDE_PATTERNS))


def plain_text_refs(text, rx):
    found = []
    for i, line in enumerate(text.splitlines(), 1):
        for m in rx.finditer(line):
            found.append(f"{i} [{m.group(0)}]")
    return found


def check(vault):
    vault = vault.resolve()
    notes = [p for p in vault.rglob("*.md") if ".obsidian" not in p.parts]
    by_name = defaultdict(list)
    for p in notes:
        by_name[p.stem.lower()].append(p)
        by_name[str(p.relative_to(vault).with_suffix("")).replace("\\", "/").lower()].append(p)

    rx = outside_regex()
    incoming = defaultdict(set)
    phantoms, outside, plain = defaultdict(list), defaultdict(list), defaultdict(list)
    for p in notes:
        raw = p.read_text(encoding="utf-8", errors="replace")
        if rx is not None:
            refs = plain_text_refs(raw, rx)
            if refs:
                plain[p].extend(refs)
        text = strip_code(raw)
        for m in WIKILINK.finditer(text):
            target = m.group(1).split("|")[0].split("#")[0].strip().lower()
            hits = by_name.get(target) or by_name.get(target.removesuffix(".md"))
            if hits:
                incoming[hits[0]].add(p)
            else:
                phantoms[p].append("[[" + m.group(1)[:50] + "]]")
        for m in MDLINK.finditer(text):
            target = m.group(1).strip("<>")
            if re.match(r"^[a-z]+://|^mailto:", target):
                continue
            path = unquote(target.split("#")[0])
            if not path:
                continue
            dest = (p.parent / path).resolve()
            try:
                dest.relative_to(vault)
            except ValueError:
                outside[p].append(target[:60])
                continue
            if not dest.exists():
                phantoms[p].append("(" + target[:50] + ")")
            elif dest.suffix.lower() == ".md":
                incoming[dest].add(p)

    orphans = sorted(p for p in notes if not incoming[p] and p.name not in META)
    print(f"== {vault}  ({len(notes)} notas)")
    print(f"   Huerfanas (nadie las enlaza): {len(orphans)}")
    for p in orphans:
        print("     -", p.relative_to(vault))
    print(f"   Destinos fantasma (enlace que no resuelve): {sum(len(v) for v in phantoms.values())}")
    for p, items in phantoms.items():
        print("     -", p.relative_to(vault), items[:5])
    print(f"   Enlaces fuera del vault: {sum(len(v) for v in outside.values())}")
    for p, items in outside.items():
        print("     -", p.relative_to(vault), items[:5])
    print(f"   Referencias en texto plano fuera del vault: {sum(len(v) for v in plain.values())}")
    for p, items in plain.items():
        print("     -", p.relative_to(vault), items[:5])
    return bool(orphans or phantoms or outside or plain)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    vaults = [Path(a) for a in sys.argv[1:]] or [Path(__file__).resolve().parent]
    failed = [v for v in vaults if check(v)]
    sys.exit(1 if failed else 0)
