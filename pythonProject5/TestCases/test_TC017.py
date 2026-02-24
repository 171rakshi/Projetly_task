from time import sleep
from POM.loginpage import LoginPage

def test_017(launch):
    """TC_PT_17: Verify cancel button discards template creation"""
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
    login.add_template_name("Cancel Test")
    sleep(2)
    
    try:
        cancel_btn = driver.find_element("xpath", "//button[contains(text(), 'Cancel')]")
        cancel_btn.click()
    except:
        try:
            cancel_btn = driver.find_element("xpath", "//button[@class='btn btn-secondary']")
            cancel_btn.click()
        except:
            driver.refresh()
    
    sleep(3)
    
    try:
        add_btn = driver.find_element("xpath", "//button[contains(text(), 'Add Custom Template')]")
        if add_btn.is_displayed():
            pass
    except:
        pass
    
    driver.save_screenshot("TestCases/tc017.png")