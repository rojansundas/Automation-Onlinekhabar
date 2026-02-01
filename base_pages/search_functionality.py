from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait 
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

class search_functionality:
    search_bar_xpath = "/html/body/div[7]/div[1]/div/div[2]/form/input"


    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,10)

    def click_search_bar(self):
        search_bar = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, self.search_bar_xpath))
        )
        search_bar.click()

    def enter_search_text(self, search_text):
        search_text_field = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, self.search_bar_xpath))
        )
        search_text_field.clear()   
        search_text_field.send_keys(search_text)
        search_text_field.send_keys(Keys.ENTER)
    
