from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import re


class DeleteHashtag:

    def __init__(self):
        options = Options()
        options.add_argument("--start-maximized")

        self.driver = webdriver.Chrome(options=options)
        self.base_url = "http://127.0.0.1:5000"

    def login(self):
        driver = self.driver

        driver.get(f"{self.base_url}/login")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.NAME, "username"))
        )

        driver.find_element(By.NAME, "username").send_keys("mhs1")
        driver.find_element(By.NAME, "password").send_keys("123")

        captcha_text = driver.find_element(By.CLASS_NAME, "text-primary").text

        angka = re.findall(r'\d+', captcha_text)

        hasil = int(angka[0]) + int(angka[1])

        driver.find_element(By.NAME, "captcha").send_keys(str(hasil))

        driver.find_element(By.TAG_NAME, "button").click()

    def buka_halaman(self):
        self.driver.get(f"{self.base_url}/kelola-hashtag")

    def hapus(self):

        driver = self.driver

        tombol = WebDriverWait(driver,10).until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//a[contains(@href,'delete-hashtag')]"
                )
            )
        )

        driver.execute_script(
            "arguments[0].scrollIntoView();",
            tombol
        )

        time.sleep(1)

        tombol.click()

        alert = WebDriverWait(driver,10).until(
            EC.alert_is_present()
        )

        alert.accept()

        time.sleep(3)

        print("Hashtag berhasil dihapus")

    def selesai(self):
        input("Tekan Enter untuk menutup browser...")
        self.driver.quit()


if __name__ == "__main__":

    test = DeleteHashtag()

    try:
        test.login()
        test.buka_halaman()
        test.hapus()
    finally:
        test.selesai()