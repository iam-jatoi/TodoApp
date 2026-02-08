"""
Task entity definition for the Todo CLI application.
"""
from typing import Dict, Any


class Task:
    """
    Represents a single task in the Todo application.

    Attributes:
        id (int): Unique identifier for the task
        title (str): The main text of the task (required)
        description (str): Additional details about the task (optional)
        completed (bool): Indicates whether the task has been completed (default False)
    """

    def __init__(self, task_id: int, title: str, description: str = "", completed: bool = False):
        """
        Initialize a new Task instance.

        Args:
            task_id (int): Unique identifier for the task
            title (str): The main text of the task (required)
            description (str): Additional details about the task (optional)
            completed (bool): Indicates whether the task has been completed (default False)

        Raises:
            ValueError: If title is empty or contains only whitespace
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty or contain only whitespace")

        self.id = task_id
        self.title = title.strip()
        self.description = description.strip() if description else ""
        self.completed = completed
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Convert the Task instance to a dictionary representation.
        
        Returns:
            Dict[str, Any]: Dictionary representation of the task
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Task':
        """
        Create a Task instance from a dictionary representation.
        
        Args:
            data (Dict[str, Any]): Dictionary containing task data
            
        Returns:
            Task: Task instance created from the dictionary
        """
        return cls(
            task_id=data["id"],
            title=data["title"],
            description=data.get("description", ""),
            completed=data.get("completed", False)
        )
    
    def __repr__(self) -> str:
        """
        Return a string representation of the Task instance.
        
        Returns:
            str: String representation of the task
        """
        status = "Completed" if self.completed else "Pending"
        return f"Task(id={self.id}, title='{self.title}', description='{self.description}', status={status})"
    
    def __eq__(self, other) -> bool:
        """
        Compare two Task instances for equality.
        
        Args:
            other: Another object to compare with
            
        Returns:
            bool: True if the tasks are equal, False otherwise
        """
        if not isinstance(other, Task):
            return False
        return (
            self.id == other.id
            and self.title == other.title
            and self.description == other.description
            and self.completed == other.completed
        )