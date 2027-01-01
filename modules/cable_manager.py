import json
import os


def load_cables():
    base_path = os.path.dirname(os.path.dirname(__file__))
    file_path = os.path.join(base_path, "database", "cables.json")

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def get_cable_names():
    cables = load_cables()
    return [cable["name"] for cable in cables]
