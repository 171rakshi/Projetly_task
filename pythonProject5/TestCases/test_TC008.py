from time import sleep
from POM.loginpage import LoginPage

def test_008(launch):
    """TC_PT_08: Verify search by name functionality with Generate button"""
    driver = launch
    login = LoginPage(driver)
    
    login.settings()
    sleep(3)
    login.project_templates()
    sleep(4)
    login.generate_button()
    sleep(3)
    login.search_template_box("Security Software Onboarding")
    sleep(3)
    login.generate_button()
    sleep(4)
    
    driver.save_screenshot("TestCases/tc008.png")