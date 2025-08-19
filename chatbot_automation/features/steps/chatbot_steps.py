from behave import given, when, then
from utils.helpers import load_test_data_from_csv
import allure

@given('the chatbot test data is loaded from "{file_path}"')
def step_impl(context, file_path):
    """
    Loads test data from the specified CSV file using a helper function
    and initializes a list to store test results.
    This data is stored in the `context` object to be accessible in other steps.
    """
    print(f"--- GIVEN: Loading test data from '{file_path}' ---")
    context.test_data = load_test_data_from_csv(file_path)
    context.results = []  # To store results of each test case

@when('I test each question from the data file on the chatbot')
def step_impl(context):
    """
    This is the core test execution step. It iterates through each row of the loaded
    test data, interacts with the chatbot, and gathers the results.
    """
    print("--- WHEN: Testing each question from the data file ---")
    # Open the chatbot website. This is done once per scenario.
    context.chatbot_page.open()

    # Iterate over each row in the DataFrame (each row is a test case)
    for index, row in context.test_data.iterrows():
        question = row['question']

        # Using allure.step creates a collapsible section in the Allure report for each question.
        with allure.step(f"Testing Question: '{question}'"):
            print(f"\n=> Testing case {index + 1}: Question: '{question}'")

            # Use the Page Object to send the question
            context.chatbot_page.send_question(question)

            # Retrieve the actual response and intent from the page
            actual_response = context.chatbot_page.get_latest_response()
            actual_intent = context.chatbot_page.get_detected_intent()

            allure.attach(f"Actual Response: {actual_response}", name="Chatbot Response", attachment_type=allure.attachment_type.TEXT)
            allure.attach(f"Detected Intent: {actual_intent}", name="Detected Intent", attachment_type=allure.attachment_type.TEXT)

            print(f"   - Actual Response: '{actual_response}'")
            print(f"   - Detected Intent: '{actual_intent}'")

            # Store all relevant data for validation in the 'Then' step
            context.results.append({
                "question": question,
                "expected_keywords": row['expected_answer_keywords'],
                "expected_intent": row['expected_intent'],
                "actual_response": actual_response,
                "actual_intent": actual_intent,
            })

@then('all chatbot responses must be validated against the expected answers and intents')
def step_impl(context):
    """
    This step performs the final validation for all test cases.
    It aggregates failures and provides a single, comprehensive report at the end.
    """
    print("\n--- THEN: Validating all chatbot responses ---")
    failures = []

    for i, result in enumerate(context.results):
        question = result['question']
        expected_keywords_str = result['expected_keywords']
        expected_intent = result['expected_intent']
        actual_response = result['actual_response']
        actual_intent = result['actual_intent']

        # 1. Validate Keywords: Check if any of the expected keywords are in the response.
        keywords = [k.strip().lower() for k in expected_keywords_str.split(',')]
        keyword_found = any(keyword in actual_response.lower() for keyword in keywords)

        # 2. Validate Intent: Check if the detected intent matches the expected one.
        intent_matches = (expected_intent.lower() == actual_intent.lower())

        # As per requirements, both must be true for the test to pass.
        if not (keyword_found and intent_matches):
            failure_message = (
                f"\n--- FAILURE: Test Case #{i + 1} for Question: '{question}' ---\n"
                f"  - Keyword Validation:\n"
                f"    - Expected Keywords: {keywords}\n"
                f"    - Actual Response: '{actual_response}'\n"
                f"    - Result: {'PASS' if keyword_found else 'FAIL'}\n"
                f"  - Intent Validation:\n"
                f"    - Expected Intent: '{expected_intent}'\n"
                f"    - Actual Intent: '{actual_intent}'\n"
                f"    - Result: {'PASS' if intent_matches else 'FAIL'}\n"
                f"--------------------------------------------------"
            )
            failures.append(failure_message)
            print(failure_message) # Print failure immediately for live logging

    # Final assertion: if the list of failures is not empty, fail the entire test run.
    if failures:
        all_failures_str = "\n".join(failures)
        assert False, f"\n\n{len(failures)} out of {len(context.results)} test cases failed. Details below:\n{all_failures_str}"
    else:
        print("\n\n+++ All test cases passed successfully! +++")
