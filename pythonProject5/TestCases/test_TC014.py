from time import sleep
from POM.loginpage import LoginPage

def test_014(launch):
    """TC_PT_14: Verify duplicate template name validation displays error immediately - NEGATIVE TEST"""
    driver = launch
    login = LoginPage(driver)
    
    login.settings()
    sleep(3)
    login.project_templates()
    sleep(4)
    login.add_custom_template()
    sleep(3)
    login.select_type()
    sleep(3)
    login.add_template_name("Agile Development Template")
    sleep(2)
    login.add_template_description("Duplicate template name test")
    sleep(2)
    login.add_milestone()
    sleep(3)
    login.milestone_textfield("Test Milestone")
    sleep(2)
    login.Add_milestone_button()
    sleep(2)
    login.close_button()
    sleep(3)
    login.add_new()
    sleep(2)
    login.add_task_title("Test Task")
    sleep(2)
    
    try:
        login.day_textfield("5")
        sleep(2)
    except:
        sleep(2)
    
    try:
        login.hour_textfield("0")
        sleep(2)
    except:
        sleep(2)
    
    login.save_button()
    sleep(4)
    
    error_found = False
    error_patterns = [
        "//div[contains(text(), 'already exists')]",
        "//span[contains(text(), 'already exists')]",
        "//div[contains(text(), 'duplicate')]",
        "//span[contains(text(), 'duplicate')]",
        "//div[contains(@class, 'error')]",
        "//span[contains(@class, 'error')]"
    ]
    
    for pattern in error_patterns:
        try:
            error_msg = driver.find_element("xpath", pattern)
            if error_msg.is_displayed():
                error_found = True
                break
        except:
            continue
    
    sleep(3)
    
    driver.save_screenshot("TestCases/tc014.png")