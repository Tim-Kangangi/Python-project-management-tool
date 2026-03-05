class Project:
    """
    Represents a project owned by a user.
    Each project can contain multiple tasks.
    """

    id_counter = 1

    def __init__(self, title, description, due_date, user):
        self.id = Project.id_counter
        self.title = title
        self.description = description
        self.due_date = due_date
        self.user = user
        self.tasks = []

        Project.id_counter += 1

    def add_task(self, task):
        """Attach a task to the project."""
        self.tasks.append(task)

    def to_dict(self):
        """Prepare the project data for JSON storage."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "user": self.user
        }

    def __str__(self):
        return f"{self.title} (Due: {self.due_date})"