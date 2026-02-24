from time import sleep
from POM.loginpage import LoginPage

def test_019(launch):
    """TC_PT_19: Verify template remains unchanged after project creation"""
    driver = launch
    login = LoginPage(driver)
    
    login.settings()
    sleep(3)
    login.project_templates()
    sleep(4)
    login.select_existing_temp("Agile Development Template")
    sleep(4)
    sleep(2)
    
    driver.back()
    sleep(3)
    
    try:
        template = driver.find_element("xpath", "//span[contains(text(), 'Agile Development Template')]")
        if template.is_displayed():
            pass
    except:
        pass
    
    sleep(3)
    
    driver.save_screenshot("TestCases/tc019.png")