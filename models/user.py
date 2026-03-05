from .person import Person


class User(Person):
    """
    Represents a user in the project management system.
    Each user can own multiple projects.
    """

    id_counter = 1

    def __init__(self, name, email):
        super().__init__(name, email)
        self.id = User.id_counter
        self.projects = []
        User.id_counter += 1

    def add_project(self, project):
        """Attach a project to this user."""
        self.projects.append(project)

    def to_dict(self):
        """Convert the user object into a dictionary for JSON storage."""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email
        }

    def __repr__(self):
        return f"User(id={self.id}, name='{self.name}')"