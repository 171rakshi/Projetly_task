from time import sleep
from POM.loginpage import LoginPage

def test_018(launch):
    """TC_PT_18: Verify user can view all templates in list"""
    driver = launch
    login = LoginPage(driver)
    
    login.settings()
    sleep(3)
    login.project_templates()
    sleep(4)
    
    try:
        templates = driver.find_elements("xpath", "//div[contains(@class, 'template')]")
    except:
        pass
    
    driver.execute_script("window.scrollBy(0, 500);")
    sleep(3)
    
    driver.save_screenshot("TestCases/tc018.png")