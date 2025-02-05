import os

from config import settings


class BasePage:
    BASE_URL = f"{settings.ciot.base_url}"
    WIDTH = 1600
    HEIGHT = 900

    def __init__(self, page) -> None:
        self.page = page

    def navigate(self) -> None:
        self.page.goto(self.BASE_URL)
        self.page.set_viewport_size({"width": self.WIDTH, "height": self.HEIGHT})

    def navigate_to(self, url: str) -> None:
        self.page.goto(url)
        self.page.set_viewport_size({"width": self.WIDTH, "height": self.HEIGHT})

    def take_screenshot(self, step_name: str, folder: str) -> None:
        screenshot_folder = f"screenshots/{folder}" if folder else "screenshots"

        if not os.path.exists(screenshot_folder):
            os.makedirs(screenshot_folder)

        screenshot_path = os.path.join(screenshot_folder, f"{step_name}.png")

        self.page.screenshot(path=screenshot_path)
        print(f"Screenshot salva: {screenshot_path}")

    def set_timeout(self, time_ms):
        self.page.set_default_timeout(time_ms)
