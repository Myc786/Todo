# Data Model: In-Memory Python Todo Console Application

**Date**: 2025-12-28
**Feature**: 001-todo-console-app

## Entity: Task

A Task represents a single todo item in the application.

### Attributes

| Attribute | Type | Required | Default | Constraints | Description |
|-----------|------|----------|---------|-------------|-------------|
| `id` | `int` | Yes | Auto-generated | Positive integer, unique, immutable | Unique identifier assigned at creation |
| `title` | `str` | Yes | - | Non-empty string | Brief description of what needs to be done |
| `description` | `str` | No | `""` | Any string (may be empty) | Additional details about the task |
| `completed` | `bool` | Yes | `False` | `True` or `False` | Whether the task has been completed |

### Data Representation

```python
from dataclasses import dataclass

@dataclass
class Task:
    """Represents a single todo item.

    Attributes:
        id: Unique identifier (auto-incremented, immutable after creation)
        title: Brief description of the task (required, non-empty)
        description: Additional details (optional)
        completed: Whether the task is done (defaults to False)
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False
```

### Identity and Uniqueness

- **Primary Key**: `id` field
- **Generation**: Auto-incremented integer starting from 1
- **Immutability**: `id` cannot be changed after task creation
- **Reuse Policy**: Deleted IDs are NOT reused; counter always increments

### State Transitions

```
                    ┌──────────────────┐
                    │     Created      │
                    │ (completed=False)│
                    └────────┬─────────┘
                             │
              ┌──────────────┼──────────────┐
              │              │              │
              ▼              ▼              ▼
        ┌──────────┐  ┌──────────┐  ┌──────────┐
        │  Update  │  │  Toggle  │  │  Delete  │
        │  title/  │  │ complete │  │  (final) │
        │   desc   │  │          │  │          │
        └──────────┘  └────┬─────┘  └──────────┘
                           │
                           ▼
                    ┌──────────────────┐
                    │    Completed     │
                    │ (completed=True) │
                    └────────┬─────────┘
                             │
                             ▼
                    ┌──────────────────┐
                    │  Toggle back to  │
                    │    incomplete    │
                    └──────────────────┘
```

### Validation Rules

| Rule | Enforcement | Error Message |
|------|-------------|---------------|
| Title must be non-empty | On add/update | "Error: Task title cannot be empty." |
| ID must be positive integer | On lookup | "Error: Task ID must be a positive number." |
| ID must exist | On update/delete/toggle | "Error: No task found with ID {id}." |

## Storage: TaskManager

The TaskManager class encapsulates in-memory storage and business operations.

### Internal State

```python
class TaskManager:
    _tasks: dict[int, Task]  # Maps task ID to Task object
    _next_id: int            # Next ID to assign (starts at 1)
```

### Operations

| Operation | Signature | Returns | Side Effects |
|-----------|-----------|---------|--------------|
| Add task | `add_task(title: str, description: str = "") -> Task` | New Task object | Increments `_next_id`, adds to `_tasks` |
| Get all | `get_all_tasks() -> list[Task]` | List of all tasks | None |
| Get one | `get_task(task_id: int) -> Task \| None` | Task or None | None |
| Update | `update_task(task_id: int, title: str \| None, description: str \| None) -> bool` | Success boolean | Modifies task in place |
| Delete | `delete_task(task_id: int) -> bool` | Success boolean | Removes from `_tasks` |
| Toggle | `toggle_complete(task_id: int) -> bool` | Success boolean | Flips `completed` flag |

### Data Lifecycle

```
Application Start
       │
       ▼
┌──────────────────┐
│ TaskManager()    │
│ _tasks = {}      │
│ _next_id = 1     │
└────────┬─────────┘
         │
         │ (user interactions)
         │
         ▼
┌──────────────────┐
│ Runtime State    │
│ _tasks = {       │
│   1: Task(...),  │
│   2: Task(...),  │
│   ...            │
│ }                │
│ _next_id = N+1   │
└────────┬─────────┘
         │
         │ (user exits)
         │
         ▼
┌──────────────────┐
│ Data Lost        │
│ (expected for    │
│  Phase One)      │
└──────────────────┘
```

## Display Format

### Task List View

```
=== Your Tasks ===

[1] [ ] Buy groceries
    Get milk, eggs, and bread

[2] [x] Write report
    Q4 summary for the team

[3] [ ] Call dentist

=== 3 task(s) total ===
```

### Empty List View

```
=== Your Tasks ===

No tasks yet. Add one to get started!
```

### Status Indicators

| Status | Indicator | Display |
|--------|-----------|---------|
| Incomplete | `[ ]` | Task not done |
| Complete | `[x]` | Task finished |

## Relationships

This Phase One implementation has a single entity (Task) with no relationships.

**Future Considerations** (out of scope for Phase One):
- Task categories/tags (many-to-many)
- Task priorities (enum attribute)
- Due dates (datetime attribute)
- Subtasks (self-referential)
