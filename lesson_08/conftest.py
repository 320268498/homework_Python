import os
import uuid

import pytest

from yougile_api import ProjectsApi

BASE_URL = "https://ru.yougile.com"


@pytest.fixture
def api():
    token = os.getenv("YOUGILE_TOKEN")
    if not token:
        pytest.fail("Задайте переменную окружения YOUGILE_TOKEN")
    return ProjectsApi(BASE_URL, token)


@pytest.fixture
def api_no_auth():
    return ProjectsApi(BASE_URL, None)


@pytest.fixture
def project_title():
    return "Тестовый проект " + uuid.uuid4().hex[:8]


@pytest.fixture
def project(api, project_title):
    resp = api.create({"title": project_title})
    project_id = resp.json()["id"]
    yield project_id
    api.update(project_id, {"deleted": True})
