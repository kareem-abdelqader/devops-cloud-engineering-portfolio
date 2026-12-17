# Project 2 — Validation Evidence

**Evidence reviewed:** 17 December 2026  
**Environment:** Ubuntu 26.04 LTS, MySQL 8.4, Apache 2.4, PHP 8.5  
**Evidence source:** terminal screenshots and project-session notes supplied by the learner.

This document records only outcomes visible in the supplied evidence. Environment-specific IP addresses, hostnames, public endpoints, SSH paths, account names, and credentials are intentionally omitted.

## 1. MySQL Source and Replica

The supplied terminal evidence shows:

- MySQL is installed and the service is active on the Replica host.
- The Replica reports both replication threads running:
  - `Replica_IO_Running: Yes`
  - `Replica_SQL_Running: Yes`
- No last IO or SQL replication errors are shown.
- Replication lag is reported as zero in the captured status.
- The Replica has read-only protections enabled:
  - `read_only = ON`
  - `super_read_only = ON`
- The Source reports binary logging enabled and a registered Replica.

## 2. Data consistency check

The screenshots show the `app_db.employees` table on both Source and Replica.

The captured checks show:

- 12 employee rows on the Source.
- 12 employee rows on the Replica.
- Matching aggregate comparison output (row count, minimum/maximum ID, ID sum, and a deterministic checksum-style fingerprint).

This is evidence of matching data at the time of the check. It is not a substitute for a full table-by-table checksum process or continuous monitoring.

## 3. Application and web-server checks

The supplied terminal evidence shows:

- Apache service active on the application host.
- PHP CLI version and Apache PHP module present.
- PHP application files located under the application directory.
- A separate application configuration directory outside the Apache document root.
- Apache virtual-host routing checks for the application and three test hostnames returned `HTTP/1.1 200 OK`.

These checks establish that the tested virtual hosts responded successfully at the time captured. They do not independently prove every CRUD path or every browser workflow.

## 4. Python track

The learner reports completing the Python exercises through Python 12 and reviewing the work with the mentor. The repository contains the exercises and sanitized examples for the topics listed in [the Python track guide](../../python/README.md).

Where a repository implementation uses mock data or a sanitized reference implementation, it is labeled accordingly. A mock replication-health exercise must not be represented as a live MySQL API integration.

## 5. Backup and restore evidence

The project notes record a backup restored into a separate test database, `app_db_restore_test`, with the restored table and sample data inspected. The uploaded backup archive is retained as user-provided evidence in the conversation, not published in this repository.

The uploaded backup archive was checked locally: the gzip integrity test passed, and a basic scan found no credential-like SQL clauses or embedded IP addresses. The archive itself is not published in this repository. The Bash script in this repository is a sanitized reference template. It is not asserted to be byte-for-byte identical to the original script executed on the EC2 host.

## 6. Security and publication boundaries

The screenshots contain environment-specific details that are deliberately excluded from this public record, including network addresses, public endpoint details, SSH key paths, hostnames, and session metadata.

Never publish:
- SSH private keys or their contents.
- Live database or replication passwords.
- Runtime configuration files containing credentials.
- Real database dumps or customer data.
- Public IPs, private IPs, or cloud identifiers unless they are genuinely required and approved for publication.

The repository contains sanitized configuration examples with placeholders. A repository-level ignore rule does not erase information from earlier Git commits; if a real credential was ever committed, rotate it and consider history remediation separately.

## 7. Known operational limitations

- MySQL replication is asynchronous; short replication lag is possible.
- Automatic failover and automatic read fallback are not implemented.
- If the Replica is unavailable, the application's read path can fail; this is a documented limitation, not high availability.
- The Python mock health-check script evaluates sample data and does not connect to MySQL.
- File-level backup verification does not prove that a database dump can be restored. Restore testing remains a separate required check.

---
This evidence record is based on the screenshots and notes supplied for the learning lab. It is not a third-party audit or a guarantee of production readiness.
