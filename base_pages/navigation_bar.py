from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait    
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.custom_logger import Log_Maker

class navigation_bar:
    # Use relative XPaths or better CSS selectors if possible
    nav_items = {
        "samachar": "//nav//ul/li[2]/a",
        "business": "//nav//ul/li[3]/a",
        "jibansaili": "//nav//ul/li[4]/a",
        "manoranjan": "//nav//ul/li[5]/a",
        "bichar": "//nav//ul/li[6]/a",
        "khel": "//nav//ul/li[7]/a",
        "others": "//nav//ul/li[8]/a"
    }

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)  # Increased wait time
        self.logger = Log_Maker.log_gen()      # Add logging support

    def click_nav_item(self, item_name):
        """
        Generic function to click any nav item by name
        """
        xpath = self.nav_items.get(item_name)
        if not xpath:
            self.logger.error(f"Navigation item '{item_name}' not found!")
            raise ValueError(f"No XPath defined for {item_name}")
        try:
            link = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, xpath))
            )
            link.click()
            self.logger.info(f"Clicked on '{item_name}' successfully.")
        except TimeoutException:
            self.driver.save_screenshot(f".\\screenshots\\click_{item_name}_timeout.png")
            self.logger.error(f"Failed to click '{item_name}' - element not clickable!")
            raise

    # Convenience methods for backward compatibility
    def click_samachar(self): self.click_nav_item("samachar")
    def click_business(self): self.click_nav_item("business")
    def click_jibansaili(self): self.click_nav_item("jibansaili")
    def click_manoranjan(self): self.click_nav_item("manoranjan")
    def click_bichar(self): self.click_nav_item("bichar")
    def click_khel(self): self.click_nav_item("khel")
    def click_others(self): self.click_nav_item("others")
