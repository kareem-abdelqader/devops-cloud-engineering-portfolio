"""Verify a backup file and write a structured audit log.

Checks file existence, non-zero size, and modification time.
This is a file-level check, not a database restore test.
"""
import argparse
import logging
from pathlib import Path

LOG_FILE = Path(__file__).with_name("backup_audit.log")


def configure_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        handlers=[
            logging.FileHandler(LOG_FILE, encoding="utf-8"),
            logging.StreamHandler(),
        ],
    )


def verify_backup(path: Path) -> bool:
    if not path.exists():
        logging.error("FAIL: backup file does not exist: %s", path)
        return False

    if not path.is_file():
        logging.error("FAIL: backup path is not a regular file: %s", path)
        return False

    size = path.stat().st_size
    modified = path.stat().st_mtime

    if size == 0:
        logging.warning("FAIL: backup file is empty: %s", path)
        return False

    logging.info(
        "PASS: backup file exists; size=%d bytes; modified_epoch=%.0f; path=%s",
        size,
        modified,
        path,
    )
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify a MySQL backup file.")
    parser.add_argument("backup_file", type=Path, help="Path to .sql or .sql.gz backup")
    args = parser.parse_args()

    configure_logging()
    return 0 if verify_backup(args.backup_file) else 1


if __name__ == "__main__":
    raise SystemExit(main())
