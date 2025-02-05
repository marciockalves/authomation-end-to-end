import json
import os
import sys

import shutil
import subprocess
import time

sys.path.append("app/commons")
sys.path.append("app/menu")
sys.path.append("app/templates")

from menu_commons import execute_process, exit_process, load_options

from manager_template_tests import modify_temp_mapper_in_file
from get_payloads_from_json import get_payload_from_json


def define_options_list_batch(options, start, end):
    all_options = options
    while True:
        print("\nEscolha os Cenários")

        print("[I] - Menu Principal")
        print("[L] - Criando Cenários em Lote")
        print("[P] - Próxima página")
        for idx, option in enumerate(options[start:end], start=start + 1):
            print(f"[{idx}] - {option['title']}")
        print("[V] -Voltar")
        print("[x] - Sair")

        find_option = input("Digite o número do cenário: ")

        if find_option == "i" or find_option == "I":
            subprocess.run(["make", "menu"])
            exit_process()

        if find_option == "l" or find_option == "L":
            execute_process("./app/menu/menu_batch_generate.py")

        if find_option == "x" or find_option == "X":
            subprocess.run(["clear"])
            exit_process()

        if find_option == "p" or find_option == "P":
            subprocess.run(["clear"])
            if end < len(all_options):
                subprocess.run(["clear"])
                end_next = end + 10
                define_options_list_batch(all_options, end, end_next)

        if find_option == "v" or find_option == "V":
            subprocess.run(["clear"])
            if start != 0:
                subprocess.run(["clear"])
                start_back = start - 10
                define_options_list_batch(all_options, start_back, start)

        elif find_option.isdigit() and 1 <= int(find_option) <= len(options):
            idx_find = int(find_option) - 1
            file_test = options[idx_find]
            execute_test_headless(file_test)
        else:
            print("Opção inválida, tente novamente.")


def execute_test_headless(file_test):
    generate_temp_test_headless(file_test)

    try:
        path_test = os.path.dirname(file_test["test"])
        path_name_floder_test = os.path.basename(file_test["test"]).replace(".py", "")

        file_test_execute = f"./{path_test}/.cache/{path_name_floder_test}/test.txt"

        with open(file_test_execute, "r") as f:
            test_list = f.read().splitlines()

        command = ["poetry", "run", "pytest"] + test_list
        subprocess.run(command)
        time.sleep(2)

        with open(file_test_execute, "w") as file_txt:
            file_txt.write("")
    except Exception as e:
        print(f"Erro em abrir arquivo: {e}")


def generate_temp_test_headless(file_name):
    try:
        new_file_test_temp = ""
        mapper_data = get_payload_from_json(file_name["data"])

        test_temp = os.path.basename(file_name["test"]).replace(".py", "")

        for index, scenario in enumerate(mapper_data["scenarios"]):
            mapper_json = get_payload_from_json(file_name["mapper"])
            for item in scenario["steps"]:
                str_index = str(index)

                file_mapper = create_temp_mapper_file(
                    mapper_json,
                    item["value"],
                    str_index,
                    item["tag"],
                )

            folder_temp = os.path.dirname(file_name["test"])
            new_folder_path = f"{folder_temp}/.cache/{test_temp}"

            if not os.path.exists(new_folder_path):
                os.makedirs(new_folder_path)

            new_file_test_temp = (
                f"{folder_temp}/.cache/{test_temp}/{test_temp}_{index}.py"
            )
            file_path_json = file_name["mapper"]
            base_name_test = os.path.basename(file_path_json)

            only_name_test = os.path.splitext(base_name_test)[0]

            new_folder_path = f"batches/.cache/{only_name_test}"

            new_file_path = (
                f"batches/.cache/{only_name_test}/{only_name_test}_{index}.json"
            )

            create_temp_test_file(file_name["test"], new_file_test_temp, new_file_path)

            modify_temp_mapper_in_file(new_file_test_temp, new_file_path, index)

            if not os.path.exists(new_folder_path):
                os.makedirs(new_folder_path)

            with open(new_file_path, "w") as file_json:
                json.dump(file_mapper, file_json, indent=4)

    except Exception as e:
        print(f"Erro ao gerar o arquivos de testes : {e}")


def create_temp_mapper_file(mapper, value, index, tag):
    for item in mapper.get("scenario", []):
        for execution in item["executions"]:
            if execution["attribute"] == tag:
                execution["attribute"] = value

            if execution["values"] == tag:
                execution["values"] = value

    return mapper


def create_temp_test_file(file_test, new_file_test, file_mapper):
    try:
        shutil.copyfile(file_test, new_file_test)
        path_new_test = os.path.dirname(new_file_test)

        template_init = "app/templates/tests/__init__.py"

        new_init_cache = f"{path_new_test}/__init__.py"

        shutil.copyfile(template_init, new_init_cache)

        path_test_txt = f"{path_new_test}/test.txt"

        with open(path_test_txt, "a") as file:
            file.writelines(new_file_test + "\n")

    except Exception as e:
        print(f"Erro ao copiar arquivos temporarios de teste: {e}")


def menu_batch():
    options = load_options("./app/menu/json/menu_batch.json")
    options.sort(key=lambda x: x["title"])
    if not options:
        return
    define_options_list_batch(options, 0, 10)


if __name__ == "__main__":
    menu_batch()
