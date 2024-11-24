from selenium import webdriver
from selenium.webdriver.common.by import By

# Step 1: Initialize the WebDriver (Assuming Chrome)
driver = webdriver.Chrome()

# Step 2: Open the webpage
driver.get('https://makuracreations.com/')  # Replace with the target URL

# Step 3: Define a list of phrases you want to highlight
phrases_to_find = ['Your', 'Makura creation', 'Makuracreation.online']

try:
    # Step 4: Loop through the list of phrases
    for phrase in phrases_to_find:
        # Use the phrase in the XPath to find the element that contains it
        element = driver.find_element(By.XPATH, f"//*[contains(text(), '{phrase}')]")

        # Step 5: Inject JavaScript to highlight the specific phrase
        js_code = f"""
        var element = arguments[0];
        var innerHTML = element.innerHTML;
        var index = innerHTML.indexOf('{phrase}');
        if (index >= 0) {{
            // Split the paragraph and wrap the specific phrase in a <span> tag
            innerHTML = innerHTML.substring(0, index) + '<span style="background-color: yellow; border: 2px solid red;">' + 
                        innerHTML.substring(index, index + '{phrase}'.length) + '</span>' + 
                        innerHTML.substring(index + '{phrase}'.length);
            element.innerHTML = innerHTML;
        }}
        """
        # Execute the JavaScript to highlight the found phrase
        driver.execute_script(js_code, element)

    print(f"Highlighted phrases: {', '.join(phrases_to_find)}")
except:
    print("Could not find the paragraph or phrases.")

# Optional: Add a delay to see the highlighted effect before closing
import time
time.sleep(50)

# Step 6: Close the browser
driver.quit()
