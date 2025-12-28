# Quickstart Guide: Python Todo Console Application

**Version**: Phase One
**Prerequisites**: Python 3.13+

## Installation

No installation required. The application uses only Python standard library.

## Running the Application

```bash
python main.py
```

## Usage

### Main Menu

When you start the application, you'll see:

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

Enter a number (1-6) and press Enter.

### Adding a Task

1. Select option `2` from the menu
2. Enter a title when prompted (required)
3. Enter a description when prompted (optional, press Enter to skip)
4. Task is created with a unique ID

**Example**:
```
Choose option (1-6): 2

Enter task title: Buy groceries
Enter description (optional): Get milk and eggs

Task added successfully! (ID: 1)
```

### Viewing Tasks

1. Select option `1` from the menu
2. All tasks are displayed with their ID, status, and details

**Example**:
```
Choose option (1-6): 1

=== Your Tasks ===

[1] [ ] Buy groceries
    Get milk and eggs

[2] [x] Call mom
    Weekly check-in

=== 2 task(s) total ===
```

Status indicators:
- `[ ]` = incomplete
- `[x]` = complete

### Updating a Task

1. Select option `3` from the menu
2. Enter the task ID to update
3. Enter new title (or press Enter to keep current)
4. Enter new description (or press Enter to keep current)

**Example**:
```
Choose option (1-6): 3

Enter task ID to update: 1
Current title: Buy groceries
Enter new title (or Enter to keep): Buy groceries and snacks
Current description: Get milk and eggs
Enter new description (or Enter to keep):

Task updated successfully!
```

### Deleting a Task

1. Select option `4` from the menu
2. Enter the task ID to delete
3. Task is permanently removed

**Example**:
```
Choose option (1-6): 4

Enter task ID to delete: 2

Task deleted successfully!
```

### Marking Task Complete/Incomplete

1. Select option `5` from the menu
2. Enter the task ID to toggle
3. Status flips between complete and incomplete

**Example**:
```
Choose option (1-6): 5

Enter task ID to toggle: 1

Task marked as complete!
```

### Exiting

Select option `6` to exit the application.

```
Choose option (1-6): 6

Goodbye!
```

## Error Handling

The application handles invalid input gracefully:

| Scenario | Response |
|----------|----------|
| Invalid menu choice | "Invalid choice. Please select 1-6." |
| Non-numeric task ID | "Error: Please enter a valid number." |
| Negative task ID | "Error: Task ID must be a positive number." |
| Non-existent task ID | "Error: No task found with ID {id}." |
| Empty task title | "Error: Task title cannot be empty." |

## Limitations (Phase One)

- **No persistence**: All tasks are lost when you exit
- **No search/filter**: View shows all tasks
- **No priorities/dates**: Tasks have only title, description, status
- **Single user**: No accounts or authentication

## Example Session

```
=== Todo Application ===
1. View tasks
2. Add task
3. Update task
4. Delete task
5. Toggle complete
6. Exit
Choose option (1-6): 2

Enter task title: Learn Python
Enter description (optional): Complete the todo app tutorial

Task added successfully! (ID: 1)

Choose option (1-6): 2

Enter task title: Review code
Enter description (optional):

Task added successfully! (ID: 2)

Choose option (1-6): 1

=== Your Tasks ===

[1] [ ] Learn Python
    Complete the todo app tutorial

[2] [ ] Review code

=== 2 task(s) total ===

Choose option (1-6): 5

Enter task ID to toggle: 1

Task marked as complete!

Choose option (1-6): 1

=== Your Tasks ===

[1] [x] Learn Python
    Complete the todo app tutorial

[2] [ ] Review code

=== 2 task(s) total ===

Choose option (1-6): 6

Goodbye!
```
