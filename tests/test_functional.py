"""Selenium yaşam döngüsü çatısı; henüz test metodu yoktur.

İlk tarayıcı testinizi bu sınıfa test_ ile başlayan bir metot olarak ekleyiniz.
Metot yalnızca self alır; pytest fixture parametresi eklemeyiniz.
Sunucuyu ayrı terminalde başlatınız. pytest sunucuyu kendiliğinden açmaz.
"""
import os
import unittest

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


@pytest.mark.browser
class StudentSearchFunctionalTests(unittest.TestCase):
    def setUp(self):
        options = webdriver.ChromeOptions()
        if os.environ.get("HEADLESS", "1") == "1":
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,900")
        options.add_argument("--disable-dev-shm-usage")
        if os.environ.get("CHROME_NO_SANDBOX") == "1":
            options.add_argument("--no-sandbox")
        if os.environ.get("CHROME_BINARY"):
            options.binary_location = os.environ["CHROME_BINARY"]
        service = (
            Service(executable_path=os.environ["CHROMEDRIVER"])
            if os.environ.get("CHROMEDRIVER")
            else Service()
        )
        self.browser = webdriver.Chrome(service=service, options=options)
        self.browser.set_page_load_timeout(10)
        self.wait = WebDriverWait(self.browser, 5)
        self.base_url = os.environ.get("BASE_URL", "http://127.0.0.1:8000")

    def tearDown(self):
        if hasattr(self, "browser"):
            self.browser.quit()

    def test_s1_initial_page_displays_form_and_prompt(self):
        self.browser.get(f"{self.base_url}/")

        heading = self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "h1")))
        self.assertEqual(heading.text.strip(), "Öğrenci Sorgulama")

        student_input = self.browser.find_element(By.ID, "student-no")
        self.assertTrue(student_input.is_displayed())
        self.assertEqual(student_input.get_attribute("name"), "student_no")
        self.assertEqual(student_input.get_attribute("type"), "text")
        self.assertIsNone(student_input.get_attribute("required"))

        search_button = self.browser.find_element(By.ID, "search-button")
        self.assertTrue(search_button.is_displayed())

        search_message = self.browser.find_element(By.ID, "search-message")
        self.assertTrue(search_message.is_displayed())
        self.assertEqual(search_message.text.strip(), "Öğrenci numarası giriniz.")

        result_cards = self.browser.find_elements(By.ID, "student-result")
        self.assertEqual(result_cards, [])

    def test_s2_valid_search_displays_student_card(self):
        self.browser.get(f"{self.base_url}/")

        student_input = self.wait.until(
            EC.presence_of_element_located((By.ID, "student-no"))
        )
        self.assertEqual(self.browser.find_elements(By.ID, "student-result"), [])

        student_input.send_keys("20260001")
        self.browser.find_element(By.ID, "search-button").click()

        result_card = self.wait.until(
            EC.visibility_of_element_located((By.ID, "student-result"))
        )
        self.assertTrue(result_card.is_displayed())

        result_no = self.browser.find_element(By.ID, "result-student-no")
        result_name = self.browser.find_element(By.ID, "result-full-name")
        self.assertEqual(result_no.text.strip(), "20260001")
        self.assertEqual(result_name.text.strip(), "Ada Deniz")

        search_message = self.browser.find_element(By.ID, "search-message")
        self.assertEqual(search_message.text.strip(), "Öğrenci bulundu.")

    def test_s4_unknown_search_displays_not_found_without_result_card(self):
        self.browser.get(f"{self.base_url}/")

        student_input = self.wait.until(
            EC.presence_of_element_located((By.ID, "student-no"))
        )
        student_input.send_keys("99999999")
        self.browser.find_element(By.ID, "search-button").click()

        self.wait.until(
            EC.text_to_be_present_in_element(
                (By.ID, "search-message"),
                "Öğrenci bulunamadı.",
            )
        )
        search_message = self.browser.find_element(By.ID, "search-message")
        self.assertEqual(search_message.text.strip(), "Öğrenci bulunamadı.")
        self.assertEqual(
            self.browser.find_elements(By.ID, "student-result"),
            [],
        )
        
    def test_s7_sequential_searches_refresh_and_clear_result_card(self):
        self.browser.get(f"{self.base_url}/")

        student_input = self.wait.until(
            EC.presence_of_element_located((By.ID, "student-no"))
        )
        student_input.clear()
        student_input.send_keys("20260001")
        self.browser.find_element(By.ID, "search-button").click()

        self.wait.until(
            EC.text_to_be_present_in_element(
                (By.ID, "result-full-name"),
                "Ada Deniz",
            )
        )
        self.assertEqual(
            self.browser.find_element(By.ID, "result-student-no").text.strip(),
            "20260001",
        )

        student_input = self.wait.until(
            EC.presence_of_element_located((By.ID, "student-no"))
        )
        student_input.clear()
        student_input.send_keys("20260002")
        self.browser.find_element(By.ID, "search-button").click()

        self.wait.until(
            EC.text_to_be_present_in_element(
                (By.ID, "result-full-name"),
                "Ege Kaya",
            )
        )
        self.assertEqual(
            self.browser.find_element(By.ID, "result-student-no").text.strip(),
            "20260002",
        )

        student_input = self.wait.until(
            EC.presence_of_element_located((By.ID, "student-no"))
        )
        student_input.clear()
        student_input.send_keys("99999999")
        self.browser.find_element(By.ID, "search-button").click()

        self.wait.until(
            EC.text_to_be_present_in_element(
                (By.ID, "search-message"),
                "Öğrenci bulunamadı.",
            )
        )
        self.assertEqual(self.browser.find_elements(By.ID, "student-result"), [])