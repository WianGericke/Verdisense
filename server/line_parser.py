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

def parse_line(line: str) -> Reading | str:
    # check hard requisites
    line_check = check_reading_reqs(line)

    # If hard requisites fail, return reason
    if (line_check is not None):
        return line_check

    # Otherwise, parse the line into a reading
    reading_parts = line.rstrip("\r\n").split(",")
    node, boot, seq, temp, hum, lux, soil, age = reading_parts

    # Attempt to create the Reading from the values
    try:
        return Reading(
            node, int(boot), int(seq),
            convert_str_to(temp, float), convert_str_to(hum, float),
            convert_str_to(lux, float), convert_str_to(soil, int), int(age)
        )
    except ValueError:
        return "Sensor value invalid"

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