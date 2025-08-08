from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import random

def test_registro_y_login(driver):
    wait = WebDriverWait(driver, 10)


    username = f"TestUser_{random.randint(1000,9999)}"
    password = "TestPass123!"

    # 1 Ir a registro
    driver.get("https://demoqa.com/register")
    wait.until(EC.presence_of_element_located((By.ID, "firstname"))).send_keys("Elim")
    driver.find_element(By.ID, "lastname").send_keys("Pichardo")
    driver.find_element(By.ID, "userName").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)

    # CAPTCHA manual 
    print(f"Ingresa el captcha manualmente y presiona 'Register'. Usuario: {username}")
    time.sleep(20)  # Espera manual para resolver captcha

    # 2 Verificar que registro fue exitoso
    assert "Login" in driver.page_source or "User Register Successfully" in driver.page_source

    # 3️Ir a login
    driver.get("https://demoqa.com/login")
    wait.until(EC.presence_of_element_located((By.ID, "userName"))).send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login").click()

    # 4Verificar login exitoso
    wait.until(EC.presence_of_element_located((By.ID, "userName-value")))
    assert username in driver.page_source
