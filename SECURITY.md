# Security Policy

## Scope

This repository contains educational infrastructure and application examples. It is not a production deployment package.

## Reporting a Concern

If you find a credential, private key, personal data, or an unsafe configuration in this repository, do not reuse or publish it. Notify the repository owner privately and include the affected file path and commit reference.

## Secret Handling

Never commit:
- Cloud access keys, passwords, API tokens, or database credentials.
- SSH private keys or TLS private keys.
- Real runtime configuration files.
- Database dumps, production logs, or personal/customer data.
- Public IP allowlists or other unnecessary environment-specific details.

Use example files with obvious placeholders such as `CHANGE_ME`. Rotate any credential that may have been exposed; deleting it from the latest commit does not remove it from Git history.

## Safe Use

- Review SQL files before execution. Some schema scripts may be destructive.
- Restrict inbound cloud firewall rules to required trusted sources.
- Do not expose MySQL ports to the public internet.
- Keep runtime configuration outside the web document root.
- Treat the PHP application as a learning demo; add authentication, authorization, CSRF protection, TLS, and other production controls before public deployment.

## Supported Versions

This repository is a learning portfolio. No production support or security patch SLA is provided.
