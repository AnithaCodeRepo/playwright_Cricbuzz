from playwright.sync_api import sync_playwright
from datetime import datetime

#Cricket score screenshot
#Chromium browser-->cricbuzz site --> navigate to any live match-->Print the score text in the terminal-->take screenshot of the scorecard and Save as score.png in project folder

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.cricbuzz.com/")
    
    # Click on the live match link (assuming the first live match is desired)
    page.click("text=Live Scores")
    
    # Wait for the scorecard to load
    page.wait_for_selector("div.flex.flex-col.gap-3.wb\:mt-1.mt-3.wb\:w-full.wb\:px-5 > div > div > div:nth-child(1) > div > div > a")
    
    # Get the score text
    score_text = page.inner_text("div.flex.flex-col.gap-3.wb\:mt-1.mt-3.wb\:w-full.wb\:px-5 > div > div > div:nth-child(1) > div > div > a")
    print("Current Score:", score_text)
    
    # Take a screenshot of the scorecard
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    screenshot_path = f"score_{timestamp}.png"
    page.screenshot(path=screenshot_path, full_page=True)
    
    print(f"Screenshot saved as {screenshot_path}")
    
    browser.close()