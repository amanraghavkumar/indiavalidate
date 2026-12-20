# internal helper, not meant to be used by people outside this library

def clean_text(value):
    # remove extra spaces from both ends and make it uppercase
    # if input is not a string, return None so the caller can handle it
    if not isinstance(value, str):
        return None
    return value.strip().upper()
