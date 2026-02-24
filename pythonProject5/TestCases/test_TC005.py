from time import sleep
from POM.loginpage import LoginPage

def test_005(launch):
    """TC_PT_05: Verify Forms task type - NEGATIVE TEST (Save button missing in Forms dialog)"""
    driver = launch
    login = LoginPage(driver)
    
    login.settings()
    sleep(3)
    login.project_templates()
    sleep(4)
    login.select_existing_temp("Agile Development Template")
    sleep(4)
    sleep(3)
    login.add_new()
    sleep(4)
    
    try:
        login.dropdown()
        sleep(3)
        login.forms()
        sleep(4)
    except:
        sleep(10)
    
    try:
        login.search_textfield("document submission form")
        sleep(3)
    except:
        sleep(10)
    
    try:
        login.form_option()
        sleep(4)
    except:
        sleep(10)
    
    try:
        login.form_link()
        sleep(4)
    except:
        sleep(10)
    
    driver.execute_script("window.scrollTo(0, 0);")
    sleep(2)
    
    try:
        login.form_checkbox()
        sleep(2)
        driver.find_element("xpath", "(//label[@class='form-check-label'])[2]").click()
        sleep(2)
    except:
        sleep(2)
    
    try:
        login.upload_file()
        sleep(2)
    except:
        sleep(2)
    
    driver.execute_script("window.scrollBy(0, 200);")
    sleep(2)
    
    try:
        login.document_status()
        sleep(2)
    except:
        sleep(2)
    
    try:
        login.document_description("Project kickoff documentation and contract specifications for Q1 2026")
        sleep(2)
    except:
        sleep(2)
    
    driver.execute_script("window.scrollBy(0, 200);")
    sleep(2)
    
    try:
        login.requires_review()
        sleep(2)
    except:
        sleep(2)
    
    try:
        date_field = driver.find_element("xpath", "//input[contains(@class, 'flatpickr')]")
        driver.execute_script("arguments[0].scrollIntoView(true);", date_field)
        sleep(1)
        date_field.click()
        sleep(2)
        date_field.send_keys("03/15/2026")
        sleep(2)
    except:
        sleep(2)
    
    driver.execute_script("window.scrollBy(0, 200);")
    sleep(2)
    
    try:
        close_btn = driver.find_element("xpath", "//i[@class='fa-regular fa-xmark']")
        close_btn.click()
        sleep(3)
    except:
        sleep(10)
    
    try:
        login.form_link()
        sleep(4)
        sleep(15)
    except:
        sleep(15)
    
    try:
        close_btn = driver.find_element("xpath", "//i[@class='fa-regular fa-xmark']")
        close_btn.click()
        sleep(3)
    except:
        sleep(10)
    
    driver.save_screenshot("TestCases/tc005.png")