import pytest
from selenium import webdriver

from page_objects import home_page, login_page
from data.references import links


@pytest.fixture(autouse=True)
def setup_and_teardown():
    # Setup
    options = webdriver.ChromeOptions()
    options.add_argument('--start-maximized')
    driver = webdriver.Chrome(options=options)

    yield driver

    # Teardown
    driver.quit()

def test_main(setup_and_teardown):
    driver = setup_and_teardown

    # Navigate to Home page
    driver.get(links["link_to_home_page"])

    # Close Cookie Notice
    home_page.close_cookie_notice(driver)

    # Click Account icon
    home_page.click_account_icon(driver)

    # Click Login link
    home_page.click_login_link(driver)

    # Assert current URL
    substring = links["link_to_login_page"]
    string = login_page.get_current_url(driver)
    assert substring in string

    # Assert Username textbox visibility
    assert login_page.get_username_textbox_visibility(driver)

    # Assert Password textbox visibility
    assert login_page.get_password_textbox_visibility(driver)

    # Assert Continue button visibility
    assert login_page.get_continue_button_visibility(driver)

    # Assert Continue button state
    assert login_page.get_continue_button_state(driver)

