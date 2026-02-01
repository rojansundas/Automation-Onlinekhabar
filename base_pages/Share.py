from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class share:
    share_icon_xpath = "/html/body/div[7]/nav/div/div[4]/div[1]/a[2]"
    share_calculator_xpath = "/html/body/div[1]/div/section/main/div/section[2]/section/div/div/a[1]/article/span"

    enter_share_quantity_id = "quantity"   # ✅ ID ONLY
    enter_purchase_price_id = "price"      # ✅ ID ONLY

    calculate_button_xpath = "/html/body/div[1]/div/section/main/div/section/section[3]/section[2]/div/article[1]/form/div[4]/button[1]"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def click_share_icon(self):
        self.wait.until(
            EC.element_to_be_clickable((By.XPATH, self.share_icon_xpath))
        ).click()

    def click_share_calculator(self):
        self.wait.until(
            EC.element_to_be_clickable((By.XPATH, self.share_calculator_xpath))
        ).click()

    def enter_share_quantity(self, s_quantity):
        qty = self.wait.until(
            EC.visibility_of_element_located((By.ID, self.enter_share_quantity_id))
        )
        qty.clear()
        qty.send_keys(str(s_quantity))

    def enter_purchase_price(self, s_price):
        price = self.wait.until(
            EC.visibility_of_element_located((By.ID, self.enter_purchase_price_id))
        )
        price.clear()
        price.send_keys(str(s_price))

    def calculate(self):
        self.wait.until(
            EC.element_to_be_clickable((By.XPATH, self.calculate_button_xpath))
        ).click()
