# Implementation Plan: In-Memory Python Todo Console Application

**Branch**: `001-todo-console-app` | **Date**: 2025-12-28 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `specs/001-todo-console-app/spec.md`

## Summary

Implement a command-line todo application in Python that allows users to add, view, update, delete, and toggle completion status of tasks. All data is stored in-memory only (no persistence). The application uses a menu-driven interface for beginner accessibility and follows spec-driven development principles.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (standard library only)
**Storage**: In-memory (dict-based)
**Testing**: Manual CLI testing (no automated test framework for Phase One)
**Target Platform**: Any system with Python 3.13+
**Project Type**: Single project
**Performance Goals**: N/A (simple CLI app)
**Constraints**: No third-party libraries, single entry point (main.py)
**Scale/Scope**: Hundreds of tasks max (in-memory limitation)

## Constitution Check

*GATE: Must pass before implementation.*

| Principle | Check | Status |
|-----------|-------|--------|
| I. Spec-Driven Development | All features traced to spec requirements | ✅ Pass |
| II. Simplicity and Clarity | Beginner-friendly code, clear naming | ✅ Pass |
| III. Deterministic Behavior | Auto-increment IDs, no randomness | ✅ Pass |
| IV. Separation of Concerns | Three layers: CLI, TaskManager, Task | ✅ Pass |
| V. Defensive Input Handling | Validation at CLI layer, try-except | ✅ Pass |
| VI. In-Memory Constraint | Dict storage, no file I/O | ✅ Pass |

## Project Structure

### Documentation (this feature)

```text
specs/001-todo-console-app/
├── spec.md              # Feature specification
├── plan.md              # This file (implementation plan)
├── research.md          # Phase 0 technical research
├── data-model.md        # Entity definitions
├── quickstart.md        # User guide
├── checklists/
│   └── requirements.md  # Spec quality checklist
└── tasks.md             # Phase 2 output (/sp.tasks command)
```

### Source Code (repository root)

```text
main.py                  # Single entry point (FR-014)
```

**Structure Decision**: Single-file implementation for Phase One simplicity. All components (Task dataclass, TaskManager class, CLI functions, main loop) are in `main.py`. This aligns with Constitution Principle II (Simplicity) and the beginner-friendly target audience.

**Future Consideration**: If the codebase grows beyond ~300 lines, consider splitting into:
```text
src/
├── models/
│   └── task.py          # Task dataclass
├── services/
│   └── task_manager.py  # TaskManager class
└── cli/
    └── handlers.py      # CLI functions

main.py                  # Entry point (imports from src/)
```

## Architecture

### Component Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                     main.py (Entry Point)                   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────────────────────────────────────────────┐   │
│  │              CLI Layer (Interaction)                 │   │
│  │  - show_menu()           Display menu options        │   │
│  │  - get_menu_choice()     Get validated choice        │   │
│  │  - get_task_id_input()   Get validated task ID       │   │
│  │  - get_text_input()      Get text with validation    │   │
│  │  - display_tasks()       Format and show task list   │   │
│  │  - handle_add_task()     Add task workflow           │   │
│  │  - handle_view_tasks()   View tasks workflow         │   │
│  │  - handle_update_task()  Update task workflow        │   │
│  │  - handle_delete_task()  Delete task workflow        │   │
│  │  - handle_toggle()       Toggle complete workflow    │   │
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
│  │  - id: int           (auto-incremented, immutable)   │   │
│  │  - title: str        (required, non-empty)           │   │
│  │  - description: str  (optional, default="")          │   │
│  │  - completed: bool   (default=False)                 │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Control Flow

```
┌────────────────┐
│ Application    │
│ Start          │
└───────┬────────┘
        │
        ▼
┌────────────────┐
│ Initialize     │
│ TaskManager()  │
└───────┬────────┘
        │
        ▼
┌────────────────┐◄──────────────────────────────┐
│ Show Menu      │                               │
└───────┬────────┘                               │
        │                                        │
        ▼                                        │
┌────────────────┐                               │
│ Get User       │                               │
│ Choice         │                               │
└───────┬────────┘                               │
        │                                        │
        ▼                                        │
┌────────────────┐     ┌──────────────────┐     │
│ Choice = 6?    │─Yes─►│ Print "Goodbye!" │     │
│ (Exit)         │     │ Exit Application │     │
└───────┬────────┘     └──────────────────┘     │
        │ No                                     │
        ▼                                        │
┌────────────────┐                               │
│ Dispatch to    │                               │
│ Handler        │                               │
│ (1-5)          │                               │
└───────┬────────┘                               │
        │                                        │
        ▼                                        │
┌────────────────┐                               │
│ Execute        │                               │
│ Operation      │                               │
└───────┬────────┘                               │
        │                                        │
        └────────────────────────────────────────┘
```

## Implementation Order

Based on spec priorities and dependencies:

### Phase 1: Foundation
1. **Task dataclass** - Data model (no dependencies)
2. **TaskManager class** - Business logic (depends on Task)

### Phase 2: Core Features (P1 User Stories)
3. **Add task** - US2 (depends on TaskManager)
4. **View tasks** - US1 (depends on TaskManager)

### Phase 3: Extended Features (P2 User Stories)
5. **Toggle complete** - US3 (depends on TaskManager)
6. **Update task** - US4 (depends on TaskManager)

### Phase 4: Complete Feature Set (P3 User Stories)
7. **Delete task** - US5 (depends on TaskManager)

### Phase 5: Integration
8. **Main menu and control loop** - Ties everything together
9. **Error handling wrapper** - Top-level exception handling

## Key Design Decisions

### Decision 1: Task Data Structure

**Choice**: Python `dataclass`

**Alternatives Considered**:
- Plain dictionary: Simpler but no type hints or validation
- NamedTuple: Immutable, awkward for mutable `completed` field
- Custom class: More boilerplate than needed

**Rationale**: Dataclass provides type hints, default values, and clean syntax while remaining beginner-readable. Available in stdlib since Python 3.7.

### Decision 2: ID Generation Strategy

**Choice**: Auto-increment integer counter

**Alternatives Considered**:
- UUID: Overkill, hard to type
- List index: IDs would change on delete (violates FR-012)
- Timestamp: Not user-friendly

**Rationale**: Sequential integers are user-friendly and match spec requirements (FR-002, FR-012).

### Decision 3: CLI Interaction Style

**Choice**: Menu-driven with numbered options

**Alternatives Considered**:
- Command-based (e.g., `add "task"`): Steeper learning curve
- Hybrid: More complex to implement

**Rationale**: Spec assumption states "Menu-based interaction is preferred for beginner accessibility."

### Decision 4: Error Handling Approach

**Choice**: Validation at CLI layer + try-except wrapper

**Strategy**:
1. Validate input before calling business logic
2. Business logic returns bool/None for expected failures
3. Top-level try-except catches unexpected exceptions

**Rationale**: Prevents crashes (FR-011) while keeping code simple.

### Decision 5: Storage Structure

**Choice**: `dict[int, Task]` keyed by task ID

**Alternatives Considered**:
- `list[Task]`: O(n) lookup, index != ID after deletion

**Rationale**: O(1) lookup by ID, maintains ID stability after deletions.

## Testing Strategy

### Manual CLI Validation

| Test Case | Input | Expected Output | Acceptance Criteria |
|-----------|-------|-----------------|---------------------|
| Add task with title | `2`, `"Buy milk"`, `""` | "Task added successfully! (ID: 1)" | FR-004, SC-001 |
| Add task with description | `2`, `"Buy milk"`, `"2% milk"` | "Task added successfully! (ID: 2)" | FR-004 |
| Add task empty title | `2`, `""` | "Error: Task title cannot be empty." | FR-010, SC-008 |
| View empty list | `1` | "No tasks yet..." | US1 scenario 1 |
| View tasks | `1` (after adding) | Task list with IDs, status | FR-005, SC-002 |
| Toggle to complete | `5`, `1` | "Task marked as complete!" | US3 scenario 1 |
| Toggle to incomplete | `5`, `1` (again) | "Task marked as incomplete!" | US3 scenario 2 |
| Toggle invalid ID | `5`, `999` | "Error: No task found with ID 999." | US3 scenario 3 |
| Update title | `3`, `1`, `"New title"`, `""` | "Task updated successfully!" | US4 scenario 1 |
| Update description | `3`, `1`, `""`, `"New desc"` | "Task updated successfully!" | US4 scenario 2 |
| Update empty title | `3`, `1`, `""`, skip | Title unchanged | US4 scenario 3 |
| Delete task | `4`, `1` | "Task deleted successfully!" | US5 scenario 1 |
| Delete invalid ID | `4`, `999` | "Error: No task found with ID 999." | US5 scenario 3 |
| Invalid menu choice | `9` | "Invalid choice. Please select 1-6." | FR-010 |
| Non-numeric ID | `5`, `"abc"` | "Error: Please enter a valid number." | Edge case |
| Negative ID | `5`, `-1` | "Error: Task ID must be a positive number." | Edge case |
| Exit | `6` | "Goodbye!" | - |

### Edge Case Testing

| Scenario | Test | Expected |
|----------|------|----------|
| Empty list operations | View, update, delete on empty | Appropriate messages |
| ID persistence | Add 3 tasks, delete ID 2, add new | New task gets ID 4, not 2 |
| Special characters | Add task with `@#$%^&*()` | Accepts and displays correctly |
| Very long title | Add 500-char title | Accepts and displays (no truncation) |
| Whitespace-only title | Add `"   "` | Treated as empty, rejected |

### Regression Checklist

After any code change, verify:
- [ ] All 5 features work independently
- [ ] Task IDs remain consistent (FR-012)
- [ ] No crashes on any input (FR-011)
- [ ] Error messages are clear (SC-008)
- [ ] Menu displays correctly

## Complexity Tracking

> No complexity violations to justify. Implementation follows simplest viable approach.

## Quality Validation Plan

### Success Criteria Verification

| Criterion | Verification Method |
|-----------|---------------------|
| SC-001: Add task < 30s | Manual timing test |
| SC-002: Single-screen display | Visual inspection |
| SC-003: Operations < 15s | Manual timing test |
| SC-004: 100% graceful recovery | Run all edge case tests |
| SC-005: Independent features | Test each feature in isolation |
| SC-006: Consistent IDs | Verify after add/delete cycles |
| SC-007: Visual indicators | Inspect [ ] and [x] display |
| SC-008: Clear error messages | Review all error scenarios |

### Acceptance Test Sequence

1. Start application
2. Verify empty list message
3. Add 3 tasks (with and without descriptions)
4. Verify task list displays correctly
5. Toggle completion on task 2
6. Update title on task 1
7. Delete task 3
8. Add new task, verify ID is 4 (not 3)
9. Test all error scenarios
10. Exit cleanly

## References

- Feature Spec: [spec.md](./spec.md)
- Research: [research.md](./research.md)
- Data Model: [data-model.md](./data-model.md)
- User Guide: [quickstart.md](./quickstart.md)
- Constitution: [.specify/memory/constitution.md](../../.specify/memory/constitution.md)
