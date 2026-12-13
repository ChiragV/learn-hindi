"""Shared helpers: parse the course file and measure reading difficulty of Hindi words.

The difficulty checker turns the written level rules in content/hindi-course.md into
numbers so that every word, including future additions, is judged the same way.
It suggests a level; the level written in the WORD BANK is still the one used.
"""
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COURSE = ROOT / "content" / "hindi-course.md"

VIRAMA = "्"
NUKTA = "़"
ANUSVARA = "ं"
CHANDRABINDU = "ँ"
VISARGA = "ः"

# Matra weights: how much extra decoding effort each vowel sign adds.
MATRA_WEIGHT = {
    "ा": 1.0,   # ा
    "ि": 1.5,   # ि  (written before the consonant it follows in sound)
    "ी": 1.5,   # ी
    "ु": 1.5,   # ु
    "ू": 1.5,   # ू
    "े": 1.5,   # े
    "ो": 1.5,   # ो
    "ै": 2.0,   # ै
    "ौ": 2.0,   # ौ
    "ॉ": 2.0,   # ॉ
    "ृ": 3.0,   # ृ
}

# Conjuncts whose written shape no longer shows both letters plainly.
TRANSFORMED = {"क्ष", "ज्ञ", "त्र", "श्र", "द्ध", "द्य", "द्व", "द्द", "द्र", "ट्ट", "ड्ड",
               "क्त", "ह्म", "ह्य", "ङ्क", "ङ्ग", "ट्र", "ड्र"}
DENSE = {"क्ष", "ज्ञ", "श्र"}


def is_consonant(ch):
    return "क" <= ch <= "ह" or "क़" <= ch <= "य़"


def is_independent_vowel(ch):
    return "ऄ" <= ch <= "औ"


def nfc(s):
    return unicodedata.normalize("NFC", s.strip())


def dedupe_key(word):
    """Spelling key for duplicates: बाज़ार and बाजार count as the same word."""
    w = unicodedata.normalize("NFD", word)
    return w.replace(NUKTA, "").replace(CHANDRABINDU, ANUSVARA)


def clusters(word):
    """Return the consonant clusters joined by virama, e.g. 'प्र', 'स्त्र'."""
    w = unicodedata.normalize("NFD", word)
    out, i = [], 0
    while i < len(w):
        if is_consonant(w[i]):
            j = i + 1
            if j < len(w) and w[j] == NUKTA:
                j += 1
            start = i
            while j + 1 < len(w) and w[j] == VIRAMA and is_consonant(w[j + 1]):
                j += 2
                if j < len(w) and w[j] == NUKTA:
                    j += 1
            seg = w[start:j]
            if VIRAMA in seg:
                out.append(unicodedata.normalize("NFC", seg))
            i = j
        else:
            i += 1
    return out


def _word_features(word):
    w = unicodedata.normalize("NFD", word)
    aks = sum(1 for k, ch in enumerate(w)
              if (is_consonant(ch) and not (k + 1 < len(w) and w[k + 1] == VIRAMA)
                  and not (k + 2 < len(w) and w[k + 1] == NUKTA and w[k + 2] == VIRAMA))
              or is_independent_vowel(ch))
    steps = max(0, aks - 2)
    steps += sum(MATRA_WEIGHT.get(ch, 0) for ch in w)
    steps += sum(1 for ch in w if ch in (ANUSVARA, CHANDRABINDU, VISARGA, NUKTA))
    steps += sum(1.5 for ch in w if ch == "ऑ")  # ऑ
    cl = clusters(word)
    transformed = 0
    dense = False
    for c in cl:
        if c in TRANSFORMED or c.startswith("र" + VIRAMA) or c.endswith(VIRAMA + "र"):
            transformed += 1
        if any(d in c for d in DENSE) or c.count(VIRAMA) >= 2:
            dense = True
    # A vowel sign hanging off a conjunct (e.g. स्कृ, क्रि) is harder to see.
    nw = unicodedata.normalize("NFC", w)
    for c in cl:
        idx = nw.find(c)
        if idx >= 0 and idx + len(c) < len(nw) and nw[idx + len(c)] == "ृ":
            transformed += 1
    return aks, steps, cl, transformed, dense


def _level_for_word(word):
    aks, steps, cl, transformed, dense = _word_features(word)
    if not cl:
        if steps <= 0:
            return 1, steps
        for limit, lvl in ((2, 2), (3, 3), (4.5, 4), (6, 5)):
            if steps <= limit:
                return lvl, steps
        return 6, steps
    lvl = 5 + (len(cl) - 1) * 2 + transformed
    if steps > 3:
        lvl += 1
    if steps > 5:
        lvl += 1
    if dense:
        lvl += 3
    return min(lvl, 10), steps + 10 * len(cl) + 5 * transformed


def suggest_level(text):
    """Suggested 1-10 level, plus a fine-grained score for ordering inside a level."""
    parts = [p for p in re.split(r"[\s\-]+", text) if p]
    results = [_level_for_word(p) for p in parts]
    lvl = max(r[0] for r in results)
    score = sum(r[1] for r in results)
    if len(parts) > 1:
        lvl = min(10, lvl + 1)
    return lvl, score


def reading_focus(text):
    """Short learner-facing tags describing what to watch for while reading."""
    tags = []
    for c in dict.fromkeys(c for p in re.split(r"[\s\-]+", text) for c in clusters(p)):
        tags.append(("conjunct", c))
    w = unicodedata.normalize("NFD", text)
    if "ृ" in w:
        tags.append(("sign", "ृ"))
    if CHANDRABINDU in w:
        tags.append(("sign", "ँ"))
    if ANUSVARA in w:
        tags.append(("sign", "ं"))
    if NUKTA in w:
        tags.append(("sign", "़"))
    if VISARGA in w:
        tags.append(("sign", "ः"))
    return tags


# ---------------------------------------------------------------- parsing

BLOCK_RE = re.compile(r"^```text ([A-Z ]+)\n(.*?)^```", re.M | re.S)


def read_blocks(path=COURSE):
    text = path.read_text(encoding="utf-8")
    blocks = {}
    for m in BLOCK_RE.finditer(text):
        rows = []
        for n, line in enumerate(m.group(2).splitlines()):
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            rows.append([nfc(x) for x in line.split("|")])
        blocks[m.group(1).strip()] = rows
    return text, blocks
