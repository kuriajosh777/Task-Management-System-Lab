from datetime import datetime

# Import validation functions
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)

# Define tasks list
tasks = []


# Implement add_task function
def add_task(title, description, due_date):
    """Validate the input and add a new task. Returns True if the task was added."""
    try:
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)
    except ValueError as error:
        print(f"Error: {error}")
        print("Task was not added.")
        return False

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")
    return True


# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    """Mark the task at the given 0-based index as complete. Returns True on success."""
    if not isinstance(index, int) or index < 0 or index >= len(tasks):
        print("Error: Invalid task number.")
        return False
    if tasks[index]["completed"]:
        print("That task is already complete.")
        return False
    tasks[index]["completed"] = True
    print("Task marked as complete!")
    return True


# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    """Print all tasks that are not complete, numbered by their position in the list."""
    pending = [(i, t) for i, t in enumerate(tasks, start=1) if not t["completed"]]
    if not pending:
        print("No pending tasks.")
        return pending
    print("Pending tasks:")
    for number, task in pending:
        print(f"{number}. {task['title']} - {task['description']} (Due: {task['due_date']})")
    return pending


# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    """Return the percentage of tasks completed (0 if there are no tasks)."""
    if not tasks:
        progress = 0
    else:
        completed = sum(1 for t in tasks if t["completed"])
        progress = completed / len(tasks) * 100
    return progress
    
