from datetime import datetime, timezone

from line_parser import parse_line
from store import open_db, save_reading

NOW = datetime(2026, 12, 31, 12, 0, 0, tzinfo=timezone.utc)


def test_duplicate_is_only_saved_once():
    conn = open_db(":memory:")
    reading = parse_line("plant-1,48213,57,21.0,43,320,2140,0\n")

    assert save_reading(conn, reading, NOW) is True
    assert save_reading(conn, reading, NOW) is False


def test_age_is_subtracted_from_received_time():
    conn = open_db(":memory:")
    reading = parse_line("plant-1,48213,57,21.0,43,320,2140,60\n")

    save_reading(conn, reading, NOW)

    row = conn.execute("SELECT taken_at FROM readings").fetchone()
    assert row[0] == "2026-12-31T11:59:00+00:00"