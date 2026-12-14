import uuid


# POST /api-v2/projects

def test_create_project_positive(api, project_title):
    resp = api.create({"title": project_title})
    project_id = resp.json().get("id")
    api.update(project_id, {"deleted": True})

    assert resp.status_code == 201
    assert project_id


def test_create_project_no_auth(api_no_auth, project_title):
    resp = api_no_auth.create({"title": project_title})

    assert resp.status_code == 401


# GET /api-v2/projects/{id}

def test_get_project_positive(api, project, project_title):
    resp = api.get(project)

    assert resp.status_code == 200
    assert resp.json()["id"] == project
    assert resp.json()["title"] == project_title


def test_get_project_not_found(api):
    resp = api.get(str(uuid.uuid4()))

    assert resp.status_code == 404


def test_get_project_no_auth(api_no_auth, project):
    resp = api_no_auth.get(project)

    assert resp.status_code == 401


# PUT /api-v2/projects/{id}

def test_update_project_positive(api, project):
    new_title = "Новое название " + uuid.uuid4().hex[:8]
    resp = api.update(project, {"title": new_title})
    get_resp = api.get(project)

    assert resp.status_code == 200
    assert resp.json()["id"] == project
    assert get_resp.json()["title"] == new_title


def test_update_project_not_found(api):
    resp = api.update(str(uuid.uuid4()), {"title": "Нет такого"})

    assert resp.status_code == 404


def test_update_project_no_auth(api_no_auth, project):
    resp = api_no_auth.update(project, {"title": "Без токена"})

    assert resp.status_code == 401
