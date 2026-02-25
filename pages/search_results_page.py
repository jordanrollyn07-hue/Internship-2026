from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from time import sleep
from pages.base_page import Page


class SearchResultsPage(Page):
    search_word = (By.CSS_SELECTOR, '[class="relative"] [class*="absolute"]')
    ADD_TO_CART_SECOND = (By.CSS_SELECTOR, '[data-test="@web/AddToCart/Fulfillment/ShippingSection"] button[id*="addToCartButton"]')
    PRESALE = 'Presale'
    FAV_ICON = (By.CSS_SELECTOR, '[class*="absolute"]')
    FAV_TOOLTIP = (By.CSS_SELECTOR, '[data-test="tooltip"]')



    def verify_product_contains_presale(self):
        product = self.find_elements(*self.search_word)

        PRODUCT_NUMBER = 1
        for product in product[1:]:
            #presale_elements = product.find_elements(*self.search_word)
            assert self.PRESALE in product.text, f"Product #{PRODUCT_NUMBER} does NOT have a Presale label"


    def hover_fav_icon(self):
        self.hover_element(*self.FAV_ICON)


    def verify_favorites_tooltip(self):
        self.find_element(*self.FAV_TOOLTIP)
        sleep(5)


    def click_add_to_cart(self):
        sleep(20)
        self.find_element(By.CSS_SELECTOR, "[data-test='chooseOptionsButton']").click()
        self.wait_until_clickable_click(self.ADD_TO_CART_SECOND)