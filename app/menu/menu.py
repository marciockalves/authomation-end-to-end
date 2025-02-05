import subprocess

from menu_commons import execute_process, exit_process, load_options, manager_menu_item


def execute_test(file_name):
    try:
        subprocess.run(["python", "-m", "pytest", file_name, "--headed"])
        # , "--screenshot=on"
    except Exception as e:
        print(f"Erro ao executar o arquivo de teste {file_name}: {e}")


def define_options_list(options, start, end):
    all_options = options
    while True:
        print("\nEscolha os Cenários")
        print("[N] - Nova Estrutura de Cenário")
        print("[G] - Gerar Teste a partir de um Cenário")
        print("[M] - Gerar Teste a partir de um Cenário Mapeado")
        print("[T] - Gerar Testes em Lote a partir de um Cenário Mapeado")
        print("[S] - Renderizar evidencias dos Screenshots")
        print("[A] - Alterar nome do título do menu")
        print("[E] - Excluir Teste a partir de um Cenário")
        print("[P] - Próxima página")
        for idx, option in enumerate(options[start:end], start=start + 1):
            print(f"[{idx}] - {option['title']}")
        print("[V] -Voltar")
        print("[x] - Sair")

        find_option = input("Digite o número do cenário: ")
        if find_option == "n" or find_option == "N":
            execute_process("./app/templates/create_template.py")
            # subprocess.run(["clear"])

        if find_option == "g" or find_option == "G":
            execute_process("./app/menu/menu_generate_tests.py")

        if find_option == "m" or find_option == "M":
            execute_process("./app/menu/menu_generate_tests_mapper.py")

        if find_option == "t" or find_option == "T":
            execute_process("./app/menu/menu_batch.py")

        if find_option == "s" or find_option == "S":
            execute_process("./app/menu/generate_evidence.py")

        if find_option == "e" or find_option == "E":
            subprocess.run(["clear"])
            manager_menu_item("e", all_options, start, end)

        if find_option == "a" or find_option == "A":
            subprocess.run(["clear"])
            manager_menu_item("a", all_options, start, end)

        if find_option == "x":
            subprocess.run(["clear"])
            exit_process()

        if find_option == "p" or find_option == "P":
            subprocess.run(["clear"])
            if end < len(all_options):
                subprocess.run(["clear"])
                end_next = end + 10
                define_options_list(all_options, end, end_next)

        if find_option == "v" or find_option == "V":
            subprocess.run(["clear"])
            if start != 0:
                subprocess.run(["clear"])
                start_back = start - 10
                define_options_list(all_options, start_back, start)

        elif find_option.isdigit() and 1 <= int(find_option) <= len(options):
            idx_find = int(find_option) - 1
            file_test = options[idx_find]["file"]
            execute_test(file_test)
        else:
            print("Opção inválida, tente novamente.")


def options_split_list(options, start, end) -> list:
    new_option = options[start:end]
    print(f"lista {new_option}")


def menu():
    options = load_options("./app/menu/json/menu_options.json")
    options.sort(key=lambda x: x["title"])
    if not options:
        return

    define_options_list(options, 0, 10)


if __name__ == "__main__":
    menu()
