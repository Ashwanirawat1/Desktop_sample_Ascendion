from pywinauto import Desktop, keyboard


class LoginPage:

    def __init__(self, desktop):
        self.desktop = desktop

        # Attach to HP Account WebView
        self.win = self.desktop.window(title_re=HPAppLocators.WEB_TITLE)
        self.win.wait("exists visible enabled ready", timeout=20)
        self.win.set_focus()
        time.sleep(2)

    def enter_firstname(self, text):
        field = self.win.child_window(**HPAppLocators.FIELD_FIRST_NAME)
        field.click_input()
        keyboard.send_keys("^a{BACKSPACE}")
        keyboard.send_keys(text, with_spaces=True)

    def enter_lastname(self, text):
        field = self.win.child_window(**HPAppLocators.FIELD_LAST_NAME)
        field.click_input()
        keyboard.send_keys("^a{BACKSPACE}")
        keyboard.send_keys(text, with_spaces=True)

    def enter_email(self, text):
        field = self.win.child_window(**HPAppLocators.FIELD_EMAIL)
        field.click_input()
        keyboard.send_keys("^a{BACKSPACE}")
        keyboard.send_keys(text, with_spaces=True)

    def enter_password(self, text):
        field = self.win.child_window(**HPAppLocators.FIELD_PASSWORD)
        field.click_input()
        keyboard.send_keys("^a{BACKSPACE}")
        keyboard.send_keys(text, with_spaces=True)

    def click_createbutton(self):
        btn = self.win.child_window(**HPAppLocators.BTN_CREATE_SUBMIT)
        btn.wait("visible enabled ready", timeout=20)
        btn.click_input()
        time.sleep(6)

    def enter_code(self, otp):
        field = self.win.child_window(**HPAppLocators.FIELD_OTP_CODE)
        field.wait("visible enabled ready", timeout=20)
        field.click_input()
        keyboard.send_keys("^a{BACKSPACE}")
        keyboard.send_keys(otp)

    def click_verifybutton(self):
        btn = self.win.child_window(**HPAppLocators.BTN_VERIFY_CODE)
        btn.wait("visible enabled ready", timeout=15)
        btn.click_input()
        time.sleep(4)


from pywinauto import Desktop
from Data.locators import HPAppLocators
import time

class UserCreationPage:

    def __init__(self, desktop: Desktop):
        self.desktop = desktop
        self.win = self.desktop.window(title_re=HPAppLocators.WEB_TITLE)
        self.win.wait("exists visible enabled ready", timeout=30)
        self.win.set_focus()

    def enter_firstname(self, text):
        self.win.child_window(**HPAppLocators.FIELD_FIRST_NAME).type_keys(text)

    def enter_lastname(self, text):
        self.win.child_window(**HPAppLocators.FIELD_LAST_NAME).type_keys(text)

    def enter_email(self, text):
        self.win.child_window(**HPAppLocators.FIELD_EMAIL).type_keys(text)

    def enter_password(self, text):
        self.win.child_window(**HPAppLocators.FIELD_PASSWORD).type_keys(text)

    def click_create(self):
        self.win.child_window(**HPAppLocators.BTN_CREATE_SUBMIT).click_input()
        time.sleep(4)

