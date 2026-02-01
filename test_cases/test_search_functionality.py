from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from base_pages.search_functionality import search_functionality
from utilities.read_properties import Read_Config
from utilities.custom_logger import Log_Maker
import pytest

class Test_02_Search_Functionality:

    def test_search_functionality(self, setup):
        logger = Log_Maker.log_gen()
        admin_page_url = Read_Config.get_admin_page_url()

        logger.info("********** Test_02_Search_Functionality Testing Started **********")

        self.driver = setup
        self.driver.get(admin_page_url)

        self.search_fp = search_functionality(self.driver)

        self.search_fp.click_search_bar()
        self.search_fp.enter_search_text("balen")

        if "बालेन" in self.driver.page_source:
            logger.info("********** Search functionality test PASSED **********")
            self.driver.quit()
            assert True
        else:
            self.driver.save_screenshot("./screenshots/test_search_functionality.png")
            logger.error("********** Search functionality test FAILED **********")
            self.driver.quit()
            assert False
