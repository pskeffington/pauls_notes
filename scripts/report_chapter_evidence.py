#!/usr/bin/env python3
"""Report chapter citation and exercise artifacts without grading scientific quality."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = Path("oncology/book-manifest.json")
CITATIONS = Path("oncology/evidence/section-citations.json")
HEADING = re.compile(r"^(#{2,3})[ \t]+(.+?)\s*$", re.M)
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
EXERCISE = re.compile(r"\b(exercise|exercises|worked example|worked scenario|thought experiment|quantitative example)\b", re.I)


def headings(markdown: str) -> list[str]:
    result = []
    fence_char = None
    fence_len = 0
    for line in markdown.splitlines():
        match = FENCE.match(line)
        if match:
            marker = match.group(1)
            if fence_char is None:
                fence_char, fence_len = marker[0], len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                fence_char = None
            continue
        if fence_char is None:
            match = HEADING.match(line)
            if match:
                result.append(match.group(2).strip())
    return result


def inspect_artifact_paths(root: Path, paths, allowed_dir: str, extensions: set[str]) -> tuple[list, list]:
    """Return existing in-scope artifacts and invalid declarations."""
    if not isinstance(paths, list):
        return [], ["<not-a-list>"]
    existing, invalid = [], []
    boundary = (root / allowed_dir).resolve()
    for value in paths:
        if not isinstance(value, str):
            invalid.append(repr(value))
            continue
        target = (root / value).resolve()
        if not target.is_relative_to(boundary) or target.suffix not in extensions:
            invalid.append(value)
        elif target.is_file():
            existing.append(value)
    return existing, invalid


def inspect(root: Path = ROOT) -> dict:
    root = Path(root).resolve()
    manifest = json.loads((root / MANIFEST).read_text(encoding="utf-8"))
    citations = json.loads((root / CITATIONS).read_text(encoding="utf-8"))
    coverage = {doc["path"]: doc["citations"] for doc in citations["documents"]}
    rows = []
    for part in manifest["parts"]:
        for chapter in part["chapters"]:
            if chapter["status"] == "planned":
                continue
            path = chapter.get("chapter_path")
            target = (root / path).resolve() if isinstance(path, str) else None
            safe = target is not None and target.is_relative_to((root / "oncology").resolve()) and target.is_file()
            headings_in_file = headings(target.read_text(encoding="utf-8")) if safe else []
            duplicate_headings = sorted({h for h in headings_in_file if headings_in_file.count(h) > 1})
            mapped = coverage.get(path, {})
            missing = sorted(set(headings_in_file) - set(mapped))
            stale = sorted(set(mapped) - set(headings_in_file))
            exercise_headings = [h for h in headings_in_file if EXERCISE.search(h)]
            labs = chapter.get("lab_paths", [])
            tests = chapter.get("test_paths", [])
            existing_labs, invalid_labs = inspect_artifact_paths(root, labs, "oncology/examples", {".py", ".R"})
            existing_tests, invalid_tests = inspect_artifact_paths(root, tests, "scripts", {".py"})
            evidence_path = chapter.get("validation_record")
            evidence_target = (root / evidence_path).resolve() if isinstance(evidence_path, str) else None
            safe_evidence = evidence_target is not None and evidence_target.is_relative_to((root / "oncology/evidence").resolve()) and evidence_target.is_file()
            rows.append({
                "id": chapter["id"],
                "status": chapter["status"],
                "chapter_path": path,
                "chapter_exists": safe,
                "h2_h3_sections": len(headings_in_file),
                "duplicate_headings": duplicate_headings,
                "citation_mapped_sections": len(set(headings_in_file) & set(mapped)),
                "unmapped_sections": missing,
                "stale_citation_mappings": stale,
                "exercise_heading_candidates": exercise_headings,
                "manifested_lab_paths": labs,
                "existing_lab_paths": existing_labs,
                "invalid_manifested_lab_paths": invalid_labs,
                "manifested_test_paths": tests,
                "existing_test_paths": existing_tests,
                "invalid_manifested_test_paths": invalid_tests,
                "validation_record": evidence_path,
                "validation_record_exists": safe_evidence,
                "execution_status": chapter.get("execution_status", "not_recorded"),
                "evidence_status": chapter.get("evidence_status", "not_recorded"),
            })
    return {
        "schema_version": "1.0",
        "scope": "manifest-declared nonplanned chapters; citation mapping and exercise artifact inventory only",
        "limitations": [
            "Section-level citation mapping does not establish claim-level support, source correctness, scientific review, or evidence quality.",
            "Exercise-heading matches are candidates only; prose is not assumed to be an executable exercise.",
            "Only manifest-declared lab and test paths are counted as executable artifacts.",
            "The report does not change chapter status or authorize clinical use.",
        ],
        "summary": {
            "chapters_in_scope": len(rows),
            "chapters_with_manuscripts": sum(row["chapter_exists"] for row in rows),
            "chapters_with_all_h2_h3_mapped": sum(row["chapter_exists"] and not row["duplicate_headings"] and not row["unmapped_sections"] and not row["stale_citation_mappings"] for row in rows),
            "chapters_with_manifested_labs": sum(bool(row["manifested_lab_paths"]) for row in rows),
            "chapters_with_manifested_tests": sum(bool(row["manifested_test_paths"]) for row in rows),
            "chapters_with_validation_records": sum(row["validation_record_exists"] for row in rows),
        },
        "chapters": rows,
    }


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = inspect()
    text = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
