from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MARK = "[VERIFY WITH FACTORY BMS MANUAL]"
ALLOWED = {
    "https://yimuenergy.com/", "https://yimuenergy.com/products/",
    "https://yimuenergy.com/about/", "https://yimuenergy.com/solutions/",
    "https://yimuenergy.com/solutions/solar-self-consumption/",
    "https://yimuenergy.com/solutions/home-battery-backup/",
    "https://yimuenergy.com/solutions/off-grid-solar-storage/",
    *{f"https://yimuenergy.com/{s}/" for s in
      ("yb100", "yb200", "yj100", "yj200", "yl300", "yl400", "yd300", "yd400")},
}
bad, marks = [], []
link = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
docs = sorted(ROOT.rglob("*.md"))
for p in docs:
    rel = p.relative_to(ROOT)
    for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
        count = line.count(MARK)
        if count:
            marks.append((rel, n, count, line.strip()))
        if re.search(r"(?i)(?:[A-Z]:\\|file://|localhost|127\.0\.0\.1|example\.com|test-domain)", line):
            bad.append(f"{rel}:{n}: local/test path residue")
        for target in link.findall(line):
            if target.startswith("mailto:"):
                continue
            if target.startswith("https://"):
                if target not in ALLOWED:
                    bad.append(f"{rel}:{n}: URL not in keyword map: {target}")
            elif not (ROOT / target).is_file():
                bad.append(f"{rel}:{n}: broken relative document link: {target}")
print(f"Markdown files checked: {len(docs)}")
print(f"Placeholder occurrences: {sum(x[2] for x in marks)}")
for rel, n, count, line in marks:
    print(f"  {rel}:{n} ({count} occurrence{'s' if count != 1 else ''}): {line}")
if bad:
    print("Errors:")
    for item in bad:
        print(f"  {item}")
    sys.exit(1)
print("Self-check passed: official business URLs, relative docs, and local/test-path residue.")
