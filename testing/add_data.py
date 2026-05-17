from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import Select
import time
import re

class AddData:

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

        captcha_text = driver.find_element(
            By.CLASS_NAME,
            "text-primary"
        ).text

        angka = re.findall(r'\d+', captcha_text)

        hasil = int(angka[0]) + int(angka[1])

        driver.find_element(
            By.NAME,
            "captcha"
        ).send_keys(str(hasil))

        driver.find_element(
            By.TAG_NAME,
            "button"
        ).click()

            time.sleep(2)

            print("Login berhasil.")

    def buka_form(self):

        self.driver.get(f"{self.base_url}/add-data")

        time.sleep(2)

    def isi_form(self):

        driver = self.driver

        driver.find_element(
            By.NAME,
            "judul"
        ).send_keys("TIF dan TPL Meraih Prestasi di Film Pendek Champion se Kota Batam")

        driver.find_element(
            By.NAME,
            "penulis"
        ).send_keys("Admin")

        driver.find_element(
            By.NAME,
            "konten"
        ).send_keys("TIF dan TPL Meraih Prestasi di Film Pendek Champion se Kota Batam")

        driver.find_element(
            By.NAME,
            "gambar"
        ).send_keys(
            r"C:\Users\stevi\Pictures\test.jpeg"
        )

        kategori = Select(
            driver.find_element(By.NAME, "id_kategori")
        )

        kategori.select_by_index(1)

        hashtags = driver.find_elements(By.NAME, "hashtags")

        if hashtags:

            driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center'});",
                hashtags[0]
            )

            time.sleep(1)

            driver.execute_script(
                "arguments[0].click();",
                hashtags[0]
            )

    def simpan(self):

        self.driver.find_element(
            By.XPATH,
            "//button[contains(text(),'Simpan')]"
        ).click()

        time.sleep(3)

        print("Data berita berhasil ditambahkan.")

    def selesai(self):
        input("Tekan Enter untuk menutup browser...")
        self.driver.quit()


if __name__ == "__main__":

    test = AddData()

    test.login()

    test.buka_form()

    test.isi_form()

    test.simpan()

    test.selesai()