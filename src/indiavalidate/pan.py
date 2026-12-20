import re

from ._utils import clean_text
from .result import ValidationResult

# PAN format: 5 letters, 4 digits, 1 letter
PAN_PATTERN = re.compile(r"^[A-Z]{5}[0-9]{4}[A-Z]$")

# 4th letter of PAN tells who holds it
PAN_TYPES = {
    "P": "Individual",
    "C": "Company",
    "H": "HUF",
    "F": "Firm",
    "A": "AOP",
    "T": "Trust",
    "B": "BOI",
    "L": "Local Authority",
    "J": "Artificial Juridical Person",
    "G": "Government",
}


def check_pan(value):
    if not isinstance(value, str):
        return ValidationResult(False, "must be a string")
    pan = clean_text(value)
    if pan == "":
        return ValidationResult(False, "value is empty")
    if len(pan) != 10:
        return ValidationResult(False, "must be 10 characters")
    if PAN_PATTERN.match(pan) is None:
        return ValidationResult(False, "must be 5 letters, 4 digits and 1 letter")
    holder_type = PAN_TYPES.get(pan[3])
    if holder_type is None:
        return ValidationResult(False, "4th character is not a valid holder type")
    return ValidationResult(True, None, {"holder_type": holder_type})


def is_valid_pan(value):
    # all the rules live in check_pan, this only returns the bool part
    return check_pan(value).valid


def get_pan_type(value):
    result = check_pan(value)
    if not result.valid:
        return None
    return result.extra.get("holder_type")
