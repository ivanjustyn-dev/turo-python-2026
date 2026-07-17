from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

chrome_options = Options()
# chrome_options.add_argument("--headless=new")
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://gentlepickle.com/collections/pickleball-paddles")

element = WebDriverWait(driver, 10000).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, '[title="11SIX24 Ultré Power 2"]'))
)

# driver.find_element(By.CSS_SELECTOR, '[title="11SIX24 Ultré Power 2"]')
driver.execute_script("arguments[0].scrollIntoView(false);", element)
time.sleep(3)
# search.send_keys("Python Programming ng pogi")
element.click()

time.sleep(10)

price = driver.find_element(By.CSS_SELECTOR, "[data-price]")

print(price.text)

# search.submit()