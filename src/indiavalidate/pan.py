import re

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


def clean_pan(value):
    # remove extra spaces from both ends and make it uppercase
    if not isinstance(value, str):
        return None
    return value.strip().upper()


def is_valid_pan(value):
    pan = clean_pan(value)
    if pan is None:
        return False
    # ^ and $ in the pattern make sure the whole string matches
    return PAN_PATTERN.match(pan) is not None


def get_pan_type(value):
    if not is_valid_pan(value):
        return None
    pan = clean_pan(value)
    # 4th letter is index 3
    return PAN_TYPES.get(pan[3])
