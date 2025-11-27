"""
Task management module.

This module provides the Task class for creating and managing individual tasks.
"""

from datetime import datetime
from typing import Optional


class Task:
    """
    Represents a single task with title, description, and completion status.
    
    Args:
        title (str): The task title. Must not be empty.
        description (str, optional): Detailed description of the task. 
            Defaults to empty string.
        due_date (str, optional): Due date in 'YYYY-MM-DD' format. 
            Defaults to None.
    
    Attributes:
        title (str): The task title.
        description (str): The task description.
        due_date (str | None): The due date or None if not set.
        completed (bool): Whether the task is completed.
        created_at (str): ISO format timestamp when task was created.
    
    Examples:
        >>> task = Task("Buy groceries", "Milk, eggs, bread")
        >>> task.title
        'Buy groceries'
        >>> task.completed
        False
    """
    
    def __init__(self, title: str, description: str = "", due_date: Optional[str] = None):
        """Initialize a new Task instance."""
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")
        
        self.title = title.strip()
        self.description = description
        self.due_date = due_date
        self.completed = False
        self.created_at = datetime.now().isoformat()
    
    def mark_complete(self) -> None:
        """
        Mark this task as completed.
        
        Once marked complete, the task's completed attribute is set to True.
        This operation is idempotent - calling it multiple times has no 
        additional effect.
        
        Examples:
            >>> task = Task("Finish homework")
            >>> task.mark_complete()
            >>> task.completed
            True
        """
        self.completed = True
    
    def mark_incomplete(self) -> None:
        """
        Mark this task as incomplete.
        
        Sets the completed attribute back to False, allowing the task to be
        worked on again.
        
        Examples:
            >>> task = Task("Review code")
            >>> task.mark_complete()
            >>> task.mark_incomplete()
            >>> task.completed
            False
        """
        self.completed = False
    
    def update(self, title: Optional[str] = None, 
               description: Optional[str] = None,
               due_date: Optional[str] = None) -> None:
        """
        Update task attributes.
        
        Only provided arguments will be updated. Pass None or omit arguments
        to leave those attributes unchanged.
        
        Args:
            title (str, optional): New task title. Must not be empty if provided.
            description (str, optional): New task description.
            due_date (str, optional): New due date in 'YYYY-MM-DD' format.
        
        Raises:
            ValueError: If title is provided but empty.
        
        Examples:
            >>> task = Task("Old title")
            >>> task.update(title="New title", description="Updated description")
            >>> task.title
            'New title'
        """
        if title is not None:
            if not title.strip():
                raise ValueError("Task title cannot be empty")
            self.title = title.strip()
        
        if description is not None:
            self.description = description
        
        if due_date is not None:
            self.due_date = due_date
    
    def to_dict(self) -> dict:
        """
        Convert task to a dictionary representation.
        
        Returns:
            dict: Dictionary with keys 'title', 'description', 'due_date',
                'completed', and 'created_at'.
        
        Examples:
            >>> task = Task("Test task")
            >>> data = task.to_dict()
            >>> data['title']
            'Test task'
            >>> 'created_at' in data
            True
        """
        return {
            'title': self.title,
            'description': self.description,
            'due_date': self.due_date,
            'completed': self.completed,
            'created_at': self.created_at
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Task':
        """
        Create a Task instance from a dictionary.
        
        Args:
            data (dict): Dictionary containing task data. Must have 'title' key.
                Optional keys: 'description', 'due_date', 'completed', 'created_at'.
        
        Returns:
            Task: A new Task instance populated with the dictionary data.
        
        Raises:
            KeyError: If 'title' key is missing from data.
        
        Examples:
            >>> data = {'title': 'Test', 'description': 'Testing', 'completed': True}
            >>> task = Task.from_dict(data)
            >>> task.completed
            True
        """
        task = cls(
            title=data['title'],
            description=data.get('description', ''),
            due_date=data.get('due_date')
        )
        task.completed = data.get('completed', False)
        if 'created_at' in data:
            task.created_at = data['created_at']
        return task
    
    def __repr__(self) -> str:
        """Return a string representation of the task."""
        status = "✓" if self.completed else " "
        return f"[{status}] {self.title}"