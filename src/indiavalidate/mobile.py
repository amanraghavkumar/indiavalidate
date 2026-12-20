import re

from .result import ValidationResult

# mobile number: 10 digits, first digit must be 6, 7, 8 or 9
MOBILE_PATTERN = re.compile(r"^[6-9][0-9]{9}$")


def check_mobile(value):
    if not isinstance(value, str):
        return ValidationResult(False, "must be a string")

    # remove spaces and hyphens from the number
    number = value.strip().replace(" ", "").replace("-", "")
    if number == "":
        return ValidationResult(False, "value is empty")

    # remove the prefix only when the total length is right
    # +91 gives 13 chars, 91 gives 12 chars, 0 gives 11 chars
    if number.startswith("+91") and len(number) == 13:
        number = number[3:]
    elif number.startswith("91") and len(number) == 12:
        number = number[2:]
    elif number.startswith("0") and len(number) == 11:
        number = number[1:]

    if not number.isdigit():
        return ValidationResult(False, "must be digits only")
    if len(number) != 10:
        return ValidationResult(False, "must be 10 digits")
    if MOBILE_PATTERN.match(number) is None:
        return ValidationResult(False, "first digit must be 6, 7, 8 or 9")
    return ValidationResult(True, None, {"number": number})


def is_valid_mobile(value):
    return check_mobile(value).valid


def clean_mobile(value):
    result = check_mobile(value)
    if not result.valid:
        return None
    return result.extra.get("number")
