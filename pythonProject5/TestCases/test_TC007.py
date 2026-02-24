from time import sleep
from POM.loginpage import LoginPage

def test_007(launch):
    """TC_PT_07: Verify user can create project from template after completing account details"""
    driver = launch
    login = LoginPage(driver)
    
    login.settings()
    sleep(3)
    login.project_templates()
    sleep(4)
    login.select_existing_temp("Agile Development Template")
    sleep(4)
    login.use_template_button()
    sleep(4)
    login.add_account()
    sleep(3)
    login.account_name()
    sleep(3)
    login.next_button()
    sleep(4)
    
    login.project_name("Q1 2024 Sprint Project")
    sleep(2)
    login.project_type("Internal")
    sleep(2)
    
    driver.execute_script("window.scrollBy(0, 300);")
    sleep(2)
    
    login.startdate("03/01/2026")
    sleep(2)
    login.expected_closure_date("06/30/2026")
    sleep(2)
    
    driver.execute_script("window.scrollBy(0, 300);")
    sleep(2)
    
    login.expected_deal_value("3000")
    sleep(2)
    
    driver.execute_script("window.scrollBy(0, 300);")
    sleep(2)
    
    login.michael_brown()
    sleep(2)
    login.daniel_lee()
    sleep(2)
    
    login.button()
    sleep(5)
    
    driver.save_screenshot("TestCases/tc007.png")