import logging
import time

import pytest
from POM.usercreationPage import LoginPage
from POM.otpPage import OTPPage
from Data.config import Config

logger = logging.getLogger(__name__)

def test_user_creation(hp_smart_app, setup):
    """
    hp_smart_app fixture already opened the HP Smart App and clicked Create Account.
    Now only perform POM flow here.
    """
    windows = setup.window_handles
    print("Windows:", windows)

    setup.switch_to.window(windows[-1])

    uc = LoginPage(setup)
    time.sleep(20)
    uc.enter_firstname(Config.first_name)
    uc.enter_lastname(Config.last_name)
    uc.enter_email(Config.email_id)
    uc.enter_password(Config.password)
    uc.click_createbutton()

    # Switch to mailsac for OTP
    uc.switch_to_window_(Config.mailsac_url)

    cd = OTPPage(setup)
    cd.enter_mail(Config.email_id)
    cd.click_mailsubmit_button()
    cd.click_newmail()
    otp = cd.get_code()

    assert otp is not None, "OTP not received!"

    # Switch back to HP Smart create page
    uc.switch_to_window_(0)
    uc.enter_code(otp)
    uc.click_verifybutton()

# from POM.usercreationPage import UserCreationPage
# from Data.config import Config
#
# def test_user_creation(hp_smart_app):
#     desktop = hp_smart_app  # IMPORTANT
#
#     uc = UserCreationPage(desktop)
#     uc.enter_firstname(Config.first_name)
#     uc.enter_lastname(Config.last_name)
#     uc.enter_email(Config.email_id)
#     uc.enter_password(Config.password)
#     uc.click_create()
