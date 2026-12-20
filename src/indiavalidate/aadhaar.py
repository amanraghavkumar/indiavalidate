import re

from ._verhoeff import verhoeff_check
from .result import ValidationResult

# aadhaar: 12 digits, first digit cannot be 0 or 1
AADHAAR_PATTERN = re.compile(r"^[2-9][0-9]{11}$")


def _read_aadhaar(value):
    # returns the plain 12 digits and the error reason
    # reason is None when the format is fine
    if not isinstance(value, str):
        return None, "must be a string"

    text = value.strip()
    if text == "":
        return None, "value is empty"

    # people write it as 4 digits, space or hyphen, 4 digits, same, 4 digits
    # so length must be 14 and both separators must be the same
    if " " in text or "-" in text:
        if len(text) != 14 or text[4] != text[9] or text[4] not in (" ", "-"):
            return None, "separators must be one space or hyphen after every 4 digits"
        text = text[0:4] + text[5:9] + text[10:14]

    if not text.isdigit():
        return None, "must be digits only"
    if len(text) != 12:
        return None, "must be 12 digits"
    if AADHAAR_PATTERN.match(text) is None:
        return None, "first digit cannot be 0 or 1"
    return text, None


def clean_aadhaar(value):
    # cleaning and format only, checksum is checked in check_aadhaar
    digits, reason = _read_aadhaar(value)
    return digits


def check_aadhaar(value):
    digits, reason = _read_aadhaar(value)
    if reason is not None:
        return ValidationResult(False, reason)
    # last digit must be the verhoeff check digit
    if not verhoeff_check(digits):
        return ValidationResult(False, "checksum does not match")
    return ValidationResult(True, None, {
        "aadhaar": digits,
        "masked": "XXXX XXXX " + digits[-4:],
    })


def is_valid_aadhaar(value):
    return check_aadhaar(value).valid


def mask_aadhaar(value):
    result = check_aadhaar(value)
    if not result.valid:
        return None
    return result.extra.get("masked")
