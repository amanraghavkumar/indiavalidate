import re

from .utils import clean_value

# IFSC format: 4 letters (bank), one 0, 6 letters or digits (branch)
IFSC_PATTERN = re.compile(r"^[A-Z]{4}0[A-Z0-9]{6}$")


def is_valid_ifsc(value):
    ifsc = clean_value(value)
    if ifsc is None:
        return False
    # ^ and $ make sure the whole string matches
    return IFSC_PATTERN.match(ifsc) is not None


def get_bank_code(value):
    if not is_valid_ifsc(value):
        return None
    ifsc = clean_value(value)
    # first 4 letters are the bank code
    return ifsc[:4]
