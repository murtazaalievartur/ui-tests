"""
Тесты авторизации на saucedemo.com.
Проверяем позитивные и негативные сценарии логина.
"""
from selenium.webdriver.common.by import By


def login(driver, username, password):
    driver.find_element(By.ID, "user-name").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()


def get_error_text(driver):
    return driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text


def test_successful_login_standard_user(driver):
    login(driver, "standard_user", "secret_sauce")
    assert "inventory.html" in driver.current_url


def test_locked_out_user_shows_error(driver):
    login(driver, "locked_out_user", "secret_sauce")
    error_text = get_error_text(driver)
    assert "locked out" in error_text.lower()
    assert "inventory.html" not in driver.current_url


def test_login_with_wrong_password_shows_error(driver):
    login(driver, "standard_user", "wrong_password")
    error_text = get_error_text(driver)
    assert "do not match" in error_text.lower() or "username and password" in error_text.lower()


def test_login_with_empty_username(driver):
    login(driver, "", "secret_sauce")
    error_text = get_error_text(driver)
    assert "username is required" in error_text.lower()


def test_login_with_empty_password(driver):
    login(driver, "standard_user", "")
    error_text = get_error_text(driver)
    assert "password is required" in error_text.lower()


def test_login_with_empty_credentials(driver):
    login(driver, "", "")
    error_text = get_error_text(driver)
    assert "username is required" in error_text.lower()
