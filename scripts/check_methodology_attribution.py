#!/usr/bin/env python3
"""Check that teaching, code and navigation are author-neutral.

Named methodological attribution is permitted in source-specific citation lines
and the dedicated bibliography, with all other tracked teaching text checked.
Run from the repository root in CI. This is text hygiene, not statistical review.
"""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
REFERENCE = "02_biomedical_coding/METHODOLOGY_SOURCE_REFERENCES.md"
# Deliberately store the search token as bytes to avoid author-name branding
# inside the neutral project itself.
AUTHOR_TOKEN = bytes.fromhex("726f736e6572").decode("ascii")

# Only an explicit source statement or bibliography entry may name the source
# in the designated guides. Headings, general guidance and code remain checked.
ALLOWED_SOURCE_LINES = {
    "03_learning/bio_stats/CATEGORICAL_RISK_ROC_REPORTING.md": (
        re.compile(r"^\*\*Source and scope\.\*\* .*" + re.escape(AUTHOR_TOKEN)
                   + r", \*Fundamentals of Biostatistics\*,.*", re.IGNORECASE),
        re.compile(r"^- " + re.escape(AUTHOR_TOKEN) + r" B\. \*Fundamentals of Biostatistics\*\.", re.IGNORECASE),
    ),
    "03_learning/bio_stats/SCIENTIFIC_STATISTICAL_REPORTING_STANDARDS.md": (
        re.compile(r"^- " + re.escape(AUTHOR_TOKEN) + r" B\. \*Fundamentals of Biostatistics\*\.", re.IGNORECASE),
    ),
}

def line_is_allowed_source_citation(relative, line):
    return any(pattern.match(line) for pattern in ALLOWED_SOURCE_LINES.get(relative, ()))


def text_violations(relative, text):
    return [number for number, line in enumerate(text.splitlines(), 1)
            if AUTHOR_TOKEN in line.casefold()
            and not line_is_allowed_source_citation(relative, line)]

def main():
    try:
        output = subprocess.check_output(
            ["git", "ls-files", "-z", "--cached"], cwd=ROOT
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        raise SystemExit(f"Cannot inspect tracked files: {exc}")
    violations = []
    paths = [p.decode("utf-8") for p in output.split(b"\0") if p]
    for relative in paths:
        if AUTHOR_TOKEN in relative.casefold():
            violations.append(f"author-named file path: {relative}")
        path = ROOT / relative
        if relative == REFERENCE or not path.is_file():
            continue
        if path.suffix.lower() not in {".md", ".markdown", ".txt", ".r", ".rmd",
                                        ".py", ".csv", ".json", ".yml", ".yaml"}:
            continue
        try:
            data = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        violations.extend(f"unnecessary attribution: {relative}:{number}"
                          for number in text_violations(relative, data))
    if violations:
        for issue in violations:
            print("FAIL:",issue,file=sys.stderr)
        raise SystemExit(1)
    print(f"PASS: {len(paths)} tracked paths checked under the source-specific citation policy.")

if __name__ == "__main__":
    main()
