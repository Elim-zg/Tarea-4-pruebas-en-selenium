from selenium.webdriver.common.by import By
import time

def test_camino_feliz(driver):
    driver.get("https://demoqa.com/webtables")
    # Click en editar primer registro
    driver.find_element(By.CSS_SELECTOR, "span[title='Edit']").click()
    # Cambiar nombre
    first_name = driver.find_element(By.ID, "firstName")
    first_name.clear()
    first_name.send_keys("Elim")
    driver.find_element(By.ID, "submit").click()
    time.sleep(1)
    assert "Elim" in driver.page_source

def test_prueba_negativa(driver):
    driver.get("https://demoqa.com/webtables")
    driver.find_element(By.CSS_SELECTOR, "span[title='Edit']").click()
    age = driver.find_element(By.ID, "age")
    age.clear()
    age.send_keys("-5")  # Edad inválida
    driver.find_element(By.ID, "submit").click()
    time.sleep(1)
    # La ventana sigue abierta (error en formulario)
    modal = driver.find_element(By.CLASS_NAME, "modal-content")
    assert modal.is_displayed()
