import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def Main():
    #========
    # Config
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")

    driver = webdriver.Chrome(options=options)

    # Espera implícita global
    driver.implicitly_wait(10)

    try:
        # =========================
        # Abas
        # =========================

        driver.get("https://the-internet.herokuapp.com/dropdown")

        driver.execute_script(
            "window.open('https://the-internet.herokuapp.com/dynamic_loading/2');"
        )

        WebDriverWait(driver, 10).until(
            lambda d: len(d.window_handles) > 1
        )

        driver.execute_script(
            "window.open('https://pt.wikipedia.org');"
        )

        WebDriverWait(driver, 10).until(
            lambda d: len(d.window_handles) > 2
        )

        abas = driver.window_handles

        # =========================
        # Dropdown (Aba 0)
        # =========================
        driver.switch_to.window(abas[0])

        dropdown = driver.find_element(By.ID, "dropdown")
        select = Select(dropdown)

        select.select_by_visible_text("Option 1")

        selected = select.first_selected_option
        valor = selected.get_attribute("value")

        print(f"[Dropdown] Valor selecionado: {valor}")

        # =========================
        #  Espera Explícita (Aba 1)
        # =========================
        driver.switch_to.window(abas[1])

        driver.find_element(By.TAG_NAME, "button").click()

        elemento = WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located((By.ID, "finish"))
        )

        print(f"[Dynamic Loading] Texto: {elemento.text}")

        # =========================
        #  Wikipédia (Aba 2)
        # =========================
        driver.switch_to.window(abas[2])

        campo_busca = driver.find_element(By.NAME, "search")
        campo_busca.send_keys("Automação")

        link = driver.find_element(By.ID, "n-featuredarticle")

        texto_link = link.text
        href_link = link.get_attribute("href")

        print(f"[Wiki] Texto do link: {texto_link}")
        print(f"[Wiki] URL do link: {href_link}")

        driver.save_screenshot("evidencia_wiki.png")
        print("[Wiki] Screenshot salva")

    finally:
        # =========================
        #  Encerramento
        # =========================
        driver.quit()


if __name__ == "__main__":
    Main()