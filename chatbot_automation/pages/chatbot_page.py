from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ChatbotPage:
    """
    Page Object for the chatbot page.
    Encapsulates all the web elements and actions on the chatbot page.
    """

    # URL of the chatbot
    URL = "https://qa-chatbot.fonepay.com/"

    # --- Locators ---
    INPUT_BOX = (By.XPATH, "//textarea[@placeholder='Ask me anything...']")
    SEND_BUTTON = (By.XPATH, "//button[@data-testid='stChatInputSubmitButton']")
    BOT_MESSAGES = (By.CSS_SELECTOR, 'div[data-testid="stChatMessage"]')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 20)

    def open(self):
        """Navigates to the chatbot page."""
        self.driver.get(self.URL)
        self.wait.until(EC.presence_of_element_located(self.INPUT_BOX))

    def send_question(self, question):
        """
        Types a question into the input box and clicks send.
        Waits for a new bot message to appear.
        """
        initial_message_count = len(self.driver.find_elements(*self.BOT_MESSAGES))

        input_element = self.wait.until(EC.element_to_be_clickable(self.INPUT_BOX))
        input_element.click()
        input_element.clear()
        input_element.send_keys(question)

        send_button = self.wait.until(EC.element_to_be_clickable(self.SEND_BUTTON))
        send_button.click()

        # Wait for a new message
        self.wait.until(
            lambda driver: len(driver.find_elements(*self.BOT_MESSAGES)) > initial_message_count,
            "Timed out waiting for a new bot response."
        )

    def get_latest_response(self):
        """Returns text of the latest chatbot response."""
        all_responses = self.driver.find_elements(*self.BOT_MESSAGES)
        return all_responses[-1].text.strip() if all_responses else ""

    def validate_response(self, expected_keywords):
        """
        Checks if the latest response contains all expected keywords.
        :param expected_keywords: List of keywords
        :return: True if all found, False otherwise
        """
        response = self.get_latest_response()
        return all(keyword.lower() in response.lower() for keyword in expected_keywords)
