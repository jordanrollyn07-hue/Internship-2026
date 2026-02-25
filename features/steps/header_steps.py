from selenium.webdriver.common.by import By
from behave import given, when, then
from time import sleep


@when('Search for {product}')
def search_for_product(context, product):
    context.app.header.search(product)


@when('Click on account button')
def click_on_account_button(context):
  context.driver.find_element(By.CSS_SELECTOR, '[aria-label="Account, sign in"]').click()


@when('Open target circle')
def open_target_circle(context):
    context.driver.find_element(By.ID, 'utilityNav-circle').click()


@when('Click on “Off-plan” at the left side menu.')
def click_Off_plan(context):
    context.app.header.click_Off_plan()


@when('Click on "Status" button')
def click_status_button(context):
    context.app.header.click_status_button()


@when('Click on “Presale” button')
def click_presale_button(context):
    context.app.header.click_presale_button()


@then('Search results for product are shown')
def verify_product_results_shown(context):
    actual_text = context.driver.find_element(By.CSS_SELECTOR, 'div[data-module-type="ListingPageResultsCount"] h2').text
    assert 'results' in actual_text, f"Expected 'results' text not in {actual_text}"

