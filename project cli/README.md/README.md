# Python Project Management CLI Tool

This project is a command line application built with Python that allows a team to manage users, projects, and tasks.

The tool demonstrates object oriented programming, file persistence using JSON, command line interfaces with argparse, and external packages.

Features
- Create and list users
- Assign projects to users
- Add tasks to projects
- Mark tasks as completed
- Store all data locally using JSON files
- Display data in clean tables using the tabulate package

Project Structure

main.py  
Entry point of the CLI application.

models/  
Contains the class definitions for User, Project, Task and Person.

utils/  
Contains helper functions for loading and saving JSON data.

data/  
Stores local data files for users, projects, and tasks.

tests/  
Contains unit tests for key classes.

Setup Instructions

1 Install dependencies

pip install -r requirements.txt

2 Run the program

python main.py

Example Commands

Add a user

python main.py add-user --name "Alex" --email "alex@mail.com"

List users

python main.py list-users

Add a project

python main.py add-project --user "Alex" --title "CLI Tool" --description "Project manager CLI" --due "2026-05-01"

List projects

python main.py list-projects

Add a task

python main.py add-task --project "CLI Tool" --title "Implement add-task" --assigned "Alex"

Complete a task

python main.py complete-task --title "Implement add-task"

Known Limitations
Currently the system does not enforce strict user authentication and uses simple text matching for relationships.

Future Improvements
Add login authentication  
Improve task filtering  
Create a simple web interface