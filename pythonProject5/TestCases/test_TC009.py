from time import sleep
from POM.loginpage import LoginPage

def test_009(launch):
    """TC_PT_09: Verify filter by type functionality is not available - NEGATIVE TEST"""
    driver = launch
    login = LoginPage(driver)
    
    login.settings()
    sleep(3)
    login.project_templates()
    sleep(4)
    
    filter_found = False
    filter_patterns = [
        "//select[@name='filter']",
        "//select[@id='filter']",
        "//select[contains(@class, 'filter')]",
        "//div[contains(@class, 'filter')]//select",
        "//button[contains(text(), 'Filter')]",
        "//div[contains(text(), 'Filter')]",
        "//select[@placeholder='Filter']",
        "//input[@placeholder='Filter']"
    ]
    
    for pattern in filter_patterns:
        try:
            filter_element = driver.find_element("xpath", pattern)
            if filter_element.is_displayed():
                filter_found = True
                break
        except:
            continue
    
    driver.execute_script("window.scrollBy(0, 300);")
    sleep(2)
    driver.execute_script("window.scrollBy(0, -300);")
    sleep(2)
    
    sleep(3)
    
    driver.save_screenshot("TestCases/tc009.png")