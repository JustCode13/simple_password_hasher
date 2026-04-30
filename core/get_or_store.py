import json


def serialize_and_store(data):
    """Serialize data to a JSON string."""
    data = json.dumps(data)

    with open("data.json", "w") as f:
        f.write(data)

    return True


def deserialize_and_load():
    """Deserialize data from a JSON string."""
    with open("data.json", "r") as f:
        data = f.read()

    return json.loads(data)
