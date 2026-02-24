from time import sleep
from POM.loginpage import LoginPage

def test_016(launch):
    """TC_PT_16: Verify system handles rapid multiple save button clicks"""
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
    login.add_template_name("Rapid Click Test")
    sleep(2)
    login.add_milestone()
    sleep(3)
    login.milestone_textfield("Testing Phase")
    sleep(2)
    login.Add_milestone_button()
    sleep(2)
    login.close_button()
    sleep(2)
    login.add_new()
    sleep(2)
    login.add_task_title("Test Execution")
    sleep(2)
    login.day_textfield("3")
    sleep(2)
    login.hour_textfield("0")
    sleep(2)
    
    try:
        login.save_button()
        sleep(1)
    except:
        pass
    
    try:
        login.save_button()
        sleep(1)
    except:
        pass
    
    try:
        login.save_button()
        sleep(1)
    except:
        pass
    
    sleep(3)
    
    driver.save_screenshot("TestCases/tc016.png")