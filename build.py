"""Builds the documentation: src/*.md -> <name>/index.html, plus the start page and the search list. Needs only Python.

Beyond plain Markdown (headings, lists, tables, bold, italic, code, links, quotes) a line may be:
  !film file | caption             a film with sound and controls
  !loop file | caption             a short silent film that repeats while it is in view
  !picture file | caption          a still picture
  !youtube id | title | length     loads YouTube only when it is pressed
  !chapters id | 0:17 words | ...  links to moments of that film
  !watch id 5:09                   a small button to one moment
Lines between two lines of ``` are shown as they are, for copying.
"""
import html
import json
import pathlib
import re

HERE = pathlib.Path(__file__).parent
ORDER = ["hairshaper", "uvanish", "posefill", "glyph", "anime-hair-studio", "tilesnap", "celtrace", "bmixer", "barray", "bref", "world-generator"]
SHOP = "https://gizmoneko.gumroad.com"
KEYS = {"N", "M", "I", "G", "Space", "Shift", "Alt", "A", "P", "Ctrl", "Tab", "S", "X", "Z", "Esc", "Wheel", "K", "E", "B", "F", "L", "D", "H", "R"}


def seconds(t):
    n = 0
    for part in t.split(":"):
        n = n * 60 + int(part)
    return n


def inline(s):
    held = []

    def hold(x):
        held.append(x)
        return f"\0{len(held) - 1}\0"

    s = re.sub(r"`([^`]+)`", lambda m: hold(f"<kbd>{m[1]}</kbd>" if m[1] in KEYS else f"<code>{html.escape(m[1])}</code>"), s)
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    return re.sub("\0(\\d+)\0", lambda m: held[int(m[1])], s)


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def size(name):
    """Width and height of a film, so that the page does not jump while it loads."""
    f = HERE / "media" / name
    if not f.exists():
        return 'width="1280" height="720"'
    b = f.read_bytes()
    best = (0, 0)
    for m in re.finditer(b"tkhd", b):
        box = m.start() + 4
        at = box + (76 if b[box] == 0 else 88)
        w, h = int.from_bytes(b[at:at + 4], "big") >> 16, int.from_bytes(b[at + 4:at + 8], "big") >> 16
        best = max(best, (w, h))
    return f'width="{best[0]}" height="{best[1]}"'


def special(line):
    kind, _, rest = line[1:].partition(" ")
    p = [x.strip() for x in rest.split("|")]
    if kind in ("film", "loop"):
        extra = "controls preload=metadata" if kind == "film" else "muted loop playsinline preload=metadata data-loop"
        still = p[0].replace(".mp4", ".jpg")
        first = f' poster="../media/{still}" src="../media/{p[0]}"' if (HERE / "media" / still).exists() else f' src="../media/{p[0]}#t=0.1"'
        return f'<figure class="{kind}"><video {extra} {size(p[0])}{first}></video><figcaption><p>{inline(p[1])}</p></figcaption></figure>'
    if kind == "picture":
        return f'<figure class="picture"><img src="../media/{p[0]}" alt="" loading="lazy"><figcaption><p>{inline(p[1])}</p></figcaption></figure>'
    if kind == "youtube":
        return (f'<figure class="tube"><a href="https://www.youtube.com/watch?v={p[0]}" data-tube="{p[0]}"><img src="https://i.ytimg.com/vi/{p[0]}/hqdefault.jpg" alt="" loading="lazy" width="480" height="360">'
                f'<i></i></a><figcaption><p>{inline(p[1])}</p><span>{p[2]}</span></figcaption></figure>')
    if kind == "chapters":
        items = "".join(f'<li><a href="https://www.youtube.com/watch?v={p[0]}&t={seconds(x.split(" ", 1)[0])}s" data-at="{p[0]}"><b>{x.split(" ", 1)[0]}</b>{inline(x.split(" ", 1)[1])}</a></li>' for x in p[1:])
        return f'<ol class="chapters">{items}</ol>'
    if kind == "watch":
        film, at = rest.split()
        return f'<p class="watch"><a href="https://www.youtube.com/watch?v={film}&t={seconds(at)}s">Watch this part <span>{at}</span></a></p>'
    raise ValueError(line)


def convert(text):
    """Returns the page's html and its sections: [level, id, title, words]."""
    out, sections, used = [], [], set()
    lines = text.strip().split("\n")
    i = 0

    def said(s):
        if sections:
            sections[-1][3] += " " + re.sub(r"[*`>|]|\[|\]\([^)]*\)", " ", s)

    while i < len(lines):
        s = lines[i]
        if not s.strip():
            i += 1
        elif m := re.match(r"(#{2,3}) (.+)", s):
            level, title = len(m[1]), m[2]
            name = slug(title)
            while name in used:
                name += "-2"
            used.add(name)
            sections.append([level, name, title, ""])
            out.append(f'<h{level} id="{name}"><a href="#{name}">{inline(title)}</a></h{level}>')
            i += 1
        elif s.startswith("```"):
            end = lines.index("```", i + 1)
            said(" ".join(lines[i + 1:end]))
            out.append(f"<pre><code>{html.escape(chr(10).join(lines[i + 1:end]))}</code></pre>")
            i = end + 1
        elif s.startswith("!"):
            row = []
            kind = s.split(" ")[0]
            while i < len(lines) and lines[i].startswith(kind + " "):
                row.append(special(lines[i]))
                said(lines[i].partition("|")[2])
                i += 1
            out.append(f'<div class="tubes">{"".join(row)}</div>' if kind == "!youtube" and len(row) > 1 else "".join(row))
        elif s.startswith("> "):
            said(s[2:])
            out.append(f"<aside>{inline(s[2:])}</aside>")
            i += 1
        elif s.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip("|").split("|")])
                said(lines[i])
                i += 1
            head, body = rows[0], rows[2:]
            out.append("<div class=table><table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body) + "</tbody></table></div>")
        elif m := re.match(r"(\d+\.|-) ", s):
            tag = "ul" if m[1] == "-" else "ol"
            items = []
            while i < len(lines) and re.match(r"(\d+\.|-) ", lines[i]):
                x = re.sub(r"^(\d+\.|-) ", "", lines[i])
                said(x)
                items.append(f"<li>{inline(x)}</li>")
                i += 1
            out.append(f"<{tag}>{''.join(items)}</{tag}>")
        else:
            words = []
            while i < len(lines) and lines[i].strip() and not re.match(r"```|[#!>|]|(\d+\.|-) ", lines[i]):
                words.append(lines[i])
                i += 1
            said(" ".join(words))
            out.append(f"<p>{inline(' '.join(words))}</p>")
    return "\n".join(out), sections


def page(title, body, up, here="", about=""):
    links = "".join(f'<a href="{up}{k}/"{" aria-current=page" if k == here else ""}>{PAGES[k].get("short", PAGES[k]["title"])}</a>' for k in ORDER)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(about)}">
<link rel="icon" href="{up}assets/logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@75..125,400..800&display=swap">
<link rel="stylesheet" href="{up}assets/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to the text</a>
<header class="bar"><a class="home" href="{up or './'}"><img src="{up}assets/logo.svg" alt="" width="34" height="34">gizmoNeko <span>docs</span></a>
<nav aria-label="Products">{links}</nav>
<div class="find"><input type="search" placeholder="Search" aria-label="Search the documentation" autocomplete="off"><div class="hits" hidden></div></div>
<a class="shop" href="{SHOP}">Shop</a></header>
{body}
<script src="{up}assets/site.js" data-up="{up}"></script>
</body>
</html>
"""


PAGES = {}
for key in ORDER:
    head, _, text = (HERE / "src" / f"{key}.md").read_text(encoding="utf-8").partition("\n\n")
    PAGES[key] = dict(x.split(": ", 1) for x in head.split("\n")) | {"text": text}

search = []
for n, key in enumerate(ORDER):
    p = PAGES[key]
    body, sections = convert(p["text"])
    search += [[key, s[1], s[2], re.sub(r"\s+", " ", s[3]).strip()] for s in sections]
    toc = "".join(f'<li class="l{level}"><a href="#{name}">{inline(title)}</a></li>' for level, name, title, _ in sections)
    nxt = ORDER[(n + 1) % len(ORDER)]
    main = f"""<div class="page {key}">
<nav class="toc" aria-label="On this page"><details open><summary>On this page</summary><ol>{toc}</ol></details></nav>
<main id="main"><div class="title"><h1>{p['title']}</h1><p>{p['line']}</p><p class="needs">{p['needs']}</p></div>
{body}
<footer><a href="../{nxt}/">Next: {PAGES[nxt]['title']}</a></footer></main></div>"""
    (HERE / key).mkdir(exist_ok=True)
    (HERE / key / "index.html").write_text(page(f"{p['title']} documentation, gizmoNeko", main, "../", key, p["line"]), encoding="utf-8", newline="\n")

cards = "".join(f'<a class="box {k}" href="{k}/"><img src="media/cover-{k}.webp" alt="" width="1200" height="600"><span><b>{PAGES[k]["title"]}</b>{PAGES[k]["line"]}</span></a>' for k in ORDER)
start = f'<main id="main" class="start"><h1>What are you working with?</h1><div class="boxes">{cards}</div></main>'
(HERE / "index.html").write_text(page("gizmoNeko documentation", start, "", about="How to use the gizmoNeko tools for Blender: " + ", ".join(PAGES[k]["title"] for k in ORDER) + "."), encoding="utf-8", newline="\n")
(HERE / "assets" / "search.json").write_text(json.dumps(search, ensure_ascii=False), encoding="utf-8", newline="\n")

need = {m for p in PAGES.values() for m in re.findall(r"^!(?:film|loop|picture) (\S+)", p["text"], re.M)} | {f"cover-{k}.webp" for k in ORDER}
missing = sorted(x for x in need if not (HERE / "media" / x).exists())
print(len(search), "sections;", "missing:" if missing else "nothing missing", *missing)
