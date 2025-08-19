from behave import given, when, then
from utils.helpers import load_test_data_from_csv
import allure

@given('the chatbot test data is loaded from "{file_path}"')
def step_impl(context, file_path):
    """
    Loads test data from the specified CSV file using a helper function
    and initializes a list to store test results.
    """
    print(f"--- GIVEN: Loading test data from '{file_path}' ---")
    context.test_data = load_test_data_from_csv(file_path)
    context.results = []  # To store results of each test case

@when('I test each question from the data file on the chatbot')
def step_impl(context):
    """
    Iterates through each row of the loaded test data, sends the question
    to the chatbot, and stores the responses for validation.
    """
    print("--- WHEN: Testing each question from the data file ---")
    # Open the chatbot website once per scenario
    context.chatbot_page.open()

    # Iterate over each row in the DataFrame
    for index, row in context.test_data.iterrows():
        question = row['question']

        # Allure step for collapsible reporting
        with allure.step(f"Testing Question: '{question}'"):
            print(f"\n=> Testing case {index + 1}: Question: '{question}'")

            # Send the question using Page Object
            context.chatbot_page.send_question(question)

            # Get the latest response
            actual_response = context.chatbot_page.get_latest_response()

            # Attach response to Allure report
            allure.attach(f"Actual Response: {actual_response}", name="Chatbot Response", attachment_type=allure.attachment_type.TEXT)

            print(f"   - Actual Response: '{actual_response}'")

            # Store results for validation
            context.results.append({
                "question": question,
                "expected_keywords": row['expected_answer_keywords'],
                "actual_response": actual_response
            })

@then('all chatbot responses must be validated against the expected answers')
def step_impl(context):
    """
    Validates all chatbot responses against expected keywords.
    Aggregates failures and provides a comprehensive report.
    """
    print("\n--- THEN: Validating all chatbot responses ---")
    failures = []

    for i, result in enumerate(context.results):
        question = result['question']
        expected_keywords_str = result['expected_keywords']
        actual_response = result['actual_response']

        # Split expected keywords and check if any appear in the response
        keywords = [k.strip().lower() for k in expected_keywords_str.split(',')]
        keyword_found = any(keyword in actual_response.lower() for keyword in keywords)

        if not keyword_found:
            failure_message = (
                f"\n--- FAILURE: Test Case #{i + 1} for Question: '{question}' ---\n"
                f"  - Expected Keywords: {keywords}\n"
                f"  - Actual Response: '{actual_response}'\n"
                f"  - Result: FAIL\n"
                f"--------------------------------------------------"
            )
            failures.append(failure_message)
            print(failure_message)

    # Final assertion
    if failures:
        all_failures_str = "\n".join(failures)
        assert False, f"\n\n{len(failures)} out of {len(context.results)} test cases failed. Details below:\n{all_failures_str}"
    else:
        print("\n\n+++ All test cases passed successfully! +++")
