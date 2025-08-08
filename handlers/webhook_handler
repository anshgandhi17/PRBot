from services.github_service import fetch_pr_diff, post_pr_comment
from services.llm_service import get_review_response, get_style_snippets, explain_pr_to_junior

async def handle_webhook(payload):
    action = payload.get("action")
    if action not in ["opened", "synchronize", "reopened", "edited", "ready_for_review"]:
        return

    pr = payload["pull_request"]
    repo = payload["repository"]
    owner = repo["owner"]["login"]
    repo_name = repo["name"]
    pr_number = pr["number"]
    title = pr.get("title", "")
    body = pr.get("body", "") or ""

    # Fetch PR diff
    diff = fetch_pr_diff(owner, repo_name, pr_number)

    # Retrieve style guide snippets (RAG-lite)
    style_guide = get_style_snippets(diff)

    # If label "junior-mode" is present, add an explanation section
    labels = [l["name"].lower() for l in pr.get("labels", [])]
    junior_mode = "junior-mode" in labels

    review_response = get_review_response(title, body, diff, style_guide)

    if junior_mode:
        junior_explain = explain_pr_to_junior(diff)
        review_response += "\n\n---\n### For a junior developer\n" + junior_explain

    post_pr_comment(owner, repo_name, pr_number, review_response)