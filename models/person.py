class Person:
    """
    A basic parent class representing a person in the system.
    This is used to demonstrate inheritance for the User class.
    """

    def __init__(self, name, email):
        self._name = name
        self._email = email

    @property
    def name(self):
        return self._name

    @property
    def email(self):
        return self._email

    def __str__(self):
        return f"{self._name} ({self._email})"