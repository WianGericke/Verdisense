from line_parser import check_reading_reqs, parse_line, Reading


def test_empty_dht11_values_become_none():
    line = "plant-1,48213,57,,,320,2140,0\n"

    result = parse_line(line)

    assert isinstance(result, Reading)
    assert result.temp_c is None
    assert result.hum_pct is None
    assert result.l_lux == 320.0
    assert result.soil_raw == 2140


def test_non_numeric_temperature_is_rejected():
    line = "plant-1,48213,57,abc,43,320,2140,0\n"

    result = parse_line(line)

    assert result == "Sensor value invalid"


def test_out_of_range_temperature_is_blanked():
    result = parse_line("plant-1,48213,57,400,43,320,2140,0\n")

    assert isinstance(result, Reading)
    assert result.temp_c is None
    assert result.hum_pct == 43.0
    assert result.rejected == ["temp_c"]


def test_good_line_is_accepted():
    line = "plant-1,48213,57,21.0,43,320,2140,0\n"

    result = check_reading_reqs(line)

    assert result is None


def test_missing_newline_is_rejected():
    line = "plant-1,48213,57,21.0,43,320,2140,0"

    result = check_reading_reqs(line)

    assert result == "incomplete reading"


def test_too_few_fields():
    line = "plant-1,48213,57,21.0,320,2140,0\n"

    result = check_reading_reqs(line)

    assert result == "wrong number of fields"