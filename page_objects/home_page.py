from selenium.webdriver.chrome.webdriver import WebDriver

from elements import home_page_elements


def close_cookie_notice(driver: WebDriver):
    home_page_elements.cookie_notice_close_button(driver).click()

def click_account_icon(driver: WebDriver):
    home_page_elements.account_icon(driver).click()

def click_login_link(driver: WebDriver):
    home_page_elements.login_page_entry(driver).click()