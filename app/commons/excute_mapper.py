import importlib
from app.commons.commons_methods import CommonsMethods


class ExecuteMapper:
    def __init__(self, file_mapper):
        self.file_mapper = file_mapper
        self.settings = None

    def define_values(self, value, page):
        if "settings" in value:
            module_settings = importlib.import_module(
                self.file_mapper["module_settings"]
            )

            settings = getattr(module_settings, self.file_mapper["settings"], page)

            value_split = value.split(".")[-1]

            if hasattr(settings, value_split):
                return getattr(settings(page), value_split)
        else:
            return value

    def run(self, page, step, folder):
        line_step = next(
            (item for item in self.file_mapper["scenario"] if item["step"] == step),
            None,
        )

        if line_step["screenshot"] and line_step["order_shot"] == "before":
            CommonsMethods(page).take_screenshot(step, folder, line_step["time_stamp"])

        for line in line_step["executions"]:
            if line["event"] == "pop_up_download":
                CommonsMethods(page).pop_up_download()

            if line["event"] == "select_options":
                CommonsMethods(page).select_options(
                    line["attribute"], self.define_values(line["values"], page)
                )

            if line["event"] == "navigate":
                CommonsMethods(page).navigate()

            if line["event"] == "navigate_to":
                CommonsMethods(page).navigate_to(
                    self.define_values(line["values"], page)
                )

            if line["event"] == "set_timeout":
                CommonsMethods(page).set_timeout(
                    int(self.define_values(line["values"], page))
                )

            if line["event"] == "generic_locator":
                CommonsMethods(page).generic_locator(
                    self.define_values(line["values"], page)
                )

            if line["event"] == "focus":
                CommonsMethods(page).focus_on_input(
                    self.define_values(line["attribute"])
                )

            if line["event"] == "click":
                CommonsMethods(page).generic_locator_click(
                    line["attribute"], line["index"]
                )

            if line["event"] == "input":
                value = self.define_values(line["values"], page)

                if isinstance(value, (int, float, str)):
                    type_event = {
                        "int": int(value) if isinstance(value, int) else value,
                        "float": float(value) if isinstance(value, float) else value,
                        "str": str(value),
                    }

                type = line["type"]

                result_value = type_event[type]

                CommonsMethods(page).generic_insert_value(
                    line["attribute"],
                    self.define_values(result_value, page),
                    line["index"],
                )

            if line["event"] == "" and not line_step["screenshot"]:
                pass

            if line["event"] == "dblclick":
                CommonsMethods(page).generic_locator_dblclick(
                    line["attribute"], line["index"]
                )

        if line_step["screenshot"] and line_step["order_shot"] == "after":
            CommonsMethods(page).take_screenshot(step, folder, line_step["time_stamp"])
