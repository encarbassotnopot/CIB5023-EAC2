from django.test import TestCase
from django.contrib.auth.models import User
from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from selenium import webdriver
from selenium.webdriver.common.by import By

# Create your tests here.
class MySeleniumTests(StaticLiveServerTestCase):
    # no crearem una BD de test en aquesta ocasió (comentem la línia)
    #fixtures = ['testdb.json',]
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        options = webdriver.ChromeOptions()
        options.add_argument('--headless')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        cls.driver = webdriver.Chrome(options=options)
        cls.driver.implicitly_wait(5)
        # creem superusuari
        user = User.objects.create_user("isard", "isard@isardvdi.com", "pirineus")
        user.is_superuser = True
        user.is_staff = True
        user.save()

    def test_eac2(self):
        self.driver.get(f'{self.live_server_url}/admin/')
        element = self.driver.find_element(By.ID, "id_username")
        element.send_keys("isard")
        element = self.driver.find_element(By.ID, "id_password")
        element.send_keys("pirineus")
        element.submit()
        self.driver.implicitly_wait(5)
        element = self.driver.find_element(By.XPATH, "//a[@href='/']")
        element.click()
        assert "EAC2 exitós!" in self.driver.page_source
