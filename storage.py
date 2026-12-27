import json
import os

DATA_FOLDER = "data"


def save_data(filename, data):
    os.makedirs(DATA_FOLDER, exist_ok=True)

    file_path = os.path.join(DATA_FOLDER, filename)

    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)


def load_data(filename):
    file_path = os.path.join(DATA_FOLDER, filename)

    if not os.path.exists(file_path):
        return []

    with open(file_path, "r") as file:
        return json.load(file)