# Quickstart Guide: Todo CLI App

**Feature**: Todo CLI App
**Date**: 2026-01-19
**Status**: Draft

## Overview

This guide provides instructions for getting started with the Todo CLI application. The application is a console-based tool that allows users to manage tasks using a simple menu interface.

## Prerequisites

- Python 3.13 or higher installed on your system
- Basic familiarity with command-line interfaces

## Running the Application

1. Navigate to the project directory:
   ```
   cd path/to/todo-app
   ```

2. Run the main application file:
   ```
   python src/cli/main.py
   ```

3. The application will start and display the main menu:
   ```
   Todo CLI App
   ============
   1. Add Task
   2. View Tasks
   3. Update Task
   4. Delete Task
   5. Toggle Complete
   6. Exit
   
   Select an option (1-6):
   ```

## Using the Application

### Adding a Task
1. Select option 1 from the menu
2. Enter a title for the task (required)
3. Optionally enter a description for the task
4. The application will confirm the task was added with its ID

### Viewing Tasks
1. Select option 2 from the menu
2. All tasks will be displayed with their ID, title, and completion status

### Updating a Task
1. Select option 3 from the menu
2. Enter the ID of the task you want to update
3. Enter a new title (or press Enter to keep the current title)
4. Enter a new description (or press Enter to keep the current description)

### Deleting a Task
1. Select option 4 from the menu
2. Enter the ID of the task you want to delete
3. The application will confirm the deletion

### Toggling Task Completion
1. Select option 5 from the menu
2. Enter the ID of the task you want to toggle
3. The application will update the completion status

### Exiting the Application
1. Select option 6 from the menu
2. The application will close

## Error Handling

The application handles various error conditions gracefully:

- Invalid menu selections will show an error message and prompt again
- Non-numeric task IDs will show an error message and prompt again
- Empty titles when adding tasks will show an error message and prompt again
- Attempting to update/delete/toggle non-existent tasks will show an error message

## Example Session

```
Todo CLI App
============
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Complete
6. Exit

Select an option (1-6): 1
Enter task title: Buy groceries
Enter task description (optional): Milk, bread, eggs
Task added successfully with ID 1

Select an option (1-6): 2
[1] Buy groceries - Pending

Select an option (1-6): 5
Enter task ID: 1
Task marked as completed.

Select an option (1-6): 2
[1] Buy groceries - Completed

Select an option (1-6): 6
```

## Troubleshooting

- If you get a "ModuleNotFoundError", ensure you're running the application from the correct directory
- If the application crashes, ensure you're using Python 3.13 or higher
- If inputs aren't being accepted, check that you're entering the correct data types (numbers for IDs, text for titles)