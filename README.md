# Todo CLI App

A console-based Todo application built with Python, following Spec-Driven Development principles.

## Overview

This application allows users to manage their tasks through a simple command-line interface. All tasks are stored in memory and will be lost when the application exits.

## Features

- Add new tasks with titles and optional descriptions
- View all tasks with their completion status
- Update existing tasks
- Delete tasks
- Toggle task completion status
- Input validation and error handling

## Requirements

- Python 3.13 or higher

## Installation

1. Clone the repository
2. Navigate to the project directory
3. Run the application with Python:

```bash
python src/cli/main.py
```

## Usage

The application presents a menu with the following options:

1. Add Task - Create a new task
2. View Tasks - See all tasks with their status
3. Update Task - Modify an existing task
4. Delete Task - Remove a task
5. Toggle Complete - Change task completion status
6. Exit - Quit the application

## Architecture

The application follows a clean architecture pattern:

- `src/models/` - Data models (Task entity)
- `src/services/` - Business logic (TaskService)
- `src/cli/` - User interface (main application)
- `src/lib/` - Utilities (validators, errors, formatters)
- `tests/` - Unit and integration tests

## Testing

Run the unit tests with:

```bash
python -m unittest discover tests/unit
```

## Contributing

This project follows Spec-Driven Development. All changes to behavior should be made through specification updates, followed by code generation.

## License

This project is licensed under the MIT License.