import sys
from datetime import datetime, timezone

from line_parser import parse_line
from store import open_db, save_reading


def main() -> None:
    conn = open_db("readings.db")

    for line in sys.stdin:
        received_at = datetime.now(timezone.utc)
        result = parse_line(line)

        if isinstance(result, str):
            print(f"rejected ({result}): {line!r}")
            continue

        is_new = save_reading(conn, result, received_at)
        status = "saved" if is_new else "duplicate"
        print(f"{status}: {result.node_id} seq={result.seq}")

        if result.rejected:
            print(f"  out of range: {', '.join(result.rejected)}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nstopped")