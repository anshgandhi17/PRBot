import os
import openai
from prompts.templates import REVIEW_PROMPT, EXPLAIN_PROMPT

openai.api_key = os.getenv("OPENAI_API_KEY")

def get_style_snippets(diff: str) -> str:
    # RAG-lite: later you can chunk+embed style_guide.txt and retrieve by cosine similarity.
    with open("prompts/style_guide.txt", "r", encoding="utf-8") as f:
        return f.read()

def _chat(messages):
    return openai.ChatCompletion.create(
        model="gpt-4",
        messages=messages,
        temperature=0.2,
    )["choices"][0]["message"]["content"]

def get_review_response(title: str, body: str, diff: str, style_guide: str) -> str:
    prompt = REVIEW_PROMPT.format(title=title, body=body, diff=diff, style_guide=style_guide)
    return _chat([{"role": "user", "content": prompt}])

def explain_pr_to_junior(diff: str) -> str:
    prompt = EXPLAIN_PROMPT.format(diff=diff)
    return _chat([{"role": "user", "content": prompt}])
