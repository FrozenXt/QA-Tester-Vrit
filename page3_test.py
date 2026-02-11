from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC
import time
import logging

driver=webdriver.Chrome()  # Ensure you have the ChromeDriver installed and in your PATH
wait = WebDriverWait(driver, 10)  # Wait for up to 10 seconds for elements to be present
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

try:
    driver.get("https://authorized-partner.vercel.app/register?step=professional-experience&edit=true")
    driver.maximize_window() #it opens the browser in full screen mode.
    logging.info("opened website.")

    # Click on the "Sign Up" button
  


    #filling the signup details in get started page
    wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='E.g., 90% ']")))
    dropdown=wait.until(EC.element_to_be_clickable((By.ID, "«R16imf5rnb»-form-item"))) 
    dropdown.click()
    logging.info("Dropdown opened.")
    time.sleep(1)
    dropdown_option=wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='1 year']")))
    dropdown_option.click()
    logging.info("Selected '1 year' option.")


    wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Enter an approximate number.']"))).send_keys("20")
    logging.info("Entered '20' in the input field.")
    time.sleep(1)
    driver.find_element(By.XPATH, "//input[@placeholder='E.g., Undergraduate admissions to Canada.']").send_keys("UNDERGRADUATE ADMISSIONS TO AUSTRALIA")
    logging.info("Entered 'UNDERGRADUATE ADMISSIONS TO AUSTRALIA' in the input field.")
    time.sleep(1)
    percent_input = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//input[@placeholder='E.g., 90% ']")))
    percent_input.clear()
    percent_input.send_keys("80")
    percent_input.send_keys(Keys.TAB)  # trigger blur
    logging.info("Entered 80% correctly")


    multiselect=wait.until(EC.element_to_be_clickable((By.ID, "«Rleimf5rnb»-form-item")))
    multiselect.click()
    logging.info("Multiselect dropdown opened.")

    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Next']"))).click()
    logging.info("Clicked on the 'Next' button.")

except Exception as e:
        logging.error("An error occurred", exc_info=True)
    
finally:
        time.sleep(8)  # Wait for a few seconds to see the result before closing the browser
        driver.quit()

