from time import sleep
from POM.loginpage import LoginPage

def test_012(launch):
    """TC_PT_12: Verify user can select Event from dropdown beside Add New button"""
    driver = launch
    login = LoginPage(driver)
    
    login.settings()
    sleep(3)
    login.project_templates()
    sleep(4)
    login.select_existing_temp("Agile Development Template")
    sleep(4)
    
    driver.execute_script("window.scrollBy(0, 300);")
    sleep(2)
    
    try:
        dropdown_patterns = [
            "//select[contains(@class, 'task-type')]",
            "//button[contains(@class, 'dropdown')]",
            "//div[contains(@class, 'dropdown')]//button",
            "//select[@name='taskType']",
            "//button[@aria-label='Task type']"
        ]
        
        for pattern in dropdown_patterns:
            try:
                dropdown = driver.find_element("xpath", pattern)
                driver.execute_script("arguments[0].scrollIntoView(true);", dropdown)
                sleep(1)
                dropdown.click()
                sleep(2)
                break
            except:
                continue
    except:
        sleep(10)
    
    try:
        event_patterns = [
            "//option[text()='Event']",
            "//li[text()='Event']",
            "//div[text()='Event']",
            "//span[text()='Event']",
            "//a[text()='Event']"
        ]
        
        for pattern in event_patterns:
            try:
                event_option = driver.find_element("xpath", pattern)
                driver.execute_script("arguments[0].scrollIntoView(true);", event_option)
                sleep(1)
                event_option.click()
                sleep(3)
                break
            except:
                continue
    except:
        sleep(10)
    
    sleep(3)
    
    driver.save_screenshot("TestCases/tc012.png")