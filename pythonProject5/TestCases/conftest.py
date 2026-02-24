from selenium.webdriver import Chrome,ChromeOptions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Generic.verifytitle import verify
from time import sleep
from POM.loginpage import LoginPage

import pytest
base_url="https://instance.test.projetly.io/auth/login"
opts=ChromeOptions()
opts.add_experimental_option("detach",True)


@pytest.fixture
def launch():
    driver=Chrome(opts)
    driver.get(base_url)
    driver.maximize_window()
    print("Launched Successfully..!!!!")
    driver.implicitly_wait(10)
    wait=WebDriverWait(driver,10)
    driver.find_element("id","email").send_keys("rakshithasannira2003@gmail.com")
    driver.find_element("xpath","//button[text()=' Send OTP ']").click()
    print("Please enter OTP within 60 seconds...")
    sleep(60)
    try:
        wait.until(EC.title_is("Login to Projetly | Your GTM Workspace"))
    except:
        driver.save_screenshot("title.png")
    
    # Wait for page to load completely after login
    sleep(5)
    
    # Choose account after login (if account selection page appears)
    try:
        login = LoginPage(driver)
        sleep(2)
        login.choose_account()
        sleep(5)
    except:
        print("Account selection not required or already selected")
        sleep(2)
        pass
    
    # Additional wait for dashboard to load
    sleep(3)

    yield driver
    sleep(3)
    driver.close()

