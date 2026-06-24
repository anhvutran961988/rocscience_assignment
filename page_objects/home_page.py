from selenium.webdriver.chrome.webdriver import WebDriver

from elements import home_page


def close_cookie_notice(driver: WebDriver):
    home_page.cookie_notice_close_button(driver).click()

def click_account_icon(driver: WebDriver):
    home_page.account_icon(driver).click()

def click_login_link(driver: WebDriver):
    home_page.link_to_login_page(driver).click()