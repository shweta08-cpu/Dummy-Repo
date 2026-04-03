from fastapi import FastAPI
from app.services.github_service import get_repositories, create_issue, list_issues

app = FastAPI()

# Root check
@app.get("/")
def home():
    return {"message": "GitHub Connector Running"}

# 1. Fetch repos
@app.get("/repos/{username}")
def fetch_repos(username: str):
    data, error = get_repositories(username)

    if error:
        return {"error": error}

    return {"data": data}

# 2. Create issue
@app.post("/create-issue")
def add_issue(owner: str, repo: str, title: str, body: str):
    return create_issue(owner, repo, title, body)

# 3. List issues
@app.get("/list-issues")
def get_issues(owner: str, repo: str):
    return list_issues(owner, repo)