---
summary: "Create issues through one guard, give each a home, split overloaded issues, and end every turn with whose turn it is."
---

# Issue hygiene

Use it before every issue creation, when an issue starts to hold several results, and at the end of every agent turn. It comes with a script, `issue_guard.py`, that refuses duplicate and parentless creates, so the rule does not depend on the agent remembering it. The script is written for Linear; for another tracker, keep its three commands and rewrite the API calls. See [Task tracker](../../system/task-tracker.md) and [Organizing projects](../../workflows/projects.md) for the reasons behind each rule.

## What you change

1. Your team key, the owner's user id and, if your tracker supports it, the agent that issues are delegated to.
2. Your workflow state names, if they differ from Todo, Waiting, In Review, Done and Blocked.
3. Set `LINEAR_API_KEY` in the agent's environment. Run `python3 -m unittest test_issue_guard.py` in the scripts folder to check the matching logic, then `issue_guard.py check` once against your team before the first create.

## Get it

- Download: [issue-hygiene.zip](https://work.maxoxo.me/skills/issue-hygiene.zip)
- Plain URLs for your agent: `https://work.maxoxo.me/skills/issue-hygiene/SKILL.md`, `https://work.maxoxo.me/skills/issue-hygiene/scripts/issue_guard.py` and `https://work.maxoxo.me/skills/issue-hygiene/scripts/test_issue_guard.py`
- Or copy the file below. See [Skills](index.md) for where to put it.

## The file

````markdown
--8<-- "skills/issue-hygiene/SKILL.md"
````

## The script

??? note "scripts/issue_guard.py"

    ```python
    --8<-- "skills/issue-hygiene/scripts/issue_guard.py"
    ```
