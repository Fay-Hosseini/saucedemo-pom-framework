
# SauceDemo POM Framework

This project is an **end-to-end test automation framework** for [SauceDemo](https://www.saucedemo.com/) built using **Selenium WebDriver**, **Pytest**, and the **Page Object Model (POM)** design pattern.

It demonstrates how to structure, run, and scale UI test automation projects for real-world web applications.

---

## Features

* **Page Object Model (POM)** for clean, maintainable test code
* **Pytest** as the test runner (simple & powerful)
* **Fixtures** for WebDriver setup/teardown
* **Assertions** to validate login, logout, and checkout workflows
* **Scalable structure** for adding more test cases

---

##  Project Structure

```
saucedemo-pom-framework/
│── pages/                  # Page classes (POM)
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   └── checkout_page.py
│
│── tests/                  # Test cases
│   ├── test_login.py
│   ├── test_checkout.py
│   └── conftest.py
│
│── requirements.txt        # Project dependencies
│── README.md               # Project documentation
```

---

## Installation & Setup

### 1. Clone this repo

```bash
git clone https://github.com/Fay-Hosseini/saucedemo-pom-framework.git
cd saucedemo-pom-framework
```

### 2. Create a virtual environment (optional but recommended)

```bash
python -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate      # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Ensure you have **Chrome** and **ChromeDriver** installed

* [Download ChromeDriver](https://chromedriver.chromium.org/downloads)
* Add it to your PATH or specify in the fixture.

---

## Running Tests

Run all tests:

```bash
pytest -v
```

Run a specific test file:

```bash
pytest tests/test_login.py -v
```

Run with HTML report:

```bash
pytest --html=report.html --self-contained-html
```

---

## Example Test Flow

* Login with valid credentials
* Verify successful login (Products page visible)
* Add an item to the cart
* Checkout and complete the purchase
* Logout and verify redirection to login page

---

## Credentials for Testing

* **Username:** `standard_user`
* **Password:** `secret_sauce`

Other test accounts:

* `locked_out_user`
* `problem_user`
* `performance_glitch_user`

---

## Next Steps (Future Enhancements)

* Add **parallel execution** with `pytest-xdist`
* Integrate with **CI/CD** (GitHub Actions, Jenkins)
* Add **cross-browser testing** (Firefox, Edge, Safari)
* Integrate with **Allure Reports** for detailed test reporting

---

## License

This project is for **educational and practice purposes** only.

---

Would you like me to also **generate the `requirements.txt`** so you can install dependencies right away and run this project?
