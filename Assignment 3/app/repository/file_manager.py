import json
from app.core import FILE_PATH
def read_file():
    try:
        with open(FILE_PATH, "r") as file:
            tasks = json.load(file)
    except FileNotFoundError:
        tasks= []
    return tasks

def rewrite(tasks):
    with open(FILE_PATH,"w") as file:
            json.dump(tasks, file, indent=4)