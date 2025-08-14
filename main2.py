from selenium.webdriver import Remote, ChromeOptions
from selenium.webdriver.chromium.remote_connection import ChromiumRemoteConnection
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

AUTH = "brd-customer-hl_531a6ac4-zone-scraping_selinium_tutorial:0hya0v0v9c02"
SBR_WEBDRIVER = f"https://{AUTH}@brd.superproxy.io:9515"


def main():
    print("Connecting to Browser API...")
    sbr_connection = ChromiumRemoteConnection(SBR_WEBDRIVER, "goog", "chrome")

    with Remote(sbr_connection, options=ChromeOptions()) as driver:
        print("Connected! Navigating...")
        driver.get("https://google.com")

        # ⏳ Ждём кнопку "Acceptă tot" и нажимаем
        try:
            WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable(
                    (By.XPATH, '//button[normalize-space()="Acceptă tot"]')
                )
            ).click()
            print("Cookies accepted.")
        except Exception as e:
            print("Cookie consent not found or error:", e)

        # 📸 Скриншот страницы
        driver.get_screenshot_as_file("./page.png")
        print("Page source:\n")
        print(driver.page_source)


if __name__ == "__main__":
    main()
