import json


def add_json(file_path, new_object):
    try:
        with open(file_path, "r") as json_file:
            data = json.load(json_file)

        if isinstance(data, list):
            print(data)
            data.append(new_object)
        else:
            print("Erro: O conteúdo do menu de opções não é uma lista.")
            return

        with open(file_path, "w") as json_file:
            json.dump(data, json_file, indent=4)

        print("Menu adicionado com sucesso.")
    except FileNotFoundError:
        print(f"Arquivo '{file_path}' não encontrado.")
    except json.JSONDecodeError:
        print("Erro ao decodificar o arquivo JSON.")


def remove_json_item(file_path, search_item, field_item):
    try:
        with open(file_path, "r") as json_file:
            data = json.load(json_file)

        if isinstance(data, list):
            for item in data:
                if search_item in item[field_item]:
                    data.remove(item)
        else:
            print("Erro: O conteúdo do menu de opções não é uma lista.")
            return

        with open(file_path, "w") as json_file:
            json.dump(data, json_file, indent=4)

        print("Menu remvido com sucesso.")
    except FileNotFoundError:
        print(f"Arquivo '{file_path}' não encontrado.")
    except json.JSONDecodeError:
        print("Erro ao decodificar o arquivo JSON.")
