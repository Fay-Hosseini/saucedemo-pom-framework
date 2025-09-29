import pytest
from selenium import webdriver

@pytest.fixture(scope="module")
def driver():
    options = webdriver.ChromeOptions()

    #Disable password manager & credentials service
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    })

    # Optional: run in incognito to avoid cached sessions
    options.add_argument("--incognito")

    # Optional: run headless if you don’t need the UI
    # options.add_argument("--headless=new")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()
