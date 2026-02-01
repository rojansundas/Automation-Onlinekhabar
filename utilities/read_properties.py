import configparser
import os

# Absolute path to config.ini
CONFIG_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),  # folder where read_properties.py is
    "..",                                         # move one level up (project root)
    "configurations",
    "config.ini"
)

config = configparser.RawConfigParser()
config.read(CONFIG_FILE)

class Read_Config:
    @staticmethod
    def get_admin_page_url():
        return config.get('admin login info','admin_page_url')
    
    @staticmethod
    def get_username():
        return config.get('admin login info','username')
        
    @staticmethod
    def get_password():
        return config.get('admin login info','password')
    
    @staticmethod
    def get_invalid_username():     
        return config.get('admin login info','invalid_username')
    
    @staticmethod
    def get_calendar_page_url():
        return config.get('calendar page info','calendar_page_url')
    
    @staticmethod
    def get_share_page_url():
        return config.get('share page info','share_page_url')
    
    @staticmethod
    def get_calculator_page_url():
        return config.get('calculator page info','calculator_page_url')
    
    @staticmethod
    def get_quantity():
        return config.get('calculator page info','quantity')
    
    @staticmethod
    def get_share_price():
        return config. get('calculator page info','share_price')
    
