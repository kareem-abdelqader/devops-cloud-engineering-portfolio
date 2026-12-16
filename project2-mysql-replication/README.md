# Project 2 — MySQL Primary–Replica Replication & Backup Automation

**Status: Completed · Mentor-reviewed**

## Overview

This project implements a two-node MySQL replication environment and a PHP application that separates database writes from reads. It also adds scheduled database backups, restore verification, and Python-based audit tooling.

The goal was to practice database reliability and operational DevOps workflows: configure replication, control database privileges, automate backups, verify recovery, and document failure behavior.

## Architecture

```text
                         Web Browser
                              |
                              v
                    Apache + PHP Application
                       on app-source
                              |
                 +------------+------------+
                 |                         |
           WRITE operations           READ operations
          INSERT / UPDATE / DELETE        SELECT
                 |                         |
                 v                         v
          MySQL SOURCE  ------------>  MySQL REPLICA
           server_id=1      async       server_id=2
           Binary Logs    replication   Relay Logs
                 |                         ^
                 +---- Replica IO Thread--+
                                           |
                                    Replica SQL Thread
                                           |
                                      Replica DB

Backup workflow on Source:
Cron (every 6 hours) -> Bash script -> mysqldump -> gzip
                                      -> validation
                                      -> retention cleanup
                                      -> backup log

Python tooling:
Backup verifier -> INFO / WARNING / ERROR audit log
Backup reader   -> inspect compressed SQL dump (read-only)
```

## Architecture Diagram

![Project 2 architecture](docs/architecture.svg)

Sanitized configuration examples: [Source](source/mysqld-replication.cnf), [Replica](source/mysqld-replica.example.cnf), and [replication account SQL](source/repl-user.example.sql).

## Environment

| Component | Role |
|---|---|
| `app-source` | Application host and MySQL Source |
| `mysql-replica` | MySQL Replica |
| PHP + Apache | Web application and request handling |
| MySQL 8.4 | Database engine and asynchronous replication |
| Bash + Cron | Scheduled backup automation |
| Python 3 | Backup validation, audit logging, and SQL dump inspection |

Private addresses used during the lab:
- Source and Replica addresses are environment-specific private IPs; use your own private addresses when recreating the lab.

These are lab addresses and may change if the instances are recreated.

## Key Implementation Details

### 1. MySQL replication

- Configured unique server IDs: Source `1`, Replica `2`.
- Enabled binary logging on the Source.
- Configured the Replica to pull binary log events from the Source.
- Verified the IO and SQL replication threads and checked replication errors and lag.
- Used a dedicated replication account with replication-specific privileges.

Replication flow:

1. The Source records database changes in its Binary Log.
2. The Replica IO thread fetches events and writes them to Relay Logs.
3. The Replica SQL thread applies the events to the Replica database.

Replication is asynchronous, so a short replication lag can occur.

### 2. PHP read/write split

The PHP application uses two PDO connections:

- Write connection: Source database for `INSERT`, `UPDATE`, and `DELETE`.
- Read connection: Replica database for `SELECT`.

This separates application writes from read traffic. The Replica is configured as read-only.

**Known limitation:** automatic read fallback or failover is not implemented. During the Replica outage simulation, the application returned HTTP 500 when its read path could not connect to the Replica. This behavior was documented rather than presented as high availability.

### 3. Database permissions and security

The lab uses separate database identities for separate responsibilities:

| Account | Purpose | Access |
|---|---|---|
| `kemo` | Application writes on Source | INSERT, UPDATE, DELETE, plus the required column-level SELECT permission |
| `app_reader` | Application reads on Replica | SELECT only |
| `repl` | Replication | Replication privilege on Source |

Additional controls:
- Replica configured with `read_only=ON` and `super_read_only=ON`.
- MySQL communication uses private instance addresses.
- Application configuration is stored outside the web document root.
- Backup directory and backup files use restrictive filesystem permissions.
- Credentials and private keys are intentionally excluded from this repository.

### 4. Automated backups

A Bash script at `/usr/local/bin/mysql_backup.sh` performs:

1. Database dump using `mysqldump`.
2. Compression using `gzip`.
3. File existence and non-zero-size checks.
4. Gzip integrity validation.
5. Retention cleanup for backups older than seven days.
6. Logging of backup outcomes.

Cron schedule:

```cron
0 */6 * * * /usr/local/bin/mysql_backup.sh
```

This schedules execution every six hours. The schedule is interpreted using the server's configured timezone.

### 5. Restore verification

A backup was restored into a separate test database named `app_db_restore_test`. The employees table and sample records were checked after restoration.

The restore test was isolated from the application database to avoid overwriting live project data.

### 6. Python backup tooling

The Python practice for this project includes:

- Backup filename validation.
- Backup file existence, size, and modification-time checks.
- Structured logging with timestamps and severity levels.
- Audit events recorded as `INFO`, `WARNING`, and `ERROR`.
- Inspection of a compressed `.sql.gz` dump by decompressing and reading its SQL text without executing it.

The backup reader is an inspection utility, not a SQL parser or database restore tool. Pattern-based extraction of SQL statements is suitable for learning and simple dumps, but is not a complete SQL grammar parser.

## Validation and Evidence

The project was reviewed and demonstrated to a mentor. The completed checks included:

- Replication health: IO thread and SQL thread running, no outstanding replication errors.
- Data consistency: Source changes propagated to the Replica.
- Application read/write split: browser-based write and read behavior verified.
- Permissions: application reader restricted to SELECT; Replica protected as read-only.
- Backup script: shell syntax checked and backup output validated.
- Restore: backup restored into the separate test database and sample data inspected.
- Python verifier: valid, missing, and empty-file cases tested.
- Audit logging: INFO, WARNING, and ERROR events confirmed.
- Failure simulation: Replica outage behavior observed and documented.

The implementation and tests were demonstrated to the mentor. The current repository does not yet contain the original screenshots or all final executable Bash/Python/PHP artifacts. Those exact reviewed files should be added from the project workspace; do not substitute newly invented scripts or fabricated screenshots. Never add credentials, real backup archives, or personal data.

## Published Automation and Python Examples

- [Bash backup script template](scripts/mysql_backup.sh.example) — uses a protected MySQL option file, compression, validation, retention, and logging.
- [Python backup verifier](../python/verify_backup.py) — file existence, size, modification time, and audit logging.
- [Mock replication health check](../python/project2_replication_health.py) and [JSON report exercise](../python/project2_json_report.py).

These are sanitized reference versions and should not be confused with the original scripts executed on the EC2 instances.

## Repository Contents

```text
project2-mysql-replication/
├── README.md
├── docs/
│   └── plan.md
└── source/
    ├── mysqld-replication.cnf
    └── repl-user.example.sql
```

The repository includes sanitized MySQL configuration examples, a Bash backup reference template, Python replication-status/JSON exercises, and a Python backup verifier with audit logging. These are portfolio-ready reference implementations; the original server-side Bash/PHP files and genuine terminal/browser screenshots are not included here. The lab itself was completed and mentor-reviewed; this remaining gap is about publishing the exact original evidence and files, not completing the lab.

## Lessons Learned

- Replication requires both transport and apply stages; IO and SQL thread health must be checked separately.
- Read/write splitting is an application-level routing decision, not automatic database failover.
- Least-privilege permissions must be tested against the actual SQL statements the application runs.
- A successful backup command is not enough: restore testing is necessary to validate recoverability.
- Backup validation and audit logs provide operational evidence, but file existence and size alone do not prove that a dump can be restored.
- Operational limitations should be documented honestly.

## Future Improvements

- Add health-aware read fallback or a controlled failover design.
- Add monitoring and alerting for replication lag and backup failures.
- Add automated restore tests in an isolated environment.
- Add CI checks for Python syntax, shell syntax, and secret scanning.
- Add sanitized screenshots and architecture diagrams.
