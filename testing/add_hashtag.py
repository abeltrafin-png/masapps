from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
import re

class AddHashtag:

    def __init__(self):
        options = Options()
        options.add_argument("--start-maximized")

        self.driver = webdriver.Chrome(options=options)
        self.base_url = "http://127.0.0.1:5000"

    def login(self):
        driver = self.driver
        driver.get(f"{self.base_url}/login")
        time.sleep(2)

        driver.find_element(By.NAME, "username").send_keys("mhs1")
        driver.find_element(By.NAME, "password").send_keys("123")

        captcha_text = driver.find_element(By.CLASS_NAME, "text-primary").text
        angka = re.findall(r'\d+', captcha_text)
        hasil = int(angka[0]) + int(angka[1])

        driver.find_element(By.NAME, "captcha").send_keys(str(hasil))
        driver.find_element(By.TAG_NAME, "button").click()

        time.sleep(2)

    def buka_form(self):
        self.driver.get(f"{self.base_url}/kelola-hashtag")
        print(self.driver.current_url)
        time.sleep(2)

    def isi_form(self):
        driver = self.driver
        time.sleep(2)

        driver.find_element(By.NAME, "nama_hashtag").send_keys("#Terbaik")

    def simpan(self):
        self.driver.find_element(
            By.XPATH,
            "//button[contains(text(),'Simpan Hashtag')]"
        ).click()

        time.sleep(3)

        print("Hashtag berhasil ditambahkan.")

    def selesai(self):
        input("Tekan Enter untuk menutup browser...")
        self.driver.quit()

if __name__ == "__main__":

    test = AddHashtag()

    try:
        test.login()
        test.buka_form()
        test.isi_form()
        test.simpan()
    finally:
        test.selesai()