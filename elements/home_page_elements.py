from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from elements.xpath import home_page


def cookie_notice_close_button(driver: WebDriver):
    return WebDriverWait(driver, 2).until(expected_conditions.visibility_of_element_located((By.XPATH, home_page["cookie_notice_close_button"])))

def account_icon(driver: WebDriver):
    return driver.find_element(By.XPATH, )

def login_page_link(driver: WebDriver):
    return WebDriverWait(driver, 2).until(expected_conditions.presence_of_element_located((By.XPATH, '')))
