"""Cleaning helpers. Extend during Week 2 data acquisition/cleaning."""

def standardize_text(value):
    if value is None:
        return value
    return str(value).strip()
