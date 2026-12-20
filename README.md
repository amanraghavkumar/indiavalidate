# indiavalidate

I built this while learning Python, because Indian apps seem to rewrite the same few regexes for PAN, IFSC, pincode and mobile number over and over. I wanted one small library that keeps those rules in one place, and I wanted to understand how the checksums actually work instead of just calling something.

It checks the format of Indian IDs. Nothing more.

No runtime dependencies, only the standard library. Python 3.9 and above.

## What it does not do

This part matters more than the usage section, so it comes first.

- It cannot tell you if an ID is real. A format check only says the string could be a valid ID. To confirm a PAN exists, use the "Verify Your PAN" service on the Income Tax e-filing portal. For Aadhaar, only UIDAI can confirm a number was issued.
- It cannot tell you if the ID belongs to the person who gave it to you. That needs the government database and consent.
- State and RTO code lists can change. The GST state codes and pincode zones sit in the source as plain dictionaries. Codes have been added and removed in the past, so check them against the official list if you rely on them.
- Old vehicle formats exist. The vehicle check covers the standard format and the BH series. Diplomatic plates, military plates and older formats are not covered, and the state code is not checked against a list.
- PAN is checked for format and holder type only. The last letter is not checked, because I could not find a public rule for it.
- A checksum only catches typing mistakes, not fake numbers. About 1 in 10 random 12 digit numbers passes the Aadhaar (Verhoeff) check, and about 1 in 36 random strings of the right shape passes the GSTIN (mod 36) check. A valid checksum proves nothing about whether the number exists.

## Install

```
pip install indiavalidate
```

Or from the source:

```
git clone https://github.com/amanraghavkumar/indiavalidate
cd indiavalidate
python -m venv env
env\Scripts\activate        # Windows
source env/bin/activate     # Mac and Linux
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

`-e` installs in editable mode, so your edits to the source show up without installing again.

## Usage

Every validator has two forms. `is_valid_x` gives you a bool. `check_x` gives you a result object with `valid`, `reason` and `extra`, which is what you want when you have to tell a user what is wrong.

```python
from indiavalidate import check_pan

result = check_pan("ABCPE123")
print(result.valid)    # False
print(result.reason)   # must be 10 characters
```

### PAN

```python
from indiavalidate import is_valid_pan, check_pan, get_pan_type

is_valid_pan("ABCPE1234F")     # True
is_valid_pan("ABCPE123")       # False
get_pan_type("ABCPE1234F")     # Individual
check_pan("ABCPE1234F").extra  # {'holder_type': 'Individual'}
check_pan("ABCPE123").reason   # must be 10 characters
```

### IFSC

```python
from indiavalidate import is_valid_ifsc, check_ifsc, get_bank_code

is_valid_ifsc("SBIN0001234")     # True
get_bank_code("SBIN0001234")     # SBIN
check_ifsc("SBIN1001234").reason # 5th character must be 0
```

### Mobile number

```python
from indiavalidate import is_valid_mobile, check_mobile, clean_mobile

is_valid_mobile("+91 98765 43210")  # True
clean_mobile("+91 98765 43210")     # 9876543210
is_valid_mobile("9123456789")       # True, this is a full 10 digit number
check_mobile("5876543210").reason   # first digit must be 6, 7, 8 or 9
```

`clean_mobile` removes a +91, 91 or 0 prefix, but only when the total length proves there is a prefix. That is why a number like 9123456789 keeps its 91.

### Pincode

```python
from indiavalidate import is_valid_pincode, check_pincode, get_pincode_zone

is_valid_pincode("110001")      # True
is_valid_pincode("110 001")     # True, one space after the first 3 digits
get_pincode_zone("110001")      # Delhi, Haryana, Punjab, Himachal, J&K, Chandigarh
check_pincode("010001").reason  # first digit cannot be 0
```

### Aadhaar

```python
from indiavalidate import is_valid_aadhaar, check_aadhaar, mask_aadhaar

is_valid_aadhaar("234567890124")    # True
is_valid_aadhaar("2345 6789 0124")  # True
mask_aadhaar("234567890124")        # XXXX XXXX 0124
check_aadhaar("234567890123").reason # checksum does not match
```

Aadhaar numbers are personal data. Use `mask_aadhaar` whenever the number goes into a log, an error message or a screen. I made the CLI do this automatically, and I would rather it be annoying than leak a number into a log file.

`clean_aadhaar` only cleans and checks the format. The Verhoeff checksum is checked in `check_aadhaar` and `is_valid_aadhaar`.

### GSTIN

```python
from indiavalidate import is_valid_gstin, check_gstin, get_gstin_state, get_gstin_pan

is_valid_gstin("27AAPFU0939F1ZV")     # True
get_gstin_state("27AAPFU0939F1ZV")    # Maharashtra
get_gstin_pan("27AAPFU0939F1ZV")      # AAPFU0939F
check_gstin("27AAPFU0939F1ZX").reason # checksum does not match
```

The GSTIN check runs the PAN check on characters 3 to 12 as well, so a GSTIN with a broken PAN part is rejected. The checksum here is the mod 36 one the GST portal uses, not Verhoeff.

### Vehicle registration number

```python
from indiavalidate import is_valid_vehicle, check_vehicle, get_vehicle_state_code, is_bh_series

is_valid_vehicle("UP15AB1234")       # True
is_valid_vehicle("UP 15 AB 1234")    # True
is_bh_series("22BH1234AA")           # True
get_vehicle_state_code("UP15AB1234") # UP
get_vehicle_state_code("22BH1234AA") # None, BH series has no state code
check_vehicle("UP15ABCD1234").reason # must be like UP15AB1234 or 22BH1234AA
```

## Supported validators

| ID | Functions | Notes |
| --- | --- | --- |
| PAN | `is_valid_pan`, `check_pan`, `get_pan_type` | holder type from the 4th character |
| IFSC | `is_valid_ifsc`, `check_ifsc`, `get_bank_code` | 4 letters, 0, then 6 letters or digits |
| Mobile | `is_valid_mobile`, `check_mobile`, `clean_mobile` | strips +91, 91 or 0 prefix |
| Pincode | `is_valid_pincode`, `check_pincode`, `clean_pincode`, `get_pincode_zone` | one space after 3 digits allowed |
| Aadhaar | `is_valid_aadhaar`, `check_aadhaar`, `clean_aadhaar`, `mask_aadhaar` | Verhoeff checksum |
| GSTIN | `is_valid_gstin`, `check_gstin`, `get_gstin_state`, `get_gstin_pan` | mod 36 checksum, checks the PAN part |
| Vehicle | `is_valid_vehicle`, `check_vehicle`, `get_vehicle_state_code`, `is_bh_series` | standard and BH series |

Two things that apply everywhere. Lowercase and extra spaces are fine. If you pass None or something that is not a string, you get False or None instead of an exception. Int is rejected on purpose: an ID is a code, not a number, so pass it as a string.

## CLI

Installing the package also gives you a command:

```
indiavalidate pan ABCPE1234F
```

```
pan: VALID
holder_type: Individual
```

An invalid one prints the reason and exits with code 1:

```
indiavalidate pan ABCPE123
```

```
pan: INVALID
reason: must be 10 characters
```

All the subcommands:

```
indiavalidate pan ABCPE1234F
indiavalidate ifsc SBIN0001234
indiavalidate mobile "+91 98765 43210"
indiavalidate pincode "110 001"
indiavalidate aadhaar 234567890124
indiavalidate gstin 27AAPFU0939F1ZV
indiavalidate vehicle "UP 15 AB 1234"
```

You can also run it without the installed command:

```
python -m indiavalidate gstin 27AAPFU0939F1ZV
```

For Aadhaar the CLI prints only the masked number, because terminal output has a habit of ending up in log files.

## Running the tests

```
python -m pytest
```

Use `python -m pytest` rather than plain `pytest`. The plain command sometimes picks up the pytest from your system Python, which then cannot find this package.

The tests build their own valid Aadhaar and GSTIN numbers with the checksum functions instead of copying real ones. An Aadhaar number is personal data and does not belong in a test file.

## Contributing

If you find a rule that is wrong or an ID format that is missing, open an issue. Small pull requests are welcome, just add a test with the fix. Please keep the code simple and keep it standard library only.

## License

MIT, see the LICENSE file.