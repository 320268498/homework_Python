import json
from pathlib import Path

import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


def load_cookies(filename: str):
    path = Path(__file__).parent / filename
    with open(path, encoding="utf-8") as f:
        return json.load(f)


@pytest.mark.parametrize(
    "cookie_file, profile_url",
    [
        ("cookies_user1.json", "https://gitflic.ru/user/320268498"),
        ("cookies_user2.json", "https://gitflic.ru/user/777091"),
    ],
)
def test_session_storage_auth_two_accounts(driver, cookie_file, profile_url):
    driver.get("https://gitflic.ru/")

    cookies = load_cookies(cookie_file)
    for raw in cookies:
        name = raw.get("name")
        value = raw.get("value")
        domain = raw.get("domain")
        path = raw.get("path", "/")

        if not domain or ".gitflic.ru" not in domain:
            continue

        if not domain.startswith("."):
            domain = "." + domain

        cookie = {"name": name, "value": value, "domain": domain, "path": path}
        try:
            driver.add_cookie(cookie)
        except Exception:
            continue

    driver.refresh()
    driver.get(profile_url)
    assert driver.current_url == profile_url
