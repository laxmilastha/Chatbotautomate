# Feature: Defines the high-level goal of testing the chatbot.
Feature: Chatbot Response and Intent Validation

  As a user, I want to test the chatbot with a set of predefined questions
  to ensure its responses are correct and the right intent is detected.

  # Scenario: A single, data-driven scenario that will test all cases from the CSV file.
  Scenario: Validate chatbot responses using data from a CSV file
    # This step loads the test data from the specified CSV file into the test context.
    Given the chatbot test data is loaded from "data/chatbot_test_data.csv"

    # This step iterates through each row of the loaded data,
    # sends the question to the chatbot, and stores the results.
    When I test each question from the data file on the chatbot

    # This step validates the collected results. It checks if the chatbot's
    # answer contains the expected keywords and if the detected intent is correct.
    # It will report all failures at the end.
    Then all chatbot responses must be validated against the expected answers and intents
