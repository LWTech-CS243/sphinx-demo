"""
Storage module for persisting tasks.

This module handles saving and loading tasks to/from JSON files.
"""

import json
from pathlib import Path
from typing import List
from .task import Task


def save_tasks(tasks: List[Task], filepath: str = "tasks.json") -> None:
    """
    Save a list of tasks to a JSON file.
    
    The tasks are serialized to dictionaries and saved in JSON format.
    If the file already exists, it will be overwritten.
    
    Args:
        tasks (list[Task]): List of Task objects to save.
        filepath (str, optional): Path to the JSON file. Defaults to 'tasks.json'.
    
    Raises:
        IOError: If the file cannot be written.
        TypeError: If tasks contains non-Task objects.
    
    Examples:
        >>> tasks = [Task("Task 1"), Task("Task 2")]
        >>> save_tasks(tasks, "my_tasks.json")
    """
    # Ensure parent directory exists
    Path(filepath).parent.mkdir(parents=True, exist_ok=True)
    
    # Convert tasks to dictionaries
    task_dicts = [task.to_dict() for task in tasks]
    
    # Write to file with pretty formatting
    with open(filepath, 'w') as f:
        json.dump(task_dicts, f, indent=2)


def load_tasks(filepath: str = "tasks.json") -> List[Task]:
    """
    Load tasks from a JSON file.
    
    Reads a JSON file and reconstructs Task objects from the saved data.
    If the file doesn't exist, returns an empty list.
    
    Args:
        filepath (str, optional): Path to the JSON file. Defaults to 'tasks.json'.
    
    Returns:
        list[Task]: List of Task objects loaded from the file. Returns empty
            list if file doesn't exist.
    
    Raises:
        json.JSONDecodeError: If the file contains invalid JSON.
        KeyError: If task data is missing required fields.
    
    Examples:
        >>> tasks = load_tasks("my_tasks.json")
        >>> len(tasks)
        2
        >>> tasks[0].title
        'Task 1'
    """
    # Return empty list if file doesn't exist
    if not Path(filepath).exists():
        return []
    
    # Read and parse JSON file
    with open(filepath, 'r') as f:
        task_dicts = json.load(f)
    
    # Reconstruct Task objects
    return [Task.from_dict(data) for data in task_dicts]


def clear_tasks(filepath: str = "tasks.json") -> None:
    """
    Delete the tasks file.
    
    Removes the specified tasks file from the filesystem. If the file
    doesn't exist, this function does nothing (no error is raised).
    
    Args:
        filepath (str, optional): Path to the JSON file. Defaults to 'tasks.json'.
    
    Examples:
        >>> clear_tasks("old_tasks.json")
    """
    path = Path(filepath)
    if path.exists():
        path.unlink()