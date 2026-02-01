from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from base_pages.Login_Admin_page import login_Admin_page
from utilities.read_properties import Read_Config
from utilities.custom_logger import Log_Maker
import pytest   

class Test_01_Admin_Login:
    admin_page_url = Read_Config.get_admin_page_url()
    username = Read_Config.get_username()
    password = Read_Config.get_password()
    invalid_username = Read_Config.get_invalid_username()
    logger = Log_Maker.log_gen()

    def test_valid_admin_login(self,setup):
        self.logger.info("**********Test_01_Admin_Login_ Testing Started**********")
        self.logger.info("**********test_valid_admin_login**********")
        self.driver = setup
        self.driver.get(self.admin_page_url)

        self.admin_lp = login_Admin_page(self.driver)
        self.admin_lp.click_login()
        self.admin_lp.enter_username(self.username)
        self.admin_lp.enter_password(self.password)
        self.admin_lp.click_username_login_btn()
        

        if "dashboard" in self.driver.current_url or self.driver.title != "Login":
            self.logger.info("**********valid admin login test passed**********")
            self.driver.close()
            assert True
        else:
            self.driver.save_screenshot(".\\screenshots\\test_valid_admin_login.png")
            self.logger.info("**********valid admin login test failed**********")
            self.driver.close()
            assert False
        

    def test_invalid_admin_login(self,setup):
        self.logger.info("**********Test_01_Admin_Login_Started**********")
        self.logger.info("**********test_invalid_admin_login**********")
        self.driver = setup
        self.driver.get(self.admin_page_url)

        self.admin_lp = login_Admin_page(self.driver)
        self.admin_lp.click_login()
        self.admin_lp.enter_username(self.invalid_username)
        self.admin_lp.enter_password(self.password)
        self.admin_lp.click_username_login_btn()
        expected_result= self.driver.find_element(By.XPATH,"//h3").text 

        if expected_result == "Login":
            self.logger.info("**********invalid admin login test passed**********")
            self.driver.close()
            assert True
            
        else:
            self.driver.save_screenshot(".\\screenshots\\test_invalid_admin_login.png")
            self.logger.info("**********invalid admin login test failed**********")
            self.driver.close()
            assert False
        

    
