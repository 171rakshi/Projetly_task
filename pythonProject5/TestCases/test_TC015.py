from time import sleep
from POM.loginpage import LoginPage

def test_015(launch):
    """TC_PT_15: Verify data persistence after page refresh - NEGATIVE TEST"""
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
    login.add_template_name("Test Data Refresh")
    sleep(2)
    
    driver.refresh()
    sleep(5)
    
    login.project_templates()
    sleep(4)
    login.generate_button()
    sleep(3)
    login.search_template_box("Test Data Refresh")
    sleep(3)
    login.generate_button()
    sleep(4)
    
    try:
        no_result = driver.find_element("xpath", "//*[contains(text(), 'No') or contains(text(), 'not found') or contains(text(), 'No results')]")
        if no_result.is_displayed():
            pass
    except:
        pass
    
    sleep(3)
    
    driver.save_screenshot("TestCases/tc015.png")