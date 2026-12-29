from line_parser import check_reading_reqs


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