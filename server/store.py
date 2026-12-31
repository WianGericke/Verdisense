import sqlite3
from datetime import datetime, timedelta

from line_parser import Reading


def open_db(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS readings (
            node_id   TEXT    NOT NULL,
            boot_id   INTEGER NOT NULL,
            seq       INTEGER NOT NULL,
            taken_at  TEXT    NOT NULL,
            temp_c    REAL,
            hum_pct   REAL,
            light_lux REAL,
            soil_raw  INTEGER,
            rejected  TEXT    NOT NULL,
            UNIQUE (node_id, boot_id, seq)
        )
    """)
    return conn


def save_reading(conn: sqlite3.Connection, reading: Reading,
                 received_at: datetime) -> bool:
    taken_at = received_at - timedelta(seconds=reading.age_sec)

    with conn:
        cursor = conn.execute(
            """
            INSERT INTO readings VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT (node_id, boot_id, seq) DO NOTHING
            """,
            (reading.node_id, reading.rand_boot_id, reading.seq,
             taken_at.isoformat(), reading.temp_c, reading.hum_pct,
             reading.l_lux, reading.soil_raw, ",".join(reading.rejected)),
        )

    return cursor.rowcount == 1