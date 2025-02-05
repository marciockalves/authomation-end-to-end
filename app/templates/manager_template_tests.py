import os


def modify_tags_in_file(file_path, new_feature_path, new_template, new_path_page):
    try:
        with open(file_path, "r") as file:
            lines = file.readlines()

        with open(file_path, "w") as file:
            for line in lines:
                if "#feature_path" in line:
                    line = line.replace("#feature_path", new_feature_path)

                if "#new-template" in line:
                    line = line.replace("#new-template", new_template)

                if "app.templates.pages.test_navigate_page" in line:
                    line = line.replace(
                        "app.templates.pages.test_navigate_page", new_path_page
                    )

                file.write(line)

        print(f"Arquivo '{file_path}' modificado com sucesso.")
    except FileNotFoundError:
        print(f"Arquivo '{file_path}' não encontrado.")
    except Exception as e:
        print(f"Ocorreu um erro: {e}")


def modify_tags_mapper_in_file(file_path, new_mapper_file):
    try:
        with open(file_path, "r") as file:
            lines = file.readlines()

        with open(file_path, "w") as file:
            for line in lines:
                if "# from app.commons.excute_mapper import ExecuteMapper" in line:
                    line = line.replace(
                        "# from app.commons.excute_mapper import ExecuteMapper",
                        "from app.commons.excute_mapper import ExecuteMapper",
                    )

                if (
                    "# from app.commons.get_payloads_from_json import get_payload_from_json"
                    in line
                ):
                    line = line.replace(
                        "# from app.commons.get_payloads_from_json import get_payload_from_json",
                        "from app.commons.get_payloads_from_json import get_payload_from_json",
                    )

                if "# mapper_file" in line:
                    line = line.replace(
                        "# mapper_file",
                        f'mapper_file = get_payload_from_json("mappers/{new_mapper_file}")',
                    )

                if "# execution = ExecuteMapper(mapper_file)" in line:
                    line = line.replace(
                        "# execution = ExecuteMapper(mapper_file)",
                        "execution = ExecuteMapper(mapper_file)",
                    )

                file.write(line)

        print(f"Arquivo '{file_path}' modificado com sucesso.")
    except FileNotFoundError:
        print(f"Arquivo '{file_path}' não encontrado.")
    except Exception as e:
        print(f"Ocorreu um erro: {e}")


def modify_temp_mapper_in_file(file_path, new_mapper_file, index):
    try:
        with open(file_path, "r") as file:
            lines = file.readlines()

        with open(file_path, "w") as file:
            for line in lines:
                if (
                    "mappers/" in line
                    and "mapper_file = get_payload_from_json(" not in line
                ):
                    line_split = line

                    line = line.replace(
                        line_split,
                        f'"{new_mapper_file}"',
                    )

                if (
                    "mapper_file = get_payload_from_json(" in line
                    and "mappers/" in line
                ):
                    line_split = line

                    line = line.replace(
                        line_split,
                        f'mapper_file = get_payload_from_json("{new_mapper_file}")\n',
                    )
                if "../features" in line:
                    line = line.replace("../", "../../../")

                if "folder =" in line:
                    new_folder = os.path.dirname(file_path)
                    new_line = line
                    line = line.replace(new_line, f'folder = "{new_folder}_{index}"\n')

                file.write(line)

        print(f"Arquivo '{file_path}' modificado com sucesso.")
    except FileNotFoundError:
        print(f"Arquivo '{file_path}' não encontrado.")
    except Exception as e:
        print(f"Ocorreu um erro: {e}")


def find_and_list_scenarious(file_path):
    try:
        with open(file_path, "r") as file:
            lines = file.readlines()

        start_reading = False
        result_lines = []

        for line in lines:
            if start_reading:
                result_lines.append(line.strip())
            if "Cenário" in line:
                start_reading = True

        return result_lines

    except FileNotFoundError:
        print(f"Arquivo '{file_path}' não encontrado.")
        return []
    except Exception as e:
        print(f"Ocorreu um erro: {e}")
        return []


def extract_lines_by_words(line: str, word_select: str):
    result_line = ""
    words = line.split()

    if words and words[0] == word_select:
        if len(words) > 1 and words[1] == "que":
            result_line = " ".join(words[2:])
        else:
            result_line = " ".join(words[1:])

    return result_line


def extract_word_by_lines(line: str) -> str:
    words = line.split(" ")

    return words[0]


def commands_tests_builder(word_feature: str) -> str:
    commands_tests = {
        "dado": "given",
        "quando": "when",
        "e": "when",
        "então": "then",
        "ou": "when",
    }

    word_feature_lower = word_feature.lower()

    if word_feature == "":
        return ""

    if word_feature_lower in commands_tests:
        return commands_tests[word_feature_lower]
    else:
        return ""


def generate_method_test(line: str) -> str:
    words_extract = ""
    letters_to_remove = "'$@#()*&%!-/."
    line_traduction = str.maketrans("", "", letters_to_remove)
    line = line.translate(line_traduction)

    words = line.split()
    if len(words) >= 5:
        words_extract = "_".join(words[:5])
    else:
        words.append("feature")
        list_len = len(words)
        words_extract = "_".join(words[:list_len])

    return words_extract.lower()


def append_methods_into_test(file_path: str, lines_to_add: list):
    try:
        with open(file_path, "a") as file:
            for line in lines_to_add:
                file.write(line + "\n")

        print(f"Métodos adicionados com sucesso ao arquivo {file_path}.")

    except FileNotFoundError:
        print(f"Arquivo '{file_path}' não encontrado.")

    except Exception as e:
        print(f"Ocorreu um erro: {e}")
