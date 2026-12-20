from indiavalidate import is_valid_pan, get_pan_type


# ---- valid cases ----

def test_valid_pan():
    assert is_valid_pan("ABCPE1234F") is True


def test_other_valid_pans():
    assert is_valid_pan("ABCCE1234F") is True  # company
    assert is_valid_pan("ABCFE1234F") is True  # firm


def test_lowercase_pan_is_valid():
    assert is_valid_pan("abcpe1234f") is True


def test_pan_with_extra_spaces():
    assert is_valid_pan("  ABCPE1234F  ") is True


# ---- invalid cases ----

def test_too_short_pan():
    assert is_valid_pan("ABCPE1234") is False


def test_too_long_pan():
    assert is_valid_pan("ABCPE12345F") is False


def test_wrong_digit_count():
    assert is_valid_pan("ABCP1234FG") is False


def test_letter_in_digit_place():
    assert is_valid_pan("ABCPE12X4F") is False


def test_pan_with_special_character():
    assert is_valid_pan("ABCPE123@F") is False


# ---- edge cases ----

def test_empty_string():
    assert is_valid_pan("") is False


def test_none_value():
    assert is_valid_pan(None) is False


def test_number_instead_of_string():
    assert is_valid_pan(1234567890) is False


def test_list_instead_of_string():
    assert is_valid_pan(["ABCPE1234F"]) is False


# ---- get_pan_type ----

def test_pan_type_individual():
    assert get_pan_type("ABCPE1234F") == "Individual"


def test_pan_type_company():
    assert get_pan_type("ABCCE1234F") == "Company"


def test_pan_type_firm():
    assert get_pan_type("ABCFE1234F") == "Firm"


def test_pan_type_works_with_lowercase_and_spaces():
    assert get_pan_type("  abcte1234f  ") == "Trust"


def test_pan_type_invalid_pan():
    assert get_pan_type("ABC123") is None


def test_pan_type_none():
    assert get_pan_type(None) is None
