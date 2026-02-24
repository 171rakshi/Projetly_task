from time import sleep
from POM.loginpage import LoginPage

def test_023(launch):
    """TC_PT_23: Verify manual template navigation when many templates exist"""
    driver = launch
    login = LoginPage(driver)
    
    login.settings()
    sleep(3)
    login.project_templates()
    sleep(4)
    
    driver.execute_script("window.scrollBy(0, 300);")
    sleep(2)
    driver.execute_script("window.scrollBy(0, 300);")
    sleep(2)
    driver.execute_script("window.scrollBy(0, 300);")
    sleep(2)
    
    sleep(3)
    
    driver.save_screenshot("TestCases/tc023.png")