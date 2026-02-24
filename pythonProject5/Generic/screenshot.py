from datetime import datetime

path=r"C:\Users\raksh\Desktop\Projectly\projectly_task\pythonProject5\screenshot"

def screenshot(driver):
    d=datetime.now().strftime("%d-%m-%Y %H-%M-%S")
    driver.save_screenshot(f"{path}/{d}.png")