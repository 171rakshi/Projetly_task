from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Generic.screenshot import screenshot

def verify(driver,title):
    wait=WebDriverWait(driver,10)
    try:
        wait.until(EC.title_is(title))
        assert driver.title==title
        print("Verification successfull!!!")
    except:
        screenshot(driver)