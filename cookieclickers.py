import time
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = uc.ChromeOptions()
options.add_argument("--start-maximized")
driver = uc.Chrome(options=options)
wait = WebDriverWait(driver, 20)

driver.get("https://orteil.dashnet.org/cookieclicker/")

# === Ждём окно согласия и кликаем "Consent" ===
try:
    consent_btn = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[.='Consent']"))
    )
    consent_btn.click()
    print("Кнопка Consent нажата")
except Exception as e:
    print("Consent не найден или не нажался:", e)

# === Ждём кнопку выбора языка и нажимаем "English" ===
try:
    lang_btn = wait.until(EC.element_to_be_clickable((By.ID, "langSelect-EN")))
    lang_btn.click()
    print("Выбран английский язык")
except:
    print("Кнопка языка не появилась — продолжаем")

# === Ждём появления кнопки печеньки ===
try:
    cookie = wait.until(EC.presence_of_element_located((By.ID, "bigCookie")))
    print("Кнопка печеньки найдена")
except Exception as e:
    print("Ошибка при поиске печеньки:", e)
    driver.quit()

# === Запускаем автоматическое нажатие на печеньку ===
while True:
    try:
        cookie.click()
    except Exception as e:
        print("Ошибка при клике по печеньке:", e)
        break
