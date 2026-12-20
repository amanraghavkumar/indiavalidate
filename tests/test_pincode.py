from indiavalidate import is_valid_pincode, clean_pincode, get_pincode_zone


# ---- valid cases ----

def test_valid_pincode():
    assert is_valid_pincode("110001") is True


def test_pincode_with_space_after_three_digits():
    assert is_valid_pincode("110 001") is True


def test_pincode_with_extra_spaces():
    assert is_valid_pincode("  110001  ") is True


def test_pincode_starting_with_each_digit():
    assert is_valid_pincode("110001") is True
    assert is_valid_pincode("248001") is True
    assert is_valid_pincode("380001") is True
    assert is_valid_pincode("400001") is True
    assert is_valid_pincode("500001") is True
    assert is_valid_pincode("600001") is True
    assert is_valid_pincode("700001") is True
    assert is_valid_pincode("800001") is True
    assert is_valid_pincode("900001") is True


# ---- clean_pincode ----

def test_clean_pincode_removes_space():
    assert clean_pincode("110 001") == "110001"


def test_clean_pincode_plain():
    assert clean_pincode("110001") == "110001"


def test_clean_pincode_invalid():
    assert clean_pincode("11001") is None


# ---- invalid cases ----

def test_pincode_starting_with_zero():
    assert is_valid_pincode("010001") is False


def test_pincode_with_five_digits():
    assert is_valid_pincode("11001") is False


def test_pincode_with_seven_digits():
    assert is_valid_pincode("1100012") is False


def test_pincode_with_letters():
    assert is_valid_pincode("11000A") is False


def test_pincode_with_space_in_wrong_place():
    # space is only allowed after the first 3 digits
    assert is_valid_pincode("1100 01") is False


def test_pincode_with_two_spaces():
    assert is_valid_pincode("11 00 01") is False


def test_pincode_with_hyphen():
    # hyphen is not allowed
    assert is_valid_pincode("110-001") is False


def test_pincode_with_special_character():
    assert is_valid_pincode("110#01") is False


# ---- edge cases ----

def test_empty_string():
    assert is_valid_pincode("") is False


def test_only_spaces():
    assert is_valid_pincode("   ") is False


def test_none_value():
    assert is_valid_pincode(None) is False


def test_int_input():
    # int is not a string, so it is not accepted
    assert is_valid_pincode(110001) is False


def test_clean_pincode_none():
    assert clean_pincode(None) is None


def test_clean_pincode_int():
    assert clean_pincode(110001) is None


# ---- get_pincode_zone ----

def test_zone_delhi():
    assert get_pincode_zone("110001").startswith("Delhi")


def test_zone_uttarakhand():
    assert get_pincode_zone("248001") == "Uttar Pradesh, Uttarakhand"


def test_zone_with_space():
    assert get_pincode_zone("110 001").startswith("Delhi")


def test_zone_invalid_pincode():
    assert get_pincode_zone("010001") is None


def test_zone_none():
    assert get_pincode_zone(None) is None
