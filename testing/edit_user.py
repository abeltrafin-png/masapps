from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import re


class EditUser:

    def __init__(self):
        options = Options()
        options.add_argument("--start-maximized")

        self.driver = webdriver.Chrome(options=options)
        self.base_url = "http://127.0.0.1:5000"

    def login(self):
        driver = self.driver

        driver.get(f"{self.base_url}/login")

        WebDriverWait(driver,10).until(
            EC.presence_of_element_located(
                (By.NAME,"username")
            )
        )

        driver.find_element(
            By.NAME,
            "username"
        ).send_keys("mhs1")

        driver.find_element(
            By.NAME,
            "password"
        ).send_keys("123")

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

        WebDriverWait(driver,10).until(
            EC.url_contains("dashboard")
        )

    def buka_form(self):
        driver = self.driver

        driver.get(
            f"{self.base_url}/kelola-user"
        )

        tombol_edit = WebDriverWait(driver,10).until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//a[contains(@href,'edit-user')]"
                )
            )
        )

        tombol_edit.click()

    def isi_form(self):
        driver = self.driver

        username = WebDriverWait(driver,10).until(
            EC.presence_of_element_located(
                (
                    By.NAME,
                    "username"
                )
            )
        )

        username.clear()

        username.send_keys(
            "mhs_edit"
        )

        nama = driver.find_element(
            By.NAME,
            "nama_lengkap"
        )

        nama.clear()

        nama.send_keys(
            "Abelina Update"
        )

        role = Select(
            driver.find_element(
                By.NAME,
                "role"
            )
        )

        role.select_by_value(
            "mahasiswa"
        )

    def simpan(self):
        driver = self.driver

        tombol = WebDriverWait(driver,10).until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//button"
                )
            )
        )

        tombol.click()

        time.sleep(3)

        print("User berhasil diedit")

    def selesai(self):
        input("Tekan Enter...")
        self.driver.quit()


if __name__=="__main__":

    test=EditUser()

    try:
        test.login()
        test.buka_form()
        test.isi_form()
        test.simpan()

    finally:
        test.selesai()