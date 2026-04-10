import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.options import Options

class TestRoboAuditoria:
    """Suíte de testes para o Robô de Auditoria"""
    
    @pytest.fixture
    def driver(self):
        """Fixture do WebDriver (setup e teardown automático)"""
        print("\n🚀 Inicializando navegador...")
        
        # Configuração headless
        chrome_options = Options()
        chrome_options.add_argument("--headless=new")
        chrome_options.add_argument("--window-size=1920,1080")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        
        driver = webdriver.Chrome(options=chrome_options)
        driver.implicitly_wait(10)  # Espera implícita global
        
        yield driver  # Fornece o driver para o teste
        
        # Teardown (executa após o teste)
        print("\n🔚 Fechando navegador...")
        driver.quit()
    
    def test_parte1_configuracao_inicial(self, driver):
        """Teste 1: Configuração inicial"""
        print("\n=== PARTE 1: Configuração Inicial ===")
        
        driver.get("https://the-internet.herokuapp.com/dropdown")
        
        # Verificações
        assert "dropdown" in driver.current_url
        assert len(driver.window_handles) == 1
        
        print("✅ Configuração inicial OK")
    
    def test_parte2_orquestracao_abas(self, driver):
        """Teste 2: Gerenciamento de múltiplas abas"""
        print("\n=== PARTE 2: Orquestração de Abas ===")
        
        # Aba 0
        driver.get("https://the-internet.herokuapp.com/dropdown")
        handles_inicial = len(driver.window_handles)
        
        # Abrir segunda aba
        driver.execute_script("window.open('https://the-internet.herokuapp.com/dynamic_loading/2');")
        time.sleep(1)
        
        # Validar abertura
        assert len(driver.window_handles) == handles_inicial + 1
        
        # Abrir terceira aba
        driver.execute_script("window.open('https://pt.wikipedia.org');")
        time.sleep(1)
        
        # Validar abertura
        assert len(driver.window_handles) == handles_inicial + 2
        
        print(f"✅ {len(driver.window_handles)} abas abertas com sucesso")
    
    def test_parte3_interacao_dropdown(self, driver):
        """Teste 3: Interação com dropdown"""
        print("\n=== PARTE 3: Interação com Dropdown ===")
        
        driver.get("https://the-internet.herokuapp.com/dropdown")
        
        # Interage com dropdown
        select_element = driver.find_element(By.ID, "dropdown")
        select = Select(select_element)
        select.select_by_visible_text("Option 1")
        
        # Verifica seleção
        first_selected = select.first_selected_option
        valor = first_selected.get_attribute("value")
        
        assert valor == "1"
        assert first_selected.text == "Option 1"
        
        print(f"✅ Opção selecionada: Option 1 (value={valor})")
    
    def test_parte4_sincronizacao_dinamica(self, driver):
        """Teste 4: Espera explícita para carregamento dinâmico"""
        print("\n=== PARTE 4: Sincronização Dinâmica ===")
        
        driver.get("https://the-internet.herokuapp.com/dynamic_loading/2")
        
        # Clica no botão Start
        start_button = driver.find_element(By.XPATH, "//button[text()='Start']")
        start_button.click()
        
        # Espera explícita (15 segundos máximo)
        elemento = WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located((By.ID, "finish"))
        )
        
        # Verifica conteúdo
        texto = elemento.text
        assert "Hello World" in texto
        
        print(f"✅ Conteúdo carregado: '{texto}'")
    
    def test_parte5_wikipedia_extracao(self, driver):
        """Teste 5: Extração de dados da Wikipédia"""
        print("\n=== PARTE 5: Extração de Dados e Evidências ===")
        
        driver.get("https://pt.wikipedia.org")
        
        # Digita na barra de pesquisa
        search_box = driver.find_element(By.ID, "searchInput")
        search_box.send_keys("Automação")
        
        # Verifica se digitou corretamente
        assert search_box.get_attribute("value") == "Automação"
        
        # Extrai informações do menu lateral
        try:
            link = driver.find_element(By.XPATH, "//div[@id='mw-panel']//a[contains(@href, 'Wikipedia:')]")
            texto_link = link.text
            href_link = link.get_attribute("href")
            
            print(f"  📌 Texto do link: {texto_link}")
            print(f"  🔗 URL destino: {href_link}")
            
            assert texto_link is not None
            assert href_link is not None
            
        except:
            print("  ⚠️ Menu lateral não encontrado (não é crítico)")
        
        # Tira screenshot
        driver.save_screenshot("evidencia_wiki.png")
        print("✅ Screenshot salvo como 'evidencia_wiki.png'")
    
    def test_fluxo_completo(self, driver):
        """Teste 6: Fluxo completo integrado"""
        print("\n=== TESTE FLUXO COMPLETO ===")
        
        # 1. Abrir primeira página
        driver.get("https://the-internet.herokuapp.com/dropdown")
        aba0 = driver.current_window_handle
        
        # 2. Abrir segunda página
        driver.execute_script("window.open('https://the-internet.herokuapp.com/dynamic_loading/2');")
        time.sleep(1)
        abas = driver.window_handles
        aba1 = abas[1]
        
        # 3. Abrir terceira página
        driver.execute_script("window.open('https://pt.wikipedia.org');")
        time.sleep(1)
        abas = driver.window_handles
        aba2 = abas[2]
        
        assert len(abas) == 3
        
        # 4. Testar dropdown na aba 0
        driver.switch_to.window(aba0)
        select = Select(driver.find_element(By.ID, "dropdown"))
        select.select_by_visible_text("Option 1")
        assert select.first_selected_option.get_attribute("value") == "1"
        print("✅ Dropdown funcionando")
        
        # 5. Testar loading na aba 1
        driver.switch_to.window(aba1)
        driver.find_element(By.XPATH, "//button[text()='Start']").click()
        finish = WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located((By.ID, "finish"))
        )
        assert "Hello World" in finish.text
        print("✅ Loading dinâmico funcionando")
        
        # 6. Testar Wikipédia na aba 2
        driver.switch_to.window(aba2)
        search = driver.find_element(By.ID, "searchInput")
        search.send_keys("Automação")
        assert search.get_attribute("value") == "Automação"
        print("✅ Wikipédia funcionando")
        
        # Screenshot final
        driver.save_screenshot("fluxo_completo.png")
        print("✅ Fluxo completo executado com sucesso!")


# Execução independente (sem pytest)
if __name__ == "__main__":
    # Permite executar o arquivo diretamente
    pytest.main([__file__, "-v", "--tb=short"])