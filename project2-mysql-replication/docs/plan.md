# Project 2 — MySQL Source/Replica Replication and Backup Automation

**Status: Completed as part of practical DevOps training.**

This file is a concise implementation reference. The project overview, architecture, validation, and lessons learned are documented in [README.md](../README.md).

## Logical Architecture

```text
Browser
  |
  v
Apache + PHP application (Source host)
  |                         |
  | writes                  | reads
  v                         v
MySQL Source  ---------->  MySQL Replica
 server_id=1   async       server_id=2
 binary log    replication read_only + super_read_only

Source backup workflow:
Cron -> Bash backup script -> mysqldump -> gzip -> validation
                                      -> retention -> log

Python utilities:
backup verification -> structured audit log
compressed SQL inspection -> read-only text inspection
```

## Lab Components

| Component | Responsibility |
|---|---|
| Application host | Apache, PHP application, MySQL Source |
| Replica host | MySQL Replica |
| Replication account | Dedicated account with replication privilege |
| Application writer | INSERT, UPDATE, DELETE on Source |
| Application reader | SELECT only on Replica |
| Bash backup script | Dump, compression, integrity checks, retention, logging |
| Cron | Runs backup job every six hours |
| Python | Backup validation, audit logging, compressed dump inspection |

The original lab used private RFC1918 addresses. They are intentionally omitted here because they are environment-specific and are not required to understand the design.

## Required Network Paths

| Source | Destination | Port | Purpose |
|---|---|---:|---|
| Administrator's approved IP | Application host | 22 | SSH administration |
| Approved client path | Application host | 80 | HTTP application access |
| Replica host | Source host | 3306 | Replica pulls binary log events |
| Application host | Replica host | 3306 | PHP read queries |

Restrict database port access to the required private hosts. Do not expose MySQL publicly.

## Completed Validation

- Replica IO and SQL threads checked.
- Source changes verified on the Replica.
- Application writes routed to Source and reads routed to Replica.
- Reader permissions restricted to SELECT.
- Replica configured as read-only and super-read-only.
- Backup creation and gzip integrity validation tested.
- Backup restored into an isolated test database and sample records checked.
- Python backup verifier tested with missing, empty, and valid backup-file cases.
- Audit log verified for INFO, WARNING, and ERROR events.
- Replica outage simulated; application read failure and recovery behavior observed.

## Operational Limitation

Replication is asynchronous. Automatic failover and automatic read fallback are not implemented. When the Replica database is unavailable, the application's read path fails; this behavior was tested and documented.

## Historical Lab Notes

This document intentionally avoids preserving old test instructions that suggested changing replication state or deleting data as routine validation. Use isolated test data and a separate restore database for destructive recovery exercises.
