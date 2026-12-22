#!/usr/bin/env python3
"""Build a booklet: Markdown chapters -> multi-page website, PDF and Anki deck.

    python _kit/build.py astronomy/telescopes [figs|code|web|pdf] [--force]

Markup on top of pandoc Markdown (see _kit/README.md):
  {{fig ID [wide] | caption}}                           figure drawn by src/figures
  {{widget NAME | web caption | FIGID | print caption}} interactive online, figure in print
  {{code FILE | title}}                                 listing plus its real output
  $$ ... $$ {#eq:ID}    {@fig:ID} {@eq:ID} {@ch:ID} {@code:ID}    ^[side note]
  ::: math Title / key / history / algo ...   ::: cards (Q:/A:)   ::: problems (P:/S:)
"""
import concurrent.futures as cf, hashlib, html, json, os, re, shutil, subprocess, sys
from pathlib import Path
KIT = Path(__file__).resolve().parent
ROOT = KIT.parent
args = [a for a in sys.argv[1:] if not a.startswith("--")]
only = next((a for a in ("figs", "code", "web", "pdf") if a in args), None); args = [a for a in args if a != only]
force = "--force" in sys.argv
BOOK = (ROOT / args[0]).resolve(); SRC = BOOK / "src"; WEB = BOOK / "web"; CACHE = SRC / ".cache"
CACHE.mkdir(exist_ok=True); (WEB / "fig").mkdir(parents=True, exist_ok=True)
meta = json.loads((SRC / "book.json").read_text())
ENV = {**os.environ, "OPENBLAS_NUM_THREADS": "1", "PYTHONPATH": f"{KIT}:{SRC/'code'}", "FIGDIR": str(WEB / "fig"), "PYTHONWARNINGS": "ignore"}
sha = lambda *p: hashlib.sha1(b"".join(Path(x).read_bytes() for x in p)).hexdigest()

# ---------------------------------------------------------------- run figures and listings
def job(kind, f):
    stamp = CACHE / f"{kind}-{f.stem}"; key = sha(f, *([KIT / "plots.py"] if kind == "figs" else []))
    if not force and stamp.exists() and stamp.read_text().split("\n", 1)[0] == key: return
    r = subprocess.run([sys.executable, str(f)], capture_output=True, text=True, env=ENV, cwd=SRC)
    if r.returncode: raise SystemExit(f"{f.name} failed\n{r.stderr[-3000:]}")
    stamp.write_text(key + "\n" + r.stdout); print("ran", f.name)
def run(kind, files):
    with cf.ThreadPoolExecutor(4) as ex: list(ex.map(lambda f: job(kind, f), files))
if only in (None, "code"): run("code", sorted((SRC / "code").glob("*.py")))
if only in (None, "figs"): run("figs", sorted(f for f in (SRC / "figures").glob("*.py") if not f.stem.startswith("_")))
if only in ("figs", "code"): raise SystemExit

# ---------------------------------------------------------------- read chapters, number things
class Ch: pass
chs = []
for f in sorted((SRC / "chapters").glob("*.md")):
    c = Ch(); raw = f.read_text(); m = re.match(r"---\n(.*?)\n---\n", raw, re.S)
    c.meta = dict(l.split(": ", 1) for l in m[1].splitlines()); c.body = raw[m.end():]
    c.id = c.meta["id"]; c.n = c.meta["n"]; c.file = f"{c.id}.html"; chs.append(c)
ref = {}
def number(c):
    n = {"fig": 0, "eq": 0, "code": 0}
    def go(m):
        k = "fig" if m[1] in ("fig", "widget") else m[1] or "eq"
        n[k] += 1; i = m[2] if m[1] else m[3]
        i = Path(i).stem
        if f"{k}:{i}" in ref: raise SystemExit(f"duplicate {k}:{i}")
        ref[f"{k}:{i}"] = (c, f"{c.n if c.n.isdigit() else 0}.{n[k]}")
    re.sub(r"\{\{(fig|widget|code) ([\w.-]+)|\{#eq:([\w-]+)\}", go, c.body)
for c in chs: ref[f"ch:{c.id}"] = (c, c.n); number(c)
WORD = {"fig": "Figure", "eq": "Equation", "ch": "Chapter", "code": "Listing"}
used = set()
def xref(c, pr):
    def go(m):
        k = m[1]
        if k not in ref: raise SystemExit(f"{c.id}: unknown reference {k}")
        t, n = ref[k]; used.add(k); kind = k.split(":")[0]
        anchor = "#" + (t.id if kind == "ch" else k.replace(":", "-"))
        href = anchor if pr or t is c else t.file + ("" if kind == "ch" else anchor)
        w = f"({n})" if kind == "eq" else f"{WORD[kind]} {n}"
        if kind == "ch" and not n.isdigit(): w = t.meta["title"]
        return f'<a class="x" href="{href}">{w}</a>'
    return go

# ---------------------------------------------------------------- Markdown -> HTML
def pandoc(s):
    r = subprocess.run(["pandoc", "-f", "markdown+tex_math_single_backslash-implicit_figures+raw_html-auto_identifiers+smart",
                        "-t", "html", "--katex", "--wrap=none"], input=s, capture_output=True, text=True)
    if r.returncode or r.stderr.strip(): raise SystemExit("pandoc: " + r.stderr)
    return r.stdout
def highlight(code):
    from pygments import highlight as h; from pygments.lexers import PythonLexer; from pygments.formatters import HtmlFormatter
    return h(code, PythonLexer(), HtmlFormatter(nowrap=True, classprefix="p-")).rstrip()
def math_all(s):
    todo = []
    def grab(m): todo.append((html.unescape(m[2]), m[1] == "display")); return f"\0{len(todo)-1}\0"
    s = re.sub(r'<span class="math (inline|display)">(.*?)</span>', grab, s, flags=re.S)
    r = subprocess.run(["node", str(KIT / "katex.js")], input=json.dumps(todo), capture_output=True, text=True)
    if r.returncode: raise SystemExit("katex: " + r.stderr[-1500:])
    out = json.loads(r.stdout)
    def put(m):                                            # keep trailing punctuation on the formula's line
        t = out[int(m[1])]
        return f'<span class="nb">{t}{m[2]}</span>' if m[2] and not todo[int(m[1])][1] else t + (m[2] or "")
    return re.sub(r"\0(\d+)\0([,.;:)?]+|’s)?", put, s)
cards, solutions = [], []
def convert(c, pr):
    s = c.body; blocks = []
    def hold(h): blocks.append(h); return f"\n\nXBLOCK{len(blocks)-1}X\n\n"
    inl = lambda t: re.sub(r"^<p>|</p>\s*$", "", pandoc(re.sub(r"\{@([\w:.-]+)\}", xref(c, pr), t.strip())).strip()) if t.strip() else ""
    def figure(fid, cap, num, cls="", inner=None):
        k = f"fig-{fid}"
        if not (WEB / "fig" / f"{fid}.svg").exists() and inner is None: raise SystemExit(f"{c.id}: no figure {fid}")
        img = inner or (f'<img src="web/fig/{fid}.svg" alt="{{ALT}}">' if pr else
              f'<div class="fs" tabindex="0" role="group" aria-label="Figure {num[1]}"><img class="lt" loading="lazy" src="fig/{fid}.svg" alt="{{ALT}}"><img class="dk" loading="lazy" src="fig/{fid}-dark.svg" alt="{{ALT}}"></div>')
        alt = html.escape(re.sub(r"[*$`]|\{@[^}]*\}|\^\[.*?\]", "", " ".join(cap.split()))[:300], quote=True)
        return f'<figure id="{num[0]}" class="{cls}">{img.replace("{ALT}", alt)}<figcaption><b>Figure {num[1]}.</b> {inl(cap)}</figcaption></figure>'
    def tag(m):
        p = [x.strip() for x in m[1].split("|")]; head = p[0].split()
        if head[0] == "fig":
            n = ref[f"fig:{head[1]}"][1]; return hold(figure(head[1], p[1], (f"fig-{head[1]}", n), " ".join(head[2:])))
        if head[0] == "widget":
            i = head[1]; n = ref[f"fig:{i}"][1]
            if pr: return hold(figure(p[2], p[3], (f"fig-{i}", n), "wide"))
            return hold(figure(i, p[1], (f"fig-{i}", n), "wide widget", f'<div class="w" data-w="{i}"><noscript>This figure needs JavaScript.</noscript></div>'))
        if head[0] == "code":
            f = Path(head[1]); src = (SRC / "code" / f).read_text().rstrip(); out = (CACHE / f"code-{f.stem}").read_text().split("\n", 1)[1].rstrip()
            n = ref[f"code:{f.stem}"][1]
            o = f'<div class="out"><span>Output</span><pre>{html.escape(out)}</pre></div>' if out else ""
            cp = "" if pr else '<button class="copy" type="button">Copy</button>'
            return hold(f'<div class="code" id="code-{f.stem}"><p class="ct"><b>Listing {n}.</b> {inl(p[1])} <span class="fn">{f}</span>{cp}</p><pre class="src"><code>{highlight(src)}</code></pre>{o}</div>')
        raise SystemExit(f"{c.id}: unknown tag {m[1][:40]}")
    seen, late = [0], []
    def cardbox(m):                                 # web: in place; print: gathered before the problems
        qa = re.findall(r"Q: (.*?)\nA: (.*?)(?=\nQ: |\Z)", m[1].strip(), re.S); h = ""
        for q, a in qa:
            seen[0] += 1; k = f"{c.id}-{seen[0]}"; q, a = inl(q), inl(a)
            if not pr: cards.append(dict(id=k, ch=c.id, n=c.n, q=q, a=a))
            h += f'<li id="q-{k}">{q} <a class="x" href="#a-{k}">answer</a></li>' if pr else \
                 f'<div class="card" data-id="{k}"><p class="q">{q}</p><div class="a" hidden>{a}</div></div>'
            if pr: solutions.append(("card", c, f'<li id="a-{k}">{a}</li>'))
        if pr: late.append(h); return "\n"
        return hold(f'<section class="cards"><h3>Recall</h3><p class="hint">Answer from memory, then check.</p><div class="deck">{h}</div></section>')
    def probs(m):
        ps = re.findall(r"P: (.*?)\nS: (.*?)(?=\nP: |\Z)", m[1].strip(), re.S); h = ""
        for i, (q, a) in enumerate(ps):
            k = f"{c.n}.{i+1}"; q = pandoc(re.sub(r"\{@([\w:.-]+)\}", xref(c, pr), q)); a = pandoc(re.sub(r"\{@([\w:.-]+)\}", xref(c, pr), a))
            h += f'<div class="prob" id="p-{c.id}-{i+1}"><b>{k}</b><div>{q}' + ("" if pr else f"<details><summary>Worked solution</summary>{a}</details>") + "</div></div>"
            if pr: solutions.append(("prob", c, f'<div class="prob"><b>{k}</b><div>{a}</div></div>'))
        cs = f'<section class="cards"><h3>Recall</h3><p class="hint">Answer from memory, then check.</p><ol>{"".join(late)}</ol></section>' if late else ""
        return hold(f'{cs}<section class="probs"><h3>Problems</h3>{h}</section>')
    s = re.sub(r"\n::: cards\n(.*?)\n:::(?=\n|$)", cardbox, s, flags=re.S)
    s = re.sub(r"\n::: problems\n(.*?)\n:::(?=\n|$)", probs, s, flags=re.S)
    s = re.sub(r"\{\{(.*?)\}\}", tag, s, flags=re.S)
    s = re.sub(r"\n::: (math|key|history|algo) ?([^\n]*)\n(.*?)\n:::(?=\n|$)",
               lambda m: f"\n\n<div class=\"box {m[1]}\">\n\n" + (f"#### {m[2]}\n\n" if m[2] else "") + m[3] + "\n\n</div>\n", s, flags=re.S)
    def eq(m):
        i = f"eq:{m[2]}"; return f'<span class="eq" id="eq-{m[2]}">$${m[1].strip()}\\tag{{{ref[i][1]}}}$$</span>'
    s = re.sub(r"\$\$((?:(?!\$\$).)*?)\$\$\s*\{#eq:([\w-]+)\}", eq, s, flags=re.S)
    s = re.sub(r"\{@([\w:.-]+)\}", xref(c, pr), s)
    k = [0]
    def note(m): k[0] += 1; return f'<span class="sr">{k[0]}</span><span class="sn"><i class="sr">{k[0]}</i> {m[1]}</span>'
    def notes(t):                                   # ^[...] with nested brackets
        o, i = "", 0
        while (j := t.find("^[", i)) >= 0:
            d, e = 1, j + 2
            while d: d += {"[": 1, "]": -1}.get(t[e], 0); e += 1
            o += t[i:j] + note([0, t[j+2:e-1]]); i = e
        return o + t[i:]
    s = notes(s); h = pandoc(s)
    h = re.sub(r"<p>XBLOCK(\d+)X</p>", lambda m: blocks[int(m[1])], h)
    h = re.sub(r"<table(.*?)</table>", r'<div class="scroll"><table\1</table></div>', h, flags=re.S)
    if "XBLOCK" in h: raise SystemExit(f"{c.id}: block left inside a paragraph: " + h[h.index("XBLOCK")-200:][:260])
    secs = []
    def sec(m): i = f"{c.id}-s{len(secs)+1}"; secs.append((i, m[1])); return f'<h2 id="{i}">{m[1]}</h2>'
    h = re.sub(r"<h2>(.*?)</h2>", sec, h); c.secs = secs
    return h
LEVEL = {"1": "Start here", "2": "Building up", "3": "Working level", "4": "Frontier"}
def opener(c):
    num = f'<span class="cn">{c.n}</span>' if c.n.isdigit() else ""
    return f'<header class="ch" id="{c.id}">{num}<h1>{c.meta["title"]}</h1><p class="lede">{pandoc(c.meta["lede"]).strip()[3:-4]}</p></header>'
parts = {}
for c in chs: parts.setdefault(c.meta["part"], []).append(c)
MINI = (KIT / "favicon.svg").read_text().strip()
fav = "data:image/svg+xml," + re.sub(r"[#%<>\"]", lambda m: "%%%02X" % ord(m[0]), MINI)

if only in (None, "web"):
    for d in ("fonts", "katex"): shutil.rmtree(WEB / d, ignore_errors=True)
    (WEB / "fonts").mkdir(); [shutil.copy(f, WEB / "fonts") for f in (KIT / "fonts").glob("*.woff2")]
    shutil.copytree(KIT / "vendor/katex/fonts", WEB / "katex/fonts"); shutil.copy(KIT / "vendor/katex/katex.min.css", WEB / "katex"); shutil.copy(KIT / "vendor/katex/LICENSE", WEB / "katex")
    shutil.copy(KIT / "style.css", WEB); shutil.copy(KIT / "book.js", WEB)
    (WEB / "widgets.js").write_text((KIT / "widgetlib.js").read_text() + "\n" + "\n".join(f.read_text() for f in sorted((SRC / "widgets").glob("*.js"))))
    if (SRC / "cover.jpg").exists(): shutil.copy(SRC / "cover.jpg", WEB)
    bodies = [math_all(convert(c, False)) for c in chs]
    flat = math_all("\1".join(x["q"] + "\2" + x["a"] for x in cards)).split("\1")
    cj = [{**x, "q": y.split("\2")[0], "a": y.split("\2")[1]} for x, y in zip(cards, flat)]
    (WEB / "cards.js").write_text("window.CARDS=" + json.dumps(cj, ensure_ascii=False).replace("</", "<\\/") + ";\n")
    def nav(cur):
        h = ""
        for p, cs in parts.items():
            h += f"<li class=\"pt\">{p}</li>" + "".join(f'<li><a href="{c.file}"{" aria-current=page" if c is cur else ""} data-ch="{c.id}"><i>{c.n if c.n.isdigit() else ""}</i>{c.meta["title"]}</a></li>' for c in cs)
        return f'<nav class="toc" id="toc" aria-label="Contents"><ol><li><a href="index.html"><i></i>Cover</a></li>{h}<li><a href="review.html"><i></i>Review cards</a></li></ol></nav>'
    def page(title, body, cur=None, cls="", desc="", widgets=False):
        return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>{html.escape(title)}</title>
<meta name="claude:search" content="{html.escape(desc, quote=True)}">
<meta name="viewport" content="width=device-width,initial-scale=1"><link rel="icon" href="{fav}">
<link rel="stylesheet" href="katex/katex.min.css"><link rel="stylesheet" href="style.css"></head>
<body class="{cls}"><header class="bar"><button id="menu" type="button" aria-expanded="false" aria-controls="toc">Contents</button><a href="index.html">{html.escape(meta["title"])}</a><span class="pg"></span></header>
{nav(cur)}
{body}
<script src="cards.js"></script><script src="book.js"></script>{'<script src="widgets.js"></script>' if widgets else ''}</body></html>
"""
    for i, (c, b) in enumerate(zip(chs, bodies)):
        pv = chs[i-1] if i else None; nx = chs[i+1] if i + 1 < len(chs) else None
        secs = "".join(f'<a href="#{a}">{t}</a>' for a, t in c.secs)
        foot = '<nav class="pn">' + (f'<a href="{pv.file}"><span>Back</span>{pv.meta["title"]}</a>' if pv else "<span></span>") + (f'<a class="nx" href="{nx.file}"><span>Next</span>{nx.meta["title"]}</a>' if nx else '<a class="nx" href="review.html"><span>Next</span>Review cards</a>') + "</nav>"
        (WEB / c.file).write_text(page(f'{c.meta["title"]}, {meta["title"]}', f'<main data-ch="{c.id}">{math_all(opener(c))}<nav class="secs" aria-label="Sections">{secs}</nav><article>{b}</article>{foot}</main>', c, "", c.meta["lede"].replace("$", ""), "data-w=" in b))
    toc = "".join(f'<section><h2>{p}</h2><ol>' + "".join(f'<li><a href="{c.file}" data-ch="{c.id}"><i>{c.n if c.n.isdigit() else ""}</i><b>{c.meta["title"]}</b><span>{math_all(pandoc(c.meta["lede"]).strip()[3:-4])}</span></a></li>' for c in cs) + "</ol></section>" for p, cs in parts.items())
    stats = dict(figs=sum(k.startswith("fig:") for k in ref), wid=sum(b.count("data-w=") for b in bodies), code=sum(k.startswith("code:") for k in ref), cards=len(cards))
    (WEB / "index.html").write_text(page(meta["title"], f'<main class="cover"><div class="hero"><img src="cover.jpg" alt="{html.escape(meta["cover_alt"], quote=True)}"><div><h1>{meta["title"]}</h1><p>{meta["subtitle"]}</p><a class="go" href="{chs[0].file}">Start reading</a></div></div><div class="intro"><p>{meta["blurb"].format(**stats)}</p></div><div class="contents">{toc}</div></main>', None, "home", meta["search"]))
    (WEB / "review.html").write_text(page(f"Review cards, {meta['title']}", '<main><header class="ch"><h1>Review cards</h1><p class="lede">Cards come back after longer and longer gaps: 1 day, 3, 7, 16, 35, 90. Progress is stored in this browser only.</p></header><article><div id="review"></div></article></main>', None, "", "Spaced-repetition review cards for the booklet."))
    strip = lambda t: re.sub(r"\s+", " ", re.sub(r'<span class="math (inline|display)">(.*?)</span>', r"\\(\2\\)", t, flags=re.S)).replace("\t", " ")
    (BOOK / "cards-anki.tsv").write_text("#separator:tab\n#html:true\n#tags column:3\n" + "\n".join(f'{strip(x["q"])}\t{strip(x["a"])}\t{BOOK.name}::{x["ch"]}' for x in cards) + "\n")
    print("web:", stats, "words:", sum(len(re.sub(r"\{\{code.*?\}\}|<[^>]+>|\$[^$]*\$", " ", c.body).split()) for c in chs))
    for k in ref:
        if k.startswith("fig:") and k not in used: print("  figure never referenced in text:", k)

# ---------------------------------------------------------------- PDF
if only in (None, "pdf"):
    solutions.clear(); body = ""
    pagecss = "".join(f'.pc-{c.id}{{page:pg-{c.id}}}@page pg-{c.id}{{@top-left{{content:"{c.n + "  " if c.n.isdigit() else ""}{c.meta["title"]}"}}}}' for c in chs)
    for p, cs in parts.items():
        for c in cs: body += f'<section class="pc pc-{c.id}">{opener(c)}<article>{convert(c, True)}</article></section>'
    def back(kind, wrap):
        o = ""
        for c in chs:
            x = "".join(h for k, cc, h in solutions if k == kind and cc is c)
            if x: o += f"<h3>{c.n}. {c.meta['title']}</h3>{wrap[0]}{x}{wrap[1]}"
        return o
    body += f'<section class="pc ans"><header class="ch" id="solutions"><h1>Worked solutions</h1></header>{back("prob", ("", ""))}</section><section class="pc ans"><header class="ch" id="answers"><h1>Recall answers</h1></header>{back("card", ("<ol>", "</ol>"))}</section>'
    body = math_all(body)
    extra = [("solutions", "Worked solutions"), ("answers", "Recall answers")]
    def render(pages):
        row = lambda i, n, t: f'<li><a href="#{i}"><i>{n}</i><span>{t}</span><em>{pages.get(i, "")}</em></a></li>'
        toc = "".join(f"<h2>{p}</h2><ol>" + "".join(row(c.id, c.n if c.n.isdigit() else "", c.meta["title"]) for c in cs) + "</ol>" for p, cs in parts.items()) + "<h2>Back matter</h2><ol>" + "".join(row(i, "", t) for i, t in extra) + "</ol>"
        h = f"""<!DOCTYPE html><html lang="en" class="print"><head><meta charset="utf-8"><title>{html.escape(meta["title"])}</title><link rel="stylesheet" href="web/katex/katex.min.css"><link rel="stylesheet" href="web/style.css"><style>{(KIT/"print.css").read_text()}{pagecss}</style></head><body>
<section class="pcover"><img src="web/cover.jpg" alt=""><div><h1>{meta["title"]}</h1><p>{meta["subtitle"]}</p></div></section>
<section class="ptoc"><h1>Contents</h1>{toc}</section>{body}</body></html>"""
        f = BOOK / ".print.html"; f.write_text(h); out = BOOK / f"{BOOK.name}.pdf"
        r = subprocess.run(["node", str(KIT / "pdf.js"), str(f), str(out)], capture_output=True, text=True)
        if r.returncode: raise SystemExit(r.stderr)
        f.unlink(); return out
    from pypdf import PdfReader
    out = render({}); rd = PdfReader(out); pages = {}
    ids = [c.id for c in chs] + [i for i, _ in extra]
    for k, d in rd.named_destinations.items():
        if k.lstrip("/") in ids: pages[k.lstrip("/")] = rd.get_destination_page_number(d) + 1
    if len(pages) != len(ids): raise SystemExit(f"missing page numbers: {set(ids) - set(pages)}")
    out = render(pages); print("pdf:", len(PdfReader(out).pages), "pages", out.stat().st_size // 1024, "KB")
