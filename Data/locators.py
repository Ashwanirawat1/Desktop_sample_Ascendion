from selenium.webdriver.common.by import By

class Path:
    #HP user creation page
    sleep = 2

    first_name = (By.XPATH, "//input[@id='firstName']")
    last_name = (By.ID, "lastName")
    email_input = (By.XPATH, f"//input[@aria-describedby='email-helper-text']")
    paswword_input = (By.XPATH, f"//label[@id='password-label']/..//input")
    create_button = (By.ID, "sign-up-submit")
    code_enter = (By.XPATH, f"//label[@id= 'code-label']/..//input")
    verify_button = (By.XPATH, f"//button[@type='submit']")

    #mailsac page
    mail_enter = (By.XPATH, f"//input[@id='field_a1xtj']")
    mailsubmit_button = (By.XPATH, f"//button[@type='submit']")
    click_mail = (By.XPATH, "//tr[@class='clickable ng-scope']")
    code = (By.XPATH, f"//p[@class='code']")


class HPAppLocators:
    APP_TITLE = ".*HP Smart.*"
    BTN_MANAGE_ACCOUNT = {"title": "Manage HP Account", "auto_id": "HpcSignedOutIcon", "control_type": "Button"}
    BTN_CREATE_ACCOUNT = {"auto_id": "HpcSignOutFlyout_CreateBtn", "control_type": "Button"}

    WEB_TITLE = ".*HP account.*"
    FIELD_FIRST_NAME = {"auto_id": "firstName", "control_type": "Edit"}
    FIELD_LAST_NAME = {"auto_id": "lastName", "control_type": "Edit"}
    FIELD_EMAIL = {"auto_id": "email", "control_type": "Edit"}
    FIELD_PASSWORD = {"auto_id": "password", "control_type": "Edit"}
    BTN_CREATE_SUBMIT = {"auto_id": "sign-up-submit", "control_type": "Button"}

    FIELD_OTP_CODE = {"auto_id": "code", "control_type": "Edit"}
    BTN_VERIFY_CODE = {"auto_id": "submit-code", "control_type": "Button"}