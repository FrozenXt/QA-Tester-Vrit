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
    driver.get("https://authorized-partner.vercel.app/register?step=verification")
    driver.maximize_window() #it opens the browser in full screen mode.
    logging.info("opened website.")

    # Click on the "Sign Up" button
    wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Enter your registration number']"))).send_keys("123456789")
    logging.info("Entered registration number.")
    dropdown_menu=wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Select Your Preferred Countries']")))
    dropdown_menu.click()
    logging.info("Dropdown menu opened.")
    time.sleep(1)
    country_option = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//span[text()='Australia']")  
    ))
    country_option.click()
    logging.info("Selected 'Australia' option.")
    selects_country = country_option.text
    logging.info(f"Selected country: {selects_country}")

    driver.find_element(By.NAME, "certification_details").send_keys("Web Development")
    logging.info("Entered certification details.")
    time.sleep(1)

    file_input = wait.until(EC.presence_of_element_located(
    (By.XPATH, "//input[@type='file']")
     ))

    file_input.send_keys(r"C:\Users\PC\Desktop\image.jpg")

    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Submit']"))).click()
    logging.info("Clicked on the 'Submit' button.")

   
except Exception as e:
        logging.error("An error occurred", exc_info=True)
    
finally:
        time.sleep(5)  # Wait for a few seconds to see the result before closing the browser
        driver.quit()

