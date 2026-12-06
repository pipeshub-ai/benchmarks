"""Re-check every evidence quote in questions_v2.json against its stated PDF page.

Extracts each page with `pdftotext -layout -f N -l N` and compares with all
whitespace collapsed. Exits non-zero on any failure.
"""
import collections, json, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).parent
PDF = {"unpriv": HERE / "specs/ratified-20260120/riscv-unprivileged.pdf",
       "priv": HERE / "specs/ratified-20260120/riscv-privileged.pdf"}
norm = lambda s: re.sub(r"\s+", " ", s).strip()
cache = {}


def page(doc, n):
    if (doc, n) not in cache:
        cache[doc, n] = norm(subprocess.run(["pdftotext", "-layout", "-f", str(n), "-l", str(n), str(PDF[doc]), "-"],
                                            capture_output=True, text=True, check=True).stdout)
    return cache[doc, n]


qs = json.load(open(HERE / "questions_v2.json"))
fails = []
for q in qs:
    srcs = {(s["doc"], s["page"]) for s in q["sources"]}
    if not 1 <= len(q["key_facts"]) <= 3:
        fails.append(f"{q['id']}: {len(q['key_facts'])} key facts")
    for e in q["evidence"]:
        if (e["doc"], e["page"]) not in srcs:
            fails.append(f"{q['id']}: evidence page {e['doc']}:{e['page']} not in sources")
        if len(e["quote"].split()) >= 25:
            fails.append(f"{q['id']}: quote has {len(e['quote'].split())} words")
        if norm(e["quote"]) not in page(e["doc"], e["page"]):
            fails.append(f"{q['id']}: NOT FOUND on {e['doc']}:{e['page']}: {e['quote']!r}")

cats = collections.Counter(q["category"] for q in qs)
both = sum(1 for q in qs if q["category"] == "cross_section" and len({s["doc"] for s in q["sources"]}) == 2)
assert [q["id"] for q in qs] == [f"Q{i:02d}" for i in range(1, len(qs) + 1)], "ids not sequential"
print(f"{len(qs)} questions, {sum(len(q['evidence']) for q in qs)} quotes; per category: {dict(cats)}; "
      f"cross_section needing both volumes: {both}")
print("\n".join(fails) or "ALL QUOTES VERIFIED")
sys.exit(1 if fails else 0)
