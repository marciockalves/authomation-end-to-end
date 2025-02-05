from pytest_bdd import given, scenarios, then, when
import sys

sys.path.append("app/commons")
sys.path.append("app/menu")
from app.commons.commons_methods import CommonsMethods
from app.templates.pages.test_navigate_page import TestNavigatePage

# from app.commons.get_payloads_from_json import get_payload_from_json
# from app.commons.excute_mapper import ExecuteMapper


scenarios("#feature_path")
folder = "#new-template"
# mapper_file
# execution = ExecuteMapper(mapper_file)


@given("que criado novo template")
def goto_login_page(page):
    TestNavigatePage(page).navigate()
    CommonsMethods(page).insert_input("E-mail", "settings.template.user.email")
    CommonsMethods(page).insert_input("Senha", "settings.template.user.password")
    CommonsMethods(page).take_screenshot("login", folder, 2)
    CommonsMethods(page).click_button("Entrar")


@when("eu digito comando em linha")
def side_menu_click(page):
    CommonsMethods(page).take_screenshot("eu digito comando em linha", folder, 3)


@then("é esperado a criação do novo template ")
def will_direct_into_emission(page):
    CommonsMethods(page).take_screenshot(
        "é esperado a criação do novo template ", folder
    )
