

from Library.Selenium_wrapper import SeleniumWrapper
from Data.locators import Path
import time


class OTPPage(SeleniumWrapper):

    def __init__(self, driver):
        super().__init__(driver)

    def enter_mail(self, text):
        self.enter_element(Path.mail_enter, text)
        time.sleep(Path.sleep)

    def click_mailsubmit_button(self):
        self.click_element(Path.mailsubmit_button)
        time.sleep(Path.sleep)

    def click_newmail(self):
        self.click_element(Path.click_mail)
        time.sleep(Path.sleep)

    def get_code(self):
        return self.get_text_from_element(Path.code)
