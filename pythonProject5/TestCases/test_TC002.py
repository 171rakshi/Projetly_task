from time import sleep
from POM.loginpage import LoginPage

def test_002(launch):
    """TC_PT_02: Verify user can add milestone to existing template"""
    driver = launch
    login = LoginPage(driver)
    
    login.settings()
    sleep(2)
    login.project_templates()
    sleep(3)
    login.select_existing_temp()
    sleep(3)
    login.plus_add_milestone()
    sleep(5)
    login.existing_temp_mil_tf("Sprint Planning")
    sleep(2)
    login.Add_milestone_button()
    sleep(2)
    login.close_button()
    sleep(3)
    driver.save_screenshot("TestCases/tc002.png")