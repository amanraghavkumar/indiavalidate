import re

from ._utils import clean_text
from .pan import is_valid_pan
from .result import ValidationResult

# gstin: 2 digit state code, 10 char PAN, 1 entity number, Z, 1 checksum
GSTIN_PATTERN = re.compile(r"^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z][1-9A-Z]Z[0-9A-Z]$")

# characters used for the mod 36 checksum, index is the value
BASE_36 = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# GST state codes, please double check this list against the official
# list on the GST portal before release, it can change
GST_STATE_CODES = {
    "01": "Jammu and Kashmir",
    "02": "Himachal Pradesh",
    "03": "Punjab",
    "04": "Chandigarh",
    "05": "Uttarakhand",
    "06": "Haryana",
    "07": "Delhi",
    "08": "Rajasthan",
    "09": "Uttar Pradesh",
    "10": "Bihar",
    "11": "Sikkim",
    "12": "Arunachal Pradesh",
    "13": "Nagaland",
    "14": "Manipur",
    "15": "Mizoram",
    "16": "Tripura",
    "17": "Meghalaya",
    "18": "Assam",
    "19": "West Bengal",
    "20": "Jharkhand",
    "21": "Odisha",
    "22": "Chhattisgarh",
    "23": "Madhya Pradesh",
    "24": "Gujarat",
    "25": "Daman and Diu (old code, discontinued)",
    "26": "Dadra and Nagar Haveli and Daman and Diu",
    "27": "Maharashtra",
    "28": "Andhra Pradesh (old code, discontinued)",
    "29": "Karnataka",
    "30": "Goa",
    "31": "Lakshadweep",
    "32": "Kerala",
    "33": "Tamil Nadu",
    "34": "Puducherry",
    "35": "Andaman and Nicobar Islands",
    "36": "Telangana",
    "37": "Andhra Pradesh",
    "38": "Ladakh",
    "97": "Other Territory",
    "99": "Centre Jurisdiction",
}


def gstin_checksum_char(first_14_chars):
    total = 0
    for i, ch in enumerate(first_14_chars):
        value = BASE_36.index(ch)
        # multiply by 1 and 2 alternately, starting with 1
        product = value * (1 if i % 2 == 0 else 2)
        # split the product into base 36 digits and add both
        total = total + (product // 36) + (product % 36)
    # the check character is the one that makes the total a multiple of 36
    return BASE_36[(36 - total % 36) % 36]


def check_gstin(value):
    if not isinstance(value, str):
        return ValidationResult(False, "must be a string")
    gstin = clean_text(value)
    if gstin == "":
        return ValidationResult(False, "value is empty")
    if len(gstin) != 15:
        return ValidationResult(False, "must be 15 characters")
    if GSTIN_PATTERN.match(gstin) is None:
        return ValidationResult(False, "must be state code, PAN, entity number, Z and checksum")
    # state code must be a real one
    if gstin[0:2] not in GST_STATE_CODES:
        return ValidationResult(False, "state code is not valid")
    # the middle part must be a valid PAN, reuse the pan validator
    if not is_valid_pan(gstin[2:12]):
        return ValidationResult(False, "PAN part is not valid")
    if gstin[14] != gstin_checksum_char(gstin[0:14]):
        return ValidationResult(False, "checksum does not match")
    return ValidationResult(True, None, {
        "state": GST_STATE_CODES[gstin[0:2]],
        "pan": gstin[2:12],
    })


def is_valid_gstin(value):
    return check_gstin(value).valid


def get_gstin_state(value):
    result = check_gstin(value)
    if not result.valid:
        return None
    return result.extra.get("state")


def get_gstin_pan(value):
    result = check_gstin(value)
    if not result.valid:
        return None
    return result.extra.get("pan")
