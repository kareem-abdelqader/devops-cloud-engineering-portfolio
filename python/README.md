# Python Practice Track — DevOps Foundations

This directory contains hands-on Python exercises used to build scripting skills relevant to Linux operations and DevOps workflows.

## Current committed exercises

| File | Topic |
|---|---|
| `practice1.py` | Conditional logic |
| `functions_practice.py` | Functions and return values |
| `read_practice.py` | Reading and parsing a simple service configuration |
| `linux_inventory.py` | Platform and host inventory |
| `system_report.py` | Functions, loops, configuration parsing, and reporting |
| `log_parser.py` | Counting INFO/ERROR/WARNING-style log events |
| `backup_validator.py` | Backup filename validation |

Supporting sample files:
- `services.conf`
- `sample_app.log`

## Running the exercises

Use Python 3 from this directory:

```bash
python3 practice1.py
python3 functions_practice.py
python3 read_practice.py
python3 linux_inventory.py
python3 system_report.py
python3 log_parser.py
python3 backup_validator.py
```

Some scripts expect their sample input files to be in the current working directory. Run them from the `python/` directory or update the paths intentionally.

## Project 2 extension

The completed learning track also included backup verification and structured audit logging. The final scripts for those last exercises are not present in the current GitHub tree yet, so they are not listed here as committed files. Add the exact mentor-reviewed versions after checking that they contain no host-specific paths, credentials, or real backup content.

No third-party Python packages are currently declared; `requirements.txt` is empty.
