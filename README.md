# DevOps & Cloud Engineering Portfolio

Hands-on infrastructure, Linux, cloud, automation, security, and database reliability projects.

This portfolio highlights two completed practical DevOps projects and a 12-exercise Python track. Project 2 is featured first because it demonstrates database reliability, replication, backup automation, and operational verification.

## ⭐ Featured Project — Project 2

### [MySQL Primary–Replica Replication & Backup Automation](project2-mysql-replication/)

**Completed · Practical training project**

A two-node MySQL architecture with an application-layer read/write split, asynchronous replication, scheduled backups, restore verification, and Python audit tooling.

- MySQL Source and Replica with separate server IDs and replication threads.
- PHP application using the Source for writes and the Replica for reads.
- Least-privilege database accounts and a read-only Replica.
- Bash backup workflow using `mysqldump`, compression, validation, retention, and logging.
- Six-hour Cron schedule and restore verification in an isolated test database.
- Python exercises for JSON reporting, backup verification, and structured audit logging.
- Documented failure behavior and operational limitations.
- Sanitized terminal validation record with no environment-specific network details.

[Open Project 2 documentation →](project2-mysql-replication/)

## Project 1 — Secure LAMP Stack on AWS EC2

**Completed · Practical training project**

A secured Linux web application stack using Apache, PHP, and MySQL on AWS EC2.

- Apache virtual hosts and reverse proxy to a localhost-only backend.
- PHP application using PDO prepared statements.
- Output escaping and server-side input validation.
- MySQL least-privilege access.
- Layered network controls using AWS Security Groups, UFW, and service binding.
- Application configuration kept outside the web document root.

[Open Project 1 documentation →](project1-lamp-stack/)

## Python DevOps Practice

**12 exercises completed**

A progressive Python track covering fundamentals, conditions, collections, functions, file handling, Linux inventory, exceptions, log parsing, dictionaries, JSON, backup verification, and audit logging.

[Explore Python exercises →](python/README.md)

## Technical Skills Demonstrated

- **Cloud:** AWS EC2, VPC, Security Groups
- **Linux:** Ubuntu, services, permissions, UFW, Cron
- **Web:** Apache, PHP, reverse proxy, PDO
- **Databases:** MySQL, asynchronous replication, backup and restore
- **Automation:** Bash, Python
- **Infrastructure as Code:** Terraform (learning track)
- **Version Control:** Git, GitHub

## Repository Layout

```text
devops-cloud-engineering-portfolio/
├── project2-mysql-replication/   # Featured: replication and backup automation
│   ├── docs/                     # Architecture, plan, validation evidence
│   ├── scripts/                  # Sanitized Bash backup template
│   └── source/                   # Sanitized MySQL configuration examples
├── project1-lamp-stack/          # Secure LAMP application on AWS
├── python/                       # 12-exercise Python practice track
├── SECURITY.md                   # Secret handling and safe-use policy
├── .gitignore
└── README.md
```

## Automated Quality Checks

GitHub Actions validates Python syntax, runs unit tests, checks the Bash backup template, validates the sample JSON, checks whitespace errors, and scans repository history with Gitleaks. The latest run passed all checks.

## Security and Reproducibility

See [SECURITY.md](SECURITY.md) for secret-handling and safe-use guidance. Configuration examples use placeholders; never commit live credentials, private keys, database dumps, or personal data. Environment-specific IP addresses and public endpoints are omitted from project documentation.

## Engineering Approach

Each project documents its architecture, implementation decisions, security controls, validation, troubleshooting, and known limitations. Credentials, private keys, live configuration secrets, and real backup archives must never be committed.

---
**Focus:** practical engineering, secure defaults, automation, reliability, and clear technical documentation.
