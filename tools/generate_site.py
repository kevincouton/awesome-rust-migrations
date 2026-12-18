#!/usr/bin/env python3
"""Generate docs/data.json from README.md for the GitHub Pages browser.

Run from anywhere: python3 tools/generate_site.py
Re-run after every curation pass that touches README.md.
"""
import datetime
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
OUT = ROOT / "docs" / "data.json"

SKIP_SECTIONS = {"Contents", "FAQ", "Footnotes"}
ENTRY = re.compile(r"^- \[([^\]]+)\]\(([^)\s]+)\) - (.+?)\s*$")

STATUS_RULES = [
    ("shipped", ["shipped", "stable", "1.0", "released", "merged", "completed",
                 "cutover", "no c remains", "became the default", "first ubuntu lts",
                 "deleted from the kernel", "ships ", "shipped as", "production"]),
    ("beta", ["beta", "release candidate", "preview"]),
    ("in progress", ["scheduled", "in progress", "in-flight", "targeting",
                     "being rebuilt", "being ported", "underway", "announced",
                     "porting", "migration", "replacing", "rewriting", "adoption",
                     "in flight", "pencils-down", "rebuilding"]),
]

EVIDENCE_RULES = {
    "tests": ["test suite", "test-suite", "tests", "test262", "regression",
              "parity", "conformance"],
    "benchmarks": ["benchmark", "faster", "speedup", "latency", "throughput",
                   "lower memory", "less cpu", "less memory", "performance",
                   "ms ", "memory"],
    "fuzzing/differential": ["fuzz", "differential", "shadow", "replay", "torture"],
    "audit": ["audit", "zellic", "cve", "miri", "sanitizer"],
    "byte-exact": ["byte-for-byte", "bit-exact", "identical"],
}


def derive_tags(desc: str):
    d = desc.lower()
    status = "tracked"
    for s, kws in STATUS_RULES:
        if any(k in d for k in kws):
            status = s
            break
    ev = [t for t, kws in EVIDENCE_RULES.items() if any(k in d for k in kws)]
    return status, ev


def main():
    entries = []
    section = subsection = None
    for line in README.read_text().splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
            subsection = None
            continue
        if line.startswith("### "):
            subsection = line[4:].strip()
            continue
        m = ENTRY.match(line)
        if m and section and section not in SKIP_SECTIONS:
            name, url, desc = m.groups()
            status, evidence = derive_tags(desc)
            entries.append({
                "name": name,
                "url": url,
                "desc": desc,
                "section": section,
                "subsection": subsection,
                "status": status,
                "evidence": evidence,
            })

    OUT.parent.mkdir(exist_ok=True)
    data = {
        "generated": datetime.date.today().isoformat(),
        "count": len(entries),
        "entries": entries,
    }
    OUT.write_text(json.dumps(data, indent=1))
    print(f"wrote {OUT} with {len(entries)} entries")


if __name__ == "__main__":
    main()
