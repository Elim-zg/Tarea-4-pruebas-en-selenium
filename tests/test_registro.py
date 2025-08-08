from selenium.webdriver.common.by import By
import time

def test_camino_feliz(driver):
    driver.get("https://demoqa.com/webtables")
    driver.find_element(By.ID, "addNewRecordButton").click()
    driver.find_element(By.ID, "firstName").send_keys("Elim")
    driver.find_element(By.ID, "lastName").send_keys("Pichardo")
    driver.find_element(By.ID, "userEmail").send_keys("Elim@correo.com")
    driver.find_element(By.ID, "age").send_keys("22")
    driver.find_element(By.ID, "salary").send_keys("5000")
    driver.find_element(By.ID, "department").send_keys("QA")
    driver.find_element(By.ID, "submit").click()
    time.sleep(1)
    assert "Elim" in driver.page_source

def test_prueba_negativa(driver):
    driver.get("https://demoqa.com/webtables")
    driver.find_element(By.ID, "addNewRecordButton").click()
    driver.find_element(By.ID, "firstName").send_keys("Elim")
    driver.find_element(By.ID, "lastName").send_keys("Pichardo")
    driver.find_element(By.ID, "userEmail").send_keys("Elim@correo.com")
    driver.find_element(By.ID, "age").send_keys("22")
    driver.find_element(By.ID, "salary").send_keys("5000")
    driver.find_element(By.ID, "department").send_keys("QA")
    driver.find_element(By.ID, "submit").click()
    time.sleep(1)
    # Este assert fallará porque "OtroNombre" no está en la página.
    # El test terminará en un AssertionError.
    assert "OtroNombre" in driver.page_source
    

