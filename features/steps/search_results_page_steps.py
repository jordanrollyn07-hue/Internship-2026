from selenium.webdriver.common.action_chains import ActionChains
from behave import given, when, then


@when('Hover favorites icon')
def hover_fav_icon(context):
    context.app.search_results_page.hover_fav_icon()


@then('Favorites tooltip is shown')
def verify_favorites_tooltip(context):
    context.app.search_results_page.verify_favorites_tooltip()



@then('Verify each product contains Presale')
def verify_product_contains_presale(context):
    context.app.search_results_page.verify_product_contains_presale()
