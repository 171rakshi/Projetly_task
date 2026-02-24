from Generic.screenshot import screenshot

def verify_button(element,driver):
    try:
        assert element.is_enabled()
    except:
        screenshot(driver)

def verify_element(element,driver):
    try:
        assert element.is_displayed()
    except:
        screenshot(driver)