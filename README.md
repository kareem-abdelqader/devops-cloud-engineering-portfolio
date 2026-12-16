# DevOps & Cloud Engineering Portfolio

Hands-on infrastructure, Linux, cloud, automation, security, and database reliability projects.

This portfolio highlights two completed, mentor-reviewed projects and a practical Python track. Project 2 is featured first because it demonstrates database reliability, replication, backup automation, and operational verification.

## ⭐ Featured Project — Project 2

### [MySQL Primary–Replica Replication & Backup Automation](project2-mysql-replication/)

**Completed · Mentor-reviewed**

A two-node MySQL architecture with an application-layer read/write split, asynchronous replication, scheduled backups, restore verification, and Python audit tooling.

- MySQL Source and Replica with separate server IDs and replication threads.
- PHP application using the Source for writes and the Replica for reads.
- Least-privilege database accounts and a read-only Replica.
- Bash backup automation using `mysqldump`, compression, validation, retention, and logging.
- Six-hour Cron schedule and a tested restore into a separate test database.
- Python backup verification, structured logging, and backup-file inspection.
- Failure simulation and documented operational limitations.

[Open Project 2 documentation →](project2-mysql-replication/)

## Project 1 — Secure LAMP Stack on AWS EC2

**Completed · Mentor-reviewed**

A secured Linux web application stack using Apache, PHP, and MySQL on AWS EC2.

- Apache virtual hosts and reverse proxy to a localhost-only backend.
- PHP CRUD application using PDO prepared statements.
- Output escaping and server-side input validation.
- MySQL least-privilege access.
- Layered network controls using AWS Security Groups, UFW, and service binding.
- Application configuration kept outside the web document root.

[Open Project 1 documentation →](project1-lamp-stack/)

## Python DevOps Practice

The Python exercises support the projects and build practical scripting skills, including:

- Input validation and exception handling.
- File handling and log parsing.
- Linux/system inventory.
- JSON processing and reporting.
- Backup verification and audit logging.
- Reading compressed SQL backup content for inspection.

[Explore Python exercises →](python/README.md)

## Technical Skills Demonstrated

- **Cloud:** AWS EC2, VPC, Security Groups
- **Linux:** Ubuntu, services, permissions, UFW, Cron
- **Web:** Apache, PHP, reverse proxy, PDO
- **Databases:** MySQL, replication, backup and restore
- **Automation:** Bash, Python
- **Infrastructure as Code:** Terraform
- **Version Control:** Git, GitHub

## Repository Layout

```text
devops-cloud-engineering-portfolio/
├── project2-mysql-replication/   # Featured: replication and backup automation
│   ├── docs/                     # Architecture and implementation notes
│   └── source/                   # Sanitized MySQL configuration examples
├── project1-lamp-stack/          # Secure LAMP application on AWS
│   └── docs/                     # Architecture diagram
├── python/                       # Python exercises and guide
├── SECURITY.md                   # Secret handling and safe-use policy
├── .gitignore
└── README.md
```

## Security and Reproducibility

See [SECURITY.md](SECURITY.md) for secret-handling and safe-use guidance. Configuration examples use placeholders; never commit live credentials, private keys, database dumps, or personal data.

## Engineering Approach

Each project documents its architecture, implementation decisions, security controls, validation, troubleshooting, and known limitations. Credentials, private keys, live configuration secrets, and real backup files must never be committed.

---
**Focus:** practical engineering, secure defaults, automation, reliability, and clear technical documentation.
