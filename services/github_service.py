# services/github_service.py
import os
import requests

def _headers():
    token = os.getenv("GITHUB_TOKEN")
    if not token:
        raise RuntimeError("GITHUB_TOKEN is not set. Check your .env or environment.")
    # "token" is the canonical prefix for PATs
    return {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json"
    }

def fetch_pr_diff(owner, repo, pr_number):
    url = f"https://api.github.com/repos/{owner}/{repo}/pulls/{pr_number}/files"
    res = requests.get(url, headers=_headers())
    res.raise_for_status()
    files = res.json()
    return "\n".join([f["patch"] for f in files if "patch" in f])

def post_pr_comment(owner, repo, pr_number, comment):
    url = f"https://api.github.com/repos/{owner}/{repo}/issues/{pr_number}/comments"
    res = requests.post(url, headers=_headers(), json={"body": comment})
    res.raise_for_status()
