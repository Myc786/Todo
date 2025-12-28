"""
In-Memory Python Todo Console Application

A simple command-line todo list manager that allows users to:
- Add tasks with title and optional description
- View all tasks with completion status
- Update task details
- Delete tasks
- Mark tasks as complete/incomplete

All data is stored in memory only (no persistence).

Usage:
    python main.py
"""

from dataclasses import dataclass


# =============================================================================
# Data Model
# =============================================================================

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


# =============================================================================
# Business Logic
# =============================================================================

class TaskManager:
    """Manages the collection of tasks with CRUD operations.

    Attributes:
        _tasks: Dictionary mapping task IDs to Task objects
        _next_id: Counter for generating unique task IDs
    """

    def __init__(self):
        """Initialize an empty task manager."""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def get_task(self, task_id: int) -> Task | None:
        """Retrieve a task by its ID.

        Args:
            task_id: The unique identifier of the task

        Returns:
            The Task object if found, None otherwise
        """
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> list[Task]:
        """Retrieve all tasks.

        Returns:
            List of all Task objects, ordered by ID
        """
        return list(self._tasks.values())

    def add_task(self, title: str, description: str = "") -> Task:
        """Add a new task.

        Args:
            title: The task title (required, non-empty)
            description: Optional task description

        Returns:
            The newly created Task object
        """
        task = Task(
            id=self._next_id,
            title=title,
            description=description
        )
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def toggle_complete(self, task_id: int) -> bool:
        """Toggle the completion status of a task.

        Args:
            task_id: The unique identifier of the task

        Returns:
            True if the task was found and toggled, False otherwise
        """
        task = self.get_task(task_id)
        if task is None:
            return False
        task.completed = not task.completed
        return True

    def update_task(
        self, task_id: int, title: str | None = None, description: str | None = None
    ) -> bool:
        """Update a task's title and/or description.

        Args:
            task_id: The unique identifier of the task
            title: New title (None to keep current)
            description: New description (None to keep current)

        Returns:
            True if the task was found and updated, False otherwise
        """
        task = self.get_task(task_id)
        if task is None:
            return False

        if title is not None:
            task.title = title
        if description is not None:
            task.description = description

        return True

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID.

        Args:
            task_id: The unique identifier of the task to delete

        Returns:
            True if the task was found and deleted, False otherwise
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False


# =============================================================================
# CLI Input Helpers
# =============================================================================

def get_text_input(prompt: str, required: bool = True) -> str:
    """Get text input from the user.

    Args:
        prompt: The prompt to display
        required: If True, empty input is rejected

    Returns:
        The user's input (stripped of whitespace)
    """
    value = input(prompt).strip()
    if required and not value:
        return ""
    return value


def get_task_id_input(prompt: str) -> int | None:
    """Get a task ID from the user with validation.

    Args:
        prompt: The prompt to display

    Returns:
        A valid positive integer task ID, or None if invalid
    """
    value = input(prompt).strip()

    try:
        task_id = int(value)
        if task_id < 1:
            print("Error: Task ID must be a positive number.")
            return None
        return task_id
    except ValueError:
        print("Error: Please enter a valid number.")
        return None


# =============================================================================
# CLI Display Functions
# =============================================================================

def display_tasks(tasks: list[Task]) -> None:
    """Display all tasks in a formatted list.

    Args:
        tasks: List of Task objects to display
    """
    print("\n=== Your Tasks ===\n")

    if not tasks:
        print("No tasks yet. Add one to get started!")
    else:
        for task in tasks:
            status = "[x]" if task.completed else "[ ]"
            print(f"[{task.id}] {status} {task.title}")
            if task.description:
                print(f"    {task.description}")
            print()

    print(f"=== {len(tasks)} task(s) total ===\n")


# =============================================================================
# CLI Handlers
# =============================================================================

def handle_view_tasks(manager: TaskManager) -> None:
    """Handle the view tasks menu option.

    Args:
        manager: The TaskManager instance
    """
    tasks = manager.get_all_tasks()
    display_tasks(tasks)


def handle_add_task(manager: TaskManager) -> None:
    """Handle the add task menu option.

    Args:
        manager: The TaskManager instance
    """
    print()
    title = get_text_input("Enter task title: ")

    if not title:
        print("Error: Task title cannot be empty.")
        return

    description = get_text_input("Enter description (optional): ", required=False)

    task = manager.add_task(title, description)
    print(f"\nTask added successfully! (ID: {task.id})")


def handle_toggle(manager: TaskManager) -> None:
    """Handle the toggle completion menu option.

    Args:
        manager: The TaskManager instance
    """
    print()
    task_id = get_task_id_input("Enter task ID to toggle: ")

    if task_id is None:
        return

    task = manager.get_task(task_id)
    if task is None:
        print(f"Error: No task found with ID {task_id}.")
        return

    manager.toggle_complete(task_id)

    status = "complete" if task.completed else "incomplete"
    print(f"\nTask marked as {status}!")


def handle_update_task(manager: TaskManager) -> None:
    """Handle the update task menu option.

    Args:
        manager: The TaskManager instance
    """
    print()
    task_id = get_task_id_input("Enter task ID to update: ")

    if task_id is None:
        return

    task = manager.get_task(task_id)
    if task is None:
        print(f"Error: No task found with ID {task_id}.")
        return

    print(f"Current title: {task.title}")
    new_title = get_text_input("Enter new title (or Enter to keep): ", required=False)

    print(f"Current description: {task.description if task.description else '(none)'}")
    new_description = get_text_input(
        "Enter new description (or Enter to keep): ", required=False
    )

    # Validate: cannot update to empty title
    if new_title == "" and task.title:
        # User pressed Enter, keep current title
        new_title = None
    elif new_title == "":
        print("Error: Task title cannot be empty.")
        return

    # Handle description: empty string means keep current
    if new_description == "":
        new_description = None

    manager.update_task(task_id, new_title, new_description)
    print("\nTask updated successfully!")


def handle_delete_task(manager: TaskManager) -> None:
    """Handle the delete task menu option.

    Args:
        manager: The TaskManager instance
    """
    print()
    task_id = get_task_id_input("Enter task ID to delete: ")

    if task_id is None:
        return

    if not manager.delete_task(task_id):
        print(f"Error: No task found with ID {task_id}.")
        return

    print("\nTask deleted successfully!")


# =============================================================================
# Main Menu and Control Loop
# =============================================================================

def show_menu() -> None:
    """Display the main menu options."""
    print("\n=== Todo Application ===")
    print("1. View tasks")
    print("2. Add task")
    print("3. Update task")
    print("4. Delete task")
    print("5. Toggle complete")
    print("6. Exit")


def get_menu_choice() -> str:
    """Get the user's menu choice.

    Returns:
        The user's choice as a string
    """
    return input("Choose option (1-6): ").strip()


def main() -> None:
    """Main entry point for the Todo application."""
    manager = TaskManager()

    print("Welcome to the Todo Application!")
    print("All tasks are stored in memory and will be lost on exit.")

    while True:
        try:
            show_menu()
            choice = get_menu_choice()

            if choice == "1":
                handle_view_tasks(manager)
            elif choice == "2":
                handle_add_task(manager)
            elif choice == "3":
                handle_update_task(manager)
            elif choice == "4":
                handle_delete_task(manager)
            elif choice == "5":
                handle_toggle(manager)
            elif choice == "6":
                print("\nGoodbye!")
                break
            else:
                print("\nInvalid choice. Please select 1-6.")

        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"\nAn unexpected error occurred: {e}")
            print("Please try again.")


if __name__ == "__main__":
    main()
