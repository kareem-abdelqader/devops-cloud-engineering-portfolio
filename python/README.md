# Python Practice Track — DevOps Foundations

This directory contains practical Python exercises developed alongside the infrastructure projects.

## Foundations

| File | Topic |
|---|---|
| `practice1.py` | Conditional logic |
| `functions_practice.py` | Functions and return values |
| `read_practice.py` | Reading and parsing a service configuration |
| `linux_inventory.py` | Platform and host inventory |
| `system_report.py` | Functions, loops, configuration parsing, and reporting |
| `log_parser.py` | Counting log levels |
| `backup_validator.py` | Backup filename validation |

## Project 2 exercises and reference artifacts

| File | Topic |
|---|---|
| `project2_replication_health.py` | Evaluate mocked replication thread status |
| `replication-status.example.json` | Safe sample replication status data |
| `project2_json_report.py` | Load JSON, handle missing keys, and write a compact report |
| `verify_backup.py` | Check backup existence, size, and modification time; write audit logs |

The replication health script uses mocked data; it does not query a live MySQL server.

## Run

Run commands from this directory:

```bash
python3 practice1.py
python3 functions_practice.py
python3 read_practice.py
python3 linux_inventory.py
python3 system_report.py
python3 log_parser.py
python3 backup_validator.py
python3 project2_replication_health.py
python3 project2_json_report.py
python3 verify_backup.py /path/to/backup.sql.gz
```

The JSON report script writes `replication-report.json` beside the script. The backup verifier writes `backup_audit.log` beside the script; generated files are ignored by Git.

## Bash backup template

The Project 2 workflow includes `project2-mysql-replication/scripts/mysql_backup.sh.example`. It is a sanitized reference template, not a copy of the original server-side script. Configure a protected MySQL option file before running it. Never store credentials in this repository.

No third-party Python packages are required.
