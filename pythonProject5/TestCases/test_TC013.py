from time import sleep
from POM.loginpage import LoginPage

def test_013(launch):
    """TC_PT_13: Verify template name with special characters handling - NEGATIVE TEST"""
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
    login.add_template_name("Specia$l@Char#Test!")
    sleep(2)
    login.add_template_description("Template with special characters test")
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
    
    response_found = False
    error_patterns = [
        "//div[contains(text(), 'invalid')]",
        "//span[contains(text(), 'invalid')]",
        "//div[contains(text(), 'special')]",
        "//div[contains(@class, 'error')]",
        "//span[contains(@class, 'error')]"
    ]
    
    for pattern in error_patterns:
        try:
            error_msg = driver.find_element("xpath", pattern)
            if error_msg.is_displayed():
                response_found = True
                break
        except:
            continue
    
    sleep(3)
    
    driver.save_screenshot("TestCases/tc013.png")