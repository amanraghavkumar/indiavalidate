from indiavalidate import is_valid_ifsc, get_bank_code


# ---- valid cases ----

def test_valid_ifsc():
    assert is_valid_ifsc("SBIN0001234") is True


def test_valid_ifsc_with_letters_in_branch():
    assert is_valid_ifsc("HDFC0ABCD12") is True


def test_lowercase_ifsc_is_valid():
    assert is_valid_ifsc("sbin0001234") is True


def test_ifsc_with_extra_spaces():
    assert is_valid_ifsc("  SBIN0001234  ") is True


# ---- invalid cases ----

def test_fifth_character_is_not_zero():
    # 5th character must be 0, here it is 1
    assert is_valid_ifsc("SBIN1001234") is False


def test_fifth_character_is_a_letter():
    assert is_valid_ifsc("SBINA001234") is False


def test_too_short_ifsc():
    assert is_valid_ifsc("SBIN000123") is False


def test_too_long_ifsc():
    assert is_valid_ifsc("SBIN00012345") is False


def test_digit_in_bank_code():
    assert is_valid_ifsc("SB1N0001234") is False


def test_special_character_in_ifsc():
    assert is_valid_ifsc("SBIN000@234") is False


# ---- edge cases ----

def test_empty_string():
    assert is_valid_ifsc("") is False


def test_none_value():
    assert is_valid_ifsc(None) is False


def test_number_instead_of_string():
    assert is_valid_ifsc(1234567890) is False


# ---- get_bank_code ----

def test_bank_code():
    assert get_bank_code("SBIN0001234") == "SBIN"


def test_bank_code_with_lowercase_and_spaces():
    assert get_bank_code("  hdfc0abcd12  ") == "HDFC"


def test_bank_code_invalid_ifsc():
    assert get_bank_code("SBIN1001234") is None


def test_bank_code_none():
    assert get_bank_code(None) is None
