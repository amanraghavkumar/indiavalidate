import re

from ._utils import clean_text
from .result import ValidationResult

# IFSC format: 4 letters (bank), one 0, 6 letters or digits (branch)
IFSC_PATTERN = re.compile(r"^[A-Z]{4}0[A-Z0-9]{6}$")


def check_ifsc(value):
    if not isinstance(value, str):
        return ValidationResult(False, "must be a string")
    ifsc = clean_text(value)
    if ifsc == "":
        return ValidationResult(False, "value is empty")
    if len(ifsc) != 11:
        return ValidationResult(False, "must be 11 characters")
    if ifsc[4] != "0":
        return ValidationResult(False, "5th character must be 0")
    if IFSC_PATTERN.match(ifsc) is None:
        return ValidationResult(False, "must be 4 letters, 0 and 6 letters or digits")
    return ValidationResult(True, None, {"bank_code": ifsc[0:4]})


def is_valid_ifsc(value):
    return check_ifsc(value).valid


def get_bank_code(value):
    result = check_ifsc(value)
    if not result.valid:
        return None
    return result.extra.get("bank_code")
