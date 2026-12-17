# Project 2 — MySQL Primary–Replica Replication & Backup Automation

**Status: Completed · Practical training project**

## Overview

This project implements a two-node MySQL replication environment and a PHP application that separates database writes from reads. It also includes scheduled database backups, restore verification, and Python-based audit tooling.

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
Python backup verifier -> INFO / WARNING / ERROR audit log
JSON report + mock replication health exercise
```

## Architecture Diagram

![Project 2 architecture](docs/architecture.svg)

Sanitized configuration examples: [Source](source/mysqld-replication.cnf), [Replica](source/mysqld-replica.example.cnf), and [replication account SQL](source/repl-user.example.sql).

## Environment

| Component | Role |
|---|---|
| Application host | Apache, PHP application, and MySQL Source |
| Replica host | MySQL Replica |
| PHP + Apache | Web application and request handling |
| MySQL 8.4 | Database engine and asynchronous replication |
| Bash + Cron | Scheduled backup automation |
| Python 3 | Validation, JSON reporting, and audit logging |

Environment-specific IP addresses, public endpoints, hostnames, and cloud identifiers are intentionally omitted.

## Key Implementation Details

### 1. MySQL replication

- Configured unique server IDs: Source `1`, Replica `2`.
- Enabled binary logging on the Source.
- Configured the Replica to pull binary log events from the Source.
- Verified the IO and SQL replication threads and checked replication errors and lag.
- Used a dedicated replication account with replication-specific privileges.
- Enabled `read_only` and `super_read_only` on the Replica.

Replication flow:

1. The Source records database changes in its Binary Log.
2. The Replica IO thread fetches events and writes them to Relay Logs.
3. The Replica SQL thread applies the events to the Replica database.

Replication is asynchronous, so a short replication lag can occur.

### 2. PHP read/write split

The PHP application uses separate PDO connections:

- Write connection: Source database for `INSERT`, `UPDATE`, and `DELETE`.
- Read connection: Replica database for `SELECT`.

This separates application writes from read traffic.

**Known limitation:** automatic read fallback or failover is not implemented. If the Replica is unavailable, the application's read path can fail. This behavior was observed and documented rather than presented as high availability.

### 3. Database permissions and security

The lab uses separate database identities for separate responsibilities:

| Account role | Purpose | Access |
|---|---|---|
| Application writer | Writes on Source | Required write operations only |
| Application reader | Reads on Replica | SELECT only |
| Replication account | Replication | Replication-specific privilege |

Additional controls:
- Replica configured with `read_only=ON` and `super_read_only=ON`.
- MySQL communication restricted to the required private network paths.
- Application configuration stored outside the web document root.
- Backup directory and backup files use restrictive filesystem permissions.
- Credentials, private keys, and real runtime configuration are excluded from this repository.

### 4. Automated backups

The lab's Bash backup workflow uses `mysqldump`, compression, validation, retention cleanup, and logging. The documented schedule runs every six hours:

```cron
0 */6 * * * /usr/local/bin/mysql_backup.sh
```

The schedule uses the server's configured timezone.

The repository's `scripts/mysql_backup.sh.example` is a **sanitized reference template**. It is not claimed to be the exact original script installed on the EC2 host.

### 5. Restore verification

The project notes record a restore into a separate test database named `app_db_restore_test`, followed by inspection of the restored table and sample data. The restore was isolated from the application database to avoid overwriting project data.

### 6. Python exercises

The Python track was completed through Exercise 12 and reviewed with the mentor. It covers foundational scripting through operational backup verification and audit logging.

The repository includes:
- Input validation and exception handling.
- Linux inventory and system reporting.
- File reading and log parsing.
- Mock replication status evaluation.
- JSON loading and report generation.
- Backup file checks and structured audit logging.

The mock replication-health utility evaluates sample status data; it does not query a live MySQL server. The backup verifier checks file-level properties and is not a database restore test.

See [Python Practice Track](../python/README.md).

## Validation and Evidence

See [Validation Evidence](docs/validation-evidence.md) for a sanitized record of the terminal evidence supplied on 17 December 2026.

The captured checks show:
- MySQL service active on the Replica.
- Replication IO and SQL threads both running, with no displayed replication errors.
- Zero lag in the captured replication status.
- Replica read-only protections enabled.
- Matching employee row counts and aggregate data fingerprint on Source and Replica.
- Apache active, PHP module available, and tested virtual hosts returning HTTP 200.

Project notes also record backup/restore verification, Python test cases, and failure simulation. The evidence document distinguishes screenshot-confirmed results from project-session notes.

## Repository Contents

```text
project2-mysql-replication/
├── README.md
├── docs/
│   ├── architecture.svg
│   ├── plan.md
│   └── validation-evidence.md
├── scripts/
│   └── mysql_backup.sh.example
└── source/
    ├── mysqld-replication.cnf
    ├── mysqld-replica.example.cnf
    └── repl-user.example.sql
```

The public repository contains sanitized reference implementations and documentation. It does not contain live credentials, private keys, runtime configuration files, or real database dumps.

## Lessons Learned

- Replication requires both transport and apply stages; IO and SQL thread health must be checked separately.
- Read/write splitting is an application-level routing decision, not automatic database failover.
- Least-privilege permissions must be tested against the actual SQL statements the application runs.
- A successful backup command is not enough: restore testing is necessary to validate recoverability.
- Backup validation and audit logs provide operational evidence, but file existence and size alone do not prove that a dump can be restored.
- Operational limitations should be documented honestly.

## Automated Repository Checks

GitHub Actions runs Python compilation and unit tests, Bash syntax validation, JSON validation, whitespace checks, and a Gitleaks scan of repository history. The latest workflow run completed successfully.

## Future Improvements

- Add health-aware read fallback or a controlled failover design.
- Add monitoring and alerting for replication lag and backup failures.
- Add automated restore tests in an isolated environment.
