"""Load a sample replication status JSON file and write a compact report."""
import json
from pathlib import Path

INPUT_FILE = Path(__file__).with_name("replication-status.example.json")
OUTPUT_FILE = Path(__file__).with_name("replication-report.json")


def main() -> None:
    try:
        with INPUT_FILE.open(encoding="utf-8") as source:
            status = json.load(source)
    except FileNotFoundError:
        raise SystemExit(f"Input file not found: {INPUT_FILE}")
    except json.JSONDecodeError as error:
        raise SystemExit(f"Invalid JSON: {error}")

    report = {
        "io_thread": status.get("Replica_IO_Running", "Unknown"),
        "sql_thread": status.get("Replica_SQL_Running", "Unknown"),
        "seconds_behind_source": status.get("Seconds_Behind_Source"),
        "health": (
            "HEALTHY"
            if status.get("Replica_IO_Running") == "Yes"
            and status.get("Replica_SQL_Running") == "Yes"
            and not status.get("Last_IO_Error")
            and not status.get("Last_SQL_Error")
            else "UNHEALTHY"
        ),
    }

    with OUTPUT_FILE.open("w", encoding="utf-8") as destination:
        json.dump(report, destination, indent=2)
        destination.write("\n")

    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
