from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import re


class EditData:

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

        WebDriverWait(driver, 10).until(
            EC.url_contains("dashboard")
        )

    def buka_form(self):
        driver = self.driver

        driver.get(f"{self.base_url}/dashboard")

        edit_button = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//a[contains(@href,'edit-data')]"))
        )

        link = edit_button.get_attribute("href")
        driver.get(link)

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.NAME, "judul"))
        )

    def isi_form(self):
        driver = self.driver

        judul = driver.find_element(By.NAME, "judul")
        judul.clear()
        judul.send_keys("Mahasiswa dengan IPk tertinggi angkatan 2023")

        penulis = driver.find_element(By.NAME, "penulis")
        penulis.clear()
        penulis.send_keys("Adimn Uvers")

        konten = driver.find_element(By.NAME, "konten")
        konten.clear()
        konten.send_keys("Konten berita sudah diupdate")

        kategori = Select(driver.find_element(By.NAME, "id_kategori"))
        kategori.select_by_index(1)

        hashtags = driver.find_elements(By.NAME, "hashtags")

        if hashtags:
            driver.execute_script("arguments[0].scrollIntoView({block:'center'});", hashtags[0])
            driver.execute_script("arguments[0].click();", hashtags[0])

    def simpan(self):
        driver = self.driver

        tombol = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Simpan Perubahan')]"))
        )

        driver.execute_script("arguments[0].click();", tombol)

        WebDriverWait(driver, 10).until(
            EC.url_contains("dashboard")
        )
        time.sleep(2)

        print("Edit berhasil.")

    def selesai(self):
        input("Tekan Enter untuk menutup browser...")
        self.driver.quit()


if __name__ == "__main__":
    test = EditData()

    try:
        test.login()
        test.buka_form()
        test.isi_form()
        test.simpan()
    finally:
        test.selesai()