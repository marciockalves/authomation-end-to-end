import os
import time
from typing import Optional
import sys

sys.path.append("app/commons")

from base import BasePage


class CommonsMethods(BasePage):
    def click_button(self, button_text):
        self.page.get_by_role("button", name=button_text).click()

    def click_input_and_insert(self, input_name, input_value, index):
        self.page.locator(f'input[name="{input_name}"]').nth(index).click()
        self.page.keyboard.type(input_value)

    def insert_input(self, input_name, input_value):
        self.page.get_by_placeholder(input_name).fill(input_value)

    def click_on_text(self, text):
        self.page.get_by_text(text).click()

    def click_on_by_id(self, by_id):
        self.page.locator(f"id={by_id}").click()

    def focus_on_input(self, input_name):
        self.page.get_by_placeholder(input_name).focus()

    def take_full_screenshot(
        self, step_name: str, folder: str, delay: Optional[int] = 1
    ) -> None:
        new_name = step_name.lower().replace(" ", "_")
        new_name = new_name.replace("/", "_")
        time.sleep(delay)

        target_file = f"screenshots/{folder}/{new_name}.png"
        os.makedirs(os.path.dirname(target_file), exist_ok=True)
        # return screenshot.save(target_file)
        # return super().take_screenshot(new_name, folder)

    def take_screenshot(
        self, step_name: str, folder: str, delay: Optional[int] = 1
    ) -> None:
        new_name = step_name.lower().replace(" ", "_")
        new_name = new_name.replace("/", "_")
        time.sleep(delay)
        return super().take_screenshot(new_name, folder)

    def insert_input_by_label(self, label_name, input_value):
        self.page.get_by_label(label_name).fill(input_value)

    def insert_input_by_name(self, input_name, input_value):
        self.page.locator(f"name={input_name}").fill(input_value)

    def select_options(self, label_name, option_value):
        self.page.select_option(label_name, label=option_value)

    def insert_input_by_id(self, by_id, intpu_value):
        self.page.locator(f"id={by_id}").fill(intpu_value)

    def generic_locator_click(self, generic_instance: str, index: Optional[int] = 0):
        self.page.locator(generic_instance).nth(index).click()

    def generic_locator_dblclick(self, generic_instance: str, index: Optional[int] = 0):
        self.page.locator(generic_instance).nth(index).dblclick()

    def generic_insert_value(self, generic_instance, value_instance, index):
        self.page.locator(generic_instance).nth(index).click()
        self.page.keyboard.type(value_instance)

    def generic_locator(self, generic_instance, index):
        return self.page.locator(generic_instance).nth(index)

    def evaluate_page(self, evaluate_value):
        self.page.evaluate(evaluate_value)

    def wait_selector(self, generic_intance, state_instance):
        self.page.wait_for_selector(generic_intance, state=state_instance)

    def wait_timeout(self, generic_intance, timoeout_time):
        self.page.wait_for_selector(generic_intance, timeout=timoeout_time)

    def pop_up_download(self):
        with self.page.expect_popup() as popup_info:
            popup_page = popup_info.value
            self.navigate_to(popup_page.url)
