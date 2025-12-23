from selenium import webdriver 
import chromedriver_autoinstaller

chromedriver_autoinstaller.install()

chrome_options = webdriver.ChromeOptions()
chrome_options.binary_location = os.environ.get("GOOGLE_CHROME_BIN")
chrome_options.add_argument("--headless")
chrome_options.add_argument("--disable-dev-shm-usage")
chrome_options.add_argument("--no-sandbow")
driver = webdriver.Chrome(executable=os.environ.get("CHROMEDRIVER_PATH"), options=chrome_options)
drier.get("https://python.org")
print(driver.title)