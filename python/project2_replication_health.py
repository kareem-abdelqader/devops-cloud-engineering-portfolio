"""Evaluate a mocked MySQL replica status dictionary.

This is a learning exercise: it does not connect to MySQL or read live status.
"""
from typing import Any


def replica_health(status: dict[str, Any]) -> str:
    required = ("Replica_IO_Running", "Replica_SQL_Running")
    if any(status.get(field) != "Yes" for field in required):
        return "UNHEALTHY"
    if status.get("Last_IO_Error") or status.get("Last_SQL_Error"):
        return "UNHEALTHY"
    return "HEALTHY"


if __name__ == "__main__":
    sample_status = {
        "Replica_IO_Running": "Yes",
        "Replica_SQL_Running": "Yes",
        "Seconds_Behind_Source": 0,
        "Last_IO_Error": "",
        "Last_SQL_Error": "",
    }
    print(f"Replica status: {replica_health(sample_status)}")
