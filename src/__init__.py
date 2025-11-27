"""
Task Manager - A simple command-line task management application.

This package provides functionality for creating, managing, and persisting
tasks with support for due dates, completion tracking, and filtering.

Modules:
    task: Core Task class and task operations
    storage: JSON persistence for tasks
    utils: Helper functions for formatting and filtering
"""

from .task import Task
from .storage import save_tasks, load_tasks, clear_tasks
from .utils import (
    format_date,
    validate_date,
    filter_completed,
    filter_incomplete,
    filter_by_due_date,
    sort_by_due_date
)

__version__ = "1.0.0"
__all__ = [
    'Task',
    'save_tasks',
    'load_tasks',
    'clear_tasks',
    'format_date',
    'validate_date',
    'filter_completed',
    'filter_incomplete',
    'filter_by_due_date',
    'sort_by_due_date',
]