import requests


class ProjectsApi:
    def __init__(self, base_url, token):
        self.url = base_url + "/api-v2/projects"
        self.headers = {"Content-Type": "application/json"}
        if token:
            self.headers["Authorization"] = "Bearer " + token

    def create(self, body):
        return requests.post(self.url, json=body, headers=self.headers)

    def get(self, project_id):
        return requests.get(
            self.url + "/" + project_id, headers=self.headers
        )

    def update(self, project_id, body):
        return requests.put(
            self.url + "/" + project_id, json=body, headers=self.headers
        )
