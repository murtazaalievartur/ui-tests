"""
Тесты каталога товаров и корзины.
Используют фикстуру logged_in_driver (авторизация уже выполнена).
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


def test_add_single_item_to_cart(logged_in_driver):
    driver = logged_in_driver
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()

    badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
    assert badge.text == "1"


def test_add_multiple_items_to_cart(logged_in_driver):
    driver = logged_in_driver
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    driver.find_element(By.ID, "add-to-cart-sauce-labs-bike-light").click()
    driver.find_element(By.ID, "add-to-cart-sauce-labs-bolt-t-shirt").click()

    badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
    assert badge.text == "3"


def test_remove_item_from_cart(logged_in_driver):
    driver = logged_in_driver
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    driver.find_element(By.ID, "remove-sauce-labs-backpack").click()

    badges = driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")
    assert len(badges) == 0  # бейдж с количеством пропадает, если корзина пуста


def test_cart_persists_items_after_navigation(logged_in_driver):
    driver = logged_in_driver
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    cart_items = driver.find_elements(By.CLASS_NAME, "cart_item")
    assert len(cart_items) == 1
    assert "Sauce Labs Backpack" in cart_items[0].text


def test_sort_products_price_low_to_high(logged_in_driver):
    driver = logged_in_driver
    sort_dropdown = Select(driver.find_element(By.CLASS_NAME, "product_sort_container"))
    sort_dropdown.select_by_value("lohi")

    prices = driver.find_elements(By.CLASS_NAME, "inventory_item_price")
    values = [float(p.text.replace("$", "")) for p in prices]
    assert values == sorted(values)


def test_sort_products_price_high_to_low(logged_in_driver):
    driver = logged_in_driver
    sort_dropdown = Select(driver.find_element(By.CLASS_NAME, "product_sort_container"))
    sort_dropdown.select_by_value("hilo")

    prices = driver.find_elements(By.CLASS_NAME, "inventory_item_price")
    values = [float(p.text.replace("$", "")) for p in prices]
    assert values == sorted(values, reverse=True)
