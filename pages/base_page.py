from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Page:
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,10)
        self.base_url = "https://soft.reelly.io/sign-in"


    def open_url(self, end_url=''):
        self.driver.get(self.base_url + end_url)

    def find_element(self,*locator):
        return self.driver.find_element(*locator)

    def find_elements(self,*locator):
        return self.driver.find_elements(*locator)

    def click(self, *locator):
        self.driver.find_element(*locator).click()


    def input_text(self, text, *locator):
        self.driver.find_element(*locator).send_keys(text)


    def get_current_window_handle(self):
        return self.driver.window_handle


    def switch_to_new_window(self):
        self.driver.wait.until(EC.new_window_is_opened)
        all_windows = self.driver.window_handles
        print('All windows: ', all_windows)
        print('Switch to window: ', all_windows)
        self.driver.switch_to_window(all_windows[1])


    def switch_to_window_by_id(self, window_id):
        self.driver.switch_to_window(window_id)


    def hover_element(self, *locator, locator2):
        element = self.driver.find_element(*locator)
        actions = ActionChains(self.driver)
        actions.move_to_element(element).click().move_to_element(*locator2).click().perform()



    def wait_until_present(self, locator):
        self.wait.until(
            EC.presence_of_element_located(locator),
            message=f"Element {locator} was not present."
        )


    def wait_until_element_invisible(self, *locator):
        self.wait.until(
            EC.invisibility_of_element_located(),
            message=f'Element still visible by locator {locator}'
        )


    def wait_until_clickable(self, locator):
        self.wait.until(
            EC.element_to_be_clickable(locator),
            message=f"Element {locator} was not present."
        )

    def wait_until_clickable_click(self, locator):
        self.wait.until(
            EC.element_to_be_clickable(locator),
            message=f"Element {locator} was not present."
        ).click()


    def verify_partial_text(self,expected_partial_text, *locator):
        actual_text = self.find_element(*locator).text
        assert expected_partial_text in actual_text, \
            f"Expected {expected_partial_text} but found {actual_text}"


    def verify_text(self,expected_text, *locator):
        actual_text = self.find_element(*locator).text
        assert expected_text == actual_text, \
            f"Expected {expected_text} not in actual {actual_text}"


    def verify_url(self, expected_url):
        actual_url = self.driver.current_url
        assert actual_url == expected_url,\
            f"Expected {expected_url} but found {actual_url}"


    def verify_url_contains(self, expected_partial_url):
        actual_url = self.driver.current_url
        assert actual_url == expected_partial_url,\
            f"Expected {expected_partial_url} not in {actual_url}"




