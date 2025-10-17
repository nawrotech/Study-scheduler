from datetime import datetime, date

VALIDATION_RULES = {
    "title": {
        "min_length": 1,
        "max_length": 255,
        "error": "Title must be 1-255 characters"
    },
    "scheduled_at": {
        "date_format": "%Y-%m-%d",
        "error": "Date has to be in ISO 8601 format e.g. 2025-12-31"
    },
    "description": {
        "min_length": 1,
        "max_length": 800,
        "error": "Description must be 1-800 characters"
    }
 
}


def validate_string_length(value: str, min_length: int, max_length: int) -> bool:
    if not isinstance(value, str):
        return False
    return min_length < len(value.strip()) <= max_length


def validate_date_format(date_input: str, date_format) -> bool:
    if not isinstance(date_input, str):
        return False
    
    try:
        datetime.strptime(date_input, date_format)
        return True
    except (ValueError, TypeError):
        return False


def validate_future_date(date_input: str, date_format: str) -> bool:
    if not isinstance(date_input, str):
        return False
    
    try:
        parsed_date = datetime.strptime(date_input, date_format).date()
    except (ValueError, TypeError):
        return False
    return parsed_date >= date.today()
        


def validate_study_session(data: dict) -> dict:
    
    errors = {}

    title, scheduled_at, description = data.values()
    
    if not title:
        errors["title"] = "Title is required"
    else:
        title_rules = VALIDATION_RULES["title"]
        if not validate_string_length(title, title_rules["min_length"], title_rules["max_length"]):
            errors['title'] = title_rules['error']
    
    if not scheduled_at:
        errors["scheduled_at"] = "Scheduled at is required"
    else:
        scheduled_at_rules = VALIDATION_RULES["scheduled_at"]
        date_format = scheduled_at_rules["date_format"]
        if not (validate_date_format(scheduled_at, date_format) and validate_future_date(scheduled_at, date_format)):
            errors["scheduled_at"] = scheduled_at_rules["error"]

    if not description:
        errors["description"] = "Description is required"
    else:
        description_rules = VALIDATION_RULES["description"]
        if not validate_string_length(description, description_rules["min_length"], description_rules["max_length"]):
            errors["description"] = description_rules["error"]

    return errors