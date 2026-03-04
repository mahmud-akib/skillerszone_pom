# SkillersZone – Selenium POM Test Suite
### 100 Test Cases | Page Object Model | Auto Screenshots | Step-by-Step HTML Report

---

## Project Structure

```
skillerszone_pom/
│
├── config/
│   └── config.py                  ← Base URL, credentials, timeouts
│
├── pages/                         ← Page Object classes
│   ├── base_page.py               ← Parent page: Selenium helpers + step logging
│   ├── home_page.py
│   ├── navbar_page.py
│   ├── search_page.py
│   ├── login_page.py
│   ├── register_page.py
│   └── contact_page.py
│
├── utilities/
│   ├── driver_factory.py          ← WebDriver creation (Chrome/Firefox/Edge)
│   ├── screenshot_manager.py      ← Named screenshots on failure
│   ├── step_logger.py             ← Per-test step tracker
│   └── html_report_plugin.py      ← Embeds steps + screenshot into report
│
├── tests/                         ← 9 test files, 100 Test Cases
│   ├── test_01_page_load.py       ← TC001–TC010
│   ├── test_02_navbar.py          ← TC011–TC020
│   ├── test_03_homepage_content.py← TC021–TC035
│   ├── test_04_search.py          ← TC036–TC050
│   ├── test_05_responsive.py      ← TC051–TC060
│   ├── test_06_login.py           ← TC061–TC070
│   ├── test_07_register.py        ← TC071–TC080
│   ├── test_08_contact.py         ← TC081–TC090
│   └── test_09_multipage.py       ← TC091–TC100
│
├── screenshots/                   ← Auto-created, stores failure screenshots
├── conftest.py                    ← Fixtures + plugin registration
├── pytest.ini                     ← Auto-generates report.html
└── requirements.txt
```

---

## Setup in PyCharm

### Step 1 – Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2 – Run All 100 Tests + Generate HTML Report
```bash
pytest
```
This auto-generates **`report.html`** in the project root.

### Step 3 – Open the Report
Double-click `report.html` or right-click → Open In → Browser in PyCharm.

---

## Screenshot Naming Convention

Every screenshot taken on failure is named:

```
<ERROR_CATEGORY>__<test_name>__<last_step>__<timestamp>.png
```

Examples:
```
ASSERT_URL_MISMATCH__test_TC001_homepage_loads_successfully__Verify_current_URL__20240101_143022.png
SELENIUM_TIMEOUT_WAITING_FOR_ELEMENT__test_TC063_email_input_present__Search_for_email_input__20240101_143055.png
ASSERT_TEXT_CONTENT_MISSING__test_TC021_homepage_body_has_text__Assert_body_text_length__20240101_143101.png
```

All screenshots are saved to the `screenshots/` folder.

---

## HTML Report Features

Each failed test row in `report.html` contains:

1. **📋 Test Steps** – Collapsible table showing every step executed,
   with the **last step highlighted in red** to pinpoint exactly where failure occurred.

2. **📸 Screenshot** – Inline base64-embedded screenshot image,
   named after the error type so you can immediately understand what failed.

---

## Configuration

Edit `config/config.py`:

| Setting | Default | Description |
|---------|---------|-------------|
| `BASE_URL` | https://skillerszone.com | Target site |
| `BROWSER` | chrome | chrome / firefox / edge |
| `HEADLESS` | False | True for CI/CD pipelines |
| `IMPLICIT_WAIT` | 10s | Default element wait |
| `EXPLICIT_WAIT` | 15s | WebDriverWait timeout |

---

## Run Specific Tests

```bash
# One file
pytest tests/test_06_login.py -v

# One test case
pytest tests/test_06_login.py::TestLoginPage::test_TC063_email_input_present -v

# Run headless (edit config.py: HEADLESS = True)
pytest
```

---

## Requirements
- Python 3.8+
- Google Chrome installed
- ChromeDriver auto-managed via webdriver-manager
