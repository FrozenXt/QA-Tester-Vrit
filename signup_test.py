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
    driver.get("https://authorized-partner.vercel.app/")
    driver.maximize_window() #it opens the browser in full screen mode.
    logging.info("opened website.")

    # Click on the "Sign Up" button
    wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Get Started"))).click()
    logging.info("Clicked on the 'Get Started' button.")
    
    checkbox=wait.until(EC.element_to_be_clickable((By.ID, "remember")))
    checkbox.click()

    continue_button=wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Continue']")))
    continue_button.click()
    logging.info("Clicked on the 'Continue' button.")

    #filling the signup details in get started page
    wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Enter Your First Name']"))).send_keys("Sujal")
    driver.find_element(By.XPATH, "//input[@placeholder='Enter Your Last Name']").send_keys("Lamichhane")
    driver.find_element(By.XPATH, "//input[@placeholder='Enter Your Email Address']").send_keys("sowenthapamagar506@gmail.com")
    driver.find_element(By.NAME, "phoneNumber").send_keys("9869415550")
    driver.find_element(By.NAME, "password").send_keys("Sujal@123")
    driver.find_element(By.NAME, "confirmPassword").send_keys("Sujal@123")
    logging.info("Filled in the signup details.")

    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Next']"))).click()
    logging.info("Clicked on the 'Next' button.")
    time.sleep(2)  # Wait for the OTP page to load

    time.sleep(50) # Wait for the user to enter the OTP manually (you can adjust this time as needed)
    verify_button= wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Verify Code']")))
    verify_button.click()
    logging.info("Clicked on the 'Verify Code' button.")
    

    #now next page agent profile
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

    #filling the signup details in get started page
    wait.until(EC.visibility_of_element_located((By.XPATH, "//span[text()='1 year']")))
    dropdown=wait.until(EC.element_to_be_clickable((By.ID, "«R16imf5rnb»-form-item"))) 
    dropdown.click()
    logging.info("Dropdown opened.")
    time.sleep(1)
    dropdown_option=wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='1 year']")))
    dropdown_option.click()
    logging.info("Selected '1 year' option.")
    time.sleep(1)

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
    time.sleep(3)

    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Next']"))).click()
    logging.info("Clicked on the 'Next' button.")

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

