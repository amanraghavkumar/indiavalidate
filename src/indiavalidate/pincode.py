import re

from .result import ValidationResult

# pincode: 6 digits, first digit cannot be 0
PINCODE_PATTERN = re.compile(r"^[1-9][0-9]{5}$")

# first digit of pincode tells the postal zone
PINCODE_ZONES = {
    "1": "Delhi, Haryana, Punjab, Himachal, J&K, Chandigarh",
    "2": "Uttar Pradesh, Uttarakhand",
    "3": "Rajasthan, Gujarat",
    "4": "Maharashtra, Goa, Madhya Pradesh, Chhattisgarh",
    "5": "Andhra Pradesh, Telangana, Karnataka",
    "6": "Tamil Nadu, Kerala",
    "7": "West Bengal, Odisha, North East",
    "8": "Bihar, Jharkhand",
    "9": "Army Postal Service",
}


def check_pincode(value):
    if not isinstance(value, str):
        return ValidationResult(False, "must be a string")

    pincode = value.strip()
    if pincode == "":
        return ValidationResult(False, "value is empty")

    # people often type a space after the first 3 digits, like 110 001
    # only that one space is allowed, no other separators
    if len(pincode) == 7 and pincode[3] == " ":
        pincode = pincode.replace(" ", "")

    if not pincode.isdigit():
        return ValidationResult(False, "must be digits only")
    if len(pincode) != 6:
        return ValidationResult(False, "must be 6 digits")
    if PINCODE_PATTERN.match(pincode) is None:
        return ValidationResult(False, "first digit cannot be 0")
    return ValidationResult(True, None, {"pincode": pincode, "zone": PINCODE_ZONES[pincode[0]]})


def is_valid_pincode(value):
    return check_pincode(value).valid


def clean_pincode(value):
    result = check_pincode(value)
    if not result.valid:
        return None
    return result.extra.get("pincode")


def get_pincode_zone(value):
    result = check_pincode(value)
    if not result.valid:
        return None
    return result.extra.get("zone")
