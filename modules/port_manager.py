import json
import os


def load_ports():
    base_path = os.path.dirname(os.path.dirname(__file__))
    file_path = os.path.join(base_path, "database", "ports.json")

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def get_port_names():
    ports = load_ports()
    return [port["name"] for port in ports]
