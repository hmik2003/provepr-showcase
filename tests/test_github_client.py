import httpx
import pytest
import respx

from provepr.config import GitHubSettings
from provepr.github_client import GitHubClient


@respx.mock
def test_get_authenticated_user_ok():
    respx.get("https://api.github.com/user").mock(
        return_value=httpx.Response(200, json={"login": "example", "id": 1})
    )
    client = GitHubClient(GitHubSettings(token="ghp_test"))
    user = client.get_authenticated_user()
    assert user["login"] == "example"


@respx.mock
def test_get_repo_ok():
    respx.get("https://api.github.com/repos/example/demo-app").mock(
        return_value=httpx.Response(200, json={"full_name": "example/demo-app"})
    )
    client = GitHubClient(GitHubSettings(token="ghp_test"))
    repo = client.get_repo("example/demo-app")
    assert repo["full_name"] == "example/demo-app"


@respx.mock
def test_get_authenticated_user_401():
    respx.get("https://api.github.com/user").mock(
        return_value=httpx.Response(401, json={"message": "Bad credentials"})
    )
    client = GitHubClient(GitHubSettings(token="bad"))
    with pytest.raises(httpx.HTTPStatusError) as error:
        client.get_authenticated_user()
    assert error.value.response.status_code == 401


@respx.mock
def test_get_pull_request_ok():
    respx.get("https://api.github.com/repos/example/demo-app/pulls/1").mock(
        return_value=httpx.Response(
            200,
            json={
                "number": 1,
                "title": "DEMO-1: sample",
                "html_url": "https://github.com/example/demo-app/pull/1",
            },
        )
    )
    client = GitHubClient(GitHubSettings(token="ghp_test"))
    pr = client.get_pull_request("example/demo-app", 1)
    assert pr["number"] == 1
    assert pr["title"] == "DEMO-1: sample"


@respx.mock
def test_get_pull_request_diff_ok():
    diff_body = "diff --git a/x b/x\n+hello\n"
    respx.get("https://api.github.com/repos/example/demo-app/pulls/1").mock(
        return_value=httpx.Response(
            200,
            text=diff_body,
            headers={"Content-Type": "application/vnd.github.diff"},
        )
    )
    client = GitHubClient(GitHubSettings(token="ghp_test"))
    diff = client.get_pull_request_diff("example/demo-app", 1)
    assert "hello" in diff


@respx.mock
def test_get_pull_request_diff_falls_back_to_files_on_403():
    respx.get("https://api.github.com/repos/example/demo-app/pulls/1").mock(
        return_value=httpx.Response(
            403, json={"message": "Resource not accessible by integration"}
        )
    )
    respx.get("https://api.github.com/repos/example/demo-app/pulls/1/files").mock(
        return_value=httpx.Response(
            200,
            json=[
                {
                    "filename": "docs/smoke.md",
                    "status": "added",
                    "patch": "@@ -0,0 +1,2 @@\n+# smoke\n+ok\n",
                }
            ],
        )
    )
    client = GitHubClient(GitHubSettings(token="ghp_test"))
    diff = client.get_pull_request_diff("example/demo-app", 1)
    assert "docs/smoke.md" in diff
    assert "+# smoke" in diff


@respx.mock
def test_create_issue_comment_ok():
    respx.post("https://api.github.com/repos/example/demo-app/issues/1/comments").mock(
        return_value=httpx.Response(
            201,
            json={
                "id": 99,
                "html_url": "https://github.com/example/demo-app/pull/1#issuecomment-99",
            },
        )
    )
    client = GitHubClient(GitHubSettings(token="ghp_test"))
    comment = client.create_issue_comment("example/demo-app", 1, "hello")
    assert comment["id"] == 99
