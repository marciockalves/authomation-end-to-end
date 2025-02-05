import json
import os


def generate_json_mapper(file_name, data):
    file_path = os.path.join("mappers", file_name)

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
