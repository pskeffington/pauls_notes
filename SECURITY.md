# Security policy

Paul's Notes is a public educational repository. Do not commit private keys, access tokens, passwords, signing material, production credentials, or restricted research data.

## Credential handling

- Keep credentials in the operating-system credential store or an approved secret manager. Supply them to local tools through environment variables or another documented secret interface; never paste secret bytes into source, notebooks, fixtures, logs, issues, or pull requests.
- `.gitignore` excludes common local credential and private-key filenames and extensions. Ignore rules can be bypassed and do not prove a tree or history is clear. The [Secret scanning workflow](.github/workflows/secret-scan.yml) runs Gitleaks on pushes to `main` and `codex/**`, pull requests, manual dispatches, and a weekly schedule. Each run fetches advertised branch, pull-request head/merge and tag refs, then scans the checked-out files and complete history reachable through those refs. The active `main` repository ruleset requires the `Scan files and Git history for secrets` check from GitHub Actions; this check passed on the consolidation PR head before enforcement was added. It does not scan forks, unadvertised GitHub objects, untracked paths, or all sensitive-data formats. Use hosted push protection when available.
- The workflow downloads the official Gitleaks release archive, verifies its pinned SHA-256, and runs the CLI without a third-party action or repository token. Gitleaks redacts secrets in output; no scan reports or artifacts are uploaded. Do not paste secrets into CI logs or issue reports. Treat an actionable finding as compromised: revoke or rotate it and assess history and dependent access.
- Use synthetic values in examples and tests. A fixture may test recognition of a secret marker, but must never contain a real credential or key payload.

## If a credential is exposed

Treat a committed or publicly transmitted credential as compromised, even if the file is later deleted. Revoke or rotate it promptly, review dependent access and logs, and report the incident through the repository's private vulnerability-reporting channel if enabled. If that channel is unavailable, contact the maintainer privately. Do not post the credential itself in a report.

Removing a secret from the current tree does not remove it from Git history or copies. Coordinate any history rewrite, branch replacement, or force-push with the repository maintainer; do not assume history cleanup substitutes for credential rotation.

## Public data boundary screening

The `Public repository data safety` workflow in draft PR #45 runs the fail-closed scanner and its regression tests on pull requests, pushes to `main` and `codex/**`, and manual dispatch. Its `data-boundary` status is required by the active `main` ruleset. The scanner rejects restricted data paths and raw-data/model formats, compressed tabular and unsupported spreadsheet/office formats, unreviewed file formats, unregistered structured or rich teaching assets, suspicious identifier fields/access metadata in CSV/TSV/JSON/JSONL/NDJSON/YAML/TOML, and identifier or credential patterns in SVG text and PowerPoint XML text layers. YAML/TOML field screening is conservative line-based detection, not full standards-compliant parsing. The asset registry accepts only declared purpose categories. Staged mode reads the Git index and rejects symlinks and submodules before reading content. Run `python3 scripts/check_public_data_boundaries.py --tracked` for the complete tracked-tree check and `python3 scripts/check_public_data_boundaries.py --staged` before committing.

This is heuristic screening, not privacy or licensing clearance. It does not inspect pixels or embedded media inside PPTX files, perform OCR, identify every indirect identifier, inspect every prose file for personal data, or scan Git history. The asset registry records repository purpose and must be reviewed; registration does not authorize real-data use. The `data-boundary` workflow is required by the active `main` ruleset alongside documentation and Gitleaks checks; its presence does not eliminate these coverage limits. Gitleaks supplies a separate credential-pattern/history check. Real-data admission still requires study-specific permission, data governance and independent review.

## Vulnerability reports

Report the affected path or component, relevant version, reproduction conditions, and impact through the private channel where available. Share only redacted evidence. Do not publish an exploitable report before the maintainer has had an opportunity to assess and address it.

This policy describes repository handling expectations. It is not a security certification or a claim that every dependency, commit, fork, or release has been scanned.
