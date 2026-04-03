import requests
from app.core.config import settings

headers = {
    "Authorization": f"token {settings.GITHUB_TOKEN}",
    "Accept": "application/vnd.github.v3+json"
}

BASE_URL = "https://api.github.com"


def get_repositories(username: str):
    url = f"{BASE_URL}/users/{username}/repos"
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return None, response.json()

    return response.json(), None


def create_issue(owner: str, repo: str, title: str, body: str):
    url = f"{BASE_URL}/repos/{owner}/{repo}/issues"

    payload = {"title": title, "body": body}
    response = requests.post(url, json=payload, headers=headers)

    if response.status_code != 201:
        return None, response.json()

    return response.json(), None


def list_issues(owner: str, repo: str):
    url = f"{BASE_URL}/repos/{owner}/{repo}/issues"
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return None, response.json()

    return response.json(), None