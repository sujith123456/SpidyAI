import json
import os

MEMORY_FILE = "memory.json"


def load_memory():
    """
    Loads memory from memory.json
    """

    if not os.path.exists(MEMORY_FILE):
        return {}

    with open(MEMORY_FILE, "r") as file:
        return json.load(file)


def save_memory(memory):
    """
    Saves memory to memory.json
    """

    with open(MEMORY_FILE, "w") as file:
        json.dump(memory, file, indent=4)


def remember(key, value):
    """
    Stores a memory.
    """

    memory = load_memory()

    memory[key] = value

    save_memory(memory)

    return f"I'll remember that your {key} is {value}."


def recall(key):
    """
    Reads a memory.
    """

    memory = load_memory()

    if key in memory:
        return f"Your {key} is {memory[key]}."

    return f"I don't know your {key} yet."