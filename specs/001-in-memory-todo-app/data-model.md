# Data Model: Phase I – In-Memory Python Console Todo Application

## Task

### Fields
- **id**: `int` - A unique identifier for the task.
- **title**: `str` - The description of the task.
- **completed**: `bool` - The completion status of the task. Defaults to `False`.

### Validation Rules
- The `title` cannot be empty.

### State Transitions
- A task is created with `completed` as `False`.
- The `completed` status can be changed from `False` to `True`.
