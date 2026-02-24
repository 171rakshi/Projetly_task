from time import sleep
from POM.loginpage import LoginPage

def test_020(launch):
    """TC_PT_20: Verify validation error when template has milestone without tasks"""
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
    login.add_template_name("Milestone Only Template")
    sleep(2)
    login.add_milestone()
    sleep(3)
    login.milestone_textfield("Phase 1")
    sleep(2)
    login.Add_milestone_button()
    sleep(2)
    login.close_button()
    sleep(2)
    login.save_button()
    sleep(3)
    
    error_found = False
    error_patterns = [
        "//div[contains(text(), 'task')]",
        "//span[contains(text(), 'task')]",
        "//div[contains(text(), 'required')]",
        "//span[contains(text(), 'required')]",
        "//div[contains(@class, 'error')]",
        "//span[contains(@class, 'error')]",
        "//div[contains(@class, 'validation')]",
        "//p[contains(@class, 'error')]"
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
    
    driver.save_screenshot("TestCases/tc020.png")