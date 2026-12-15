from datetime import datetime


def validate_task_title(title):
    """Raise ValueError if the title is empty or longer than 100 characters."""
    if not isinstance(title, str):
        raise ValueError("Title must be text.")
    title = title.strip()
    if len(title) == 0:
        raise ValueError("Title cannot be empty.")
    if len(title) > 100:
        raise ValueError("Title must be 100 characters or fewer.")
    return True


def validate_task_description(description):
    """Raise ValueError if the description is empty or longer than 500 characters."""
    if not isinstance(description, str):
        raise ValueError("Description must be text.")
    description = description.strip()
    if len(description) == 0:
        raise ValueError("Description cannot be empty.")
    if len(description) > 500:
        raise ValueError("Description must be 500 characters or fewer.")
    return True


def validate_due_date(due_date):
    """Raise ValueError if the due date is not a valid YYYY-MM-DD date."""
    if not isinstance(due_date, str):
        raise ValueError("Due date must be text in the format YYYY-MM-DD.")
    try:
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
    except ValueError:
        raise ValueError("Invalid due date. Use the format YYYY-MM-DD (e.g. 2024-06-26).")
    return True
