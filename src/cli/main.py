"""
Main CLI application for the Todo application.
"""
import sys
from typing import Optional
from src.services.task_service import TaskService
from src.lib.errors import InvalidTaskTitleError, InvalidTaskIdError, InvalidMenuChoiceError, TaskNotFoundError


class TodoApp:
    """
    Main CLI application class for the Todo application.
    """

    def __init__(self):
        """
        Initialize the TodoApp with a TaskService instance.
        """
        self.service = TaskService()
        self.running = True
    
    def display_menu(self):
        """
        Display the main menu options to the user.
        """
        print("\nIn-Memory Python Console App")
        print("=" * 12)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Toggle Complete")
        print("6. Exit")
        print()
    
    def get_user_choice(self) -> Optional[int]:
        """
        Get and validate the user's menu choice.
        
        Returns:
            Optional[int]: The user's choice (1-6) or None if invalid input
        """
        try:
            choice = input("Select an option (1-6): ").strip()
            return int(choice)
        except ValueError:
            print("Invalid option. Please select a valid number.")
            return None
    
    def run(self):
        """
        Run the main application loop.
        """
        print("Welcome to the In-Memory Python Console App!")
        
        while self.running:
            self.display_menu()
            choice = self.get_user_choice()
            
            if choice is None:
                continue  # Invalid input, show menu again
            
            if choice == 1:
                self.handle_add_task()
            elif choice == 2:
                self.handle_view_tasks()
            elif choice == 3:
                self.handle_update_task()
            elif choice == 4:
                self.handle_delete_task()
            elif choice == 5:
                self.handle_toggle_complete()
            elif choice == 6:
                self.handle_exit()
            else:
                print("Invalid option. Please select a valid number (1-6).")
    
    def handle_add_task(self):
        """
        Handle the 'Add Task' menu option.
        """
        print("\n--- Add Task ---")
        title = input("Enter task title: ").strip()

        if not title:
            print("Title cannot be empty.")
            return

        description = input("Enter task description (optional): ").strip()
        try:
            task = self.service.add_task(title, description)
            print(f"Task added successfully with ID {task.id}")
        except ValueError as e:
            print(f"Error: {e}")
    
    def handle_view_tasks(self):
        """
        Handle the 'View Tasks' menu option.
        """
        print("\n--- View Tasks ---")
        tasks = self.service.get_all_tasks()

        from src.lib.formatters import format_task_list
        print(format_task_list(tasks))
    
    def handle_update_task(self):
        """
        Handle the 'Update Task' menu option.
        """
        print("\n--- Update Task ---")
        task_id_str = input("Enter task ID: ").strip()
        
        try:
            task_id = int(task_id_str)
        except ValueError:
            print("Please enter a valid number.")
            return
        
        # Check if task exists
        task = self.service.get_task_by_id(task_id)
        if not task:
            print("Task not found.")
            return
        
        print(f"Current title: {task.title}")
        new_title = input("Enter new title (leave blank to keep current): ").strip()
        
        print(f"Current description: {task.description}")
        new_description = input("Enter new description (leave blank to keep current): ").strip()
        
        # Use None to indicate no change, empty string to clear
        title_to_update = new_title if new_title != "" else (None if new_title == "" else task.title)
        description_to_update = new_description if new_description != "" else None
        
        updated_task = self.service.update_task(task_id, title_to_update, description_to_update)
        if updated_task:
            print("Task updated successfully.")
        else:
            print("Failed to update task.")
    
    def handle_delete_task(self):
        """
        Handle the 'Delete Task' menu option.
        """
        print("\n--- Delete Task ---")
        task_id_str = input("Enter task ID: ").strip()
        
        try:
            task_id = int(task_id_str)
        except ValueError:
            print("Please enter a valid number.")
            return
        
        if self.service.delete_task(task_id):
            print("Task deleted successfully.")
        else:
            print("Task not found.")
    
    def handle_toggle_complete(self):
        """
        Handle the 'Toggle Complete' menu option.
        """
        print("\n--- Toggle Complete ---")
        task_id_str = input("Enter task ID: ").strip()
        
        try:
            task_id = int(task_id_str)
        except ValueError:
            print("Please enter a valid number.")
            return
        
        task = self.service.toggle_task_completion(task_id)
        if task:
            status = "completed" if task.completed else "pending"
            print(f"Task marked as {status}.")
        else:
            print("Task not found.")
    
    def handle_exit(self):
        """
        Handle the 'Exit' menu option.
        """
        print("Thank you for using the Todo CLI App!")
        self.running = False


def main():
    """
    Main entry point for the application.
    """
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()