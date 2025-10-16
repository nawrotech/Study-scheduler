from datetime import datetime, date
from typing import Any


def is_empty(self, value: Any) -> bool:
    if isinstance(value, str):
        return not value.strip()
    return not value


def is_valid_length(self, value: str, max_length: int = 255):
    if not isinstance(value, str):
        return False
    return 0 < len(value.strip()) <= max_length


def is_valid_date_format(self, date_input: str, date_format: str = "%Y-%m-%d") -> bool:
    if not isinstance(date_input, str):
        return False
    
    try:
        datetime.strptime(date_input, date_format)
        return True
    except (ValueError, TypeError):
        return False


def is_future_date(self, date_input: str, date_format: str) -> bool:
    if not isinstance(date_input, str):
        return False
    
    try:
        parsed_date = datetime.strptime(date_input, date_format).date()
    except (ValueError, TypeError):
        return False
    return parsed_date >= date.today()
        





