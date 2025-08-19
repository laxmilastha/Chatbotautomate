# Feature: Defines the high-level goal of testing the chatbot.
Feature: Chatbot Response Validation

  As a user, I want to test the chatbot with a set of predefined questions
  to ensure its responses contain the correct keywords.

  # Scenario: A single, data-driven scenario that will test all cases from the CSV file.
  Scenario: Validate chatbot responses using data from a CSV file
    # Load the test data from the specified CSV file into the test context.
    Given the chatbot test data is loaded from "data/chatbot_test_data.csv"

    # Iterate through each row of the loaded data, send the question to the chatbot, and store the results.
    When I test each question from the data file on the chatbot

    # Validate the collected results by checking if the chatbot's answer contains the expected keywords.
    Then all chatbot responses must be validated against the expected answers
