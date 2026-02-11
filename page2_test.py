from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    driver.get("https://authorized-partner.vercel.app/register?step=details&edit=true")
    driver.maximize_window()
    logging.info("Opened website.")

    # Fill Agency Details
    wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Enter Agency Name']"))).send_keys("Sujal Lamichhane")
    time.sleep(1)
    wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Enter Your Role in Agency']"))).send_keys("Manager")
    wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Enter Your Agency Email Address']"))).send_keys("sujalcompany123@gmail.com")
    wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Enter Your Agency Website']"))).send_keys("www.sujalcompany.com")
    wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Enter Your Agency Address']"))).send_keys("Jorpati, Kathmandu")
    time.sleep(2)

    # Click the dropdown to open it
    dropdown_span = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//span[text()='Select Your Region of Operation']")  # adjust text/class if needed
    ))
    dropdown_span.click()
    logging.info("Dropdown opened.")
    time.sleep(1)

    # Wait for the first country option to be clickable
    first_country_option = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//span[text()='Australia']")  # adjust tag/class to match your dropdown options
    ))

    # Click the first country
    first_country_option.click()
    selected_country = first_country_option.text
    logging.info(f"Selected country: {selected_country}")

    # Click Next button
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Next']"))).click()
    logging.info("Clicked on the 'Next' button.")

except Exception as e:
    logging.error("An error occurred", exc_info=True)

finally:
    time.sleep(5)
    driver.quit()
