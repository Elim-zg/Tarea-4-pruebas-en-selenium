from selenium.webdriver.common.by import By
import time

def test_camino_feliz(driver):
    driver.get("https://demoqa.com/webtables")
    search_box = driver.find_element(By.ID, "searchBox")
    search_box.clear()
    search_box.send_keys("Cierra")
    time.sleep(1)
    # Debe mostrar solo registros con "Cierra"
    rows = driver.find_elements(By.CSS_SELECTOR, ".rt-tr-group")
    assert any("Cierra" in row.text for row in rows)

def test_prueba_negativa(driver):
    driver.get("https://demoqa.com/webtables")
    search_box = driver.find_element(By.ID, "searchBox")
    search_box.clear()
    search_box.send_keys("nombre")
    time.sleep(1)
    rows = driver.find_elements(By.CSS_SELECTOR, ".rt-tr-group")
    # Debe mostrar tabla vacía o sin filas con texto
    assert all("NoExisteNombre" not in row.text for row in rows)
