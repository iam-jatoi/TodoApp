"""
Business logic for task operations in the Todo CLI application.
"""
from typing import Dict, List, Optional
from src.models.task import Task
from src.lib.validators import validate_task_title


class TaskService:
    """
    Service class that handles all business logic for task operations.
    """

    def __init__(self):
        """
        Initialize the TaskService with an empty task collection.
        """
        self._tasks: Dict[int, Task] = {}
        self._next_id = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to the collection.

        Args:
            title (str): The title of the task (required)
            description (str): The description of the task (optional)

        Returns:
            Task: The newly created task with a unique ID

        Raises:
            ValueError: If the title is empty or contains only whitespace
        """
        if not validate_task_title(title):
            raise ValueError("Title cannot be empty or contain only whitespace")

        task_id = self._next_id
        self._next_id += 1

        task = Task(task_id=task_id, title=title, description=description)
        self._tasks[task_id] = task

        return task
    
    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.
        
        Args:
            task_id (int): The ID of the task to retrieve
            
        Returns:
            Optional[Task]: The task if found, None otherwise
        """
        return self._tasks.get(task_id)
    
    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks in the collection.
        
        Returns:
            List[Task]: A list of all tasks, sorted by ID
        """
        return sorted(list(self._tasks.values()), key=lambda x: x.id)
    
    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
        """
        Update an existing task's title and/or description.
        
        Args:
            task_id (int): The ID of the task to update
            title (Optional[str]): New title for the task (optional)
            description (Optional[str]): New description for the task (optional)
            
        Returns:
            Optional[Task]: The updated task if found, None otherwise
        """
        if task_id not in self._tasks:
            return None
        
        task = self._tasks[task_id]
        
        if title is not None:
            # Only update if title is provided and not empty string
            if title != "":
                task.title = title.strip()
        
        if description is not None:
            # Only update if description is provided (empty string is allowed)
            task.description = description.strip()
        
        return task
    
    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task from the collection.
        
        Args:
            task_id (int): The ID of the task to delete
            
        Returns:
            bool: True if the task was deleted, False if it didn't exist
        """
        if task_id not in self._tasks:
            return False
        
        del self._tasks[task_id]
        return True
    
    def toggle_task_completion(self, task_id: int) -> Optional[Task]:
        """
        Toggle the completion status of a task.
        
        Args:
            task_id (int): The ID of the task to toggle
            
        Returns:
            Optional[Task]: The updated task if found, None otherwise
        """
        if task_id not in self._tasks:
            return None
        
        task = self._tasks[task_id]
        task.completed = not task.completed
        return task
    
    def get_next_id(self) -> int:
        """
        Get the next available ID for a new task.
        
        Returns:
            int: The next available ID
        """
        return self._next_id