class Task:
    """
    Represents an individual task inside a project.
    """

    id_counter = 1

    def __init__(self, title, assigned_to):
        self.id = Task.id_counter
        self.title = title
        self.assigned_to = assigned_to
        self.status = "Pending"

        Task.id_counter += 1

    def complete(self):
        """Mark the task as completed."""
        self.status = "Completed"

    def to_dict(self):
        """Convert the task to dictionary format."""
        return {
            "id": self.id,
            "title": self.title,
            "assigned_to": self.assigned_to,
            "status": self.status
        }

    def __repr__(self):
        return f"Task(id={self.id}, title='{self.title}', status='{self.status}')"