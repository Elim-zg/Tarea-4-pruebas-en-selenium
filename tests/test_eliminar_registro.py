from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def contar_filas(driver):
    filas = driver.find_elements(By.CSS_SELECTOR, ".rt-tr-group")
    return len([f for f in filas if f.text.strip() != ""])

def test_camino_feliz(driver):
    driver.get("https://demoqa.com/webtables")

    rows_before = contar_filas(driver)

    # Eliminar primer registro
    driver.find_element(By.CSS_SELECTOR, "span[title='Delete']").click()

    
    WebDriverWait(driver, 5).until(
        lambda d: contar_filas(d) == rows_before - 1
    )

    rows_after = contar_filas(driver)
    assert rows_after == rows_before - 1
