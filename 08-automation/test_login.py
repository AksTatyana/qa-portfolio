import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

def test_login(driver):
    driver.get("https://www.saucedemo.com")

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    wait = WebDriverWait(driver, 10)
    wait.until(EC.presence_of_element_located((By.CLASS_NAME, "title")))

    assert "Products" in driver.page_source, "Не попали на главную страницу"

    products = driver.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(products) > 0, "Товары не найдены"

    print("Логин успешен, товаров:", len(products))


def test_login_wrong_password(driver):
    driver.get("https://www.saucedemo.com")

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("wrong_password")
    driver.find_element(By.ID, "login-button").click()

    # Проверяем, что появилось сообщение об ошибке
    error = driver.find_element(By.CLASS_NAME, "error-message-container")
    assert "Username and password do not match" in error.text, "Нет сообщения об ошибке"

    print("Негативный тест пройден")