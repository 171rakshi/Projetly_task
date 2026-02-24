# Projetly Test Automation Framework

A comprehensive Selenium-based test automation framework for testing the Projetly project management application. This framework uses Python, Pytest, and the Page Object Model (POM) design pattern to ensure maintainable and scalable test automation.

## Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running Tests](#running-tests)
- [Test Coverage](#test-coverage)
- [Reports](#reports)
- [Contributing](#contributing)

## Features

- **Page Object Model (POM)**: Clean separation of test logic and page interactions
- **Pytest Framework**: Robust test execution with fixtures and plugins
- **Excel-based Locators**: Centralized locator management using Excel files
- **HTML Reports**: Detailed test execution reports with pytest-html
- **Screenshot Capture**: Automatic screenshot capture for test evidence
- **Reusable Components**: Generic utilities for common operations
- **Implicit & Explicit Waits**: Robust element synchronization
- **OTP-based Login**: Automated login flow with OTP handling

## Project Structure

```
pythonProject5/
├── Generic/                    # Generic utilities and helper functions
│   ├── commoncode.py          # Common reusable functions
│   ├── screenshot.py          # Screenshot capture utilities
│   └── verifytitle.py         # Title verification utilities
├── POM/                       # Page Object Model classes
│   └── loginpage.py           # Login and main page objects
├── TestCases/                 # Test case files
│   ├── test_TC001.py          # Create custom template test
│   ├── test_TC002.py          # Edit template test
│   ├── ...                    # Additional test cases (TC003-TC025)
│   ├── conftest.py            # Pytest fixtures and configuration
│   └── assets/                # Report styling assets
├── Utils/                     # Utility modules
│   └── readlocators.py        # Excel locator reader
├── excel_files/               # Locator storage
│   └── projetly_locators.xlsx # Element locators
├── screenshot/                # Test screenshots
├── report/                    # Test execution reports
└── requirements.txt           # Python dependencies
```

## Prerequisites

- Python 3.8 or higher
- Google Chrome browser
- ChromeDriver (compatible with your Chrome version)
- Active Projetly account with valid credentials

## Installation

1. Clone the repository:
```bash
git clone <https://github.com/171rakshi/Projetly_task>
cd pythonProject5
```

2. Create a virtual environment:
```bash
python -m venv .venv
```

3. Activate the virtual environment:
   - Windows:
     ```bash
     .venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source .venv/bin/activate
     ```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

## Configuration

### Update Login Credentials

Edit `TestCases/conftest.py` and update the email address:

```python
driver.find_element("id","email").send_keys("your-email@example.com")
```

### Locator Management

Locators are stored in `excel_files/projetly_locators.xlsx`. To update locators:

1. Open the Excel file
2. Update the locator values in the appropriate sheet
3. Save the file
4. The framework will automatically read the updated locators

## Running Tests

### Run All Tests

```bash
pytest TestCases/ --html=TestCases/report.html --self-contained-html
```

### Run Specific Test

```bash
pytest TestCases/test_TC001.py -v
```

### Run Tests with Specific Markers

```bash
pytest TestCases/ -m "smoke" -v
```

### Run Tests in Parallel (requires pytest-xdist)

```bash
pip install pytest-xdist
pytest TestCases/ -n 4
```

## Test Coverage

The framework includes 25 comprehensive test cases covering:

### Template Management
- **TC001**: Create custom template with milestone and task
- **TC002**: Edit existing template
- **TC003**: Delete template
- **TC004**: Duplicate template name validation
- **TC005**: Form integration with templates

### Milestone Operations
- **TC006**: Add milestone to existing template
- **TC007**: Edit milestone
- **TC008**: Delete milestone
- **TC009**: Milestone without tasks validation

### Task Management
- **TC010**: Add task to milestone
- **TC011**: Edit task details
- **TC012**: Delete task
- **TC013**: Task duration validation
- **TC014**: Tag assignment to tasks
- **TC015**: User assignment to tasks

### Template Features
- **TC016**: Template search functionality
- **TC017**: Template filtering
- **TC018**: View all templates
- **TC019**: Template sorting
- **TC020**: Template export

### Edge Cases & Validation
- **TC021**: Empty template name validation
- **TC022**: Special characters in template name
- **TC023**: Maximum character limit validation
- **TC024**: Concurrent user operations
- **TC025**: Data persistence after page refresh

## Reports

### HTML Reports

After test execution, view the HTML report:

```bash
TestCases/report.html
```

The report includes:
- Test execution summary
- Pass/Fail status for each test
- Execution time
- Error messages and stack traces
- Screenshots (when captured)

### Screenshots

Screenshots are automatically saved in the `screenshot/` directory with descriptive names corresponding to each test case.

## Key Features Explained

### OTP Login Flow

The framework handles OTP-based authentication:
1. Navigates to login page
2. Enters email address
3. Clicks "Send OTP"
4. Waits 60 seconds for manual OTP entry
5. Proceeds with test execution after successful login

### Page Object Model

The `LoginPage` class encapsulates all page interactions:
- Element locators
- Page actions (click, type, select)
- Wait strategies
- Error handling with fallback mechanisms

### Robust Element Handling

The framework includes multiple fallback strategies:
- Excel-based locators (primary)
- XPath fallbacks
- JavaScript execution for stubborn elements
- Explicit waits with custom conditions

## Troubleshooting

### Common Issues

**Issue**: ChromeDriver version mismatch
```
Solution: Update ChromeDriver to match your Chrome browser version
```

**Issue**: Element not found errors
```
Solution: Check if locators in Excel file are up to date
```

**Issue**: OTP timeout
```
Solution: Increase sleep time in conftest.py if needed
```

**Issue**: Tests fail intermittently
```
Solution: Increase implicit/explicit wait times for slower environments
```

## Best Practices

1. **Keep locators updated**: Regularly review and update Excel locators
2. **Use descriptive test names**: Follow the TC_PT_XX naming convention
3. **Capture screenshots**: Always capture evidence for critical steps
4. **Handle waits properly**: Use explicit waits for dynamic elements
5. **Clean test data**: Ensure tests clean up created data when possible

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-test`)
3. Commit your changes (`git commit -m 'Add new test case'`)
4. Push to the branch (`git push origin feature/new-test`)
5. Create a Pull Request

## Dependencies

- `selenium`: Web browser automation
- `pytest`: Testing framework
- `pytest-html`: HTML report generation
- `xlrd`: Excel file reading

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Contact

For questions or support, please open an issue in the repository.

---

**Note**: This framework requires manual OTP entry during login. Ensure you have access to the registered email account when running tests.
