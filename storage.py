import json
import os


def load_undo_log(filename="undo_log.json"):
    if not os.path.exists(filename):
        return []

    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data
        return []

    except (json.JSONDecodeError, OSError):
        return []


def save_undo_log(move_log, filename="undo_log.json"):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(move_log, file, indent=4)
        return True
    except OSError:
        return False


def clear_undo_log(filename="undo_log.json"):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump([], file, indent=4)
        return True
    except OSError:
        return False
