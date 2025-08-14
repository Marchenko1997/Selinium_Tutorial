import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = uc.ChromeOptions()
options.add_argument("--no-sandbox")
options.add_argument("--disable-blink-features=AutomationControlled")

with uc.Chrome(options=options) as driver:
    driver.get("https://www.google.com/")
    wait = WebDriverWait(driver, 10)

    try:
        wait.until(EC.element_to_be_clickable((By.ID, "L2AGLb"))).click()
    except:
        pass

    search = wait.until(EC.visibility_of_element_located((By.NAME, "q")))
    search.clear()
    search.send_keys("Tech With Tim", Keys.ENTER)

    wait.until(EC.title_contains("Tech With Tim"))
    link = wait.until(EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT, "Tech With")))
    link.click()
