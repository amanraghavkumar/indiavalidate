from indiavalidate import is_valid_gstin, get_gstin_state, get_gstin_pan
from indiavalidate.gstin import gstin_checksum_char


# build gstins in the test, we do not copy numbers from memory
def make_gstin(state, pan, entity="1", extra="Z"):
    first_14 = state + pan + entity + extra
    return first_14 + gstin_checksum_char(first_14)


VALID = make_gstin("27", "ABCPE1234F")
VALID_2 = make_gstin("07", "ABCFE9876K")


# ---- checksum helper ----

def test_checksum_char_known_example():
    assert gstin_checksum_char("27AAPFU0939F1Z") == "V"


def test_checksum_char_known_example_two():
    assert gstin_checksum_char("07AEFPA4963B1Z") == "Y"


def test_checksum_char_is_one_character():
    assert len(gstin_checksum_char("27ABCPE1234F1Z")) == 1


# ---- valid cases ----

def test_valid_gstin():
    assert is_valid_gstin(VALID) is True


def test_another_valid_gstin():
    assert is_valid_gstin(VALID_2) is True


def test_gstin_in_lowercase():
    assert is_valid_gstin(VALID.lower()) is True


def test_gstin_with_spaces():
    assert is_valid_gstin("  " + VALID + "  ") is True


def test_gstin_with_entity_letter():
    assert is_valid_gstin(make_gstin("27", "ABCPE1234F", "A")) is True


# ---- state code ----

def test_state_code_maharashtra():
    assert get_gstin_state(VALID) == "Maharashtra"


def test_state_code_delhi():
    assert get_gstin_state(VALID_2) == "Delhi"


def test_unknown_state_code():
    assert is_valid_gstin(make_gstin("41", "ABCPE1234F")) is False


def test_state_code_not_in_list():
    assert is_valid_gstin(make_gstin("00", "ABCPE1234F")) is False


# ---- pan part ----

def test_bad_pan_part():
    # PAN part has a digit where a letter should be
    bad = make_gstin("27", "ABC1E1234F")
    assert is_valid_gstin(bad) is False


def test_get_pan_part():
    assert get_gstin_pan(VALID) == "ABCPE1234F"


def test_get_pan_part_with_lowercase_input():
    assert get_gstin_pan(VALID.lower()) == "ABCPE1234F"


# ---- 14th character and entity number ----

def test_fourteenth_character_not_z():
    bad = make_gstin("27", "ABCPE1234F", "1", "A")
    assert is_valid_gstin(bad) is False


def test_entity_number_zero():
    # entity number cannot be 0
    bad = make_gstin("27", "ABCPE1234F", "0")
    assert is_valid_gstin(bad) is False


# ---- checksum ----

def test_wrong_checksum():
    # change the last character, checksum no longer matches
    wrong = VALID[:14] + ("A" if VALID[14] != "A" else "B")
    assert is_valid_gstin(wrong) is False


def test_swapped_digits_are_caught():
    # swap two digits inside the pan part but keep the old check character
    # so the checksum no longer matches
    wrong = VALID[:8] + VALID[9] + VALID[8] + VALID[10:]
    assert is_valid_gstin(wrong) is False


# ---- wrong lengths and types ----

def test_too_short_gstin():
    assert is_valid_gstin(VALID[:14]) is False


def test_too_long_gstin():
    assert is_valid_gstin(VALID + "Z") is False


def test_empty_string():
    assert is_valid_gstin("") is False


def test_none_value():
    assert is_valid_gstin(None) is False


def test_int_input():
    assert is_valid_gstin(27) is False


# ---- getters on invalid input ----

def test_state_of_invalid_gstin():
    assert get_gstin_state("27ABCPE1234F1Z") is None


def test_pan_of_invalid_gstin():
    assert get_gstin_pan(None) is None
