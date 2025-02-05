from collections import OrderedDict
import os
import sys
import click

sys.path.append("app/templates")

from generate_json_mapper import generate_json_mapper

from manager_template_tests import (
    append_methods_into_test,
    commands_tests_builder,
    extract_lines_by_words,
    extract_word_by_lines,
    find_and_list_scenarious,
    generate_method_test,
    modify_tags_mapper_in_file,
)


@click.command()
def name_feature() -> str:
    feature_name = click.prompt("Digite o caminho relativo e nome da feature de origem")
    return feature_name


@click.command()
def name_test() -> str:
    feature_name = click.prompt("Digite o caminho relativo e nome do teste de destino")
    return feature_name


def set_line_setp_scenario(scenario_lines):
    list_scenario = []

    for line in scenario_lines:
        first_word = extract_word_by_lines(line)
        step_scenario = extract_lines_by_words(line, first_word)

        list_scenario.append(step_scenario)

    return OrderedDict.fromkeys(list_scenario)


def populate_json(origin_feature):
    data_json = {"module_settings": "", "settings": "", "scenario": []}

    scenario_lines = find_and_list_scenarious(origin_feature)

    extracted_lines = set_line_setp_scenario(scenario_lines)

    for line in extracted_lines:
        if line:
            item = {
                "step": line,
                "screenshot": False,
                "order_shot": "",  # after|before
                "time_stamp": 0,  # seconds
                "executions": [
                    {
                        "attribute": "",
                        "values": "",
                        "index": 0,
                        "type": "str",  # str | float | int
                        "event": "",  # click| dblclick | input
                    }
                ],
            }

            data_json["scenario"].append(item)
    return data_json


def create_name_map_json(target_test):
    extract_file_name = os.path.splitext(os.path.basename(target_test))[0]
    json_mapper_file = f"{extract_file_name}_mapper.json"
    return json_mapper_file


def save_data_to_json(target_test, data_populate):
    json_mapper_file = create_name_map_json(target_test)
    generate_json_mapper(file_name=json_mapper_file, data=data_populate)


def modify_tag_in_file():
    pass


def menu_generate_tests_mapper():
    print("----- Gerador de Testes Mapeados------")
    print(
        "Estes testes atomatizados são gerados a partir do mapeamento \n de um json dentro da pasta mappers."
    )
    origin_feature = name_feature(standalone_mode=False)
    target_test = name_test(standalone_mode=False)

    scenario_lines = find_and_list_scenarious(origin_feature)

    data_populate = populate_json(origin_feature)

    save_data_to_json(target_test, data_populate)

    list_methods = []
    list_methods.append("# inicia aqui a geração dos métodos")
    for line in scenario_lines:
        first_word = extract_word_by_lines(line)
        extracted_line = extract_lines_by_words(line, first_word)
        comand_test = commands_tests_builder(first_word)

        if comand_test:
            create_method = f"""@{comand_test}("{extracted_line}")
def {generate_method_test(extracted_line)}(page):
        execution.run(page, "{extracted_line}", folder)

"""
            list_methods.append(create_method)

    list_methods.append("# finaliza aqui a geração dos métodos")

    append_methods_into_test(target_test, list_methods)

    new_mapper_file = create_name_map_json(target_test)

    modify_tags_mapper_in_file(target_test, new_mapper_file)


if __name__ == "__main__":
    menu_generate_tests_mapper()
