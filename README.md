# indiavalidate

Small Python library to check the format of Indian IDs like PAN, IFSC and mobile numbers.

I built this while learning Python, so the code is simple on purpose. It uses only the standard library, so there is nothing to install at runtime. Works on Python 3.9 and above.

## What it can do right now

PAN, IFSC and mobile numbers are ready.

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
is_valid_ifsc("SBIN1001234")  # False, the 5th character must be 0
```

```python
from indiavalidate import is_valid_mobile, clean_mobile

is_valid_mobile("+91 98765 43210")  # True
clean_mobile("+91 98765 43210")     # '9876543210'
is_valid_mobile("9123456789")       # True, this is a full number, not a 91 prefix
```

`clean_mobile` strips the +91, 91 or 0 prefix and returns a plain 10 digit number. It only strips a prefix when the total length proves it is one, so a number like 9123456789 keeps its 91.

Lowercase and extra spaces are fine everywhere. If you pass None or something that is not a string, the functions return False or None instead of crashing.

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

The `[dev]` part installs pytest. It is pinned to 9.1.1 on purpose, because pytest 9.2.0 crashes on Python 3.10.0 with an internal error. If you are on a newer Python you can unpin it.

## Running the tests

```
python -m pytest
```

Use `python -m pytest` instead of plain `pytest`. The plain command sometimes picks up the pytest from your system Python, which then cannot find this package.

At the moment:

```
collected 60 items
60 passed
```
