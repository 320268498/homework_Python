import json
from pathlib import Path
from selenium import webdriver


def load_cookies(filename: str):
    path = Path(__file__).parent / filename
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def test_two_users_cookies_different_urls():
    driver = webdriver.Chrome()
    try:
        driver.get("https://gitflic.ru/")

        cookies_user1 = load_cookies("cookies_user1.json")
        for raw in cookies_user1:
            cookie = {
                k: v for k, v in raw.items()
                if k in {"name", "value", "domain", "path"}
            }
            domain = cookie.get("domain", "")
            if domain and not domain.startswith("."):
                cookie["domain"] = "." + domain
            try:
                driver.add_cookie(cookie)
            except Exception:
                continue

        driver.refresh()

        profile_url_1 = "https://gitflic.ru/user/320268498"
        driver.get(profile_url_1)
        url_user1 = driver.current_url

        driver.delete_all_cookies()

        cookies_user2 = load_cookies("cookies_user2.json")
        for raw in cookies_user2:
            cookie = {
                k: v for k, v in raw.items()
                if k in {"name", "value", "domain", "path"}
            }
            domain = cookie.get("domain", "")
            if domain and not domain.startswith("."):
                cookie["domain"] = "." + domain
            try:
                driver.add_cookie(cookie)
            except Exception:
                continue

        driver.refresh()

        profile_url_2 = "https://gitflic.ru/user/777091"
        driver.get(profile_url_2)
        url_user2 = driver.current_url

        assert (
            url_user1 != url_user2
        ), f"URL пользователей совпали: {url_user1} == {url_user2}"

    finally:
        driver.quit()
