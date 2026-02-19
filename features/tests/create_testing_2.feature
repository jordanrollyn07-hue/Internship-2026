# created by rollyn

Feature: Create the test case

    Scenario: User can filter by Announced
        Given Open the main page
        When Enter the email
        And Enter the password
        And Click on “Off-plan” at the left side menu.
        And Click on "Status" button
        And Click on “Presale” button
        Then Verify each product contains Presale