from selenium.webdriver.chrome.webdriver import WebDriver

from elements import login_page_elements


def get_current_url(driver: WebDriver):
    return driver.current_url

def get_username_textbox_visibility(driver: WebDriver):
    return login_page_elements.username_textbox(driver).is_displayed()

def get_password_textbox_visibility(driver: WebDriver):
    return login_page_elements.password_textbox(driver).is_displayed()

def get_continue_button_visibility(driver: WebDriver):
    return login_page_elements.continue_button(driver).is_displayed()

def get_continue_button_state(driver: WebDriver):
    return login_page_elements.continue_button(driver).is_enabled()