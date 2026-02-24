from time import sleep
from POM.loginpage import LoginPage

def test_001(launch):
    """TC_PT_01: Verify user can create custom template with milestone and task"""
    driver = launch
    login = LoginPage(driver)
    
    login.settings()
    login.project_templates()
    login.add_custom_template()
    login.select_type()
    sleep(3)
    login.add_template_name("Agile Sprint")
    login.add_template_description("Template for agile sprint planning")
    login.add_milestone()
    sleep(3)
    login.milestone_textfield("Sprint Planning")
    sleep(2)
    login.Add_milestone_button()
    sleep(2)
    login.close_button()
    sleep(3)
    login.add_new()
    sleep(2)
    login.add_task_title("Define Sprint Goals")
    sleep(2)
    login.day_textfield("5")
    sleep(2)
    login.hour_textfield("0")
    sleep(5)
    login.save_button()
    sleep(3)
    
    driver.save_screenshot("TestCases/tc001.png")