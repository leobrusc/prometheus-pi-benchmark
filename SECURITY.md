# Security policy

Report suspected vulnerabilities privately to the repository owner through a trusted private channel. Include affected versions, impact, and reproduction context with secrets and private samples redacted. Keep security reports out of public issues.

Local Git hooks and CI scan tracked files for likely credentials. Keep real secrets in environment variables or an approved credential store. If a secret was committed, revoke or rotate it immediately and coordinate removal with the repository owner.

Run Bandit against `src` and pip-audit against the installed environment. Review and remediate findings before sharing benchmark artifacts. Treat model serialization and dataset contents as untrusted unless their provenance has been verified.
