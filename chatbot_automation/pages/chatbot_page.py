from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class ChatbotPage:
    """
    Page Object for the chatbot page.
    Encapsulates all the web elements and actions on the chatbot page.
    """

    # URL of the chatbot
    URL = "https://qa-chatbot.fonepay.com/"

    # --- Locators ---
    # NOTE: These are placeholder selectors. You may need to inspect the
    # chatbot's web page to find the correct ones.

    # The input box for typing messages. It's common to find it by placeholder.
    INPUT_BOX = (By.CSS_SELECTOR, "input[placeholder='Type your message...']")
    # The button to send the message. A submit button is a likely candidate.
    SEND_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    # Locator for all chat messages from the bot.
    # We assume bot messages have a specific class to distinguish them.
    BOT_MESSAGES = (By.CSS_SELECTOR, "div.message.bot")
    # Locator for the element displaying the detected intent.
    # This is a hypothetical element. You MUST verify if it exists and
    # update the selector if needed. A non-existent selector will be handled gracefully.
    DETECTED_INTENT = (By.ID, "detected-intent")


    def __init__(self, driver):
        """
        Initializes the ChatbotPage with a Selenium WebDriver instance.
        """
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 20) # 20-second wait time

    def open(self):
        """
        Navigates the driver to the chatbot's URL.
        """
        self.driver.get(self.URL)
        # It's good practice to wait for a key element to be present after page load
        self.wait.until(EC.presence_of_element_located(self.INPUT_BOX))


    def send_question(self, question):
        """
        Types a question into the input box and clicks the send button.
        It also waits for a new response to appear after sending the question.

        :param question: The question string to send to the chatbot.
        """
        # Get the count of bot messages before sending a new question.
        initial_message_count = len(self.driver.find_elements(*self.BOT_MESSAGES))

        # Find the input box, clear it, and type the question
        input_element = self.wait.until(
            EC.visibility_of_element_located(self.INPUT_BOX)
        )
        input_element.clear()
        input_element.send_keys(question)

        # Find and click the send button
        send_button_element = self.wait.until(
            EC.element_to_be_clickable(self.SEND_BUTTON)
        )
        send_button_element.click()

        # Wait for a new message from the bot to appear.
        # We do this by waiting for the number of bot messages to increase.
        self.wait.until(
            lambda driver: len(driver.find_elements(*self.BOT_MESSAGES)) > initial_message_count,
            "Timed out waiting for a new bot response to appear."
        )

    def get_latest_response(self):
        """
        Retrieves the text of the latest message from the chatbot.
        It assumes the last message in the list of BOT_MESSAGES is the newest.

        :return: The text content of the latest chatbot response.
        """
        # Get all bot messages and return the text of the last one
        all_responses = self.driver.find_elements(*self.BOT_MESSAGES)
        if all_responses:
            return all_responses[-1].text.strip()
        return ""

    def get_detected_intent(self):
        """
        Retrieves the text of the detected intent.

        NOTE: This method relies on a placeholder selector. If the intent is
        not displayed on the page or uses a different selector, this will fail gracefully.

        :return: The text of the detected intent, or "IntentNotDetected" if not found.
        """
        try:
            # Use a shorter wait time for this, as it might not exist.
            intent_element = WebDriverWait(self.driver, 2).until(
                EC.visibility_of_element_located(self.DETECTED_INTENT)
            )
            return intent_element.text.strip()
        except Exception:
            # If the element is not found, return a default value.
            # This allows the test to proceed with just keyword validation.
            print("INFO: Intent element not found. Continuing without intent validation.")
            return "IntentNotDetected"
