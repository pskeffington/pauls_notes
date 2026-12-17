#!/usr/bin/env python3
"""Fail-closed public Git safety for cancer-study files from ANY provider.

Heuristic defense in depth: cannot certify absence of all PII/PHI, nor scan Git history.
Never prints sensitive matched values.
"""
import argparse
import hashlib
import csv
import io
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
BLOCKED_DIRS = frozenset({
    "raw_data", "controlled_data", "controlled_access", "restricted_data",
    "patient_data", "participant_data", "external_data", "gdc_downloads",
    "private_data", "research_runs", "model_outputs", "datasets",
    "medical_images", "clinical_images", "patient_images", "restricted_cohorts",
})
BLOCKED_ENDINGS = (
    ".bam", ".bai", ".cram", ".fastq", ".fastq.gz", ".fq", ".fq.gz",
    ".vcf", ".vcf.gz", ".maf", ".maf.gz", ".svs", ".dcm", ".dicom",
    ".tar", ".tar.gz", ".tgz", ".zip", ".7z",
    ".csv.gz", ".tsv.gz", ".json.gz", ".jsonl.gz", ".ndjson.gz",
    ".xlsx", ".xls", ".xlsm", ".xlsb", ".ods",
    ".doc", ".docx", ".docm", ".odt", ".rtf",
    ".ppt", ".pptm", ".odp", ".pdf", ".parquet", ".feather",
    ".h5ad", ".nii", ".nii.gz", ".nrrd", ".ndpi", ".mrxs", ".ome.tiff",
    ".rds", ".rdata", ".pkl", ".pickle", ".joblib", ".pt",
    ".pth", ".safetensors", ".onnx", ".pem", ".p12", ".key",
)
DATA_ENDINGS = (".csv", ".tsv", ".json", ".jsonl", ".ndjson")
KEY_VALUE_DATA_ENDINGS = (".yaml", ".yml", ".toml")
RICH_TEXT_ENDINGS = (".svg", ".pptx")
ASSET_ENDINGS = DATA_ENDINGS + RICH_TEXT_ENDINGS
STRUCTURED_TEXT_ENDINGS = DATA_ENDINGS + KEY_VALUE_DATA_ENDINGS
REVIEWED_TEXT_ENDINGS = frozenset({
    ".bib", ".csv", ".json", ".jsonl", ".lock", ".markdown", ".md",
    ".ndjson", ".py", ".qmd", ".r", ".rmd", ".rs", ".sh", ".svg",
    ".tex", ".toml", ".tsv", ".txt", ".yaml", ".yml", ".pptx",
})
REVIEWED_EXTENSIONLESS = frozenset({".editorconfig", ".gitignore", "license"})
ASSET_KINDS = frozenset({
    "literature",
    "public scientific or methodological metadata",
    "public teaching visual; text-layer review only",
    "repository navigation, task, or math metadata",
    "synthetic teaching or validation metadata",
})
IDENTIFIER_FIELDS = frozenset({
    "full_name", "first_name", "last_name", "patient_name",
    "subject_name", "medical_record_number", "mrn", "ssn",
    "social_security_number", "date_of_birth", "dob", "street_address",
    "home_address", "address_line_1", "email", "email_address",
    "phone", "phone_number", "patient_id", "case_id",
    "case_submitter_id", "submitter_id",
})
ACCESS_FIELDS = frozenset({"access", "access_level", "access_type", "data_access", "data_access_level"})
SSN = re.compile(rb"\b\d{3}-\d{2}-\d{4}\b")
EMAIL = re.compile(rb"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
BARCODE = re.compile(rb"\bTCGA-[A-Z0-9]{2}-[A-Z0-9]{4}(?:-[A-Z0-9]{2,4})?\b", re.I)
SECRET = re.compile(
    rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|"
    rb"\b(?:ghp_|gho_|ghu_|ghs_|github_pat_)[A-Za-z0-9_]{15,}",
    re.I,
)

def norm(value):
    return re.sub(r"[^a-z0-9]+", "_", str(value).lower()).strip("_")

def json_keys_and_access(value):
    if isinstance(value, dict):
        for key, item in value.items():
            if norm(key) in IDENTIFIER_FIELDS:
                return True
            if norm(key) in ACCESS_FIELDS and isinstance(item, str) and item.lower() != "open":
                # Reject controlled/unknown metadata when a data object claims access.
                return True
            if json_keys_and_access(item):
                return True
    elif isinstance(value, list):
        return any(json_keys_and_access(item) for item in value)
    return False

def key_value_fields_and_access(blob):
    """Conservatively screen simple YAML/TOML field lines without a parser dependency."""
    names = b"|".join(
        rb"[_ -]+".join(re.escape(part.encode("ascii")) for part in name.split("_"))
        for name in sorted(IDENTIFIER_FIELDS)
    )
    identifier_key = re.compile(rb"(?i)(?<![A-Za-z0-9_])(?:" + names + rb")(?![A-Za-z0-9_])[\"']?\s*[:=]")
    access_names = b"|".join(re.escape(name.encode("ascii")) for name in sorted(ACCESS_FIELDS))
    access_key = re.compile(rb"(?i)(?<![A-Za-z0-9_])(?:" + access_names + rb")(?![A-Za-z0-9_])\s*[:=]\s*[\"']?([A-Za-z0-9_-]*)")
    for line in blob.decode("utf-8-sig", errors="replace").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        line = line.split("#", 1)[0].strip()
        line_bytes = line.encode("utf-8")
        if identifier_key.search(line_bytes):
            return True
        access_match = access_key.search(line_bytes)
        if access_match and access_match.group(1).lower() != b"open":
            return True
        if line.startswith("- "):
            line = line[2:].lstrip()
        separator = "=" if "=" in line and (":" not in line or line.index("=") < line.index(":")) else ":"
        if separator not in line:
            continue
        key, _, value = line.partition(separator)
        key = key.strip().strip("'\"[]")
        value = value.strip().strip("'\"").lower()
        if norm(key) in IDENTIFIER_FIELDS:
            return True
        if norm(key) in ACCESS_FIELDS and value != "open":
            return True
    return False

def extract_reviewable_text(path, blob):
    """Read text layers from SVG/PPTX without extracting archive members."""
    lower = path.lower()
    if lower.endswith(".svg"):
        return blob
    if not lower.endswith(".pptx"):
        return b""
    if len(blob) > 25_000_000:
        raise ValueError("oversize presentation")
    try:
        with zipfile.ZipFile(io.BytesIO(blob)) as archive:
            selected = [
                item for item in archive.infolist()
                if item.filename.startswith(("ppt/slides/", "ppt/notesSlides/", "docProps/"))
                and item.filename.endswith(".xml")
            ]
            if len(selected) > 500 or sum(item.file_size for item in selected) > 25_000_000:
                raise ValueError("oversize presentation text layer")
            return b"\n".join(archive.read(item) for item in selected)
    except (zipfile.BadZipFile, OSError, RuntimeError) as exc:
        raise ValueError("invalid presentation archive") from exc

def inspect(path, blob):
    """Return only error categories; no matched values or identifiers."""
    p = PurePosixPath(path)
    lower = str(p).lower()
    errors = []
    if "\\" in path or p.is_absolute() or ".." in p.parts or set(part.lower() for part in p.parts) & BLOCKED_DIRS:
        errors.append("restricted directory/path")
    if lower.endswith(BLOCKED_ENDINGS) or (
        p.name.lower().startswith(("clinical.project-tcga-", "biospecimen.project-tcga-"))
    ):
        errors.append("raw dataset, archive, model artifact or credential format")
    if p.name.lower() in {".env", ".env.local", ".env.production", "credentials.json", "gdc-user-token.txt"} or (
        any(word in p.name.lower() for word in ("gdc-token", "dbgap-token", "patient-export"))
    ):
        errors.append("credentials or participant export filename")
    if p.suffix.lower() not in REVIEWED_TEXT_ENDINGS and p.name.lower() not in REVIEWED_EXTENSIONLESS:
        errors.append("unreviewed file format")
    if len(blob) > 5_000_000 and lower.endswith(DATA_ENDINGS):
        errors.append("large tabular data in Git")
    searchable = blob
    if lower.endswith(RICH_TEXT_ENDINGS):
        try:
            searchable += b"\n" + extract_reviewable_text(path, blob)
        except ValueError:
            errors.append("invalid or oversized rich teaching asset")
    if SECRET.search(searchable):
        errors.append("private key or credential signature")
    if SSN.search(searchable) and lower.endswith(ASSET_ENDINGS + KEY_VALUE_DATA_ENDINGS):
        errors.append("direct identifier pattern in reviewed asset")
    if lower.endswith(ASSET_ENDINGS + KEY_VALUE_DATA_ENDINGS):
        if EMAIL.search(searchable):
            errors.append("email-like identifier in reviewed asset")
        if BARCODE.search(searchable):
            errors.append("TCGA case/sample barcode in reviewed asset")
    if lower.endswith(KEY_VALUE_DATA_ENDINGS) and key_value_fields_and_access(blob):
        errors.append("identifier field or non-open access metadata")
    if lower.endswith(DATA_ENDINGS):
        if lower.endswith((".csv", ".tsv")):
            text = blob.decode("utf-8-sig", errors="replace")
            try:
                header = next(csv.reader(io.StringIO(text), delimiter="\t" if lower.endswith(".tsv") else ","))
            except (csv.Error, StopIteration):
                header = []
            if any(norm(field) in IDENTIFIER_FIELDS for field in header):
                errors.append("direct or pseudonymous identifier column")
        if lower.endswith((".json", ".jsonl", ".ndjson")):
            try:
                lines = [blob] if lower.endswith(".json") else blob.splitlines()
                if any(json_keys_and_access(json.loads(line)) for line in lines if line.strip()):
                    errors.append("identifier field or non-open access metadata")
            except (UnicodeDecodeError, json.JSONDecodeError):
                errors.append("invalid structured data")
    return sorted(set(errors))

def git_output(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])

def indexed_modes():
    """Use Git's staged modes; reading a symlink target does not establish safety."""
    modes = {}
    for record in git_output("ls-files", "--stage", "-z").split(b"\0"):
        if not record:
            continue
        metadata, separator, name = record.partition(b"\t")
        if not separator:
            raise ValueError("Malformed Git index record")
        mode = metadata.split(b" ", 1)[0]
        # Multiple index stages indicate an unresolved merge; fail closed.
        modes[name] = b"unmerged" if name in modes else mode
    return modes


def safe_git_mode(mode):
    """Only ordinary executable/non-executable files are eligible for review."""
    return mode in (b"100644", b"100755")


def paths_and_reader(staged):
    modes = indexed_modes()
    if staged:
        paths = git_output("diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z").split(b"\0")
        def reader(path):
            return git_output("show", ":" + path)
    else:
        paths = git_output("ls-files", "-z").split(b"\0")
        def reader(path):
            location = ROOT / path
            if location.is_symlink():
                raise ValueError("Nonregular tracked entry")
            return location.read_bytes()
    for encoded in paths:
        if encoded:
            path = encoded.decode("utf-8")
            mode = modes.get(encoded)
            # Reject tracked symlinks/submodules before resolving or inspecting content.
            if not safe_git_mode(mode):
                yield path, b"", mode
                continue
            yield path, reader(path), mode

def registered_assets(staged):
    """Consult a reviewed exact-path registry; read index bytes for staged safety."""
    raw = (git_output("show", ":scripts/public_data_assets.json") if staged
           else (ROOT / "scripts/public_data_assets.json").read_bytes())
    policy = json.loads(raw)
    if not isinstance(policy, dict) or policy.get("schema_version") != 1 or not isinstance(policy.get("assets"), list):
        raise ValueError("Missing or malformed public structured-file registration")
    entries = policy["assets"]
    allowed = {}
    for entry in entries:
        if not isinstance(entry, dict) or set(entry) != {"path", "kind"}:
            raise ValueError("Invalid asset registry entry")
        path, kind = entry["path"], entry["kind"]
        if not isinstance(path, str) or not isinstance(kind, str) or kind not in ASSET_KINDS:
            raise ValueError("Invalid registered asset")
        if "\\" in path or PurePosixPath(path).is_absolute() or ".." in PurePosixPath(path).parts or path in allowed:
            raise ValueError("Duplicate/invalid registered asset path")
        if not path.lower().endswith(ASSET_ENDINGS):
            raise ValueError("Registered asset must be structured or rich teaching data")
        allowed[path] = kind
    if "scripts/public_data_assets.json" not in allowed:
        raise ValueError("Asset registry must register itself")
    return allowed

def registration_problem(path, allowed):
    if path.lower().endswith(ASSET_ENDINGS) and path not in allowed:
        return "unregistered data asset; requires public asset review"
    return None

def redacted_failure(path, reason):
    """Do not echo filenames that could contain participant identifiers."""
    fingerprint = hashlib.sha256(path.encode("utf-8")).hexdigest()[:12]
    return f"BLOCKED path_hash={fingerprint}: {reason}"

def main(argv=None):
    cli = argparse.ArgumentParser(description=__doc__)
    selection = cli.add_mutually_exclusive_group(required=True)
    selection.add_argument("--tracked", action="store_true")
    selection.add_argument("--staged", action="store_true")
    args = cli.parse_args(argv)
    approved = registered_assets(args.staged)
    failures = []
    paths_seen = set()
    for path, blob, mode in paths_and_reader(args.staged):
        paths_seen.add(path)
        if not safe_git_mode(mode):
            failures.append((path, "symlink, submodule or unresolved Git entry"))
            continue
        reason = registration_problem(path, approved)
        if reason:
            failures.append((path, reason))
        for reason in inspect(path, blob):
            failures.append((path, reason))
    if not args.staged:
        for path in sorted(set(approved) - paths_seen):
            failures.append((path, "registered structured asset missing from Git"))
    if failures:
        for path, reason in failures:
            print(redacted_failure(path, reason), file=sys.stderr)
        print(f"Data boundary check FAILED: {len(failures)} issue(s).", file=sys.stderr)
        return 1
    print("Public repository data boundary check passed (heuristic; does not cover Git history).")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
