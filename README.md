# Read Hindi · हिंदी पढ़ें

A free, step-by-step course for learning to **read Hindi**, from the first letter of the
Devanagari alphabet to your first full sentences. Lessons go from simple to complex, and
every Hindi word and sentence comes with simple English pronunciation and its meaning.

The course is a static website (hosted on GitHub Pages) and a Kindle-ready e-book. Both are
generated from the same source file, so they always contain the same lessons.

**Live site:** https://chiragv.github.io/learn-hindi/

## What you will learn

| # | Chapter | What it covers |
|---|---|---|
| 1 | The Devanagari alphabet | All 13 vowels and 38 consonants, grouped by where they are said, with each vowel's sign form |
| 2 | Barakhadi | Every consonant with every vowel sign (क, का, कि, की …) in one table, with pronunciation |
| 3 | Tricky spellings and sounds | What barakhadi does not teach: the silent "a" (धर्म is *dharm*), र on top (र्म) and below (प्र), the ृ sign (आकृति *aakriti*), half letters, क्ष त्र ज्ञ श्र, doubled letters, ं ँ ः, dotted letters (ड़ ज़ फ़), ॉ, and why ि is written first |
| 4–7 | Words, levels 1–4 | Short words without conjuncts, getting longer and adding more vowel signs |
| 8 | Reading conjunct letters | Every conjunct used in the course, how it breaks into parts, with example words |
| 9–14 | Words, levels 5–10 | Words with conjuncts, up to dense forms like श्रद्धा and स्वास्थ्य |
| 15–19 | Sentences | Beginner sentences in five lessons, from "यह घर है।" to longer everyday sentences |

There are 520 words in ten levels. Levels are set by **how hard a word is to read**, not by how
hard its meaning is. Conjuncts raise the level the most.

## Features

- **Pronunciation toggle:** show or hide the English pronunciation on any lesson. The Hindi
  and the meaning stay visible.
- **Meaning toggle:** hide the English meanings to test yourself. Hover over a card to peek.
- **Listen:** tap any Hindi text to hear it, if your browser or phone has a Hindi voice.
- **Progress:** tick off chapters as you finish them. The home page remembers where you stopped.
- Works on phones, has a dark mode, and needs no account. Settings are saved in your browser only.

## Kindle and e-book

Each build also writes:

- `read-hindi-site/book/read-hindi.epub`: send it to your Kindle with Amazon's *Send to Kindle*, or open it in
  any e-reader app. It can also be used as the manuscript for Kindle Direct Publishing.
- `read-hindi-site/book/read-hindi.md`: the whole course as one Markdown file.

In the book, the pronunciation is always shown, because e-readers have no toggles.

## Project layout

| Path | What it is |
|---|---|
| `read-hindi-site/content/hindi-course.md` | **The single source of truth**: the specification, level rules, characters, tricky sounds, word bank, and sentences |
| `read-hindi-site/content/word-bank-changes.md` | Record of the one-time clean-up of the word bank (duplicates merged, levels re-assigned) |
| `read-hindi-site/tools/build.py` | Builds the website into `docs/` and the book into `read-hindi-site/book/` |
| `read-hindi-site/tools/hindi.py` | Reads the course file and measures reading difficulty using the level rules |
| `read-hindi-site/tools/relevel.py` | Checks word levels against the rules. `--write` re-levels and sorts the word bank |
| `read-hindi-site/tools/assets/` | Website style sheet and script |
| `docs/` | The generated website. Do not edit by hand |
| `read-hindi-site/book/` | The generated EPUB and Markdown book. Do not edit by hand |

## Adding words, sentences, or topics

Everything is edited in `read-hindi-site/content/hindi-course.md`. You never edit the HTML pages.

1. Add a line to the right block:
   - **Word:** in `WORD BANK`, as `level | देवनागरी | pronunciation | english | notes`
   - **Sentence:** in `SENTENCES`, as `lesson name | देवनागरी | pronunciation | english`.
     A new lesson name creates a new sentence chapter.
   - **Tricky sound example:** in `TRICKY SOUNDS`, as `topic | word | split | pronunciation | english`
2. Check the word levels:
   ```sh
   python3 read-hindi-site/tools/relevel.py
   ```
   This lists any word whose level does not match the level rules. You can keep your own level.
   The check is only a guide.
3. Rebuild the website and the book:
   ```sh
   python3 read-hindi-site/tools/build.py
   ```
   The build warns about duplicate words and levels that look wrong.
4. Commit everything, including `docs/` and `read-hindi-site/book/`, and push.

You only need Python 3.9 or newer. There are no packages to install.

Pronunciation uses simple learner spelling, not academic transliteration: `aa` for आ/ा,
`ee` for ई/ी, `oo` for ऊ/ू, `n` for nasal sounds, and no final "a" where Hindi drops it.

## How the site is built (Python)

Python is only the build tool. It never runs on the website.

1. `read-hindi-site/tools/hindi.py` reads the course file and scores how hard each Hindi
   word is to read.
2. `read-hindi-site/tools/build.py` generates the website in `docs/` and the book in
   `read-hindi-site/book/` from that one source file.
3. `read-hindi-site/tools/relevel.py` checks that word levels follow the level rules.

GitHub Pages serves only the finished files in `docs/` as static HTML, CSS, and JavaScript.
To rebuild after changing lessons, run `python3 read-hindi-site/tools/build.py` on your own
machine, then commit and push. Only the Python standard library is used, so there is nothing
to install beyond Python 3.9 or newer.

## Publishing on GitHub Pages

1. Push this repository to GitHub. A public repository is needed for Pages on a free account.
2. On GitHub, open **Settings → Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**, then branch `main` and
   folder `/docs`, and click **Save**.
4. After a minute the site is live at https://chiragv.github.io/learn-hindi/.

Each time you push a new build, the site updates on its own.

## Preview locally

Open `docs/index.html` in a browser, or run a small local server:

```sh
python3 -m http.server --directory docs 8000
```

Then visit http://localhost:8000.
