from indiavalidate import is_valid_vehicle, is_bh_series, get_vehicle_state_code


# ---- valid standard numbers ----

def test_valid_vehicle():
    assert is_valid_vehicle("UP15AB1234") is True


def test_vehicle_with_one_digit_rto():
    assert is_valid_vehicle("DL1CAB1234") is True


def test_vehicle_with_spaces():
    assert is_valid_vehicle("UP 15 AB 1234") is True


def test_vehicle_with_hyphens():
    assert is_valid_vehicle("UP-15-AB-1234") is True


def test_vehicle_without_series_letters():
    # a real plate needs a series like UP 15 AB 1234, so this is rejected
    assert is_valid_vehicle("UP151234") is False


def test_vehicle_with_three_letter_series():
    assert is_valid_vehicle("MH12ABC1234") is True


def test_vehicle_with_one_digit_number():
    assert is_valid_vehicle("MH12AB1") is True


def test_vehicle_lowercase():
    assert is_valid_vehicle("up15ab1234") is True


# ---- BH series ----

def test_valid_bh_series():
    assert is_valid_vehicle("22BH1234AA") is True


def test_bh_series_with_space():
    assert is_valid_vehicle("22 BH 1234 AA") is True


def test_bh_series_with_one_letter():
    assert is_valid_vehicle("22BH1234A") is True


def test_is_bh_series_true():
    assert is_bh_series("22BH1234AA") is True


def test_is_bh_series_false_for_standard():
    assert is_bh_series("UP15AB1234") is False


def test_bh_series_has_no_state_code():
    assert get_vehicle_state_code("22BH1234AA") is None


# ---- state code ----

def test_state_code_up():
    assert get_vehicle_state_code("UP15AB1234") == "UP"


def test_state_code_with_spaces():
    assert get_vehicle_state_code("up 15 ab 1234") == "UP"


def test_state_code_of_invalid():
    assert get_vehicle_state_code("1234") is None


# ---- invalid cases ----

def test_vehicle_with_one_letter_state():
    assert is_valid_vehicle("U15AB1234") is False


def test_vehicle_with_three_digit_rto():
    assert is_valid_vehicle("UP155AB1234") is False


def test_vehicle_with_four_letter_series():
    assert is_valid_vehicle("UP15ABCD1234") is False


def test_vehicle_with_five_digit_number():
    assert is_valid_vehicle("UP15AB12345") is False


def test_vehicle_with_digit_in_state():
    assert is_valid_vehicle("U115AB1234") is False


def test_vehicle_with_letter_in_rto():
    assert is_valid_vehicle("UPABAB1234") is False


def test_vehicle_with_only_letters():
    assert is_valid_vehicle("UPAB") is False


def test_vehicle_with_odd_separator():
    assert is_valid_vehicle("UP_15_AB_1234") is False


def test_vehicle_with_many_spaces():
    assert is_valid_vehicle("UP  15  AB  1234") is False


def test_bh_series_with_three_letters():
    assert is_valid_vehicle("22BH1234AAA") is False


def test_bh_series_with_three_digit_year():
    assert is_valid_vehicle("221BH1234AA") is False


# ---- edge cases ----

def test_empty_string():
    assert is_valid_vehicle("") is False


def test_none_value():
    assert is_valid_vehicle(None) is False


def test_int_input():
    assert is_valid_vehicle(1234) is False


def test_is_bh_series_none():
    assert is_bh_series(None) is False
