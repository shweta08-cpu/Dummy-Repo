from fastapi import APIRouter
from app.services.github_service import *
from app.utils.response import success_response, error_response
from app.models.schemas import IssueCreate

router = APIRouter()


@router.get("/repos/{username}")
def fetch_repos(username: str):
    data, error = get_repositories(username)

    if error:
        return error_response("Failed to fetch repositories", error)

    return success_response(
        {"count": len(data), "repositories": data},
        "Repositories fetched successfully"
    )


@router.post("/create-issue")
def add_issue(issue: IssueCreate):
    data, error = create_issue(
        issue.owner, issue.repo, issue.title, issue.body
    )

    if error:
        return error_response("Failed to create issue", error)

    return success_response(data, "Issue created successfully")


@router.get("/list-issues")
def get_issues(owner: str, repo: str):
    data, error = list_issues(owner, repo)

    if error:
        return error_response("Failed to fetch issues", error)

    return success_response(
        {"count": len(data), "issues": data},
        "Issues fetched successfully"
    )