"""
Unit tests for viewing all tasks in the Todo CLI application.
"""
import unittest
from src.services.task_service import TaskService


class TestTaskServiceView(unittest.TestCase):
    """Test cases for viewing tasks functionality."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.service = TaskService()
    
    def test_get_all_tasks_empty(self):
        """Test getting all tasks when none exist."""
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 0)
        self.assertEqual(tasks, [])
    
    def test_get_all_tasks_single(self):
        """Test getting all tasks when one exists."""
        task = self.service.add_task("Test task", "Test description")
        tasks = self.service.get_all_tasks()
        
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].id, task.id)
        self.assertEqual(tasks[0].title, "Test task")
        self.assertEqual(tasks[0].description, "Test description")
        self.assertFalse(tasks[0].completed)
    
    def test_get_all_tasks_multiple(self):
        """Test getting all tasks when multiple exist."""
        task1 = self.service.add_task("First task", "First description")
        task2 = self.service.add_task("Second task", "Second description")
        task3 = self.service.add_task("Third task", "Third description")
        
        tasks = self.service.get_all_tasks()
        
        self.assertEqual(len(tasks), 3)
        # Tasks should be sorted by ID
        self.assertEqual(tasks[0].id, task1.id)
        self.assertEqual(tasks[1].id, task2.id)
        self.assertEqual(tasks[2].id, task3.id)
    
    def test_get_all_tasks_after_deletion(self):
        """Test getting all tasks after one has been deleted."""
        task1 = self.service.add_task("First task", "First description")
        task2 = self.service.add_task("Second task", "Second description")
        
        self.service.delete_task(task1.id)
        
        tasks = self.service.get_all_tasks()
        
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].id, task2.id)
        self.assertNotEqual(tasks[0].id, task1.id)


if __name__ == '__main__':
    unittest.main()