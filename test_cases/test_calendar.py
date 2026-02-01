from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait    
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.read_properties import Read_Config
from utilities.custom_logger import Log_Maker
from base_pages.Calendar import calendar
import pytest
import os

class Test_04_Calendar:

    def test_calendar_functionality(self, setup):
        logger = Log_Maker.log_gen()
        admin_page_url = Read_Config.get_admin_page_url()

        logger.info("********** Test_04_Calendar Testing Started **********")

        self.driver = setup
        self.driver.get(admin_page_url)

        self.calendar_fp = calendar(self.driver)

        try:
            self.calendar_fp.click_calendar_icon()
          

            # Verify if the selected year and month are reflected in the page source
            if "calendar" in self.driver.page_source:
                logger.info("********** Calendar functionality test PASSED **********")
                self.driver.quit()
                assert True
            else:
                raise TimeoutException("Selected year or month not found in page source")

        except TimeoutException:
            # Create screenshots folder if it doesn't exist
            if not os.path.exists("./screenshots"):
                os.makedirs("./screenshots")
            self.driver.save_screenshot("./screenshots/test_calendar_functionality.png")
            logger.error("********** Calendar functionality test FAILED **********")
            self.driver.quit()
            assert False
    
    def test_date_change(self, setup):
        logger = Log_Maker.log_gen()
        calendar_page_url = Read_Config.get_calendar_page_url()

        logger.info("********** Test_04_Calendar Date Change Testing Started **********")

        self.driver = setup
        self.driver.get(calendar_page_url)

        self.calendar_fp = calendar(self.driver)

        try:
            self.calendar_fp.select_month()
            self.calendar_fp.change_date()

            # Verify if the date change is reflected in the page source
            if "April" in self.driver.page_source:
                logger.info("********** Date change functionality test PASSED **********")
                self.driver.quit()
                assert True
            else:
                raise TimeoutException("Date change not found in page source")

        except TimeoutException:
            # Create screenshots folder if it doesn't exist
            if not os.path.exists("./screenshots"):
                os.makedirs("./screenshots")
            self.driver.save_screenshot("./screenshots/test_date_change_functionality.png")
            logger.error("********** Date change functionality test FAILED **********")
            self.driver.quit()
            assert False
