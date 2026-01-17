# CLI Contracts: Phase I – In-Memory Python Console Todo Application

This document defines the command-line interface for the todo application.

## Main Menu
The application will present the user with the following options:
1. Add a new task
2. View all tasks
3. Update a task
4. Mark a task as complete
5. Delete a task
6. Exit

## Commands

### 1. Add a new task
- **Input**: The user selects option 1, then provides a string for the task title when prompted.
- **Output**:
    - Success: "Task added successfully."
    - Error (empty title): "Task title cannot be empty."

### 2. View all tasks
- **Input**: The user selects option 2.
- **Output**:
    - A numbered list of all tasks, with their completion status. Example:
        ```
        1. [X] Buy milk
        2. [ ] Write a blog post
        ```
    - If there are no tasks: "No tasks found."

### 3. Update a task
- **Input**:
    1. The user selects option 3.
    2. The user provides the number of the task to update.
    3. The user provides the new title for the task.
- **Output**:
    - Success: "Task updated successfully."
    - Error (invalid task number): "Invalid task number."
    - Error (empty title): "Task title cannot be empty."

### 4. Mark a task as complete
- **Input**:
    1. The user selects option 4.
    2. The user provides the number of the task to mark as complete.
- **Output**:
    - Success: "Task marked as complete."
    - Error (invalid task number): "Invalid task number."

### 5. Delete a task
- **Input**:
    1. The user selects option 5.
    2. The user provides the number of the task to delete.
- **Output**:
    - Success: "Task deleted successfully."
    - Error (invalid task number): "Invalid task number."

### 6. Exit
- **Input**: The user selects option 6.
- **Output**: The application terminates.
