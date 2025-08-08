import os
import requests

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
HEADERS = {
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "Accept": "application/vnd.github.v3+json"
}

def fetch_pr_diff(owner, repo, pr_number):
    url = f"https://api.github.com/repos/{owner}/{repo}/pulls/{pr_number}/files"
    res = requests.get(url, headers=HEADERS)
    res.raise_for_status()
    files = res.json()
    # Concatenate patches (diff hunks)
    return "\n".join([f["patch"] for f in files if "patch" in f])

def post_pr_comment(owner, repo, pr_number, comment):
    url = f"https://api.github.com/repos/{owner}/{repo}/issues/{pr_number}/comments"
    res = requests.post(url, headers=HEADERS, json={"body": comment})
    res.raise_for_status()
