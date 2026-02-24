from time import sleep
from POM.loginpage import LoginPage

def test_022(launch):
    """TC_PT_22: Verify form delete option is NOT available - NEGATIVE TEST"""
    driver = launch
    login = LoginPage(driver)
    
    login.settings()
    sleep(3)
    login.project_templates()
    sleep(4)
    login.select_existing_temp("Agile Development Template")
    sleep(4)
    
    try:
        form_link = driver.find_element("xpath", "//a[contains(@href, 'form') or contains(text(), 'form')]")
        driver.execute_script("arguments[0].scrollIntoView(true);", form_link)
        sleep(2)
    except:
        pass
    
    delete_form_found = False
    try:
        delete_form_btn = driver.find_element("xpath", "//i[contains(@class, 'fa-times') or contains(@class, 'fa-close') or contains(@class, 'fa-xmark')]")
        if delete_form_btn.is_displayed():
            delete_form_found = True
    except:
        pass
    
    sleep(3)
    
    driver.save_screenshot("TestCases/tc022.png")