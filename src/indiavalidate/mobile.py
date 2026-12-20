import re

# mobile number: 10 digits, first digit must be 6, 7, 8 or 9
MOBILE_PATTERN = re.compile(r"^[6-9][0-9]{9}$")


def clean_mobile(value):
    if not isinstance(value, str):
        return None

    # remove spaces and hyphens from the number
    number = value.strip().replace(" ", "").replace("-", "")

    # remove the prefix only when the total length is right
    # +91 gives 13 chars, 91 gives 12 chars, 0 gives 11 chars
    if number.startswith("+91") and len(number) == 13:
        number = number[3:]
    elif number.startswith("91") and len(number) == 12:
        number = number[2:]
    elif number.startswith("0") and len(number) == 11:
        number = number[1:]

    # after removing the prefix, it must be a proper 10 digit number
    if MOBILE_PATTERN.match(number) is None:
        return None
    return number


def is_valid_mobile(value):
    return clean_mobile(value) is not None
