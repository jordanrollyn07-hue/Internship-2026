from behave import then, given, when


@when('Enter the email')
def enter_email(context):
    context.app.login_page.enter_email()


@when('Enter the password')
def enter_password(context):
    context.app.login_page.enter_password()



