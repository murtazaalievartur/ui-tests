import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

BASE_URL = "https://www.saucedemo.com/"


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    # Раскомментируйте, если нужно запускать без окна браузера (например, в CI)
    # options.add_argument("--headless=new")
    options.add_argument("--window-size=1400,900")

    service = Service(ChromeDriverManager().install())
    drv = webdriver.Chrome(service=service, options=options)
    drv.implicitly_wait(5)
    drv.get(BASE_URL)

    yield drv

    drv.quit()


@pytest.fixture
def logged_in_driver(driver):
    """Отдельная фикстура: сразу возвращает драйвер с выполненным логином
    под стандартным пользователем — удобно для тестов корзины и чекаута."""
    driver.find_element("id", "user-name").send_keys("standard_user")
    driver.find_element("id", "password").send_keys("secret_sauce")
    driver.find_element("id", "login-button").click()
    return driver
