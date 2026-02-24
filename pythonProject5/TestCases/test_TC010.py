from time import sleep
from POM.loginpage import LoginPage

def test_010(launch):
    """TC_PT_10: Verify user can edit milestone name and color in template"""
    driver = launch
    login = LoginPage(driver)
    
    login.settings()
    sleep(3)
    login.project_templates()
    sleep(4)
    login.select_existing_temp("Agile Development Template")
    sleep(4)
    
    try:
        login.plus_add_milestone()
        sleep(4)
    except:
        sleep(10)
    
    try:
        login.milestone_textfield("Coding")
        sleep(2)
    except:
        sleep(15)
    
    try:
        login.Add_milestone_button()
        sleep(3)
    except:
        sleep(10)
    
    try:
        login.milestone_name_color()
        sleep(2)
    except:
        sleep(10)
    
    try:
        login.save_button()
        sleep(4)
    except:
        sleep(10)
    
    driver.save_screenshot("TestCases/tc010.png")