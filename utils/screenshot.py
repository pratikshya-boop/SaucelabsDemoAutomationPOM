import os
import time
import allure


def take_screenshot(driver, name):
    screenshots_dir = "screenshots"
    if not os.path.exists(screenshots_dir):
        os.makedirs(screenshots_dir)

    timestamp = int(time.time())
    filename = f"{screenshots_dir}/{name}_{timestamp}.png"
    driver.save_screenshot(filename)

    allure.attach.file(
        filename,
        name=name,
        attachment_type=allure.attachment_type.PNG
    )
