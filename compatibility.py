
import json
import os


def load_database(filename):
    base_path = os.path.dirname(os.path.dirname(__file__))
    file_path = os.path.join(base_path, "database", filename)

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def check_compatibility(cable_name, port_name):
    cables = load_database("cables.json")
    ports = load_database("ports.json")

    cable = next(
        (item for item in cables if item["name"] == cable_name),
        None
    )

    port = next(
        (item for item in ports if item["name"] == port_name),
        None
    )

    if cable is None or port is None:
        return "Unknown Cable or Port"

    cable_connector = cable["connector"].strip().lower()
    port_connector = port["connector"].strip().lower()

    if cable_connector != port_connector:
        return "Not Compatible"

    if cable_connector == "usb type-c":
        return "Connector Match - Check Feature Support"

    return "Compatible"


def get_compatibility_details(cable_name, port_name):

    cables = load_database("cables.json")
    ports = load_database("ports.json")

    cable = next(
        (item for item in cables if item["name"] == cable_name),
        None
    )

    port = next(
        (item for item in ports if item["name"] == port_name),
        None
    )

    result = check_compatibility(cable_name, port_name)

    details = {
        "status": result,
        "connector_match": False,
        "data_transfer": "Not verified",
        "video_support": "Not verified",
        "power_delivery": "Not verified"
    }

    if cable is None or port is None:
        return details

    if result == "Not Compatible" or result.startswith("Unknown"):
        return details

    details["connector_match"] = True

    details["data_transfer"] = (
        f"Cable: {cable['data_transfer']} | "
        f"Port: {port['data_transfer']}"
    )

    details["video_support"] = (
        f"Cable: {cable['video_support']} | "
        f"Port: {port['video_support']}"
    )

    details["power_delivery"] = (
        f"Cable: {cable['power_delivery']} | "
        f"Port: {port['power_delivery']}"
    )

    return details
