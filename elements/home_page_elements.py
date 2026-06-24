from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from elements.xpath import home_page_xpath


def cookie_notice_close_button(driver: WebDriver):
    return WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, home_page_xpath["cookie_notice_close_button"])))

def account_icon(driver: WebDriver):
    return driver.find_element(By.XPATH, home_page_xpath["account_icon"])

def login_page_entry(driver: WebDriver):
    return WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, home_page_xpath["login_page_entry"])))
