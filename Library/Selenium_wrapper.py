import logging
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class SeleniumWrapper:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    # ---------------------- ELEMENT ACTIONS -------------------------

    def click_element(self, element):
        """Click an element after waiting for it to be clickable"""
        logging.info(f"Clicking element: {element}")
        self.wait.until(EC.element_to_be_clickable((element[0], element[1])))
        self.driver.find_element(element[0], element[1]).click()

    def enter_element(self, element, text):
        """Clear field and enter text."""
        logging.info(f"Entering text into element: {element} | Value: {text}")
        self.wait.until(EC.visibility_of_element_located((element[0], element[1])))
        ele = self.driver.find_element(element[0], element[1])
        ele.clear()
        ele.send_keys(text)

    def get_text_from_element(self, element):
        """Get text of a single element."""
        logging.info(f"Getting text from element: {element}")
        self.wait.until(EC.visibility_of_element_located((element[0], element[1])))
        return self.driver.find_element(element[0], element[1]).text

    def get_text_from_multiple_elements(self, element):
        """Return TEXT from multiple elements as a list."""
        logging.info(f"Getting texts from multiple elements: {element}")
        elements = self.driver.find_elements(element[0], element[1])
        return [el.text for el in elements]

    # ---------------------- MOUSE ACTIONS -------------------------

    def mouse_over(self, element):
        logging.info(f"Mouse hovering over: {element}")
        ele = self.driver.find_element(element[0], element[1])
        ActionChains(self.driver).move_to_element(ele).perform()
        time.sleep(1)

    def drag_and_drop(self, source, target):
        logging.info(f"Dragging {source} to {target}")
        src = self.driver.find_element(source[0], source[1])
        tgt = self.driver.find_element(target[0], target[1])
        ActionChains(self.driver).drag_and_drop(src, tgt).perform()
        time.sleep(1)

    # ---------------------- FRAME SWITCHING -------------------------

    def switch_to_frame_(self, element):
        logging.info(f"Switching to frame: {element}")
        iframe = self.driver.find_element(element[0], element[1])
        self.driver.switch_to.frame(iframe)

    # ---------------------- WINDOW SWITCHING -------------------------

    def switch_to_window_(self, index=None, title=None, url_contains=None):
        """Switch to browser window using index, title, or URL substring."""
        windows = self.driver.window_handles
        logging.info(f"Available windows: {windows}")

        if index is not None:
            logging.info(f"Switching to window index: {index}")
            self.driver.switch_to.window(windows[index])
            return windows[index]

        if title is not None:
            for win in windows:
                self.driver.switch_to.window(win)
                if self.driver.title == title:
                    logging.info(f"Switched to window with title: {title}")
                    return win
            raise Exception(f"Window with title '{title}' not found")

        if url_contains is not None:
            for win in windows:
                self.driver.switch_to.window(win)
                if url_contains in self.driver.current_url:
                    logging.info(f"Switched to window with URL containing: {url_contains}")
                    return win
            raise Exception(f"Window containing URL '{url_contains}' not found")

        raise Exception("No valid window switch parameter provided")

    # ---------------------- SELECT DROPDOWN -------------------------

    def select_element(self, element, item=None):
        logging.info(f"Selecting from dropdown: {element} | Value: {item}")
        ele = self.driver.find_element(element[0], element[1])
        select = Select(ele)
        if isinstance(item, str):
            select.select_by_visible_text(item)
        elif isinstance(item, int):
            select.select_by_index(item)
        else:
            raise ValueError("Dropdown value must be string or index")

    # ---------------------- EXPLICIT WAIT -------------------------

    def wait_til(self, element):
        """Wait for element to be visible."""
        logging.info(f"Waiting for element: {element}")
        return self.wait.until(EC.visibility_of_element_located((element[0], element[1])))






















# import logging
# import time
# from selenium.common import NoSuchElementException
# from selenium.webdriver import ActionChains
# from selenium.webdriver.support.expected_conditions import visibility_of_element_located
# from selenium.webdriver.support.select import Select
# from selenium.webdriver.support.wait import WebDriverWait
#
# class SeleniumWrapper:
#     def __init__(self, driver):
#         self.driver = driver
#
#     # Generic method is used to click an element
#     def click_element(self, element):
#         self.driver.find_element(element[0], element[1]).click()
#         logging.info("Clicked on")
#
#     # Generic method is used to enter an element
#     def enter_element(self, element, text):
#         self.driver.find_element(element[0], element[1]).send_keys(text)
#
#     # Generic method is used to get text from element
#     def get_text_from_element(self, element):
#         object_ = self.driver.find_element(element[0], element[1])
#         return object_.text
#
#     # Generic method is used to get text from multiple elements
#     def get_text_from_multiple_elements(self, element):
#         objects = self.driver.find_elements(element[0], element[1])
#         return objects
#
#     # Generic method is used to take data from table
#     def get_table_data(self, element):
#         rows = self.driver.find_elements(element[0], element[1])
#         table_data = []
#         for row in rows:
#             table_data.append(row.text)
#         return table_data
#
#     # Generic method is used to move mouse to specifics module
#     def mouse_over(self, element):
#         action = ActionChains(self.driver)
#         electric = self.driver.find_element(element[0], element[1])
#         action.move_to_element(electric).perform()
#         time.sleep(2)
#
#     # Generic method is used to drag element to specifics target element
#     def drag_and_drop(self, source, target):
#         source = self.driver.find_element(source[0], source[1])
#         target = self.driver.find_element(target[0], target[1])
#         action = ActionChains(self.driver)
#         action.drag_and_drop(source, target).perform()
#         time.sleep(4)
#
#     # Generic method is used to switch to iframe
#     def switch_to_frame_(self, element):
#         iframe = self.driver.find_element(element[0], element[1])
#         self.driver.switch_to.frame(iframe)
#         time.sleep(2)
#
#     # Generic method is used to switch new tab
#     def switch_to_window_(self, index=None, title=None, url_contains=None):
#         """Switch to a browser window based on:
#             - index: integer window index
#             - title: exact window title
#             - url_contains: partial URL match"""
#
#         windows = self.driver.window_handles
#
#         # Switch by index
#         if index is not None:
#             self.driver.switch_to.window(windows[index])
#             time.sleep(2)
#             return
#
#         # Switch by title
#         if title is not None:
#             for win in windows:
#                 self.driver.switch_to.window(win)
#                 if self.driver.title == title:
#                     time.sleep(2)
#                     return
#             raise Exception(f"Window with title '{title}' not found")
#
#         # Switch by URL substring
#         if url_contains is not None:
#             for win in windows:
#                 self.driver.switch_to.window(win)
#                 if url_contains in self.driver.current_url:
#                     time.sleep(2)
#                     return
#             raise Exception(f"Window containing URL '{url_contains}' not found")
#
#         raise Exception("No valid parameter provided to switch to window.")
#
#
#
#
#     # Generic method is used for select item
#     def select_element(self, element, item=None):
#         element = self.driver.find_element(element[0], element[1])
#         s = Select(element)
#         if isinstance(item, str):
#             s.select_by_visible_text(item)
#         elif isinstance(item, int):
#             s.select_by_index(item)
#         else:
#             raise Exception
#
#
#     def wait_til(self, element):
#         wait = WebDriverWait(self.driver, timeout=15)
#         if wait.until(visibility_of_element_located((element[0], element[1]))):
#             return
#         # else:
#         #     raise NoSuchElementException