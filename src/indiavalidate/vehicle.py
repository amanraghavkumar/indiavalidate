import re

from ._utils import clean_text
from .result import ValidationResult

# standard: 2 letter state, 1 or 2 digit RTO, 1 to 3 letter series, 1 to 4 digit number
STANDARD_PATTERN = re.compile(r"^[A-Z]{2}[- ]?[0-9]{1,2}[- ]?[A-Z]{1,3}[- ]?[0-9]{1,4}$")

# BH series: 2 digit year, BH, 4 digit number, 1 or 2 letters
BH_PATTERN = re.compile(r"^[0-9]{2}[- ]?BH[- ]?[0-9]{4}[- ]?[A-Z]{1,2}$")


def check_vehicle(value):
    if not isinstance(value, str):
        return ValidationResult(False, "must be a string")
    vehicle = clean_text(value)
    if vehicle == "":
        return ValidationResult(False, "value is empty")
    if STANDARD_PATTERN.match(vehicle) is not None:
        # first 2 letters are the state code
        return ValidationResult(True, None, {"state_code": vehicle[0:2], "bh_series": False})
    if BH_PATTERN.match(vehicle) is not None:
        # BH series has no state code
        return ValidationResult(True, None, {"state_code": None, "bh_series": True})
    return ValidationResult(False, "must be like UP15AB1234 or 22BH1234AA")


def is_valid_vehicle(value):
    return check_vehicle(value).valid


def is_bh_series(value):
    result = check_vehicle(value)
    if not result.valid:
        return False
    return result.extra.get("bh_series")


def get_vehicle_state_code(value):
    result = check_vehicle(value)
    if not result.valid:
        return None
    return result.extra.get("state_code")
