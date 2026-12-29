from dataclasses import dataclass

@dataclass 
class Reading:
    node_id: int
    rand_boot_id: int
    seq: int
    temp_c: float
    hum_pct: float
    l_lux: float
    soil_raw: int
    age_sec: int

def parse_line(line: str) -> Reading:
    return None

def check_reading_reqs(line: str) -> str | None:
    if not line.endswith("\n"):
        return "incomplete reading"

    fields = line.rstrip("\r\n").split(",")
    if len(fields) != 8:
        return "wrong number of fields"

    node_id, boot_id, seq = fields[:3]
    age = fields[7]

    if not node_id:
        return "node id invalid"
    if not boot_id.isdecimal():
        return "random boot id invalid"
    if not seq.isdecimal():
        return "sequence number invalid"
    if not age.isdecimal():
        return "reading age invalid"

    return None