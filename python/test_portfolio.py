"""Unit tests for the small Python DevOps helpers."""
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))

from project2_replication_health import replica_health
from verify_backup import verify_backup


class ReplicaHealthTests(unittest.TestCase):
    def test_healthy_threads_without_errors(self):
        status = {
            "Replica_IO_Running": "Yes",
            "Replica_SQL_Running": "Yes",
            "Last_IO_Error": "",
            "Last_SQL_Error": "",
        }
        self.assertEqual(replica_health(status), "HEALTHY")

    def test_stopped_thread_is_unhealthy(self):
        status = {
            "Replica_IO_Running": "Yes",
            "Replica_SQL_Running": "No",
            "Last_IO_Error": "",
            "Last_SQL_Error": "",
        }
        self.assertEqual(replica_health(status), "UNHEALTHY")

    def test_replication_error_is_unhealthy(self):
        status = {
            "Replica_IO_Running": "Yes",
            "Replica_SQL_Running": "Yes",
            "Last_IO_Error": "connection failed",
            "Last_SQL_Error": "",
        }
        self.assertEqual(replica_health(status), "UNHEALTHY")

    def test_missing_status_field_is_unhealthy(self):
        self.assertEqual(replica_health({"Replica_IO_Running": "Yes"}), "UNHEALTHY")


class BackupVerifierTests(unittest.TestCase):
    def test_missing_file_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "missing.sql.gz"
            with patch("verify_backup.logging.error"):
                self.assertFalse(verify_backup(path))

    def test_empty_file_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "empty.sql.gz"
            path.touch()
            with patch("verify_backup.logging.warning"):
                self.assertFalse(verify_backup(path))

    def test_non_empty_file_passes(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "backup.sql.gz"
            path.write_bytes(b"sample")
            with patch("verify_backup.logging.info"):
                self.assertTrue(verify_backup(path))


if __name__ == "__main__":
    unittest.main()
