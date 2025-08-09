REVIEW_PROMPT = """
You are a senior software engineer doing a PR review.

PR Title:
{title}

PR Body:
{body}

Unified Diff:
{diff}

Relevant style guide snippets:
{style_guide}

Please provide:
1) A concise summary of what this PR changes.
2) Specific anti-patterns, code smells, or risky areas (reference lines if possible).
3) Concrete improvement suggestions (naming, structure, error handling, performance).
4) Missing documentation or tests to add.
Make the feedback actionable, kind, and prioritized.
"""

EXPLAIN_PROMPT = """
Explain this pull request to a junior developer in clear, friendly language.
Assume they know basic programming but not this codebase.

Unified Diff:
{diff}

Include:
- What is being changed and why that might be needed
- The flow in plain English
- Any potential edge cases or pitfalls, with examples
- One or two small learning tips related to the changes
"""
