import pytest
import logging
from pywinauto.keyboard import send_keys
from pywinauto import Desktop
from selenium import webdriver

logger = logging.getLogger(__name__)

@pytest.fixture(scope="session")
def hp_smart_app():
    """
    Launch HP Smart and navigate to Create Account screen.
    Returns the main window for further automation.
    """
    try:
        send_keys("{VK_LWIN}HP Smart{ENTER}")
        logger.info("Launching HP Smart...")

        desktop = Desktop(backend="uia")

        main_win = desktop.window(title_re=".*HP Smart.*")
        main_win.wait("exists visible enabled ready", timeout=40)
        main_win.set_focus()
        logger.info("HP Smart window detected.")

        # Flexible locator for Manage HP Account
        manage_account_btn = main_win.child_window(
            title_re=".*Manage.*Account.*",
            control_type="Button"
        )
        manage_account_btn.wait("visible enabled ready", timeout=40)
        manage_account_btn.click_input()
        logger.info("Clicked Manage HP Account.")

        # Flexible locator for Create Account
        create_account_btn = main_win.child_window(
            title_re=".*Create.*",
            control_type="Button"
        )
        create_account_btn.wait("visible enabled ready", timeout=40)
        create_account_btn.click_input()
        logger.info("Clicked Create Account.")

        return main_win  # return main window

    except Exception as e:
        logger.error(f"HP Smart failed to launch: {e}")
        pytest.fail(f"HP Smart launch failed: {e}")



@pytest.fixture
def setup():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


#
# import time
# import pytest
# import logging
# from pywinauto import Desktop
# from pywinauto.keyboard import send_keys
#
# logger = logging.getLogger(__name__)
#
# @pytest.fixture(scope="session")
# def hp_smart_app():
#     """
#     Launch HP Smart and navigate to Create Account screen.
#     Returns Desktop instance for further automation.
#     """
#     try:
#         send_keys("{VK_LWIN}HP Smart{ENTER}")
#         logger.info("Launching HP Smart...")
#
#         desktop = Desktop(backend="uia")
#
#         main_win = desktop.window(title_re=".*HP Smart.*")
#         main_win.wait("exists visible enabled ready", timeout=40)
#         main_win.set_focus()
#         logger.info("HP Smart window detected.")
#
#         main_win.child_window(
#             title="Manage HP Account",
#             auto_id="HpcSignedOutIcon",
#             control_type="Button",
#         ).wait("visible enabled ready", timeout=20).click_input()
#
#         main_win.child_window(
#             auto_id="HpcSignOutFlyout_CreateBtn",
#             control_type="Button",
#         ).wait("visible enabled ready", timeout=20).click_input()
#
#         time.sleep(6)  # 🔥 critical: wait for HP Account WebView
#
#         return desktop
#
#     except Exception as e:
#         logger.error(f"HP Smart failed to launch: {e}")
#         pytest.fail(f"HP Smart launch failed: {e}")
#
#
# @pytest.fixture
# def setup():
#     from selenium import webdriver
#     driver = webdriver.Chrome()
#     driver.maximize_window()
#     yield driver
#     driver.quit()
