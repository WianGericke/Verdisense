from dataclasses import dataclass, field

# Valid sensor ranges, not alert thresholds
LIMITS = {
    "temp_c": (0, 50),
    "hum_pct": (20, 90),
    "l_lux": (0, 65535),
    "soil_raw": (0, 4095),
}

@dataclass
class Reading:
    node_id: str
    rand_boot_id: int
    seq: int
    temp_c: float | None
    hum_pct: float | None
    l_lux: float | None
    soil_raw: int | None
    age_sec: int
    rejected: list[str] = field(default_factory=list)

def parse_line(line: str) -> Reading | str:
    # check hard requisites
    line_check = check_reading_reqs(line)

    # If hard requisites fail, return reason
    if line_check is not None:
        return line_check

    # Otherwise, parse the line into a reading
    reading_parts = line.rstrip("\r\n").split(",")
    node, boot, seq, temp, hum, lux, soil, age = reading_parts

    # Attempt to create the Reading from the values
    try:
        reading = Reading(
            node, int(boot), int(seq),
            convert_str_to(temp, float), convert_str_to(hum, float),
            convert_str_to(lux, float), convert_str_to(soil, int), int(age)
        )
    except ValueError:
        return "Sensor value invalid"

    apply_limits(reading)
    return reading

def apply_limits(reading: Reading) -> None:
    # Blank out any out-of-range value and record its field name
    for name, (low, high) in LIMITS.items():
        value = getattr(reading, name)
        if value is not None and not (low <= value <= high):
            setattr(reading, name, None)
            reading.rejected.append(name)

def convert_str_to(base: str, conversion: type):
    if not base:
        return None

    return conversion(base)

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