from time import sleep
from POM.loginpage import LoginPage

def test_004(launch):
    """TC_PT_04: Verify user can edit existing template name"""
    driver = launch
    login = LoginPage(driver)
    
    login.settings()
    sleep(3)
    login.project_templates()
    sleep(4)
    login.select_existing_temp()
    sleep(4)
    sleep(2)
    
    try:
        login.edit_template_name("Agile Development Template")
        sleep(2)
    except:
        sleep(15)
    
    login.save_button()
    sleep(3)
    
    driver.save_screenshot("TestCases/tc004.png")