"""Selenium WebDriver automated tests for the DevOps Login Portal."""

from pathlib import Path

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

SCREENSHOTS_DIR = Path(__file__).resolve().parent.parent / "screenshots"


def _get_message(driver):
    return driver.find_element(By.ID, "message")


def _fill_and_submit(driver, username: str, password: str):
    driver.find_element(By.ID, "username").clear()
    driver.find_element(By.ID, "password").clear()
    driver.find_element(By.ID, "username").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-btn").click()


def test_correct_input(driver):
    """1. Test for correct input."""
    _fill_and_submit(driver, "admin", "password123")

    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.ID, "welcome-card"))
    )
    assert "Welcome, admin!" in driver.find_element(By.ID, "welcome-text").text


def test_incorrect_or_empty_input(driver):
    """2. Test for incorrect or empty input."""
    cases = [
        ("", "", "Please enter username and password."),
        ("", "password123", "Username cannot be empty."),
        ("admin", "", "Password cannot be empty."),
        ("wronguser", "wrongpass", "Invalid username or password. Please try again."),
    ]

    for username, password, _ in cases:
        _fill_and_submit(driver, username, password)
        assert driver.find_element(By.ID, "login-card").is_displayed()
        assert "hidden" in driver.find_element(By.ID, "welcome-card").get_attribute("class")


def test_button_click_functionality(driver):
    """3. Test for button click functionality."""
    login_btn = driver.find_element(By.ID, "login-btn")
    assert login_btn.is_displayed()
    assert login_btn.is_enabled()

    driver.find_element(By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys("wrong")
    login_btn.click()

    WebDriverWait(driver, 3).until(lambda d: _get_message(d).text != "")
    assert _get_message(driver).text != ""


def test_expected_output_or_validation_message(driver):
    """4. Test for expected output or validation message."""
    cases = [
        ("", "", "Please enter username and password."),
        ("", "password123", "Username cannot be empty."),
        ("admin", "", "Password cannot be empty."),
        ("wronguser", "wrongpass", "Invalid username or password. Please try again."),
    ]

    for username, password, expected in cases:
        _fill_and_submit(driver, username, password)
        message = _get_message(driver)
        assert message.text == expected
        assert "error" in message.get_attribute("class")

    _fill_and_submit(driver, "admin", "password123")
    WebDriverWait(driver, 5).until(
        lambda d: "success" in _get_message(d).get_attribute("class")
    )
    assert _get_message(driver).text == "Login successful! Redirecting..."


def test_execution_output(driver, capsys):
    """5. Test execution screenshot or output."""
    _fill_and_submit(driver, "admin", "password123")

    SCREENSHOTS_DIR.mkdir(exist_ok=True)
    screenshot_path = SCREENSHOTS_DIR / "test_execution.png"
    driver.save_screenshot(str(screenshot_path))

    print(f"Page title: {driver.title}")
    print(f"Screenshot saved: {screenshot_path}")

    captured = capsys.readouterr()
    assert "DevOps Login Portal" in captured.out
    assert screenshot_path.exists()
