# Security policy

Paul's Notes is a public educational repository. Do not commit private keys, access tokens, passwords, signing material, production credentials, or restricted research data.

## Credential handling

- Keep credentials in the operating-system credential store or an approved secret manager. Supply them to local tools through environment variables or another documented secret interface; never paste secret bytes into source, notebooks, fixtures, logs, issues, or pull requests.
- `.gitignore` excludes common local credential and private-key filenames and extensions. Ignore rules can be bypassed and do not prove a tree or history is clear. The [Secret scanning workflow](.github/workflows/secret-scan.yml) runs Gitleaks on pushes to `main`, pull requests, manual dispatches, and a weekly schedule. Push and pull-request runs scan the relevant commit range; scheduled and manual runs scan the fetched Git history. A workflow check is useful detection, but only becomes a required gate if repository branch protection requires it. Use hosted push protection when available.
- The workflow disables PR comments, job summaries, and SARIF artifact uploads; the pinned action also invokes Gitleaks with redaction enabled. The token is read-only and used to retrieve pull-request commits. Do not paste secrets into CI logs or issue reports. Treat an actionable finding as compromised: revoke or rotate it and assess history and dependent access.
- Use synthetic values in examples and tests. A fixture may test recognition of a secret marker, but must never contain a real credential or key payload.

## If a credential is exposed

Treat a committed or publicly transmitted credential as compromised, even if the file is later deleted. Revoke or rotate it promptly, review dependent access and logs, and report the incident through the repository's private vulnerability-reporting channel if enabled. If that channel is unavailable, contact the maintainer privately. Do not post the credential itself in a report.

Removing a secret from the current tree does not remove it from Git history or copies. Coordinate any history rewrite, branch replacement, or force-push with the repository maintainer; do not assume history cleanup substitutes for credential rotation.

## Vulnerability reports

Report the affected path or component, relevant version, reproduction conditions, and impact through the private channel where available. Share only redacted evidence. Do not publish an exploitable report before the maintainer has had an opportunity to assess and address it.

This policy describes repository handling expectations. It is not a security certification or a claim that every dependency, commit, fork, or release has been scanned.
