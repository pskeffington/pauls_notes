# Security policy

Paul's Notes is a public educational repository. Do not commit private keys, access tokens, passwords, signing material, production credentials, or restricted research data.

## Credential handling

- Keep credentials in the operating-system credential store or an approved secret manager. Supply them to local tools through environment variables or another documented secret interface; never paste secret bytes into source, notebooks, fixtures, logs, issues, or pull requests.
- `.gitignore` excludes common local credential and private-key filenames and extensions. Ignore rules can be bypassed and do not prove a tree or history is clear. Run an approved secret scanner on changes before publication and use hosted push protection when available.
- Use synthetic values in examples and tests. A fixture may test recognition of a secret marker, but must never contain a real credential or key payload.

## If a credential is exposed

Treat a committed or publicly transmitted credential as compromised, even if the file is later deleted. Revoke or rotate it promptly, review dependent access and logs, and report the incident through the repository's private vulnerability-reporting channel if enabled. If that channel is unavailable, contact the maintainer privately. Do not post the credential itself in a report.

Removing a secret from the current tree does not remove it from Git history or copies. Coordinate any history rewrite, branch replacement, or force-push with the repository maintainer; do not assume history cleanup substitutes for credential rotation.

## Vulnerability reports

Report the affected path or component, relevant version, reproduction conditions, and impact through the private channel where available. Share only redacted evidence. Do not publish an exploitable report before the maintainer has had an opportunity to assess and address it.

This policy describes repository handling expectations. It is not a security certification or a claim that every dependency, commit, fork, or release has been scanned.
