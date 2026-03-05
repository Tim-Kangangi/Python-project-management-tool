import argparse
from tabulate import tabulate
from utils.storage import load_data, save_data

USERS_FILE = "data/users.json"
PROJECTS_FILE = "data/projects.json"
TASKS_FILE = "data/tasks.json"


def add_user(name, email):
    users = load_data(USERS_FILE)

    user = {
        "name": name,
        "email": email
    }

    users.append(user)
    save_data(USERS_FILE, users)

    print(f"User '{name}' added successfully.")


def list_users():
    users = load_data(USERS_FILE)

    if not users:
        print("No users found.")
        return

    print(tabulate(users, headers="keys"))


def add_project(user, title, description, due_date):
    projects = load_data(PROJECTS_FILE)

    project = {
        "user": user,
        "title": title,
        "description": description,
        "due_date": due_date
    }

    projects.append(project)
    save_data(PROJECTS_FILE, projects)

    print(f"Project '{title}' added.")


def list_projects(user=None):
    projects = load_data(PROJECTS_FILE)

    if user:
        projects = [p for p in projects if p["user"] == user]

    if not projects:
        print("No projects found.")
        return

    print(tabulate(projects, headers="keys"))


def add_task(project, title, assigned_to):
    tasks = load_data(TASKS_FILE)

    task = {
        "project": project,
        "title": title,
        "assigned_to": assigned_to,
        "status": "Pending"
    }

    tasks.append(task)
    save_data(TASKS_FILE, tasks)

    print(f"Task '{title}' added to project '{project}'.")


def complete_task(title):
    tasks = load_data(TASKS_FILE)

    for task in tasks:
        if task["title"] == title:
            task["status"] = "Completed"

    save_data(TASKS_FILE, tasks)

    print("Task marked as completed.")


def main():

    parser = argparse.ArgumentParser(description="Project Management CLI Tool")

    subparsers = parser.add_subparsers(dest="command")

    # add user
    user_parser = subparsers.add_parser("add-user")
    user_parser.add_argument("--name", required=True)
    user_parser.add_argument("--email", required=True)

    # list users
    subparsers.add_parser("list-users")

    # add project
    project_parser = subparsers.add_parser("add-project")
    project_parser.add_argument("--user", required=True)
    project_parser.add_argument("--title", required=True)
    project_parser.add_argument("--description", required=True)
    project_parser.add_argument("--due", required=True)

    # list projects
    list_projects_parser = subparsers.add_parser("list-projects")
    list_projects_parser.add_argument("--user")

    # add task
    task_parser = subparsers.add_parser("add-task")
    task_parser.add_argument("--project", required=True)
    task_parser.add_argument("--title", required=True)
    task_parser.add_argument("--assigned", required=True)

    # complete task
    complete_parser = subparsers.add_parser("complete-task")
    complete_parser.add_argument("--title", required=True)

    args = parser.parse_args()

    if args.command == "add-user":
        add_user(args.name, args.email)

    elif args.command == "list-users":
        list_users()

    elif args.command == "add-project":
        add_project(args.user, args.title, args.description, args.due)

    elif args.command == "list-projects":
        list_projects(args.user)

    elif args.command == "add-task":
        add_task(args.project, args.title, args.assigned)

    elif args.command == "complete-task":
        complete_task(args.title)


if __name__ == "__main__":
    main()