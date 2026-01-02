# Data Model for In-Memory Python Console Todo App

## Task Entity

**Structure**:
```python
{
    "id": int,           # Zero-based index in the task list
    "description": str,  # The task description text
    "completed": bool    # Whether the task is marked as complete
}
```

**Validation Rules**:
- `id` must be a non-negative integer corresponding to list index
- `description` must be a non-empty string
- `completed` must be a boolean value (default: False)

**State Transitions**:
- `completed` can transition from `False` to `True` (mark as complete)
- `completed` can transition from `True` to `False` (mark as incomplete)

## Task List Entity

**Structure**:
- A Python list containing Task entities
- Maintains order of task creation
- Dynamically grows and shrinks as tasks are added/removed

**Operations**:
- Add: Append new Task to the end of the list
- Read: Access Task by index
- Update: Modify Task properties by index
- Delete: Remove Task by index
- List: Display all Tasks in the list