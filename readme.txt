Authorized Partner Registration – Selenium Automation

Project Overview
This project automates the Authorized Partner registration workflow using Selenium with Python.
It covers multi-step form submission including:



Account signup

1. OTP verification (manual)
2. Agent profile details
3. Dropdown handling
4. Multi-select checkbox/button selection
5. Professional experience form
6. The automation uses explicit waits to handle dynamic React-based UI components.

Technology Stack

Language: Python 3.x
Automation Framework: Selenium WebDriver
Browser: Google Chrome
Driver: ChromeDriver
Wait Strategy: Explicit Wait (WebDriverWait)
Logging: Python logging module


Environment & Setup
1. Prerequisites
i have installed following:
Python 3.9 or higher
Google Chrome (latest stable version recommended)
ChromeDriver version 144.0.7559.133
pip (Python package manager)


2. Check Chrome Version
Open Chrome and go to:
chrome://settings/help
Note the version number.

3. Download ChromeDriver
Download the matching version from:
https://chromedriver.chromium.org/downloads

Extract and:

Option A (Recommended):
Add ChromeDriver to system PATH

Option B:
Place chromedriver.exe inside the project folder.

4. Install Dependencies

From project root folder:
pip install selenium


(Optional if logging or additional packages added)





If using virtual environment:

python -m venv venv
venv\Scripts\activate   # Windows
pip install selenium
python main.py

Driver Version

Chrome Version: 144.0.7559.133
ChromeDriver Version: 144.0.7559.133

Note: ChromeDriver version must match Chrome browser version.

Test Data Used (Sample)
For testing purposes, the following dummy data was used:

First Name: Sujal
Last Name: Lamichhane
Email: sujallamichhane1122@gmail.com

Phone: 9869415950
Password: Sujal@123

Agency Name: Sujal Lamichhane
Role: Manager
Agency Email: sujalcompany123@gmail.com

Website: www.sujalcompany.com

Address: Jorpati, Kathmandu

Professional Experience:

Experience: 1 year

Approximate Number: 20

Specialization: Undergraduate admissions to Australia

Success Rate: 80%

Note:
OTP verification step requires manual entry during execution.

Automation Strategy Used

Explicit waits for dynamic elements
JavaScript click for React button-based checkboxes
Text-based XPath locators instead of unstable dynamic IDs
Scroll into view before click when required
Blur trigger using Keys.TAB when needed

Known Limitations

OTP is manually entered
Script depends on UI text 
Dynamic React rendering may require additional wait conditions in future updates

Future Enhancements
Implement Page Object Model (POM)
Integrate with pytest framework
Automate OTP using email API
Add screenshot capture on failure
CI/CD integration

Author

Sujal Lamichhane
Web & Software Developer
Selenium Automation Practice Project