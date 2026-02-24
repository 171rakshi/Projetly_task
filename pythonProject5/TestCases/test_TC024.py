from time import sleep
from POM.loginpage import LoginPage

def test_024(launch):
    """TC_PT_24: Verify user can generate and use pre-built project templates"""
    driver = launch
    login = LoginPage(driver)
    
    login.settings()
    sleep(3)
    login.project_templates()
    sleep(4)
    login.generate_button()
    sleep(3)
    
    sleep(3)
    
    driver.save_screenshot("TestCases/tc024.png")