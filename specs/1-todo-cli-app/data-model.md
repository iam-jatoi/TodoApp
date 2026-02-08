# Data Model: Todo CLI App

**Feature**: Todo CLI App
**Date**: 2026-01-19
**Status**: Completed

## Overview

This document defines the data model for the Todo CLI application, detailing the structure of the Task entity and its relationships.

## Task Entity

### Attributes

- **id** (integer)
  - Type: Integer
  - Constraints: Unique, Auto-incremented starting from 1
  - Required: Yes
  - Description: Unique identifier for each task

- **title** (string)
  - Type: String
  - Constraints: Required, Non-empty
  - Required: Yes
  - Description: The main text of the task

- **description** (string)
  - Type: String
  - Constraints: Optional
  - Required: No
  - Description: Additional details about the task (can be empty)

- **completed** (boolean)
  - Type: Boolean
  - Default Value: False
  - Required: Yes
  - Description: Indicates whether the task has been completed

### Example Representation

```python
{
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, bread, eggs, fruits",
    "completed": False
}
```

## Data Relationships

### Task Collection

- **Structure**: List of Task entities
- **Access Method**: By unique ID
- **Operations Supported**:
  - Add new task
  - Retrieve task by ID
  - Update task by ID
  - Delete task by ID
  - List all tasks

## Validation Rules

1. **Title Validation**:
   - Must not be empty or contain only whitespace
   - Must be a string
   - Length should be reasonable (e.g., less than 1000 characters)

2. **Description Validation**:
   - Optional field
   - If provided, must be a string
   - Length should be reasonable (e.g., less than 10000 characters)

3. **ID Validation**:
   - Must be a positive integer
   - Must be unique within the collection
   - Auto-generated and read-only

4. **Completed Validation**:
   - Must be a boolean value
   - Default value is False

## State Transitions

### Task Completion Status

- **Initial State**: completed = False
- **Transition to Complete**: When user toggles completion status on an incomplete task
- **Transition to Incomplete**: When user toggles completion status on a completed task

## In-Memory Storage Structure

The application will maintain tasks in memory using a dictionary where:
- Keys are task IDs (integers)
- Values are task objects (dictionaries with the attributes defined above)

Example structure:
```python
tasks = {
    1: {
        "id": 1,
        "title": "Buy groceries",
        "description": "Milk, bread, eggs, fruits",
        "completed": False
    },
    2: {
        "id": 2,
        "title": "Call mom",
        "description": "Catch up on family news",
        "completed": True
    }
}
```

## Operations

### Create Task
- Generate a new unique ID
- Validate title is not empty
- Set completed to False by default
- Add to the tasks collection

### Read Task(s)
- Retrieve single task by ID
- Retrieve all tasks

### Update Task
- Validate task exists by ID
- Allow updating title and description
- Preserve ID and creation timestamp

### Delete Task
- Validate task exists by ID
- Remove from tasks collection

### Toggle Completion
- Validate task exists by ID
- Flip the completed status