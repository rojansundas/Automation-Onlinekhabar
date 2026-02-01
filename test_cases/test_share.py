from selenium.common.exceptions import TimeoutException
from utilities.read_properties import Read_Config
from utilities.custom_logger import Log_Maker
from base_pages.Share import share
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

import os


class Test_05_Share:

    def test_share_functionality(self, setup):
        logger = Log_Maker.log_gen()
        admin_page_url = Read_Config.get_admin_page_url()

        logger.info("********** Test_05_Share Testing Started **********")

        driver = setup
        driver.get(admin_page_url)

        share_fp = share(driver)

        try:
            share_fp.click_share_icon()

            if "Share" in driver.page_source:
                logger.info("********** Share functionality test PASSED **********")
                assert True
            else:
                raise TimeoutException("Share text not found")

        except Exception as e:
            os.makedirs("./screenshots", exist_ok=True)
            driver.save_screenshot("./screenshots/test_share_functionality.png")
            logger.error(f"********** Share functionality test FAILED ********** {e}")
            assert False

        finally:
            driver.quit()

    def test_share_page_navigation(self, setup):
        logger = Log_Maker.log_gen()
        share_page_url = Read_Config.get_share_page_url()

        logger.info("********** Test_05_Share Page Navigation Testing Started **********")

        driver = setup
        driver.get(share_page_url)

        share_fp = share(driver)

        try:
            share_fp.click_share_calculator()

            if "Share Calculator" in driver.page_source:
                logger.info("********** Share page navigation test PASSED **********")
                assert True
            else:
                raise TimeoutException("Share Calculator text not found")

        except Exception as e:
            os.makedirs("./screenshots", exist_ok=True)
            driver.save_screenshot("./screenshots/test_share_page_navigation.png")
            logger.error(f"********** Share page navigation test FAILED ********** {e}")
            assert False

        finally:
            driver.quit()

    def test_share_calculator(self, setup):
        logger = Log_Maker.log_gen()

        calculator_page_url = Read_Config.get_calculator_page_url()
        quantity = Read_Config.get_quantity()
        share_price = Read_Config.get_share_price()

        logger.info("********** Test_05_Share Calculator Testing Started **********")

        driver = setup
        driver.get(calculator_page_url)

        calculator_fp = share(driver)

    
        calculator_fp.enter_share_quantity(quantity)
        calculator_fp.enter_purchase_price(share_price)
        calculator_fp.calculate()

        
        if "Total Amount Payable" in self.driver.page_source:
            logger.info("*********test calculator sucessfully passed")
            assert True
        else:
            logger.info("**********test fail*********")
            assert False
