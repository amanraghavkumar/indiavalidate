from indiavalidate import is_valid_mobile, clean_mobile


# ---- valid cases ----

def test_valid_mobile():
    assert is_valid_mobile("9876543210") is True


def test_mobile_starting_with_each_allowed_digit():
    assert is_valid_mobile("6123456789") is True
    assert is_valid_mobile("7123456789") is True
    assert is_valid_mobile("8123456789") is True
    assert is_valid_mobile("9123456789") is True


def test_mobile_with_plus_91_prefix():
    assert is_valid_mobile("+919876543210") is True


def test_mobile_with_91_prefix():
    assert is_valid_mobile("919876543210") is True


def test_mobile_with_zero_prefix():
    assert is_valid_mobile("09876543210") is True


def test_mobile_with_spaces():
    assert is_valid_mobile("+91 98765 43210") is True


def test_mobile_with_hyphens():
    assert is_valid_mobile("98765-43210") is True


def test_mobile_with_spaces_and_hyphens():
    assert is_valid_mobile("+91 98765-43210") is True


# ---- clean_mobile ----

def test_clean_mobile_returns_plain_number():
    assert clean_mobile("+91 98765 43210") == "9876543210"


def test_clean_mobile_removes_91_prefix():
    assert clean_mobile("919876543210") == "9876543210"


def test_clean_mobile_removes_zero_prefix():
    assert clean_mobile("09876543210") == "9876543210"


def test_clean_mobile_keeps_number_that_starts_with_91():
    # 10 digits starting with 91 must not lose the 91
    assert clean_mobile("9123456789") == "9123456789"


# ---- invalid cases ----

def test_mobile_starting_with_5():
    assert is_valid_mobile("5876543210") is False


def test_mobile_starting_with_0_but_10_digits():
    # 10 digits, so the 0 is part of the number and not a prefix
    assert is_valid_mobile("0987654321") is False


def test_too_short_mobile():
    assert is_valid_mobile("987654321") is False


def test_too_long_mobile():
    assert is_valid_mobile("98765432101") is False


def test_mobile_with_letters():
    assert is_valid_mobile("98765abcde") is False


def test_wrong_prefix_length():
    # 91 plus 9 digits is not a full number
    assert is_valid_mobile("91987654321") is False


def test_international_number():
    assert is_valid_mobile("+14155552671") is False


# ---- edge cases ----

def test_empty_string():
    assert is_valid_mobile("") is False


def test_only_spaces():
    assert is_valid_mobile("   ") is False


def test_none_value():
    assert is_valid_mobile(None) is False


def test_number_instead_of_string():
    assert is_valid_mobile(9876543210) is False


def test_clean_mobile_on_invalid_input():
    assert clean_mobile("12345") is None
    assert clean_mobile(None) is None
