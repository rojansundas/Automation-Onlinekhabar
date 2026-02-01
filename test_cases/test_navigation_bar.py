from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait    
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.read_properties import Read_Config
from utilities.custom_logger import Log_Maker
from base_pages.navigation_bar import navigation_bar
import pytest
import os

class Test_03_Navigation_Bar:

    @pytest.mark.parametrize("nav_item,expected_text,screenshot", [
        ("samachar", "समाचार", "test_navigation_bar_samachar.png"),
        ("business", "व्याबिजनेस", "test_navigation_bar_business.png"),
        ("jibansaili", "जीवनशैली", "test_navigation_bar_jibansaili.png"),
        ("manoranjan", "मनोरञ्जन", "test_navigation_bar_manoranjan.png"),
        ("bichar", "बिचार", "test_navigation_bar_bichar.png"),
        ("khel", "खेलकुद", "test_navigation_bar_khel.png"),
        ("others", "अन्य", "test_navigation_bar_others.png")
    ])
    def test_navigation_items(self, setup, nav_item, expected_text, screenshot):
        """
        Generic test for navigation bar items
        """
        logger = Log_Maker.log_gen()
        admin_page_url = Read_Config.get_admin_page_url()

        logger.info("********** Test_03_Navigation_Bar Started **********")

        driver = setup
        driver.get(admin_page_url)

        nav_bar = navigation_bar(driver)

        try:
            # Click the nav item using generic method
            nav_bar.click_nav_item(nav_item)

            # Wait for expected text to appear in page source
            WebDriverWait(driver, 10).until(
                lambda d: expected_text in d.page_source
            )
            logger.info(f"********** '{nav_item}' navigation test PASSED **********")

        except TimeoutException:
            # Create screenshots folder if it doesn't exist
            if not os.path.exists("./screenshots"):
                os.makedirs("./screenshots")

            driver.save_screenshot(f"./screenshots/{screenshot}")
            logger.error(f"********** '{nav_item}' navigation test FAILED **********")
            driver.quit()
            assert False, f"{nav_item} navigation test failed"

        finally:
            # Navigate back to home page for next item
            driver.back()

        # If last item, close the driver
        if nav_item == "others":
            driver.quit()
            logger.info("********** Navigation Bar Test Completed **********")
            assert True
  