# Phase 0 Research: In-Memory Python Todo Console Application

**Date**: 2025-12-28
**Feature**: 001-todo-console-app
**Status**: Complete

## Research Summary

This document captures technical research and design decisions for the Python Todo Console Application. Given the constrained scope (stdlib only, in-memory, CLI), research focuses on Python idioms and design patterns rather than external libraries.

## Technical Decisions

### 1. Task Data Structure: Dictionary vs. Dataclass

**Options Considered**:

| Option | Pros | Cons |
|--------|------|------|
| Plain Dictionary | Simple, no imports, beginner-friendly | No type hints, no validation, magic strings |
| Dataclass | Type hints, immutable id, clean syntax | Requires Python 3.7+ (we have 3.13+) |
| NamedTuple | Immutable, lightweight | Awkward for mutable `completed` field |
| Custom Class | Full control, encapsulation | More boilerplate for simple use case |

**Decision**: **Dataclass**

**Rationale**: Python 3.13+ is required, so `dataclasses` is available in stdlib. Dataclasses provide:
- Clear field definitions with type hints
- Default values (`completed=False`)
- Automatic `__repr__` for debugging
- Beginner-readable syntax
- Aligns with Constitution Principle II (Simplicity and Clarity)

```python
from dataclasses import dataclass, field

@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    completed: bool = False
```

### 2. Task ID Generation: Auto-Increment Strategy

**Options Considered**:

| Option | Pros | Cons |
|--------|------|------|
| UUID | Globally unique, no collision | Overkill, hard to type, not user-friendly |
| Auto-increment counter | Simple, predictable, user-friendly | Must track "next ID" state |
| List index | No extra state | IDs change on delete (spec violation) |
| Timestamp-based | Unique, sortable | Hard to type, not beginner-friendly |

**Decision**: **Auto-increment integer counter**

**Rationale**:
- FR-002 requires "unique, auto-incremented integer ID starting from 1"
- FR-012 requires "deleted IDs are not reused"
- Simple counter (`next_id`) increments on each add, never decrements
- Aligns with Constitution Principle III (Deterministic Behavior)

```python
class TaskManager:
    def __init__(self):
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        task = Task(id=self._next_id, title=title, description=description)
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task
```

### 3. In-Memory Storage: Dictionary vs. List

**Options Considered**:

| Option | Pros | Cons |
|--------|------|------|
| List[Task] | Simple iteration | O(n) lookup by ID, index != ID |
| Dict[int, Task] | O(1) lookup by ID | Slightly more complex iteration |

**Decision**: **Dict[int, Task]**

**Rationale**:
- Most operations require lookup by ID (update, delete, toggle)
- Dictionary keys preserve ID stability after deletions
- Iteration via `.values()` is straightforward
- Aligns with Constitution Principle VI (In-Memory Constraint) - simple structure

### 4. CLI Interaction Style: Menu-Driven vs. Command-Based

**Options Considered**:

| Option | Pros | Cons |
|--------|------|------|
| Menu-driven (numbered options) | Beginner-friendly, discoverable | More prompts per action |
| Command-based (e.g., `add "task"`) | Faster for experts | Steeper learning curve |
| Hybrid (menu + shortcuts) | Flexible | More complex to implement |

**Decision**: **Menu-driven (numbered options)**

**Rationale**:
- Spec Assumptions: "Menu-based interaction is preferred for beginner accessibility"
- Target audience: "Beginner to intermediate Python learners"
- Aligns with Constitution Principle II (Simplicity and Clarity)
- Clear prompts satisfy FR-013

**Menu Structure**:
```
=== Todo Application ===
1. View tasks
2. Add task
3. Update task
4. Delete task
5. Toggle complete
6. Exit
Choose option (1-6):
```

### 5. Error Handling Approach

**Strategy**: Try-except with user-friendly messages

**Patterns**:
1. **Input validation at CLI layer** - validate before calling business logic
2. **Business logic returns result/error** - no exceptions for expected failures
3. **Catch unexpected exceptions at top level** - prevent crashes (FR-011)

```python
def get_task_id_input(prompt: str) -> int | None:
    """Returns valid integer ID or None if invalid."""
    try:
        value = input(prompt).strip()
        task_id = int(value)
        if task_id < 1:
            print("Error: Task ID must be a positive number.")
            return None
        return task_id
    except ValueError:
        print("Error: Please enter a valid number.")
        return None
```

**Error Messages** (aligned with SC-008):
- "Error: Task ID must be a positive number."
- "Error: No task found with ID {id}."
- "Error: Task title cannot be empty."
- "Error: Please enter a valid number."

### 6. Application Control Loop

**Pattern**: Simple while loop with menu dispatch

```python
def main():
    manager = TaskManager()

    while True:
        show_menu()
        choice = get_menu_choice()

        if choice == "1":
            view_tasks(manager)
        elif choice == "2":
            add_task(manager)
        # ... etc
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-6.")
```

**Rationale**:
- Single entry point (FR-014)
- Clear control flow
- Easy to test individual handlers
- Aligns with Constitution Principle IV (Separation of Concerns)

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                     main.py (Entry Point)                   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────────────────────────────────────────────┐   │
│  │              CLI Layer (Interaction)                 │   │
│  │  - show_menu()                                       │   │
│  │  - get_menu_choice()                                 │   │
│  │  - get_task_id_input()                               │   │
│  │  - display_tasks()                                   │   │
│  │  - display_error() / display_success()               │   │
│  └────────────────────────┬────────────────────────────┘   │
│                           │                                 │
│                           ▼                                 │
│  ┌─────────────────────────────────────────────────────┐   │
│  │            TaskManager (Business Logic)              │   │
│  │  - add_task(title, description) -> Task              │   │
│  │  - get_all_tasks() -> list[Task]                     │   │
│  │  - get_task(id) -> Task | None                       │   │
│  │  - update_task(id, title, description) -> bool       │   │
│  │  - delete_task(id) -> bool                           │   │
│  │  - toggle_complete(id) -> bool                       │   │
│  └────────────────────────┬────────────────────────────┘   │
│                           │                                 │
│                           ▼                                 │
│  ┌─────────────────────────────────────────────────────┐   │
│  │              Task (Data Model)                       │   │
│  │  @dataclass                                          │   │
│  │  - id: int                                           │   │
│  │  - title: str                                        │   │
│  │  - description: str                                  │   │
│  │  - completed: bool                                   │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

## Constitution Compliance Verification

| Principle | Compliance | Notes |
|-----------|------------|-------|
| I. Spec-Driven Development | ✅ | All features traced to FR-001 through FR-015 |
| II. Simplicity and Clarity | ✅ | Dataclass, simple functions, clear naming |
| III. Deterministic Behavior | ✅ | Auto-increment IDs, no randomness |
| IV. Separation of Concerns | ✅ | Three layers: CLI, TaskManager, Task |
| V. Defensive Input Handling | ✅ | Validation at CLI layer, try-except wrapper |
| VI. In-Memory Constraint | ✅ | Dict storage, no persistence |

## Open Questions (Resolved)

1. **Q: Should description be prompted separately or on same line?**
   A: Separate prompts for clarity (beginner-friendly)

2. **Q: Should update allow partial updates (title OR description)?**
   A: Yes, per spec "title and/or description" - prompt for each, allow empty to skip

3. **Q: Should delete require confirmation?**
   A: No, keep simple for Phase One (can add in future phase)

## References

- Feature Spec: `specs/001-todo-console-app/spec.md`
- Constitution: `.specify/memory/constitution.md`
- Python dataclasses: https://docs.python.org/3/library/dataclasses.html
