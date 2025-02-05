import shutil
import sys
import click

sys.path.append("app/menu")


from menu_json_manager import add_json


TEMPLATE_DATA_FILE = "app/templates/data/test.json"
MENU_JSON_BATCH = "app/menu/json/menu_batch.json"


@click.command()
def title_test() -> str:
    title = click.prompt("Digite o título do teste em lote")
    return title


@click.command()
def name_test() -> str:
    name_test = click.prompt("Digite o caminho relativo do teste de origem")
    return name_test


@click.command()
def name_mapper() -> str:
    name_map = click.prompt("Digite o caminho relativo do mapa JSON de origem")
    return name_map


def menu_generate_tests_batches():
    try:
        print("----- Gerador de Testes em Lote------")
        print(
            "Estes testes atomatizados são gerados a partir do mapeamento \n em com valores em lote na pasta Batches."
        )
        title = title_test(standalone_mode=False)
        title_for_name = title.replace(" ", "_").replace("-", "_").lower()

        origin_test = name_test(standalone_mode=False)

        origin_mapper = name_mapper(standalone_mode=False)

        target_data = f"batches/data/{title_for_name}.json"

        target_mapper = f"batches/mappers/{title_for_name}_mapper.json"

        shutil.copyfile(origin_mapper, target_mapper)

        shutil.copyfile(TEMPLATE_DATA_FILE, target_data)

        menu_json_content = {
            "title": title,
            "test": origin_test,
            "mapper": target_mapper,
            "data": target_data,
        }

        add_json(MENU_JSON_BATCH, menu_json_content)

    except Exception as e:
        print(f"Arquivo não encontrado : {e}")


if __name__ == "__main__":
    menu_generate_tests_batches()
