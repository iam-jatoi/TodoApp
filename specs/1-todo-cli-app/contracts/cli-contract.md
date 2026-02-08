# CLI Interface Contract: Todo CLI App

**Feature**: Todo CLI App
**Date**: 2026-01-19
**Status**: Draft

## Overview

This document specifies the contract for the command-line interface of the Todo application. It defines the expected inputs, outputs, and behaviors of the CLI.

## Application Entry Point

**Command**: `python src/cli/main.py`
**Purpose**: Starts the interactive Todo application
**Expected Environment**: Console/terminal supporting standard input/output

## Main Menu Interface

### Input
- **Type**: Numeric selection (1-6)
- **Format**: Single digit followed by Enter
- **Validation**: Must be an integer between 1 and 6 inclusive

### Valid Options
1. **Add Task**
   - **Input**: Menu selection "1"
   - **Behavior**: Prompts for task title and optional description
   - **Output**: Confirmation message with new task ID

2. **View Tasks**
   - **Input**: Menu selection "2"
   - **Behavior**: Displays all tasks with ID, title, and status
   - **Output**: Formatted list of tasks or "No tasks found."

3. **Update Task**
   - **Input**: Menu selection "3", then task ID, new title, new description
   - **Behavior**: Updates specified task fields
   - **Output**: Success/error message

4. **Delete Task**
   - **Input**: Menu selection "4", then task ID
   - **Behavior**: Removes task from memory
   - **Output**: Success/error message

5. **Toggle Complete**
   - **Input**: Menu selection "5", then task ID
   - **Behavior**: Flips completion status of specified task
   - **Output**: Success/error message indicating new status

6. **Exit**
   - **Input**: Menu selection "6"
   - **Behavior**: Terminates the application
   - **Output**: Application closes

## Input Validation Contracts

### Task Title
- **Requirement**: Required field
- **Validation**: Must be a non-empty string after trimming whitespace
- **Error Response**: "Title cannot be empty." followed by re-prompt

### Task Description
- **Requirement**: Optional field
- **Validation**: Any string (including empty string)
- **Error Response**: N/A (always accepted)

### Task ID
- **Requirement**: Required for update, delete, toggle operations
- **Validation**: Must be a positive integer that corresponds to an existing task
- **Error Response**: "Task not found." followed by re-prompt

### Menu Selection
- **Requirement**: Must be an integer between 1 and 6
- **Validation**: Checked against valid range
- **Error Response**: "Invalid option. Please select a valid number." followed by menu re-display

## Error Handling Contract

### Expected Error Messages
- "Invalid option. Please select a valid number." - For invalid menu choices
- "Please enter a valid number." - For non-integer inputs where numbers expected
- "Title cannot be empty." - For empty titles when adding tasks
- "Task not found." - For operations on non-existent tasks
- "Task added successfully with ID X" - Success message for adding tasks
- "Task updated successfully." - Success message for updating tasks
- "Task deleted successfully." - Success message for deleting tasks
- "Task marked as completed." or "Task marked as pending." - Success message for toggling completion

### Error Recovery
- Application must not crash on any user input
- Invalid inputs should result in error message and re-prompt
- Application should continue running after displaying error messages

## Output Format Contract

### Task Display Format
- **Pattern**: `[ID] Title - Status`
- **Example**: `[1] Buy groceries - Pending`
- **Status Values**: "Pending" for incomplete tasks, "Completed" for complete tasks

### Application Flow
- Application runs in an infinite loop until "Exit" option is selected
- Menu is displayed after each operation completes
- Clear feedback is provided after each operation