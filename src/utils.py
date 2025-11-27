"""
Utility functions for task management.

This module provides helper functions for formatting, validation, and filtering.
"""

from datetime import datetime
from typing import List
from .task import Task


def format_date(date_str: str) -> str:
    """
    Format an ISO date string into a human-readable format.
    
    Args:
        date_str (str): Date string in 'YYYY-MM-DD' format.
    
    Returns:
        str: Formatted date like 'January 15, 2024'.
    
    Raises:
        ValueError: If date_str is not in valid 'YYYY-MM-DD' format.
    
    Examples:
        >>> format_date("2024-01-15")
        'January 15, 2024'
        >>> format_date("2024-12-25")
        'December 25, 2024'
    """
    try:
        date_obj = datetime.strptime(date_str, "%Y-%m-%d")
        return date_obj.strftime("%B %d, %Y")
    except ValueError:
        raise ValueError(f"Invalid date format: {date_str}. Expected YYYY-MM-DD")


def validate_date(date_str: str) -> bool:
    """
    Check if a date string is in valid YYYY-MM-DD format.
    
    Args:
        date_str (str): Date string to validate.
    
    Returns:
        bool: True if valid, False otherwise.
    
    Examples:
        >>> validate_date("2024-01-15")
        True
        >>> validate_date("01/15/2024")
        False
        >>> validate_date("invalid")
        False
    """
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def filter_completed(tasks: List[Task]) -> List[Task]:
    """
    Filter tasks to only completed ones.
    
    Args:
        tasks (list[Task]): List of tasks to filter.
    
    Returns:
        list[Task]: New list containing only completed tasks.
    
    Examples:
        >>> task1 = Task("Done task")
        >>> task1.mark_complete()
        >>> task2 = Task("Pending task")
        >>> completed = filter_completed([task1, task2])
        >>> len(completed)
        1
        >>> completed[0].title
        'Done task'
    """
    return [task for task in tasks if task.completed]


def filter_incomplete(tasks: List[Task]) -> List[Task]:
    """
    Filter tasks to only incomplete ones.
    
    Args:
        tasks (list[Task]): List of tasks to filter.
    
    Returns:
        list[Task]: New list containing only incomplete tasks.
    
    Examples:
        >>> task1 = Task("Done task")
        >>> task1.mark_complete()
        >>> task2 = Task("Pending task")
        >>> incomplete = filter_incomplete([task1, task2])
        >>> len(incomplete)
        1
        >>> incomplete[0].title
        'Pending task'
    """
    return [task for task in tasks if not task.completed]


def filter_by_due_date(tasks: List[Task], due_date: str) -> List[Task]:
    """
    Filter tasks by a specific due date.
    
    Args:
        tasks (list[Task]): List of tasks to filter.
        due_date (str): Due date to match in 'YYYY-MM-DD' format.
    
    Returns:
        list[Task]: New list containing only tasks with the specified due date.
    
    Examples:
        >>> task1 = Task("Task 1", due_date="2024-01-15")
        >>> task2 = Task("Task 2", due_date="2024-01-20")
        >>> task3 = Task("Task 3", due_date="2024-01-15")
        >>> filtered = filter_by_due_date([task1, task2, task3], "2024-01-15")
        >>> len(filtered)
        2
    """
    return [task for task in tasks if task.due_date == due_date]


def sort_by_due_date(tasks: List[Task], reverse: bool = False) -> List[Task]:
    """
    Sort tasks by due date.
    
    Tasks without due dates are placed at the end. Sorting is stable,
    preserving the original order for tasks with the same due date.
    
    Args:
        tasks (list[Task]): List of tasks to sort.
        reverse (bool, optional): If True, sort in descending order (latest first).
            Defaults to False (earliest first).
    
    Returns:
        list[Task]: New sorted list of tasks.
    
    Examples:
        >>> task1 = Task("Later task", due_date="2024-01-20")
        >>> task2 = Task("Earlier task", due_date="2024-01-15")
        >>> task3 = Task("No due date")
        >>> sorted_tasks = sort_by_due_date([task1, task2, task3])
        >>> sorted_tasks[0].title
        'Earlier task'
        >>> sorted_tasks[-1].title
        'No due date'
    """
    # Separate tasks with and without due dates
    with_dates = [t for t in tasks if t.due_date is not None]
    without_dates = [t for t in tasks if t.due_date is None]
    
    # Sort tasks with dates
    with_dates.sort(key=lambda t: t.due_date, reverse=reverse)
    
    # Combine: tasks with dates first, then tasks without
    return with_dates + without_dates