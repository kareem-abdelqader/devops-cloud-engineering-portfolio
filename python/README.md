# Python Practice Track — DevOps Foundations

**Progress: Exercises 01–12 completed.**

This directory contains the Python exercises completed alongside the Linux, AWS, web, database, and backup projects. The exercises progress from basic syntax to small operational utilities.

## Exercise Map

| Exercise | Topic | Main concepts |
|---|---|---|
| 01 | Python basics and system report | Variables, strings, input, output |
| 02 | Conditions | `if / elif / else`, comparisons |
| 03 | Collections and loops | Lists, dictionaries, iteration |
| 04 | Functions | Parameters, return values, reusable functions |
| 05 | Read files | `with open`, parsing `name:port` configuration |
| 06 | Linux inventory | `platform`, OS/release/architecture/Python version |
| 07 | Exceptions and validation | `try / except / else / finally`, `raise`, input validation |
| 08 | Log parser | File handling, counters, ERROR/WARNING matching |
| 09 | Replication status dictionary | Dictionaries, functions, boolean health evaluation with mock data |
| 10 | JSON report | `json.load()`, missing-key handling, `json.dump()` |
| 11 | Backup verifier | `pathlib`, existence, file size, modification time |
| 12 | Backup audit logging | `logging`, timestamps, INFO/WARNING/ERROR |

## Repository Files

| File | Purpose |
|---|---|
| `system_report.py` | Functions, loops, service configuration parsing, and reporting |
| `practice1.py` | Conditional logic practice |
| `functions_practice.py` | Functions and return values |
| `read_practice.py` | Reading and parsing service configuration |
| `services.conf` | Non-secret sample service/port configuration |
| `linux_inventory.py` | Platform and host inventory |
| `backup_validator.py` | Backup filename validation |
| `log_parser.py` | Counts total, ERROR, and WARNING log lines |
| `sample_app.log` | Safe sample application log |
| `project2_replication_health.py` | Evaluates mocked replication thread status |
| `replication-status.example.json` | Safe sample replication status |
| `project2_json_report.py` | Loads status JSON and writes a compact report |
| `verify_backup.py` | Checks backup file metadata and writes audit logs |

## Run

Run commands from this directory:

```bash
python3 practice1.py
python3 functions_practice.py
python3 read_practice.py
python3 linux_inventory.py
python3 system_report.py
python3 backup_validator.py
python3 log_parser.py
python3 project2_replication_health.py
python3 project2_json_report.py
python3 verify_backup.py /path/to/backup.sql.gz
```

The JSON report script writes `replication-report.json`. The backup verifier writes `backup_audit.log`; generated output files are ignored by Git.

## Verification Notes

- The early exercises were tested with valid and invalid inputs as appropriate.
- The Linux inventory exercise was checked in short, verbose, uppercase, and empty-input modes.
- The backup filename validator was tested with valid `.sql` and `.sql.gz` names, empty/whitespace input, and invalid extensions.
- The log parser was tested against the sample file and a missing-file case; the sample contains 8 lines, including 2 ERROR and 2 WARNING entries.
- The replication status exercise uses mock data by design. It does not connect to a live MySQL instance.
- The backup verifier checks file existence, non-zero size, and modification time, and logs INFO/WARNING/ERROR outcomes. It does not inspect gzip integrity or restore a database.
- Python 12 logging is intended to make the verifier's outcomes auditable.

The learner reports completing the 12 exercises and reviewing the work with the mentor. Some repository files are sanitized/reference versions and may not be byte-for-byte identical to the original working copies.

## Dependencies

No third-party packages are required; the exercises use the Python standard library.

## Safety

Use sample logs and sample backup paths. Never put passwords, tokens, private keys, customer information, or real database dumps in this directory.
