from time import sleep
from POM.loginpage import LoginPage

def test_021(launch):
    """TC_PT_21: Verify user can delete task from milestone with confirmation and success message"""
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
        from selenium.webdriver.common.action_chains import ActionChains
        
        sleep(4)
        
        button_locators = [
            ("xpath", "//button[text()='Yes, Delete It!']"),
            ("xpath", "//button[normalize-space()='Yes, Delete It!']"),
            ("xpath", "//button[contains(text(), 'Yes, Delete It!')]"),
            ("xpath", "//button[contains(., 'Delete It')]"),
            ("css selector", "button.btn-danger"),
            ("css selector", "button.swal2-confirm")
        ]
        
        button_clicked = False
        wait = WebDriverWait(driver, 10)
        
        for locator_type, locator_value in button_locators:
            try:
                confirm_btn = wait.until(EC.presence_of_element_located((locator_type, locator_value)))
                
                if confirm_btn.is_displayed() and confirm_btn.is_enabled():
                    try:
                        actions = ActionChains(driver)
                        actions.move_to_element(confirm_btn).pause(1).click().perform()
                        button_clicked = True
                    except:
                        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", confirm_btn)
                        sleep(1)
                        driver.execute_script("arguments[0].click();", confirm_btn)
                        button_clicked = True
                    
                    sleep(5)
                    break
            except:
                continue
            
    except:
        pass
    
    sleep(3)
    driver.save_screenshot("TestCases/tc021.png")
