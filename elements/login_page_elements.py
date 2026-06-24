from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By


# Username textbox
def username_textbox(driver: WebDriver):
    return driver.find_element(By.XPATH, '//input[@id="username"]')

# Password textbox
def password_textbox(driver: WebDriver):
    return driver.find_element(By.XPATH, '//input[@id="password"]')

# Continue button
def continue_button(driver: WebDriver):
    return driver.find_element(By.XPATH, '//button[@name="action"]')