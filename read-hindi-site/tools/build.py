"""Build the website (docs/) and the Kindle-ready book (book/) from content/hindi-course.md.

  python3 tools/build.py

No third-party packages are needed. Every lesson is built from one chapter model, so the
web pages and the book always contain the same content in the same order.
"""
import html
import json
import re
import shutil
import sys
import zipfile
from collections import OrderedDict
from datetime import date
from pathlib import Path

from hindi import ROOT, clusters, dedupe_key, read_blocks, reading_focus, suggest_level, VIRAMA, TRANSFORMED, DENSE

DOCS = ROOT.parent / "docs"  # repo-root /docs: the folder GitHub Pages publishes
BOOK = ROOT / "book"
ASSETS = Path(__file__).resolve().parent / "assets"
TITLE = "Read Hindi"
SUBTITLE = "From the alphabet to your first sentences"
esc = html.escape

VOWEL_SIGNS = {"अ": "", "आ": "ा", "इ": "ि", "ई": "ी", "उ": "ु", "ऊ": "ू", "ऋ": "ृ", "ए": "े",
               "ऐ": "ै", "ओ": "ो", "औ": "ौ", "अं": "ं", "अः": "ः"}


# ---------------------------------------------------------------- content model

def level_rules(text):
    rules = {}
    for m in re.finditer(r"^\d+\. Level (\d+): (.+)$", text, re.M):
        rules[int(m.group(1))] = m.group(2).strip()
    return rules


def load():
    text, b = read_blocks()
    warnings = []
    words = OrderedDict()
    for row in b["WORD BANK"]:
        row += [""] * (5 - len(row))
        lvl, word, pron, eng, note = row[:5]
        if not lvl.isdigit() or not 1 <= int(lvl) <= 10:
            warnings.append(f"Bad level '{lvl}' for {word}; skipped.")
            continue
        key = dedupe_key(word)
        if key in words:
            warnings.append(f"Duplicate word {word} (level {lvl}); the first entry is used.")
            continue
        sug, score = suggest_level(word)
        if abs(sug - int(lvl)) >= 2:
            warnings.append(f"{word} is level {lvl} but the level rules suggest {sug}.")
        words[key] = dict(level=int(lvl), word=word, pron=pron, english=eng, note=note, score=score)
    sentences = OrderedDict()
    for row in b.get("SENTENCES", []):
        if len(row) < 4:
            warnings.append(f"Sentence row needs 4 fields: {' | '.join(row)}")
            continue
        sentences.setdefault(row[0], []).append(dict(hindi=row[1], pron=row[2], english=row[3]))
    return text, b, list(words.values()), sentences, warnings


def build_chapters():
    text, b, words, sentences, warnings = load()
    rules = level_rules(text)
    chapters = []

    # Chapter: characters
    vowels = [dict(char=r[0], pron=r[1], sign=VOWEL_SIGNS.get(r[0], "")) for r in b["VOWELS"]]
    groups = OrderedDict()
    for g, ch, pr in b["CONSONANTS"]:
        groups.setdefault(g, []).append(dict(char=ch, pron=pr))
    chapters.append(dict(slug="alphabet", kind="alphabet", title="The Devanagari alphabet",
                         hindi="वर्णमाला",
                         intro=["Hindi is written in Devanagari. It is read left to right, and most letters "
                                "hang from a line across the top called the shirorekha.",
                                "There are two kinds of letters. Vowels (स्वर) are sounds on their own. "
                                "Consonants (व्यंजन) carry a built-in short \"a\" sound: क is \"ka\", not just \"k\".",
                                "Each vowel also has a sign form (matra) that attaches to a consonant. "
                                "You will use these signs in the next chapter."],
                         vowels=vowels, groups=groups))

    # Chapter: barakhadi
    cols = [dict(label=r[0], sign=(r[1] if len(r) > 1 else "")) for r in b["BARAKHADI VOWELS"]]
    rows = []
    for ch, pr in b["BARAKHADI"]:
        stem = pr[:-1] if pr.endswith("a") else pr
        rows.append(dict(char=ch, pron=pr,
                         cells=[dict(text=ch + c["sign"], pron=stem + c["label"]) for c in cols]))
    chapters.append(dict(slug="barakhadi", kind="barakhadi", title="Barakhadi: consonants with vowel signs",
                         hindi="बारहखड़ी",
                         intro=["Barakhadi is the table of every consonant joined with every vowel sign. "
                                "Learn one row, and every other row follows the same pattern.",
                                "Read across a row: क, का, कि, की... The consonant stays the same and only "
                                "the vowel sound changes. Note that ि is written before the consonant "
                                "but sounds after it."],
                         cols=cols, rows=rows))

    # Chapter: tricky sounds that barakhadi does not cover
    examples = OrderedDict()
    for row in b.get("TRICKY SOUNDS", []):
        if len(row) >= 5:
            examples.setdefault(row[0], []).append(dict(hindi=row[1], split=row[2], pron=row[3], english=row[4]))
    topics = [dict(id=r[0], title=r[1], hindi=r[2], text=r[3], examples=examples.get(r[0], []))
              for r in b.get("TRICKY TOPICS", []) if len(r) >= 4]
    if topics:
        chapters.append(dict(slug="tricky-sounds", kind="tricky", title="Tricky spellings and sounds",
                             hindi="कठिन उच्चारण",
                             intro=["Barakhadi shows one consonant with one vowel. Real words also have silent "
                                    "letters, letters that join, and marks above and below. This chapter shows "
                                    "each one, how it is written piece by piece, and how it is said."],
                             topics=topics))

    # Word chapters, with a conjunct primer before the first level that uses conjuncts.
    by_level = OrderedDict((lvl, []) for lvl in range(1, 11))
    for w in words:
        by_level[w["level"]].append(w)
    first_conj_level = min((w["level"] for w in words if clusters(w["word"])), default=11)
    for lvl, items in by_level.items():
        if lvl == first_conj_level:
            chapters.append(conjunct_chapter(words))
        if not items:
            continue
        items.sort(key=lambda w: w["score"])
        for w in items:
            w["focus"] = reading_focus(w["word"])
        chapters.append(dict(slug=f"words-level-{lvl}", kind="words", level=lvl,
                             title=f"Words, level {lvl}", hindi=f"शब्द · स्तर {lvl}",
                             intro=[level_intro(rules.get(lvl, ""))], words=items))

    for i, (group, items) in enumerate(sentences.items(), 1):
        chapters.append(dict(slug=f"sentences-{i}-{slugify(group)}", kind="sentences",
                             title=f"Sentences: {group}", hindi="वाक्य",
                             intro=["Read the Hindi first. Show the pronunciation only when you need it."]
                             if i == 1 else [],
                             sentences=items))

    for n, ch in enumerate(chapters, 1):
        ch["num"] = n
        ch["file"] = f"{n:02d}-{ch['slug']}.html"
    return chapters, words, sentences, warnings


def level_intro(rule):
    rule = rule.replace("`", "").strip()
    return f"What makes this level: {rule[:1].lower()}{rule[1:]}" if rule else ""


def conjunct_chapter(words):
    seen = OrderedDict()
    for w in sorted(words, key=lambda w: (w["level"], w["score"])):
        for c in clusters(w["word"]):
            seen.setdefault(c, []).append(w)
    plain, ra, special = [], [], []
    for c, ws in seen.items():
        parts = [p + VIRAMA for p in c.split(VIRAMA)[:-1]] + [c.split(VIRAMA)[-1]]
        entry = dict(conj=c, parts=parts, examples=ws[:3], count=len(ws))
        if c in TRANSFORMED or any(d in c for d in DENSE) or c.count(VIRAMA) >= 2:
            special.append(entry)
        elif c.startswith("र" + VIRAMA) or c.endswith(VIRAMA + "र"):
            ra.append(entry)
        else:
            plain.append(entry)
    return dict(slug="conjuncts", kind="conjuncts", title="Reading conjunct letters", hindi="संयुक्त अक्षर",
                intro=["A conjunct is two or more consonants with no vowel between them. The first "
                       "consonant loses its built-in \"a\" sound. The halant sign ् shows this: "
                       "स् is just \"s\", so स् + त = स्त \"st\".",
                       "Most consonants drop their vertical stroke to make a half letter (स्त, न्य, च्छ). "
                       "र changes shape: before a consonant it becomes a small hook on top (र्म in धर्म), "
                       "after a consonant it becomes a small slanted stroke (प्र in प्रेम).",
                       "A few conjuncts look like new letters. Learn क्ष, त्र, ज्ञ and श्र by sight.",
                       "Every conjunct used in this course's word lists is shown below, with words that use it."],
                groups=[("Half letters", plain), ("Conjuncts with र", ra), ("Special shapes", special)])


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


# ---------------------------------------------------------------- web pages

def page(title, body, depth=0, chapter=None):
    pre = "../" * depth
    data = f' data-chapter="{chapter["num"]}"' if chapter else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@400;600;700&family=Inter:wght@400;600;700&display=swap">
<link rel="stylesheet" href="{pre}assets/style.css">
</head>
<body{data}>
<header class="site"><a class="brand" href="{pre}index.html"><span class="mark">अ</span> {TITLE}</a></header>
{body}
<footer class="site">Built from <code>content/hindi-course.md</code>. Tap any Hindi text to hear it, where your browser has a Hindi voice.</footer>
<script src="{pre}assets/app.js"></script>
</body>
</html>
"""


def hi(text, cls="hi"):
    return f'<span class="{cls}" lang="hi" data-say="{esc(text)}">{esc(text)}</span>'


def toolbar(meaning=True):
    t = ('<div class="toolbar" role="group" aria-label="Display options">'
         '<button type="button" class="toggle" data-toggle="pron" aria-pressed="true">'
         '<span class="dot"></span>Pronunciation</button>')
    if meaning:
        t += ('<button type="button" class="toggle" data-toggle="meaning" aria-pressed="true">'
              '<span class="dot"></span>English meaning</button>')
    return t + "</div>"


def render_chapter(ch, chapters):
    parts = [f'<main class="lesson {ch["kind"]}">',
             f'<p class="eyebrow">Chapter {ch["num"]} of {len(chapters)}</p>',
             f'<h1>{esc(ch["title"])} <span class="h-hi" lang="hi">{esc(ch["hindi"])}</span></h1>']
    for p in ch.get("intro", []):
        if p:
            parts.append(f"<p class=\"intro\">{esc(p)}</p>")
    k = ch["kind"]
    if k == "alphabet":
        parts.append(toolbar(meaning=False))
        parts.append(f'<h2>Vowels <span class="h-hi" lang="hi">स्वर</span> <span class="count">{len(ch["vowels"])}</span></h2><div class="grid letters">')
        for v in ch["vowels"]:
            sign = f'<span class="sign">sign <b lang="hi">{esc("क" + v["sign"]) if v["sign"] else "none"}</b></span>' if v["char"] != "अ" else '<span class="sign">built into every consonant</span>'
            parts.append(f'<div class="card letter">{hi(v["char"], "hi big")}<span class="pron">{esc(v["pron"])}</span>{sign}</div>')
        parts.append("</div>")
        total = sum(len(g) for g in ch["groups"].values())
        parts.append(f'<h2>Consonants <span class="h-hi" lang="hi">व्यंजन</span> <span class="count">{total}</span></h2>')
        for g, items in ch["groups"].items():
            parts.append(f'<h3>{esc(g)}</h3><div class="grid letters">')
            for c in items:
                parts.append(f'<div class="card letter">{hi(c["char"], "hi big")}<span class="pron">{esc(c["pron"])}</span></div>')
            parts.append("</div>")
    elif k == "barakhadi":
        parts.append(toolbar(meaning=False))
        parts.append('<div class="table-wrap"><table class="barakhadi"><thead><tr><th></th>')
        for c in ch["cols"]:
            parts.append(f'<th><span lang="hi">{esc(c["sign"]) if c["sign"] else "–"}</span><small>{esc(c["label"])}</small></th>')
        parts.append("</tr></thead><tbody>")
        for r in ch["rows"]:
            parts.append(f'<tr><th>{hi(r["char"])}</th>')
            for cell in r["cells"]:
                parts.append(f'<td>{hi(cell["text"])}<span class="pron">{esc(cell["pron"])}</span></td>')
            parts.append("</tr>")
        parts.append("</tbody></table></div>")
    elif k == "tricky":
        parts.append(toolbar())
        parts.append('<nav class="jump">' + "".join(
            f'<a href="#{t["id"]}">{esc(t["title"])}</a>' for t in ch["topics"]) + "</nav>")
        for t in ch["topics"]:
            parts.append(f'<section class="topic" id="{t["id"]}"><h2>{esc(t["title"])} '
                         f'<span class="h-hi" lang="hi">{esc(t["hindi"])}</span></h2><p>{esc(t["text"])}</p>'
                         '<div class="grid words">')
            for e in t["examples"]:
                split = " ".join(f'<span class="piece" lang="hi">{esc(x.strip())}</span>' if x.strip() != "+" else
                                 '<span class="plus">+</span>' for x in re.split(r"(\+)", e["split"]))
                parts.append(f'<div class="card word">{hi(e["hindi"], "hi big")}<span class="split">{split}</span>'
                             f'<span class="pron">{esc(e["pron"])}</span><span class="en">{esc(e["english"])}</span></div>')
            parts.append("</div></section>")
    elif k == "conjuncts":
        parts.append(toolbar())
        for gname, entries in ch["groups"]:
            if not entries:
                continue
            parts.append(f'<h2>{esc(gname)} <span class="count">{len(entries)}</span></h2><div class="grid conj">')
            for e in entries:
                eq = " + ".join(esc(p) for p in e["parts"])
                ex = "".join(f'<li>{hi(w["word"])} <span class="pron">{esc(w["pron"])}</span> <span class="en">{esc(w["english"])}</span></li>' for w in e["examples"])
                parts.append(f'<div class="card conj-card"><div class="conj-head">{hi(e["conj"], "hi big")}'
                             f'<span class="eq" lang="hi">{eq}</span></div><ul>{ex}</ul></div>')
            parts.append("</div>")
    elif k == "words":
        parts.append(toolbar())
        parts.append(f'<p class="meta">{len(ch["words"])} words, easiest first.</p><div class="grid words">')
        for w in ch["words"]:
            tags = "".join(f'<span class="tag {t}" lang="hi">{esc(v)}</span>' for t, v in w["focus"])
            parts.append(f'<div class="card word">{hi(w["word"], "hi big")}<span class="pron">{esc(w["pron"])}</span>'
                         f'<span class="en">{esc(w["english"])}</span>'
                         + (f'<span class="tags">{tags}</span>' if tags else "") + "</div>")
        parts.append("</div>")
    elif k == "sentences":
        parts.append(toolbar())
        parts.append('<ol class="sentences">')
        for s in ch["sentences"]:
            parts.append(f'<li class="card sentence">{hi(s["hindi"], "hi")}<span class="pron">{esc(s["pron"])}</span>'
                         f'<span class="en">{esc(s["english"])}</span></li>')
        parts.append("</ol>")

    n = ch["num"]
    prev_ch = chapters[n - 2] if n > 1 else None
    next_ch = chapters[n] if n < len(chapters) else None
    parts.append('<label class="done"><input type="checkbox" data-done> I have read this chapter</label>')
    parts.append('<nav class="pager">')
    parts.append(f'<a class="prev" href="{prev_ch["file"]}"><small>Previous</small>{esc(prev_ch["title"])}</a>' if prev_ch else "<span></span>")
    parts.append(f'<a class="next" href="{next_ch["file"]}"><small>Next</small>{esc(next_ch["title"])}</a>' if next_ch else '<a class="next" href="../index.html"><small>Finished</small>Back to contents</a>')
    parts.append("</nav></main>")
    return page(f'{ch["title"]} · {TITLE}', "\n".join(parts), depth=1, chapter=ch)


def chapter_count_label(ch):
    k = ch["kind"]
    if k == "alphabet":
        return f'{len(ch["vowels"])} vowels, {sum(len(g) for g in ch["groups"].values())} consonants'
    if k == "barakhadi":
        return f'{len(ch["rows"])} × {len(ch["cols"])} table'
    if k == "tricky":
        return f'{len(ch["topics"])} topics'
    if k == "conjuncts":
        return f'{sum(len(e) for _, e in ch["groups"])} conjuncts'
    if k == "words":
        return f'{len(ch["words"])} words'
    return f'{len(ch["sentences"])} sentences'


def render_index(chapters, words, sentences):
    parts = ['<main class="home">',
             f'<section class="hero"><h1>{TITLE} <span class="h-hi" lang="hi">हिंदी पढ़ें</span></h1>'
             f'<p>{SUBTITLE}. Start with every letter, practise the barakhadi, then read '
             f'{len(words)} words in ten levels of difficulty and finish with '
             f'{sum(len(s) for s in sentences.values())} beginner sentences.</p>'
             f'<a class="cta" href="lessons/{chapters[0]["file"]}" data-continue>Start reading</a></section>',
             '<h2>Contents</h2><ol class="toc">']
    part_names = {"alphabet": "Letters", "barakhadi": "Letters", "tricky": "Letters", "words": "Words", "conjuncts": "Words",
                  "sentences": "Sentences"}
    last = None
    for ch in chapters:
        pn = part_names[ch["kind"]]
        if pn != last:
            parts.append(f'<li class="part">{pn}</li>')
            last = pn
        parts.append(f'<li><a href="lessons/{ch["file"]}" data-chapter-link="{ch["num"]}">'
                     f'<span class="num">{ch["num"]}</span><span class="t">{esc(ch["title"])}'
                     f'<small>{chapter_count_label(ch)}</small></span><span class="tick" aria-hidden="true">✓</span></a></li>')
    parts.append("</ol></main>")
    return page(TITLE, "\n".join(parts))


# ---------------------------------------------------------------- book (Markdown + EPUB)

def book_markdown(chapters):
    out = [f"# {TITLE}", "", f"_{SUBTITLE}_", ""]
    for ch in chapters:
        out += [f"## Chapter {ch['num']}. {ch['title']} ({ch['hindi']})", ""]
        out += [p + "\n" for p in ch.get("intro", []) if p]
        k = ch["kind"]
        if k == "alphabet":
            out += ["### Vowels", "", "| Letter | Sound | Sign |", "|---|---|---|"]
            out += [f"| {v['char']} | {v['pron']} | {('क' + v['sign']) if v['sign'] else '–'} |" for v in ch["vowels"]]
            for g, items in ch["groups"].items():
                out += ["", f"### {g}", "", "| Letter | Sound |", "|---|---|"]
                out += [f"| {c['char']} | {c['pron']} |" for c in items]
        elif k == "barakhadi":
            out += ["| " + " | ".join([""] + [c["label"] for c in ch["cols"]]) + " |",
                    "|" + "---|" * (len(ch["cols"]) + 1)]
            out += ["| " + " | ".join([r["char"]] + [c["text"] for c in r["cells"]]) + " |" for r in ch["rows"]]
        elif k == "tricky":
            for t in ch["topics"]:
                out += [f"### {t['title']} ({t['hindi']})", "", t["text"], "",
                        "| Hindi | Written as | Said | Meaning |", "|---|---|---|---|"]
                out += [f"| {e['hindi']} | {e['split']} | {e['pron']} | {e['english']} |" for e in t["examples"]]
                out.append("")
        elif k == "conjuncts":
            for gname, entries in ch["groups"]:
                if entries:
                    out += [f"### {gname}", ""]
                    out += [f"- **{e['conj']}** = {' + '.join(e['parts'])}: " +
                            ", ".join(f"{w['word']} ({w['pron']}, {w['english']})" for w in e["examples"])
                            for e in entries]
                    out.append("")
        elif k == "words":
            out += ["| Hindi | Pronunciation | Meaning |", "|---|---|---|"]
            out += [f"| {w['word']} | {w['pron']} | {w['english']} |" for w in ch["words"]]
        elif k == "sentences":
            for i, s in enumerate(ch["sentences"], 1):
                out += [f"{i}. **{s['hindi']}**  ", f"   _{s['pron']}_  ", f"   {s['english']}", ""]
        out.append("")
    return "\n".join(out)


def xhtml_chapter(ch):
    b = [f"<h1>Chapter {ch['num']}. {esc(ch['title'])}</h1>", f'<p class="hh" lang="hi">{esc(ch["hindi"])}</p>']
    b += [f"<p>{esc(p)}</p>" for p in ch.get("intro", []) if p]
    k = ch["kind"]
    if k == "alphabet":
        b.append("<h2>Vowels</h2><table><tr><th>Letter</th><th>Sound</th><th>Sign</th></tr>")
        b += [f'<tr><td class="hi" lang="hi">{esc(v["char"])}</td><td>{esc(v["pron"])}</td><td lang="hi">{esc("क" + v["sign"]) if v["sign"] else "–"}</td></tr>' for v in ch["vowels"]]
        b.append("</table>")
        for g, items in ch["groups"].items():
            b.append(f"<h2>{esc(g)}</h2><table><tr><th>Letter</th><th>Sound</th></tr>")
            b += [f'<tr><td class="hi" lang="hi">{esc(c["char"])}</td><td>{esc(c["pron"])}</td></tr>' for c in items]
            b.append("</table>")
    elif k == "barakhadi":
        # One small table per consonant reads better on narrow e-reader screens.
        for r in ch["rows"]:
            b.append(f'<h3 lang="hi">{esc(r["char"])} ({esc(r["pron"])})</h3><p class="row" lang="hi">' +
                     " · ".join(f'{esc(c["text"])} <span class="pr">{esc(c["pron"])}</span>' for c in r["cells"]) + "</p>")
    elif k == "tricky":
        for t in ch["topics"]:
            b.append(f'<h2>{esc(t["title"])}</h2><p>{esc(t["text"])}</p><table>'
                     '<tr><th>Hindi</th><th>Written as</th><th>Said</th><th>Meaning</th></tr>')
            b += [f'<tr><td class="hi" lang="hi">{esc(e["hindi"])}</td><td lang="hi">{esc(e["split"])}</td>'
                  f'<td>{esc(e["pron"])}</td><td>{esc(e["english"])}</td></tr>' for e in t["examples"]]
            b.append("</table>")
    elif k == "conjuncts":
        for gname, entries in ch["groups"]:
            if entries:
                b.append(f"<h2>{esc(gname)}</h2><ul>")
                b += [f'<li><span class="hi" lang="hi">{esc(e["conj"])}</span> = <span lang="hi">{esc(" + ".join(e["parts"]))}</span>: ' +
                      ", ".join(f'<span lang="hi">{esc(w["word"])}</span> ({esc(w["pron"])}, {esc(w["english"])})' for w in e["examples"]) + "</li>"
                      for e in entries]
                b.append("</ul>")
    elif k == "words":
        b.append("<table><tr><th>Hindi</th><th>Pronunciation</th><th>Meaning</th></tr>")
        b += [f'<tr><td class="hi" lang="hi">{esc(w["word"])}</td><td>{esc(w["pron"])}</td><td>{esc(w["english"])}</td></tr>' for w in ch["words"]]
        b.append("</table>")
    elif k == "sentences":
        b.append("<ol>")
        b += [f'<li><p class="hi" lang="hi">{esc(s["hindi"])}</p><p class="pr">{esc(s["pron"])}</p><p>{esc(s["english"])}</p></li>' for s in ch["sentences"]]
        b.append("</ol>")
    return ('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n'
            '<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en" xml:lang="en">'
            f'<head><meta charset="utf-8"/><title>{esc(ch["title"])}</title><link rel="stylesheet" href="book.css"/></head>'
            f'<body>{"".join(b)}</body></html>')


BOOK_CSS = """body{font-family:serif;line-height:1.5}
.hi{font-size:1.4em}.hh{font-size:1.3em;margin-top:0}.pr{font-style:italic;color:#555}
table{border-collapse:collapse;width:100%}td,th{border-bottom:1px solid #ccc;padding:.3em;text-align:left}
li p{margin:.1em 0}li{margin-bottom:.8em}.row{font-size:1.2em;line-height:1.9}"""


def write_epub(chapters, path):
    uid = "urn:read-hindi:course"
    files = [(f"ch{ch['num']:02d}.xhtml", ch) for ch in chapters]
    manifest = "".join(f'<item id="c{ch["num"]}" href="{f}" media-type="application/xhtml+xml"/>' for f, ch in files)
    spine = "".join(f'<itemref idref="c{ch["num"]}"/>' for f, ch in files)
    opf = f"""<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid" xml:lang="en">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="uid">{uid}</dc:identifier><dc:title>{TITLE}: {SUBTITLE}</dc:title>
<dc:language>en</dc:language><dc:language>hi</dc:language>
<meta property="dcterms:modified">{date.today().isoformat()}T00:00:00Z</meta>
</metadata>
<manifest><item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>
<item id="css" href="book.css" media-type="text/css"/>{manifest}</manifest>
<spine>{spine}</spine></package>"""
    nav = ('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n<html xmlns="http://www.w3.org/1999/xhtml" '
           'xmlns:epub="http://www.idpf.org/2007/ops"><head><meta charset="utf-8"/><title>Contents</title></head><body>'
           '<nav epub:type="toc"><h1>Contents</h1><ol>' +
           "".join(f'<li><a href="{f}">{ch["num"]}. {esc(ch["title"])}</a></li>' for f, ch in files) +
           "</ol></nav></body></html>")
    container = ('<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
                 '<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>'
                 '</rootfiles></container>')
    with zipfile.ZipFile(path, "w") as z:
        z.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        z.writestr("META-INF/container.xml", container, compress_type=zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/content.opf", opf, compress_type=zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/nav.xhtml", nav, compress_type=zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/book.css", BOOK_CSS, compress_type=zipfile.ZIP_DEFLATED)
        for f, ch in files:
            z.writestr(f"OEBPS/{f}", xhtml_chapter(ch), compress_type=zipfile.ZIP_DEFLATED)


# ---------------------------------------------------------------- main

def main():
    chapters, words, sentences, warnings = build_chapters()
    if DOCS.exists():
        shutil.rmtree(DOCS)
    (DOCS / "lessons").mkdir(parents=True)
    shutil.copytree(ASSETS, DOCS / "assets")
    (DOCS / ".nojekyll").write_text("")
    (DOCS / "index.html").write_text(render_index(chapters, words, sentences), encoding="utf-8")
    for ch in chapters:
        (DOCS / "lessons" / ch["file"]).write_text(render_chapter(ch, chapters), encoding="utf-8")
    toc = [dict(num=c["num"], title=c["title"], file="lessons/" + c["file"]) for c in chapters]
    (DOCS / "assets" / "chapters.json").write_text(json.dumps(toc, ensure_ascii=False, indent=1), encoding="utf-8")

    BOOK.mkdir(exist_ok=True)
    (BOOK / "read-hindi.md").write_text(book_markdown(chapters), encoding="utf-8")
    write_epub(chapters, BOOK / "read-hindi.epub")

    print(f"Built {len(chapters)} chapters: {len(words)} words, "
          f"{sum(len(s) for s in sentences.values())} sentences.")
    for w in warnings:
        print("warning:", w, file=sys.stderr)


if __name__ == "__main__":
    main()
