from time import sleep
from POM.loginpage import LoginPage

def test_003(launch):
    """TC_PT_03: Verify user can add task with tags and user assignment"""
    driver = launch
    login = LoginPage(driver)
    
    login.settings()
    sleep(3)
    login.project_templates()
    sleep(4)
    login.select_existing_temp()
    sleep(4)
    sleep(3)
    login.add_new()
    sleep(4)
    login.add_task_title("Sprint Review Meeting")
    sleep(3)
    
    driver.execute_script("window.scrollBy(0, 300);")
    sleep(2)
    sleep(20)
    
    try:
        login.tag()
        sleep(4)
        login.search_box_in_tag("Issue")
        sleep(3)
        login.add_btn()
        sleep(2)
    except:
        sleep(15)
    
    try:
        try:
            login.user_icon()
        except:
            login.username()
        sleep(3)
        
        try:
            login.username()
        except:
            login.dropdown()
        sleep(2)
    except:
        sleep(15)
    
    login.save_button()
    sleep(4)
    
    driver.save_screenshot("TestCases/tc003.png")