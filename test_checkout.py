"""
Тесты полного флоу оформления заказа: от добавления товара
в корзину до экрана "Спасибо за заказ".
"""
from selenium.webdriver.common.by import By


def add_item_and_go_to_cart(driver):
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()


def test_successful_checkout_flow(logged_in_driver):
    driver = logged_in_driver
    add_item_and_go_to_cart(driver)

    driver.find_element(By.ID, "checkout").click()
    driver.find_element(By.ID, "first-name").send_keys("Artur")
    driver.find_element(By.ID, "last-name").send_keys("Murtazaaliev")
    driver.find_element(By.ID, "postal-code").send_keys("620000")
    driver.find_element(By.ID, "continue").click()

    driver.find_element(By.ID, "finish").click()

    header = driver.find_element(By.CLASS_NAME, "complete-header")
    assert "Thank you for your order" in header.text


def test_checkout_without_required_fields_shows_error(logged_in_driver):
    driver = logged_in_driver
    add_item_and_go_to_cart(driver)

    driver.find_element(By.ID, "checkout").click()
    driver.find_element(By.ID, "continue").click()  # поля не заполнены

    error_text = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
    assert "first name is required" in error_text.lower()


def test_checkout_cancel_returns_to_cart(logged_in_driver):
    driver = logged_in_driver
    add_item_and_go_to_cart(driver)

    driver.find_element(By.ID, "checkout").click()
    driver.find_element(By.ID, "cancel").click()

    assert "cart.html" in driver.current_url
