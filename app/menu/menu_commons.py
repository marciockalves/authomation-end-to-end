import json
import os
import subprocess

from menu_json_manager import add_json, remove_json_item


def update_menu_item(option_menu):
    input_question = input(
        f'Tem certeza que deseja alterar o título do item {option_menu['title']}? S/N :'
    )

    if input_question == "s" or input_question == "S":
        input_file_name = input("Digite o novo título: ")
        if input_file_name:
            file_test = option_menu["file"]

            folder_test = os.path.dirname(file_test)

            info_folder = folder_test.split("/tests", 2)

            title = option_menu["title"]

            remove_json_item("app/menu_options.json", title, "title")

            option_menu["title"] = f"[{info_folder[0]}]: {input_file_name}"

            add_json("app/menu_options.json", option_menu)

            execute_process("./app/menu/menu.py")

    else:
        subprocess.run(["clear"])
        execute_process("./app/menu/menu.py")


def delete_menu_item(option_menu):
    delete_item = input(
        f'Tem certeza que deseja excluir o item {option_menu['title']}? S/N :'
    )

    if delete_item == "s" or delete_item == "S":
        file_test = option_menu["file"]

        folder_test = os.path.dirname(file_test)

        base_name_test = os.path.basename(file_test)

        only_name_test = os.path.splitext(base_name_test)[0]

        only_name_feature = (
            f"{only_name_test.replace("test_", "").replace("_","-")}.feature"
        )

        only_name_mappers = f"{only_name_test}_mapper.json"

        path_feature = f"{folder_test.split("tests", 2)[0]}features/{only_name_feature}"

        path_mappers = f"mappers/{only_name_mappers}"

        title = option_menu["title"]
        remove_json_item("app/menu_options.json", title, "title")

        if os.path.exists(file_test):
            os.remove(file_test)

        if os.path.exists(path_feature):
            os.remove(path_feature)

        if os.path.exists(path_mappers):
            os.remove(path_mappers)
    else:
        subprocess.run(["clear"])
        execute_process("./app/menu/menu.py")


def execute_item_manager(option_menu, option_manger):
    if option_manger == "e" or option_manger == "E":
        delete_menu_item(option_menu)

    if option_manger == "a" or option_manger == "A":
        update_menu_item(option_menu)


def load_options(json_file):
    try:
        with open(json_file, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        print("Arquivo de opções não encontrado.")
        return []
    except json.JSONDecodeError:
        print("Erro ao decodificar o aquivo JSON")
        return []


def execute_process(file_name):
    try:
        subprocess.run(["python", file_name])
    except Exception as e:
        print(f"Erro ao executar o arquivo de teste {file_name}: {e}")


def manager_menu_item(option_menu, options, start, end):
    all_options = options

    opt_mn = {"e": "Exclusão", "a": "Atualização"}

    while True:
        print(f"\nEscolha as opções para {opt_mn[option_menu]} dos Cenários")
        print("[P] - Próxima página")
        for idx, option in enumerate(options[start:end], start=start + 1):
            print(f"[{idx}] - {option['title']}")
        print("[V] - Voltar")
        print("[x] - Sair")

        find_option = input("Digite o número do cenário: ")

        if find_option == "x":
            subprocess.run(["clear"])
            exit_process()

        if find_option == "p" or find_option == "P":
            subprocess.run(["clear"])
            if end < len(all_options):
                subprocess.run(["clear"])
                end_next = end + 10
                manager_menu_item(option_menu, all_options, end, end_next)

        if find_option == "v" or find_option == "V":
            subprocess.run(["clear"])
            if start != 0:
                subprocess.run(["clear"])
                start_back = start - 10
                manager_menu_item(option_menu, all_options, start_back, start)

        elif find_option.isdigit() and 1 <= int(find_option) <= len(options):
            idx_find = int(find_option) - 1
            option_test = options[idx_find]
            execute_item_manager(option_test, option_menu)
        else:
            print("Opção inválida, tente novamente.")


def exit_process():
    print("Saindo.....")
    exit()
