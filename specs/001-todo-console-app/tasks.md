# Tasks: In-Memory Python Todo Console Application

**Input**: Design documents from `/specs/001-todo-console-app/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md, research.md, quickstart.md

**Tests**: Manual CLI testing only (no automated tests per plan.md)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single file project**: All code in `main.py` at repository root
- No `src/` or `tests/` directories (Phase One simplicity)

---

## Phase 1: Setup

**Purpose**: Create the project entry point file

- [x] T001 Create main.py with module docstring and imports (dataclasses) in main.py

**Checkpoint**: Empty main.py exists with proper structure

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core data model and business logic that ALL user stories depend on

**CRITICAL**: No user story work can begin until this phase is complete

- [x] T002 Implement Task dataclass with id, title, description, completed fields in main.py
- [x] T003 Implement TaskManager class with _tasks dict and _next_id counter in main.py
- [x] T004 Implement TaskManager.get_task(task_id) method returning Task or None in main.py
- [x] T005 Implement TaskManager.get_all_tasks() method returning list[Task] in main.py

**Checkpoint**: Foundation ready - Task and TaskManager core structure complete

---

## Phase 3: User Story 1 - View Task List (Priority: P1)

**Goal**: Users can view all tasks with ID, title, and completion status

**Independent Test**: Run app, manually add tasks via Python REPL, call display function to verify output format

### Implementation for User Story 1

- [x] T006 [US1] Implement display_tasks(tasks) function to format and print task list in main.py
- [x] T007 [US1] Implement handle_view_tasks(manager) handler that calls get_all_tasks and display_tasks in main.py
- [x] T008 [US1] Add empty list message "No tasks yet. Add one to get started!" in display_tasks in main.py

**Checkpoint**: User Story 1 complete - can view tasks (empty and populated lists)

---

## Phase 4: User Story 2 - Add Task (Priority: P1)

**Goal**: Users can add new tasks with title and optional description

**Independent Test**: Run app, add task, verify task appears in list with correct ID

### Implementation for User Story 2

- [x] T009 [US2] Implement TaskManager.add_task(title, description) method in main.py
- [x] T010 [US2] Implement get_text_input(prompt, required) helper for text input validation in main.py
- [x] T011 [US2] Implement handle_add_task(manager) handler with title/description prompts in main.py
- [x] T012 [US2] Add empty title validation with error message in handle_add_task in main.py

**Checkpoint**: User Story 2 complete - can add tasks with validation

---

## Phase 5: User Story 3 - Mark Task Complete/Incomplete (Priority: P2)

**Goal**: Users can toggle task completion status by ID

**Independent Test**: Add task, toggle status, verify [x] vs [ ] indicator changes

### Implementation for User Story 3

- [x] T013 [US3] Implement TaskManager.toggle_complete(task_id) method returning bool in main.py
- [x] T014 [US3] Implement get_task_id_input(prompt) helper for ID validation in main.py
- [x] T015 [US3] Implement handle_toggle(manager) handler with ID prompt and feedback in main.py
- [x] T016 [US3] Add "task not found" error handling in handle_toggle in main.py

**Checkpoint**: User Story 3 complete - can toggle task completion status

---

## Phase 6: User Story 4 - Update Task (Priority: P2)

**Goal**: Users can update task title and/or description by ID

**Independent Test**: Add task, update title, verify change persists in list view

### Implementation for User Story 4

- [x] T017 [US4] Implement TaskManager.update_task(task_id, title, description) method in main.py
- [x] T018 [US4] Implement handle_update_task(manager) handler with ID and field prompts in main.py
- [x] T019 [US4] Add "keep current value" logic when user presses Enter without input in main.py
- [x] T020 [US4] Add empty title validation (cannot update to empty) in handle_update_task in main.py

**Checkpoint**: User Story 4 complete - can update task details

---

## Phase 7: User Story 5 - Delete Task (Priority: P3)

**Goal**: Users can delete tasks by ID

**Independent Test**: Add tasks, delete one by ID, verify it no longer appears in list

### Implementation for User Story 5

- [x] T021 [US5] Implement TaskManager.delete_task(task_id) method returning bool in main.py
- [x] T022 [US5] Implement handle_delete_task(manager) handler with ID prompt in main.py
- [x] T023 [US5] Add "task not found" error handling in handle_delete_task in main.py

**Checkpoint**: User Story 5 complete - can delete tasks

---

## Phase 8: Integration & Polish

**Purpose**: Main menu, control loop, and error handling wrapper

- [x] T024 Implement show_menu() function displaying numbered options 1-6 in main.py
- [x] T025 Implement get_menu_choice() function with input validation in main.py
- [x] T026 Implement main() function with TaskManager init and while loop in main.py
- [x] T027 Add menu dispatch logic (if/elif) calling appropriate handlers in main() in main.py
- [x] T028 Add exit option (choice 6) with "Goodbye!" message in main() in main.py
- [x] T029 Add invalid menu choice error message in main() in main.py
- [x] T030 Add top-level try-except wrapper in main() to prevent crashes in main.py
- [x] T031 Add if __name__ == "__main__": main() entry point guard in main.py
- [x] T032 Manual validation: run quickstart.md example session to verify all features in main.py

**Checkpoint**: Application complete - all features integrated and working

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - start immediately
- **Foundational (Phase 2)**: Depends on Phase 1 - BLOCKS all user stories
- **User Stories (Phases 3-7)**: All depend on Phase 2 completion
  - US1 and US2 can run in parallel (both P1, no cross-dependencies)
  - US3, US4, US5 can run after Phase 2 (may run parallel if separate developers)
- **Integration (Phase 8)**: Depends on all user stories being complete

### User Story Dependencies

- **US1 (View)**: Depends on TaskManager.get_all_tasks() from Phase 2
- **US2 (Add)**: Depends on TaskManager core from Phase 2
- **US3 (Toggle)**: Depends on TaskManager.get_task() from Phase 2
- **US4 (Update)**: Depends on TaskManager.get_task() from Phase 2
- **US5 (Delete)**: Depends on TaskManager core from Phase 2

### Within Each Phase

- Tasks are ordered by dependency (e.g., TaskManager method before handler)
- No [P] markers in this project because all code is in single file (main.py)
- Sequential execution required to avoid merge conflicts

---

## Implementation Strategy

### MVP First (User Stories 1 + 2 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: User Story 1 (View)
4. Complete Phase 4: User Story 2 (Add)
5. **STOP and VALIDATE**: Can add and view tasks
6. Minimal integration (show_menu, main loop with options 1, 2, 6)

### Full Implementation (All Stories)

1. Complete Phases 1-4 (Setup + Foundation + US1 + US2)
2. Complete Phase 5: User Story 3 (Toggle)
3. Complete Phase 6: User Story 4 (Update)
4. Complete Phase 7: User Story 5 (Delete)
5. Complete Phase 8: Integration
6. Run full quickstart.md validation

### Incremental Delivery

Each user story phase adds a working feature:
- After Phase 4: MVP with add + view
- After Phase 5: Can track completion
- After Phase 6: Can edit mistakes
- After Phase 7: Can clean up list
- After Phase 8: Full polished application

---

## Manual Testing Checklist

After each phase, verify:

### After Phase 2 (Foundational)
- [ ] Task dataclass can be instantiated
- [ ] TaskManager initializes with empty dict and next_id=1

### After Phase 3 (US1: View)
- [ ] Empty list shows "No tasks yet" message
- [ ] Task list shows ID, status indicator, title, description

### After Phase 4 (US2: Add)
- [ ] Can add task with title only
- [ ] Can add task with title and description
- [ ] IDs increment correctly (1, 2, 3...)
- [ ] Empty title shows error message

### After Phase 5 (US3: Toggle)
- [ ] Can toggle task to complete [x]
- [ ] Can toggle back to incomplete [ ]
- [ ] Invalid ID shows error message

### After Phase 6 (US4: Update)
- [ ] Can update title
- [ ] Can update description
- [ ] Press Enter keeps current value
- [ ] Empty title update shows error

### After Phase 7 (US5: Delete)
- [ ] Can delete task by ID
- [ ] Task disappears from list
- [ ] Invalid ID shows error message
- [ ] IDs are not reused after delete

### After Phase 8 (Integration)
- [ ] Menu displays correctly
- [ ] All options (1-6) work
- [ ] Invalid menu choice shows error
- [ ] Exit prints "Goodbye!"
- [ ] App never crashes on any input

---

## Notes

- All tasks modify single file (main.py) - no parallel execution
- Manual testing only (no pytest or unittest)
- Commit after each completed phase
- Test each user story independently before moving to next
- Refer to quickstart.md for expected input/output format
