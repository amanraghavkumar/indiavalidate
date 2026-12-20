from indiavalidate import is_valid_aadhaar, clean_aadhaar, mask_aadhaar
from indiavalidate._verhoeff import verhoeff_check, verhoeff_generate


# build valid aadhaar numbers from an 11 digit base, so we never use real numbers
BASE_1 = "23456789012"
VALID_1 = BASE_1 + verhoeff_generate(BASE_1)

BASE_2 = "98765432109"
VALID_2 = BASE_2 + verhoeff_generate(BASE_2)


# ---- valid cases ----

def test_valid_aadhaar():
    assert is_valid_aadhaar(VALID_1) is True


def test_another_valid_aadhaar():
    assert is_valid_aadhaar(VALID_2) is True


def test_aadhaar_with_spaces():
    text = VALID_1[0:4] + " " + VALID_1[4:8] + " " + VALID_1[8:12]
    assert is_valid_aadhaar(text) is True


def test_aadhaar_with_hyphens():
    text = VALID_1[0:4] + "-" + VALID_1[4:8] + "-" + VALID_1[8:12]
    assert is_valid_aadhaar(text) is True


def test_aadhaar_with_leading_and_trailing_spaces():
    assert is_valid_aadhaar("  " + VALID_1 + "  ") is True


# ---- clean_aadhaar (format only, no checksum) ----

def test_clean_aadhaar_plain():
    assert clean_aadhaar(VALID_1) == VALID_1


def test_clean_aadhaar_removes_spaces():
    text = VALID_1[0:4] + " " + VALID_1[4:8] + " " + VALID_1[8:12]
    assert clean_aadhaar(text) == VALID_1


def test_clean_aadhaar_removes_hyphens():
    text = VALID_1[0:4] + "-" + VALID_1[4:8] + "-" + VALID_1[8:12]
    assert clean_aadhaar(text) == VALID_1


def test_clean_aadhaar_does_not_check_checksum():
    # format is fine, so cleaning returns the number even if checksum is wrong
    assert clean_aadhaar("234567890123") == "234567890123"


def test_clean_aadhaar_invalid_format():
    assert clean_aadhaar("23456789012") is None


# ---- checksum cases ----

def test_format_ok_but_checksum_wrong():
    # same digits as a valid number, last digit changed
    wrong = VALID_1[:11] + str((int(VALID_1[11]) + 1) % 10)
    assert is_valid_aadhaar(wrong) is False


def test_one_digit_changed_is_caught():
    # change the 6th digit, keep the same check digit
    wrong_digit = str((int(VALID_1[5]) + 1) % 10)
    wrong = VALID_1[:5] + wrong_digit + VALID_1[6:]
    assert is_valid_aadhaar(wrong) is False


def test_swapping_adjacent_digits_is_caught():
    # swap the 3rd and 4th digits, the check digit stays in place
    wrong = VALID_1[:2] + VALID_1[3] + VALID_1[2] + VALID_1[4:]
    assert is_valid_aadhaar(wrong) is False


def test_hand_made_number_from_step_4():
    assert is_valid_aadhaar("234567890123") is False


# ---- invalid format cases ----

def test_aadhaar_starting_with_zero():
    assert is_valid_aadhaar("0" + VALID_1[1:]) is False


def test_aadhaar_starting_with_one():
    assert is_valid_aadhaar("1" + VALID_1[1:]) is False


def test_aadhaar_with_11_digits():
    assert is_valid_aadhaar("23456789012") is False


def test_aadhaar_with_13_digits():
    assert is_valid_aadhaar("2345678901234") is False


def test_aadhaar_with_letters():
    assert is_valid_aadhaar("23456789012A") is False


def test_aadhaar_with_mixed_separators():
    assert is_valid_aadhaar("2345 6789-0123") is False


def test_aadhaar_with_odd_grouping():
    assert is_valid_aadhaar("23 456789 0123") is False


def test_aadhaar_with_separator_in_wrong_place():
    assert is_valid_aadhaar("2345678901 23") is False


def test_empty_string():
    assert is_valid_aadhaar("") is False


def test_only_spaces():
    assert is_valid_aadhaar("   ") is False


def test_none_value():
    assert is_valid_aadhaar(None) is False


def test_int_input():
    assert is_valid_aadhaar(234567890123) is False


# ---- mask_aadhaar ----

def test_mask_aadhaar():
    assert mask_aadhaar(VALID_1) == "XXXX XXXX " + VALID_1[-4:]


def test_mask_aadhaar_with_spaces():
    text = VALID_1[0:4] + " " + VALID_1[4:8] + " " + VALID_1[8:12]
    assert mask_aadhaar(text) == "XXXX XXXX " + VALID_1[-4:]


def test_mask_aadhaar_invalid_checksum():
    assert mask_aadhaar("234567890123") is None


def test_mask_aadhaar_none():
    assert mask_aadhaar(None) is None
