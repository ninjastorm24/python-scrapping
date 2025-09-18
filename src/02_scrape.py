from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os
import requests


url = "https://ripcodes.com"
driver = webdriver.Chrome()
driver.get(url)
driver.maximize_window()

web_development_link = driver.find_element(
    By.XPATH, "/html/body/div[2]/div/section[2]/div/div[2]/a[1]"
).get_attribute("href")
driver.get(web_development_link)
web_dev_image = driver.find_element(
    By.XPATH, "/html/body/div[2]/div/section[2]/div[3]/div[2]/div[1]/div[3]/div[2]/img"
).get_attribute("src")

image_name = web_dev_image.split("/")[-1]
current_dir = os.getcwd()
# src folder
src_dir = os.path.join(current_dir, "src")
os.makedirs(src_dir, exist_ok=True)

# src/images folder
images_dir = os.path.join(src_dir, "images")
os.makedirs(images_dir, exist_ok=True)

image_path = os.path.join(images_dir, image_name + ".webp")

request = requests.get(web_dev_image)
if request.status_code == 200:
    with open(image_path, "wb") as f:
        f.write(request.content)
    print(f"Image saved to {image_path}")
else:
    print("Failed to download the image")

time.sleep(100)
