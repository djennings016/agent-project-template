#!/usr/bin/env python3
"""check_packet.py — zero-dependency checker for a run record packet.

Usage:
    python tools/check_packet.py <run-record.md> <artifact-file> [<artifact-file> ...]

Verifies:
  1. The run record has a non-empty "Not checked" section.
  2. Every quoted string in the anchored-evidence table appears verbatim
     in at least one artifact file (whitespace-normalized match).

Exit 0 = packet valid; exit 1 = violations listed. shortcut: naive table
parsing; if your run record deviates from templates/run-record.md columns,
the parser may miss quotes — keep the template shape.
"""
import sys, re, pathlib

def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace("\r\n", "\n").strip())

def main() -> int:
    if len(sys.argv) < 3:
        print("usage: check_packet.py <run-record.md> <artifact> [...]")
        return 2
    record = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
    artifacts = {p: norm(pathlib.Path(p).read_text(encoding="utf-8", errors="replace"))
                 for p in sys.argv[2:]}

    fails = []

    # 1. Not-checked section must exist and be non-empty
    m = re.search(r"##\s*Not checked[^\n]*\n(.*?)(?=\n##\s|\Z)", record, re.S | re.I)
    if not m or not m.group(1).strip() or "mandatory" in m.group(1).lower() and len(m.group(1).strip()) < 20:
        fails.append("Not-checked section missing or empty")

    # 2. Anchored-evidence quotes must be verbatim substrings (at least one required)
    body = re.search(r"##\s*Anchored evidence.*?(?=\n##\s|\Z)", record, re.S | re.I)
    if body:
        quote_count = 0
        for line in body.group(0).splitlines():
            stripped = line.strip()
            if line.count("|") < 3 or re.match(r"^\|\s*-+", stripped) or "Claim about" in line:
                continue
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            if len(cells) < 2 or not cells[1]:
                continue
            quote = norm(cells[1].strip("`").strip())
            if quote:
                quote_count += 1
                if not any(quote in a for a in artifacts.values()):
                    fails.append(f"Quote not verbatim in any artifact: {cells[1][:60]!r}")
        if quote_count == 0:
            fails.append("Anchored-evidence table has no quotes")
    else:
        fails.append("No anchored-evidence section found")

    if fails:
        print("PACKET INVALID:")
        for f in fails:
            print(" -", f)
        return 1
    print("PACKET VALID")
    return 0

if __name__ == "__main__":
    sys.exit(main())
