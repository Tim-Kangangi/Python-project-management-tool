import json
import os


def load_data(filepath):
    """
    Load data from a JSON file.
    If the file doesn't exist, return an empty list.
    """

    if not os.path.exists(filepath):
        return []

    try:
        with open(filepath, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []


def save_data(filepath, data):
    """
    Save data to a JSON file.
    """

    with open(filepath, "w") as file:
        json.dump(data, file, indent=4)