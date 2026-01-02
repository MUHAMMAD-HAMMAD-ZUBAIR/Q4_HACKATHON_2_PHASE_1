from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from rich import print as rprint

from InquirerPy import prompt
from InquirerPy.base.control import Choice

from models.task import TaskList

console = Console()


# Show app header
def show_header():
    console.clear()
    console.print(
        Panel(
            "[bold cyan]📝 Interactive Todo CLI App[/bold cyan]\n"
            "[white]Manage your tasks with style[/white]",
            expand=False,
            border_style="bright_blue"
        )
    )


# Show main menu
def main_menu():
    show_header()
    console.print(
        "\n[1] ➕ Add Task\n"
        "[2] 📋 View Tasks\n"
        "[3] ✏️ Update Task\n"
        "[4] 🗑️ Delete Task\n"
        "[5] ✅ Mark Complete / Incomplete\n"
        "[6] ❌ Exit\n",
        style="bold green"
    )
    return Prompt.ask("Choose an option", default="6")


# Display all tasks in table
def view_tasks(task_list):
    if task_list.is_empty():
        rprint("[yellow]⚠ No tasks found. Add some first![/yellow]")
        return

    table = Table(title="📋 Your Todo List", header_style="bold magenta")
    table.add_column("#", justify="center")
    table.add_column("Status")
    table.add_column("Task Description")

    for i, task in enumerate(task_list.get_all_tasks(), start=1):
        status = "✅ Done" if task.completed else "⏳ Pending"
        table.add_row(str(i), status, task.description)

    console.print(table)


# Select a task interactively
def select_task(task_list, action):
    if task_list.is_empty():
        rprint("[red]❌ No tasks available[/red]")
        return None

    choices = [
        Choice(i, f"{i+1}. {'✔' if t.completed else '✘'} {t.description}")
        for i, t in enumerate(task_list.get_all_tasks())
    ]
    choices.append(Choice(-1, "Cancel"))

    result = prompt([
        {
            "type": "list",
            "name": "task",
            "message": f"Select task to {action}",
            "choices": choices
        }
    ])

    return result["task"]


def main():
    task_list = TaskList()

    while True:
        choice = main_menu()

        # Add task
        if choice == "1":
            desc = Prompt.ask("Enter task description").strip()
            if desc:
                task_list.add_task(desc)
                rprint("[green]✅ Task added successfully[/green]")

        # View tasks
        elif choice == "2":
            view_tasks(task_list)

        # Update task
        elif choice == "3":
            index = select_task(task_list, "update")
            if index not in (None, -1):
                new_desc = Prompt.ask("Enter new description").strip()
                if new_desc:
                    task_list.update_task(index, new_desc)
                    rprint("[green]✏️ Task updated[/green]")

        # Delete task
        elif choice == "4":
            index = select_task(task_list, "delete")
            if index not in (None, -1):
                if Confirm.ask("Are you sure you want to delete this task?"):
                    task_list.delete_task(index)
                    rprint("[green]🗑️ Task deleted[/green]")

        # Toggle status
        elif choice == "5":
            index = select_task(task_list, "change status")
            if index not in (None, -1):
                task_list.toggle_task(index)
                rprint("[green]🔁 Task status updated[/green]")

        # Exit app
        elif choice == "6":
            rprint("[bold cyan]👋 Thanks for using Todo App Bhai![/bold cyan]")
            break

        console.input("\n[bold blue]Press Enter to continue...[/bold blue]")


if __name__ == "__main__":
    main()
