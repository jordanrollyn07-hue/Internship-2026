from selenium.webdriver.common.by import By
from time import sleep
from pages.base_page import Page
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Header(Page):
    OFF_PLAN = (By.CSS_SELECTOR, '[data-sentry-element="SidebarMenu"] li a[href="/"]')
    SEARCH_FIELD = (By.ID, 'search')
    SEARCH_ICON = (By.CSS_SELECTOR, '[data-test="@web/Search/SearchButton"]')
    STATUS_BUTTON = (By.CSS_SELECTOR,
                      '[data-sentry-component="ScrollableFilters"] [data-test-id=filter-sale-status-dropdown]')
    PRESALE_BUTTON = (By.CSS_SELECTOR,
                      '[data-test-id="filter-badge-presale"] [data-sentry-source-file="SalesStatusBadges.tsx"]')



    def search(self, product):
        self.input_text(product, *self.SEARCH_FIELD)
        self.click(*self.SEARCH_ICON)
        sleep(10)


    def click_Off_plan(self):
        self.wait_until_clickable(self.OFF_PLAN)


    def click_status_button(self):
        self.wait_until_clickable(self.STATUS_BUTTON)
        # add* before self(like on the click Off plan) when there is multiple arguments)


    def click_presale_button(self):
        self.hover_element(self.PRESALE_BUTTON)
        ## same for this self as well, add* before self ##
