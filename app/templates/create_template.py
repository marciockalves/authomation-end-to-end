import os
import shutil
import click
import sys

sys.path.append("app/menu")
sys.path.append("app/templates")

from menu_json_manager import add_json
from manager_template_tests import modify_tags_in_file

TEMPLATE_FEATURE_FILE = "new-template.feature"
TEMPLATE_TESTE_FILE = "test_new_template.py"
TEMPLATE_PAGE_FILE = "test_navigate_page.py"
SUB_FOLDER_FEATURES = "features"
SUB_FOLDER_TESTS = "tests"
SUB_FOLDER_PAGES = "pages"
FOLDER_TEMPLATES = "app/templates"
MENU_OPTIONS = "app/menu/json/menu_options.json"
CONF_TEST = "conftest.py"
INIT_TEST = "__init__.py"
MAIN_FOLDER = "scenarios"


@click.command()
def folder_name_destination() -> str:
    folder_name = click.prompt("Digite o nome da pasta da aplicação (ex: ciot)")
    return folder_name


@click.command()
def sub_folder_name_destination() -> str:
    folder_name = click.prompt(
        "Digite o nome da subpasta do cenário (ex: login, emissao, cobranca)"
    )
    return folder_name


@click.command()
def file_name_destination() -> str:
    file_name = click.prompt("Digite o título do novo Cenário")
    return file_name


def sub_folders(folder_name: str):
    features_folder = f"{folder_name}/{SUB_FOLDER_FEATURES}"
    tests_folder = f"{folder_name}/{SUB_FOLDER_TESTS}"
    pages_folder = f"{folder_name}/{SUB_FOLDER_PAGES}"
    return {"features": features_folder, "tests": tests_folder, "pages": pages_folder}


def create_or_set_folder(folder_name: str):
    sub_folders_ = sub_folders(folder_name)

    if not os.path.exists(folder_name):
        os.makedirs(folder_name)
        os.makedirs(sub_folders_["features"])
        os.makedirs(sub_folders_["tests"])
        os.makedirs(sub_folders_["pages"])

        click.echo(f"Pasta {folder_name} criada com sucesso.")


def copy_template_file():
    folder_name = folder_name_destination(standalone_mode=False)
    folder_name = folder_name.lower().replace(" ", "-")

    sub_folder_name = sub_folder_name_destination(standalone_mode=False)
    sub_folder_name = sub_folder_name.lower().replace(" ", "-")

    folder_full_name = f"{MAIN_FOLDER}/{folder_name}/{sub_folder_name}"

    new_file_name = file_name_destination(standalone_mode=False)
    new_file_name = new_file_name.lower().replace(" ", "-")

    create_or_set_folder(folder_full_name)

    destination_folders = sub_folders(folder_full_name)

    new_file_name_feature = f"{new_file_name}.feature"

    new_file_name_test = f"test_{new_file_name.replace("-", "_")}.py"

    scenario_path = f"../{SUB_FOLDER_FEATURES}/{new_file_name_feature}"

    new_file_name_feature = os.path.join(
        destination_folders["features"], new_file_name_feature
    )

    new_file_name_page = os.path.join(destination_folders["pages"], TEMPLATE_PAGE_FILE)

    new_file_name_test = os.path.join(destination_folders["tests"], new_file_name_test)

    new_file_init_test = os.path.join(destination_folders["tests"], INIT_TEST)
    new_file_conf_test = os.path.join(folder_full_name, CONF_TEST)

    template_sub_folders = sub_folders(FOLDER_TEMPLATES)
    template_file_name_feature = os.path.join(
        template_sub_folders["features"], TEMPLATE_FEATURE_FILE
    )
    template_file_name_test = os.path.join(
        template_sub_folders["tests"], TEMPLATE_TESTE_FILE
    )
    template_file_name_init_test = os.path.join(
        template_sub_folders["tests"], INIT_TEST
    )
    template_file_name_page = os.path.join(
        template_sub_folders["pages"], TEMPLATE_PAGE_FILE
    )
    template_file_conf_test = os.path.join(FOLDER_TEMPLATES, CONF_TEST)

    try:
        shutil.copy(template_file_name_feature, new_file_name_feature)
        shutil.copy(template_file_name_test, new_file_name_test)
        shutil.copy(template_file_name_init_test, new_file_init_test)

        if not os.path.exists(new_file_name_page):
            shutil.copy(template_file_name_page, new_file_name_page)

        shutil.copy(template_file_conf_test, new_file_conf_test)

        locator_title = folder_full_name.replace("scenarios/", "")

        new_title = f"[{locator_title}]: {new_file_name.replace("-", " ")}"

        new_option_menu = {"title": new_title, "file": new_file_name_test}

        new_template_folder = os.path.join(locator_title, new_file_name)
        new_path_page = new_file_name_page.replace(".py", "").replace("/", ".")

        modify_tags_in_file(
            new_file_name_test, scenario_path, new_template_folder, new_path_page
        )

        print(f"{new_option_menu}")
        add_json(MENU_OPTIONS, new_option_menu)

    except FileNotFoundError:
        print("O arquivo template não foi encontrado.")
    except Exception as e:
        print(f"Ocorreu um erro: {e}")
        exit


if __name__ == "__main__":
    copy_template_file()
