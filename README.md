# indiavalidate

Small Python library to check the format of Indian IDs like PAN, IFSC and mobile numbers.

I built this while learning Python, so the code is simple on purpose. It uses only the standard library, no dependencies. Works on Python 3.9 and above.

## What it can do right now

```python
from indiavalidate import is_valid_pan, get_pan_type

is_valid_pan("ABCPE1234F")   # True
get_pan_type("ABCPE1234F")   # 'Individual'
is_valid_pan("ABCPE123")     # False
```

```python
from indiavalidate import is_valid_ifsc, get_bank_code

is_valid_ifsc("SBIN0001234")  # True
get_bank_code("SBIN0001234")  # 'SBIN'
```

```python
from indiavalidate import is_valid_mobile, clean_mobile

is_valid_mobile("+91 98765 43210")  # True
clean_mobile("+91 98765 43210")     # '9876543210'
```

Lowercase and extra spaces are fine. If you pass None or something that is not a string, the functions return False or None instead of crashing.

More IDs are coming later, like pincode, Aadhaar, GSTIN and vehicle numbers.

## What it does not do

It only checks the format. It cannot tell if an ID is real, active, or belongs to the person who gave it to you.

That needs the government database. For a PAN, the Income Tax e-filing portal has a free "Verify Your PAN" service. So a True from this library only means the string could be a valid ID, not that the ID exists.

## Installing for development

```
python -m venv env
env\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

Installing `-e` means editable, so changes to the source files show up without reinstalling.

## Running the tests

```
python -m pytest
```

Use `python -m pytest` instead of plain `pytest`. The plain command sometimes picks up the pytest from your system Python, which then cannot find this package.
