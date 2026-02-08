# Research: Todo CLI App

**Feature**: Todo CLI App
**Date**: 2026-01-19
**Status**: Completed

## Overview

This document captures the research conducted for implementing the Todo CLI App, focusing on resolving all "NEEDS CLARIFICATION" items and establishing best practices for the project.

## Research Tasks and Findings

### 1. Python Console Application Best Practices

**Decision**: Use built-in Python input/output functions for console interaction
**Rationale**: Since the app is console-first and must use only built-in libraries, we'll use `input()` for user input and `print()` for output. This aligns with the constraint of no external dependencies.
**Alternatives considered**: Third-party CLI libraries like Click or Typer were considered but rejected due to the constraint of using only built-in libraries.

### 2. In-Memory Data Storage Implementation

**Decision**: Use Python dictionaries and lists for in-memory storage
**Rationale**: Python's built-in data structures (dict for task objects, list for task collection) provide all necessary functionality for storing tasks in memory without external dependencies.
**Alternatives considered**: Using classes with attributes, named tuples, or other structures. Standard dict/list combination was chosen for simplicity and clarity.

### 3. Task ID Auto-Increment Strategy

**Decision**: Use a simple counter variable that increments with each new task
**Rationale**: A module-level variable that starts at 1 and increments with each new task creation ensures unique IDs without complexity.
**Alternatives considered**: Using UUIDs or timestamps as IDs. Simple counter was chosen to match the requirement of integer IDs that auto-increment.

### 4. Input Validation Approach

**Decision**: Implement validation functions for each input type
**Rationale**: Separate validation functions for menu selection, task IDs, titles, and descriptions provide clear error handling and maintainability.
**Alternatives considered**: Inline validation vs. dedicated functions. Dedicated functions were chosen for better separation of concerns.

### 5. Error Handling Strategy

**Decision**: Use try-catch blocks for input conversion and custom error messages for business logic
**Rationale**: Python's exception handling combined with custom validation provides robust error handling that prevents crashes while providing clear feedback.
**Alternatives considered**: Defensive programming vs. exception handling. A combination of both was chosen for comprehensive error coverage.

### 6. Application Loop Structure

**Decision**: Implement a while loop that continues until the user selects "Exit"
**Rationale**: A simple while loop with conditional breaks for each menu option provides the required continuous operation until user exit.
**Alternatives considered**: Using recursion vs. loops. Loops were chosen for better performance and avoiding potential stack overflow issues.

## Technology Stack Confirmation

- **Language**: Python 3.13+ (as specified in requirements)
- **Dependencies**: Only built-in Python libraries (to satisfy no-external-dependencies constraint)
- **Data Structures**: Dictionary for tasks (with ID as key) and lists where appropriate
- **Validation**: Custom validation functions using Python's built-in string and type checking methods