import random
import string
import time
import json
import logging
from seleniumbase import Driver

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("worker.log"),
        logging.StreamHandler()
    ]
)

def generate_realistic_data():
    first_names = ["John", "David", "Michael", "Chidi", "Emeka", "Oluwaseun", "Blessing", "Chinelo", "Fatima", "Amina", "Kelechi", "Tunde", "Ifeanyi", "Zainab", "Ngozi"]
    last_names = ["Okonkwo", "Adeyemi", "Bello", "Ibrahim", "Nwosu", "Umar", "Suleiman", "Obi", "Anyanwu", "Danjuma", "Okoro", "Abubakar", "Eze", "Balogun", "Mustapha"]
    domains = ["gmail.com", "yahoo.com", "outlook.com", "hotmail.com"]
    
    first = random.choice(first_names)
    last = random.choice(last_names)
    name = f"{first} {last}"
    email = f"{first.lower()}.{last.lower()}{random.randint(100, 9999)}@{random.choice(domains)}"
    
    # Nigerian phone numbers
    prefixes = ["070", "080", "081", "090", "091"]
    phone = random.choice(prefixes) + "".join(random.choices(string.digits, k=8))
    
    password = "".join(random.choices(string.ascii_letters + string.digits, k=12))
    
    return {
        "name": name,
        "email": email,
        "phone": phone,
        "password": password
    }

def solve_captcha(driver):
    logging.info("Checking for CAPTCHA...")
    try:
        # Wait for potential CAPTCHA to appear
        time.sleep(2)
        body_text = driver.find_element("tag name", "body").text
        import re
        match = re.search(r"Click in order\s+(.+)", body_text)
        if not match:
            logging.info("No CAPTCHA instruction found.")
            return False
            
        instruction = match.group(1).strip().replace("\u00a0", " ")
        targets = instruction.split()
        logging.info(f"CAPTCHA Targets: {targets}")
        
        for target in targets:
            xpath = f"//div[contains(@class, 'cap-num-el') and text()='{target}']"
            try:
                driver.click(xpath)
                logging.info(f"Clicked CAPTCHA number: {target}")
                time.sleep(1)
            except Exception as e:
                logging.error(f"Failed to click {target}: {e}")
                return False
        return True
    except Exception as e:
        logging.error(f"Error during CAPTCHA solving: {e}")
        return False

def register_user(referral_code="RAGZUJC7", proxy=None):
    data = generate_realistic_data()
    logging.info(f"Attempting Registration: {data['name']} - Phone: {data['phone']}")
    
    # Configure Driver
    options = {
        "browser": "chrome",
        "uc": True,
        "headless": True,
    }
    if proxy:
        logging.info(f"Using proxy: {proxy}")
        options["proxy"] = proxy

    driver = Driver(**options)
    try:
        url = f"https://www.nairaworld.ng/register?ref={referral_code}"
        driver.set_page_load_timeout(45)
        driver.get(url)
        time.sleep(5)
        
        # Check for access restriction early
        if "restricted" in driver.find_element("tag name", "body").text.lower():
            logging.warning("Access restricted with this IP.")
            return False

        # Fill form
        driver.type("#phoneInput", data['phone'])
        driver.type("#pw", data['password'])
        driver.type("#cpw", data['password'])
        
        # Submit
        driver.click("#signupBtn")
        time.sleep(2)
        
        # Handle CAPTCHA
        solve_captcha(driver)
        
        time.sleep(8) # Wait for redirect
        current_url = driver.current_url
        logging.info(f"Final URL: {current_url}")
        
        if "dashboard" in current_url or "success" in driver.find_element("tag name", "body").text.lower():
            logging.info("SUCCESS: Registration completed!")
            return True
        else:
            logging.warning("FAILED: Registration did not reach dashboard.")
            return False
            
    except Exception as e:
        logging.error(f"Execution error: {str(e)[:100]}...")
        return False
    finally:
        driver.quit()

def main():
    # Expanded Nigerian Proxy List (Static for now, could be dynamic)
    proxies = [
        "41.203.76.166:8080",
        "41.203.83.242:8080",
        "155.93.96.210:8080",
        "102.221.238.238:8080",
        "102.88.13.62:8080",
        "154.113.18.189:2020",
        "102.36.133.62:8080",
        "197.211.45.4:10000",
        "41.203.84.134:8080",
        "129.18.210.10:8080",
        "41.73.243.39:8080"
    ]
    
    logging.info("Worker started. Continuous mode enabled.")
    
    while True:
        # Pick a random proxy
        proxy = random.choice(proxies)
        
        # Run registration
        success = register_user(proxy=proxy)
        
        # Random interval between 1 and 7 minutes
        wait_time = random.randint(60, 420)
        logging.info(f"Waiting for {wait_time} seconds before next attempt...")
        time.sleep(wait_time)

if __name__ == "__main__":
    main()
