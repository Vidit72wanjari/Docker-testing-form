"""
Refined Selenium Test Script for Contact Form
Optimized with Explicit Waits and Select Class
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
import sys
import time

def setup_driver():
    """Initialize Chrome driver with essential production options"""
    options = Options()
    # options.add_argument("--headless") # Commented out so the browser opens visibly
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    
    try:
        driver = webdriver.Chrome(options=options)
        return driver
    except Exception as e:
        print(f"Error initializing WebDriver: {e}")
        sys.exit(1)

def test_form_loading(driver, url):
    """Test 1: Verify form page loads successfully"""
    print("Test 1: Checking form page loads...")
    driver.get(url)
    
    # Wait until the body is loaded
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    
    assert "Get in Touch" in driver.page_source
    print("[OK] Form page loaded successfully")

def test_form_fields(driver):
    """Test 2: Verify all form fields are present and visible"""
    print("\nTest 2: Checking form fields...")
    
    # Using a dictionary for cleaner iteration
    fields = {
        "name": (By.ID, "name"),
        "email": (By.ID, "email"),
        "subject": (By.ID, "subject"),
        "phone": (By.ID, "phone"),
        "category": (By.ID, "category"),
        "message": (By.ID, "message")
    }
    
    for field_name, locator in fields.items():
        element = driver.find_element(*locator)
        assert element.is_displayed(), f"{field_name} field not visible"
        print(f"  [OK] {field_name} field found")
    
    print("[OK] All form fields present")

def test_form_submission(driver):
    """Test 3: Test form submission with proper element handling"""
    print("\nTest 3: Testing form interaction...")
    import time
    
    # Standard text inputs with user provided data and delays
    driver.find_element(By.ID, "name").send_keys("vidit")
    time.sleep(1)
    driver.find_element(By.ID, "email").send_keys("vidit@gmail.com")
    time.sleep(1)
    driver.find_element(By.ID, "subject").send_keys("english")
    time.sleep(1)
    driver.find_element(By.ID, "phone").send_keys("7888043502")
    time.sleep(1)
    
    # Proper Dropdown handling using Select class
    category_element = driver.find_element(By.ID, "category")
    select = Select(category_element)
    select.select_by_value("support") # Technical Support corresponds to 'support' value
    time.sleep(1)
    
    driver.find_element(By.ID, "message").send_keys("HI this is vidit")
    time.sleep(1)
    
    # Click submit
    submit_btn = driver.find_element(By.CLASS_NAME, "submit-btn")
    submit_btn.click()
    
    # Wait for any page transition/reload to complete
    time.sleep(2)
    
    print("[OK] Form fields populated with Vidit's data and submit clicked")

def test_button_styling(driver):
    """Test 4: Verify buttons exist and have correct details"""
    print("\nTest 4: Checking buttons...")
    submit_btn = driver.find_element(By.ID, "submit-btn")
    reset_btn = driver.find_element(By.ID, "reset-btn")
    
    assert submit_btn.is_displayed()
    assert "Send Message" in submit_btn.text
    assert reset_btn.is_displayed()
    assert "Reset Form" in reset_btn.text
    print("[OK] Submit and Reset buttons verified")

def test_reset_functionality(driver):
    """Test 5: Verify reset button clears the form"""
    print("\nTest 5: Testing reset functionality...")
    name_field = driver.find_element(By.ID, "name")
    name_field.send_keys("Temporary Data")
    
    reset_btn = driver.find_element(By.ID, "reset-btn")
    reset_btn.click()
    
    time.sleep(1)
    assert name_field.get_attribute("value") == "", "Reset button did not clear the name field"
    print("[OK] Reset functionality verified")

def main():
    # If running locally without Docker, use file path
    url = "file:///c:/Users/sit.lab1/Desktop/devops/index.html" 
    
    driver = setup_driver()
    passed = 0
    failed = 0
    
    # Group tests to run in sequence
    test_list = [
        ("Loading", lambda: test_form_loading(driver, url)),
        ("Fields", lambda: test_form_fields(driver)),
        ("Reset", lambda: test_reset_functionality(driver)),
        ("Submission", lambda: test_form_submission(driver)),
        ("Styling", lambda: test_button_styling(driver))
    ]
    
    print("="*50)
    print("STARTING PREMIUM SELENIUM AUTOMATION SUITE")
    print("="*50)

    try:
        for name, func in test_list:
            try:
                func()
                passed += 1
            except Exception as e:
                print(f"[FAIL] {name} failed: {str(e)[:100]}...")
                failed += 1
    finally:
        driver.quit()
    
    print("\n" + "="*50)
    print(f"TEST RESULTS: {passed} passed, {failed} failed")
    print("="*50)

if __name__ == "__main__":
    main()
