import re
from pathlib import Path

DUMP_PATH = Path("clean_chat.txt")
DOCS_DIR = Path("docs")

if not DUMP_PATH.exists():
    print("Положите clean_chat.txt в корень проекта для сверки артикулов.")
    raise SystemExit(1)

raw_dump = DUMP_PATH.read_text(encoding="utf-8").upper()
raw_compact = re.sub(r"[^A-Z0-9]", "", raw_dump)

OEM_RE = re.compile(r"\b(?:\d{5}-[A-Z0-9]{5}|[A-Z]{2,5}-?\d{3,6}[A-Z0-9]*)\b")

issues = 0
for md in sorted(DOCS_DIR.glob("*.md")):
    text = md.read_text(encoding="utf-8")
    codes = sorted(set(OEM_RE.findall(text.upper())))
    missing = []
    for c in codes:
        c_compact = re.sub(r"[^A-Z0-9]", "", c)
        if len(c_compact) < 5:
            continue
        if c not in raw_dump and c_compact not in raw_compact:
            missing.append(c)
    if missing:
        issues += len(missing)
        print(f"[CHECK] {md.name}: проверить вручную -> {', '.join(missing)}")

if not issues:
    print("OK: все найденные коды присутствуют в исходном дампе.")
