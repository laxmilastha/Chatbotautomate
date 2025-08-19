import os
import allure
from allure_commons.types import AttachmentType
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from pages.chatbot_page import ChatbotPage

def before_all(context):
    """
    This hook runs once before all features and scenarios.
    It sets up the browser and WebDriver.
    """
    print("--- Setting up browser and WebDriver ---")

    # Using webdriver-manager to automatically download and manage ChromeDriver.
    # This avoids the need to manually place chromedriver in the system's PATH.
    try:
        service = ChromeService(ChromeDriverManager().install())

        # You can add Chrome options here if needed, for example, to run headless.
        # options = webdriver.ChromeOptions()
        # options.add_argument("--headless")
        # options.add_argument("--window-size=1920,1080")
        # context.driver = webdriver.Chrome(service=service, options=options)

        context.driver = webdriver.Chrome(service=service)
        context.driver.maximize_window()

        # Implicitly wait for elements to be found.
        context.driver.implicitly_wait(10)
        print("WebDriver initialized successfully.")
    except Exception as e:
        print(f"Error initializing WebDriver: {e}")
        # Exit if the driver cannot be set up
        raise

def after_all(context):
    """
    This hook runs once after all features and scenarios.
    It quits the WebDriver to close the browser session.
    """
    print("--- Tearing down browser ---")
    if hasattr(context, 'driver'):
        context.driver.quit()

def before_scenario(context, scenario):
    """
    This hook runs before each scenario.
    Here, we initialize our Page Object Model class.
    """
    print(f"\n--- Starting Scenario: {scenario.name} ---")
    # Storing an instance of the ChatbotPage in the context object
    # makes it accessible in the step definition files.
    context.chatbot_page = ChatbotPage(context.driver)

def after_scenario(context, scenario):
    """
    This hook runs after each scenario.
    If a scenario fails, it takes a screenshot and attaches it to the Allure report.
    """
    print(f"--- Finished Scenario: {scenario.name} | Status: {scenario.status} ---")

    # Check if the scenario failed
    if scenario.status == "failed":
        print("Scenario failed. Taking a screenshot...")

        # Define the path for the screenshot
        screenshots_dir = "screenshots"
        if not os.path.exists(screenshots_dir):
            os.makedirs(screenshots_dir)

        screenshot_path = os.path.join(screenshots_dir, f"{scenario.name.replace(' ', '_')}_failure.png")

        try:
            # Save the screenshot file
            context.driver.save_screenshot(screenshot_path)
            print(f"Screenshot saved to: {screenshot_path}")

            # Attach the screenshot to the Allure report for rich reporting.
            allure.attach(
                context.driver.get_screenshot_as_png(),
                name="failure_screenshot",
                attachment_type=AttachmentType.PNG
            )
            print("Screenshot successfully attached to Allure report.")
        except Exception as e:
            print(f"Error taking or attaching screenshot: {e}")
