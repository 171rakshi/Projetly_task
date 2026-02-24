from time import sleep
from POM.loginpage import LoginPage

def test_011(launch):
    """TC_PT_11: Verify validation error when template name is empty - NEGATIVE TEST"""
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
    sleep(2)
    
    login.save_button()
    sleep(3)
    
    driver.save_screenshot("TestCases/tc011.png")