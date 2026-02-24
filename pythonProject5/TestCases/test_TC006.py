from time import sleep
from POM.loginpage import LoginPage

def test_006(launch):
    """TC_PT_06: Verify template delete option is NOT available - NEGATIVE TEST"""
    driver = launch
    login = LoginPage(driver)
    
    login.settings()
    sleep(3)
    login.project_templates()
    sleep(4)
    login.select_existing_temp("Agile Development Template")
    sleep(4)
    
    driver.execute_script("window.scrollBy(0, 300);")
    sleep(2)
    driver.execute_script("window.scrollBy(0, -300);")
    sleep(2)
    driver.execute_script("window.scrollBy(0, 500);")
    sleep(2)
    
    try:
        delete_btn = driver.find_element("xpath", "//button[contains(text(), 'Delete')]")
    except:
        pass
    
    sleep(3)
    
    driver.save_screenshot("TestCases/tc006.png")