from indiavalidate.result import ValidationResult
from indiavalidate import (
    check_pan,
    check_ifsc,
    check_mobile,
    check_pincode,
    check_aadhaar,
    check_gstin,
    check_vehicle,
)
from indiavalidate._verhoeff import verhoeff_generate


def make_aadhaar(base):
    return base + verhoeff_generate(base)


BASE = "23456789012"
VALID_AADHAAR = make_aadhaar(BASE)


# ---- the result object itself ----

def test_result_defaults():
    result = ValidationResult(True)
    assert result.valid is True
    assert result.reason is None
    assert result.extra == {}


def test_result_extra_is_not_shared():
    # each result gets its own dict
    first = ValidationResult(True)
    second = ValidationResult(True)
    first.extra["a"] = 1
    assert second.extra == {}


# ---- pan ----

def test_check_pan_valid():
    result = check_pan("ABCPE1234F")
    assert result.valid is True
    assert result.reason is None
    assert result.extra["holder_type"] == "Individual"


def test_check_pan_wrong_length():
    result = check_pan("ABCPE123")
    assert result.valid is False
    assert result.reason == "must be 10 characters"


def test_check_pan_bad_holder_type():
    result = check_pan("ABCXE1234F")
    assert result.valid is False
    assert result.reason == "4th character is not a valid holder type"


def test_check_pan_not_string():
    result = check_pan(None)
    assert result.valid is False
    assert result.reason == "must be a string"


def test_check_pan_int():
    assert check_pan(1234567890).reason == "must be a string"


# ---- ifsc ----

def test_check_ifsc_valid():
    result = check_ifsc("SBIN0001234")
    assert result.valid is True
    assert result.extra["bank_code"] == "SBIN"


def test_check_ifsc_fifth_char():
    assert check_ifsc("SBIN1001234").reason == "5th character must be 0"


def test_check_ifsc_wrong_length():
    assert check_ifsc("SBIN000123").reason == "must be 11 characters"


def test_check_ifsc_not_string():
    assert check_ifsc(None).reason == "must be a string"


def test_check_ifsc_int():
    assert check_ifsc(1234).valid is False


# ---- mobile ----

def test_check_mobile_valid():
    result = check_mobile("+91 98765 43210")
    assert result.valid is True
    assert result.extra["number"] == "9876543210"


def test_check_mobile_letters():
    assert check_mobile("98765abcde").reason == "must be digits only"


def test_check_mobile_wrong_length():
    assert check_mobile("987654321").reason == "must be 10 digits"


def test_check_mobile_first_digit():
    assert check_mobile("5876543210").reason == "first digit must be 6, 7, 8 or 9"


def test_check_mobile_not_string():
    assert check_mobile(None).reason == "must be a string"


def test_check_mobile_int():
    assert check_mobile(9876543210).valid is False


# ---- pincode ----

def test_check_pincode_valid():
    result = check_pincode("110 001")
    assert result.valid is True
    assert result.extra["pincode"] == "110001"
    assert result.extra["zone"].startswith("Delhi")


def test_check_pincode_starts_with_zero():
    assert check_pincode("010001").reason == "first digit cannot be 0"


def test_check_pincode_wrong_length():
    assert check_pincode("11001").reason == "must be 6 digits"


def test_check_pincode_not_string():
    assert check_pincode(None).reason == "must be a string"


def test_check_pincode_int():
    assert check_pincode(110001).valid is False


# ---- aadhaar ----

def test_check_aadhaar_valid():
    result = check_aadhaar(VALID_AADHAAR)
    assert result.valid is True
    assert result.extra["masked"] == "XXXX XXXX " + VALID_AADHAAR[-4:]


def test_check_aadhaar_bad_checksum():
    wrong = VALID_AADHAAR[:11] + str((int(VALID_AADHAAR[11]) + 1) % 10)
    assert check_aadhaar(wrong).reason == "checksum does not match"


def test_check_aadhaar_bad_grouping():
    result = check_aadhaar("2345 67890 123")
    assert result.valid is False
    assert result.reason == "separators must be one space or hyphen after every 4 digits"


def test_check_aadhaar_starts_with_one():
    assert check_aadhaar("1" + VALID_AADHAAR[1:]).reason == "first digit cannot be 0 or 1"


def test_check_aadhaar_not_string():
    assert check_aadhaar(None).reason == "must be a string"


def test_check_aadhaar_int():
    assert check_aadhaar(234567890123).valid is False


# ---- gstin ----

def test_check_gstin_valid():
    result = check_gstin("27AAPFU0939F1ZV")
    assert result.valid is True
    assert result.extra["state"] == "Maharashtra"
    assert result.extra["pan"] == "AAPFU0939F"


def test_check_gstin_bad_state():
    assert check_gstin("41AAPFU0939F1ZV").reason == "state code is not valid"


def test_check_gstin_bad_pan():
    # X in the 4th place of the PAN is not a valid holder type
    # the gstin format itself is fine, so the pan check is what catches it
    assert check_gstin("27ABCXE1234F1ZV").reason == "PAN part is not valid"


def test_check_gstin_bad_checksum():
    assert check_gstin("27AAPFU0939F1ZX").reason == "checksum does not match"


def test_check_gstin_wrong_length():
    assert check_gstin("27AAPFU0939F1Z").reason == "must be 15 characters"


def test_check_gstin_not_string():
    assert check_gstin(None).reason == "must be a string"


def test_check_gstin_int():
    assert check_gstin(27).valid is False


# ---- vehicle ----

def test_check_vehicle_valid_standard():
    result = check_vehicle("UP 15 AB 1234")
    assert result.valid is True
    assert result.extra["state_code"] == "UP"
    assert result.extra["bh_series"] is False


def test_check_vehicle_valid_bh():
    result = check_vehicle("22BH1234AA")
    assert result.valid is True
    assert result.extra["state_code"] is None
    assert result.extra["bh_series"] is True


def test_check_vehicle_bad_format():
    result = check_vehicle("UP15ABCD1234")
    assert result.valid is False
    assert result.reason == "must be like UP15AB1234 or 22BH1234AA"


def test_check_vehicle_not_string():
    assert check_vehicle(None).reason == "must be a string"


def test_check_vehicle_int():
    assert check_vehicle(1234).valid is False
