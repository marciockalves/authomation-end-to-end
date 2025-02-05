import json


def get_payload_from_json(file_path):
    try:
        with open(file_path, encoding="utf-8") as json_file:
            payload = json.load(json_file)
            payload_dumps = json.dumps(payload)
            payload_loads = json.loads(payload_dumps)
            return payload_loads

    except FileNotFoundError:
        print(f"Arquivo '{file_path}' não encontrado.")
    except json.JSONDecodeError:
        print("Erro ao decodificar o arquivo JSON.")
