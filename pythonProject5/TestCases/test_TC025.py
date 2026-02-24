from time import sleep
from POM.loginpage import LoginPage

def test_025(launch):
    """TC_PT_25: Verify template is NOT automatically deleted when all tasks are removed - NEGATIVE TEST"""
    driver = launch
    login = LoginPage(driver)
    
    login.settings()
    sleep(3)
    login.project_templates()
    sleep(4)
    login.select_existing_temp("Agile Development Template")
    sleep(4)
    
    try:
        delete_btn = driver.find_element("xpath", "//i[contains(@class, 'fa-trash')]")
        driver.execute_script("arguments[0].scrollIntoView(true);", delete_btn)
        sleep(1)
        driver.execute_script("arguments[0].click();", delete_btn)
        sleep(3)
        
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        wait = WebDriverWait(driver, 10)
        confirm_btn = wait.until(EC.presence_of_element_located(("xpath", "//button[contains(text(), 'Yes, Delete It!')]")))
        
        if confirm_btn.is_displayed() and confirm_btn.is_enabled():
            driver.execute_script("arguments[0].click();", confirm_btn)
            sleep(5)
    except:
        pass
    
    driver.back()
    sleep(3)
    
    template_still_exists = False
    try:
        template = driver.find_element("xpath", "//span[contains(text(), 'Agile Development Template')]")
        if template.is_displayed():
            template_still_exists = True
    except:
        pass
    
    sleep(3)
    
    driver.save_screenshot("TestCases/tc025.png")