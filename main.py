from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Настройки для Edge браузера
edge_options = webdriver.EdgeOptions()
edge_options.add_experimental_option("prefs", {
    "profile.default_content_settings.popups": 0,
    "download.prompt_for_download": False
})
edge_options.add_argument("--start-maximized")
edge_options.add_argument("--disable-blink-features=AutomationControlled")

# Путь к драйверу
edge_service = Service(r"C:\Users\opilane\source\repos\edgedriver_win64\msedgedriver.exe")

# Инициализация драйвера
driver = webdriver.Edge(service=edge_service, options=edge_options)

try:
    # Открываем Википедию
    driver.get("https://www.wikipedia.org")
    time.sleep(3)

    # Вводим запрос в поисковую строку
    input_search = driver.find_element(By.ID, "searchInput")
    input_search.send_keys("Python")
    time.sleep(1)
    input_search.send_keys(Keys.ENTER)
    time.sleep(3)

    # Скроллим вниз на 500 пикселей и обратно вверх
    driver.execute_script("window.scrollBy(0, 500);")
    time.sleep(2)
    driver.execute_script("window.scrollBy(0, -500);")
    time.sleep(2)

    # Открываем новую вкладку с формой
    driver.execute_script("window.open('https://www.w3schools.com/html/html_forms.asp');")
    driver.switch_to.window(driver.window_handles[-1])
    time.sleep(3)

    # Заполняем форму
    first_name = driver.find_element(By.NAME, "firstname")
    first_name.send_keys("TestUser")
    time.sleep(1)

    last_name = driver.find_element(By.NAME, "lastname")
    last_name.send_keys("Automation")
    time.sleep(1)

    # Нажимаем на кнопку отправки
    button_submit = driver.find_element(By.TAG_NAME, "button")
    button_submit.click()
    time.sleep(3)

finally:
    # Закрываем браузер
    driver.quit()
