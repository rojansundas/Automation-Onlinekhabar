from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

class calendar:

    calendar_icon_xpath = "/html/body/div[7]/nav/div/div[4]/div[1]/a[1]"
    year_picker_xpath = "//div[@class=' css-19bb58m']"
    month_picker_xpath = "/html/body/div[1]/section/div/div[2]/div[2]/div[3]/div[3]/div/div[2]/div[1]/form/div/div[1]/div[3]/div"
    change_date_button_xpath = "//button[@class='btn btn-medium primary primary-gradient ']"




    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def click_calendar_icon(self):
        calendar_icon = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, self.calendar_icon_xpath))
        )
        calendar_icon.click()

    def select_month(self):
        self.wait.until(
            EC.element_to_be_clickable((By.XPATH, self.month_picker_xpath))
        ).click()
        self.wait.until(
            EC.element_to_be_clickable((By.XPATH,"//div[text()='बैशाख']"))
        ).click()

    def change_date(self):
        self.wait.until(EC.element_to_be_clickable((By.XPATH, self.change_date_button_xpath))).click()