import sys
import click

sys.path.append("app/templates")

from manager_template_tests import (
    append_methods_into_test,
    commands_tests_builder,
    extract_lines_by_words,
    extract_word_by_lines,
    find_and_list_scenarious,
    generate_method_test,
)


@click.command()
def name_feature() -> str:
    feature_name = click.prompt("Digite o caminho e nome da feature de origem")
    return feature_name


@click.command()
def name_test() -> str:
    feature_name = click.prompt("Digite o caminho e nome do teste de destino")
    return feature_name


def menu_generate_tests():
    print("----- Gerador de Testes ------")
    origin_feature = name_feature(standalone_mode=False)
    target_test = name_test(standalone_mode=False)

    scenario_lines = find_and_list_scenarious(origin_feature)

    list_methods = []
    list_methods.append("# inicia aqui a geração dos métodos")
    for line in scenario_lines:
        first_word = extract_word_by_lines(line)
        extracted_line = extract_lines_by_words(line, first_word)
        comand_test = commands_tests_builder(first_word)

        if comand_test:
            create_method = f"""@{comand_test}("{extracted_line}")
def {generate_method_test(extracted_line)}(page):
    pass
"""
            list_methods.append(create_method)

    list_methods.append("# finaliza aqui a geração dos métodos")

    append_methods_into_test(target_test, list_methods)


if __name__ == "__main__":
    menu_generate_tests()
