"""Check (default) or rewrite (--write) the WORD BANK so levels follow the level rules.

  python3 tools/relevel.py          # list words whose level differs from the suggestion
  python3 tools/relevel.py --write  # merge duplicates, apply suggested levels, sort the bank,
                                    # and record every change in content/word-bank-changes.md
"""
import re
import sys
from collections import OrderedDict

from hindi import COURSE, ROOT, dedupe_key, read_blocks, suggest_level, clusters

PRON_FIXES = {
    "पढ़ना": "padhnaa", "गुरुवार": "guruvaar", "अक्टूबर": "aktoobar",
    "समुदाय": "samudaay", "महत्वपूर्ण": "mahatvapoorn", "जरूरी": "zarooree",
    "दुनिया": "duniyaa", "ऑफिस": "ofis", "डेटा": "detaa", "डॉक्टर": "doktar",
    "रिपोर्ट": "riport", "ऑनलाइन": "onlaain", "ऑफलाइन": "oflaain", "मोबाइल": "mobaail",
    "इंटरनेट": "intarnet", "वीडियो": "veediyo", "फोटो": "foto", "फोन": "fon",
    "उपलब्धि": "upalabdhi", "कंप्यूटर": "kampyootar", "जुलाई": "julaaee",
}


def merge_meanings(a, b):
    parts = [p.strip() for p in (a + " / " + b).split("/")]
    return " / ".join(OrderedDict((p.lower(), p) for p in parts if p).values())


def main(write):
    text, blocks = read_blocks()
    entries = OrderedDict()
    changes = []
    for row in blocks["WORD BANK"]:
        row += [""] * (5 - len(row))
        lvl, word, pron, eng, note = row[:5]
        key = dedupe_key(word)
        if key in entries:
            e = entries[key]
            merged = merge_meanings(e["english"], eng)
            changes.append(f"- Merged duplicate **{word}** (level {lvl}, \"{eng}\") into the entry "
                           f"for {e['word']} (level {e['old']})."
                           + (f" Meaning is now \"{merged}\"." if merged != e["english"] else ""))
            e["english"] = merged
            continue
        entries[key] = dict(old=int(lvl), word=word, pron=pron, english=eng, note=note)

    mismatches = []
    for e in entries.values():
        new, score = suggest_level(e["word"])
        e["level"], e["score"] = new, score
        if e["word"] in PRON_FIXES and PRON_FIXES[e["word"]] != e["pron"]:
            changes.append(f"- Pronunciation of **{e['word']}**: `{e['pron']}` → `{PRON_FIXES[e['word']]}`.")
            e["pron"] = PRON_FIXES[e["word"]]
        note_l = e["note"].lower()
        if not clusters(e["word"]) and re.search(r"cluster|conjunct(?!ion)", note_l):
            e["note"] = "no conjunct; read letter by letter"
        if e["note"] == "repeated entry retained":
            e["note"] = ""
        if new != e["old"]:
            mismatches.append(e)

    if not write:
        for e in mismatches:
            print(f"{e['word']}: written {e['old']}, rules suggest {e['level']}")
        print(f"{len(mismatches)} of {len(entries)} words differ from the suggested level.")
        return

    lines = ["# Hindi word bank",
             "# Format:",
             "# level | devanagari | pronunciation | english | notes",
             "# Use levels from 1 to 10. Add new words anywhere; run tools/relevel.py to check levels.",
             ""]
    for lvl in range(1, 11):
        group = sorted((e for e in entries.values() if e["level"] == lvl), key=lambda e: e["score"])
        if not group:
            continue
        lines.append(f"# Level {lvl}")
        for e in group:
            lines.append(" | ".join([str(lvl), e["word"], e["pron"], e["english"], e["note"]]).rstrip(" |"))
        lines.append("")
    new_block = "\n".join(lines)
    text = re.sub(r"(```text WORD BANK\n)(.*?)(^```)", lambda m: m.group(1) + new_block + "\n" + m.group(3),
                  text, count=1, flags=re.S | re.M)
    COURSE.write_text(text, encoding="utf-8")

    moved = sorted(mismatches, key=lambda e: (e["old"], e["level"]))
    report = ["# Word bank changes", "",
              "Levels were re-assigned so every word follows the written level rules in "
              "`hindi-course.md`. The rules are measured by `tools/hindi.py`: number of syllables, "
              "vowel signs, nasal marks, and above all conjuncts (dense ones such as क्ष, ज्ञ, श्र "
              "count most).", "",
              f"{len(entries)} unique words. {len(changes)} merges and fixes, {len(moved)} level changes.", "",
              "## Merges and fixes", ""] + changes + ["", "## Level changes", "",
              "| Word | Was | Now |", "|---|---|---|"]
    report += [f"| {e['word']} | {e['old']} | {e['level']} |" for e in moved]
    (ROOT / "content" / "word-bank-changes.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"Rewrote word bank: {len(entries)} words, {len(moved)} level changes, {len(changes)} merges/fixes.")


if __name__ == "__main__":
    main("--write" in sys.argv)
