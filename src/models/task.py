# This file handles task logic (data layer)

class Task:
    # Represents a single todo task
    def __init__(self, description, completed=False):
        self.description = description
        self.completed = completed


class TaskList:
    # Stores all tasks in memory
    def __init__(self):
        self.tasks = []

    # Check if task list is empty
    def is_empty(self):
        return len(self.tasks) == 0

    # Add new task
    def add_task(self, description):
        self.tasks.append(Task(description))

    # Return all tasks
    def get_all_tasks(self):
        return self.tasks

    # Update task description
    def update_task(self, index, new_description):
        if 0 <= index < len(self.tasks):
            self.tasks[index].description = new_description
            return True
        return False

    # Delete task
    def delete_task(self, index):
        if 0 <= index < len(self.tasks):
            del self.tasks[index]
            return True
        return False

    # Mark task complete / incomplete
    def toggle_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index].completed = not self.tasks[index].completed
            return True
        return False
