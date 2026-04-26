from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common import keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://sauce-demo.myshopify.com/account/login")
login = driver.find_element(By.ID,"customer_email").send_keys("standard_user")
password = driver.find_element(By.ID,"customer_password").send_keys("secret_sauce")
login_btn = driver.find_element(By.XPATH, "//input[@value='Sign In']").click()

WebDriverWait(driver,10).until(
    EC.presence_of_element_located((By.TAG_NAME, "body"))
)

driver.quit()
