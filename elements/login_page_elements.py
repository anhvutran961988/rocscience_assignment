from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By

from elements.xpath import login_page_xpath


def username_textbox(driver: WebDriver):
    return driver.find_element(By.XPATH, login_page_xpath["username_textbox"])

def password_textbox(driver: WebDriver):
    return driver.find_element(By.XPATH, login_page_xpath["password_textbox"])

def continue_button(driver: WebDriver):
    return driver.find_element(By.XPATH, login_page_xpath["continue_button"])