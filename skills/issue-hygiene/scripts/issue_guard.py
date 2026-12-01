#!/usr/bin/env python3
"""Duplicate and home guard for issue creation in a Linear team.

Every issue an agent creates goes through this script, so the duplicate check
and the parent rule cannot be skipped.

Subcommands:

  check    Read-only. Searches open issues, and issues closed in the last
           --days, for the same source link (in attachments, descriptions and
           comments) and for similar titles or object terms. Prints matches and
           a last line:
             VERDICT: UPDATE <KEY>   an issue already tracks this source
             VERDICT: CHECK <KEYS>   similar issues; read them first
             VERDICT: CREATE         nothing similar
           Exit code 0.

  create   Runs the same check, then creates the issue only if it is clear.
           Exit 3: an issue already tracks this source (comment there).
           Exit 4: similar issues not cleared with --distinct-from.
           Exit 5: no --parent and no --standalone reason.
           On success it attaches every --url, adds a marker line, reads the
           issue back and prints its key and URL.

  orphans  Read-only. Lists open issues created in the last --hours with no
           parent and no children, so each gets a parent or a reason.

Setup: export LINEAR_API_KEY (a personal API key; never put it in a file
in this folder). Python 3.9+, standard library only.

Examples:
  issue_guard.py check  --team PROJ --url <message link> --term "pricing page"
  issue_guard.py create --team PROJ --title "Reply to the pricing question" \\
      --description-file body.md --url <message link> --term "pricing page" \\
      --parent PROJ-123
  issue_guard.py orphans --team PROJ --hours 24
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.parse
import urllib.request

API = "https://api.linear.app/graphql"
MARKER = "Created through issue_guard (duplicate check passed)."
URL_RE = re.compile(r"https?://[\x21-\x7e]+")  # ASCII only: text around links may be any language
STOP = {"the", "a", "an", "to", "of", "for", "and", "or", "in", "on", "with", "re", "fw", "fwd"}


# ---------------------------------------------------------------- transport

def gql(query: str, variables: dict | None = None) -> dict:
    key = os.environ.get("LINEAR_API_KEY")
    if not key:
        sys.exit("LINEAR_API_KEY is not set")
    body = json.dumps({"query": query, "variables": variables or {}}).encode()
    req = urllib.request.Request(API, data=body, headers={
        "Content-Type": "application/json", "Authorization": key})
    with urllib.request.urlopen(req, timeout=30) as resp:
        out = json.load(resp)
    if out.get("errors"):
        sys.exit("Linear API error: " + json.dumps(out["errors"])[:500])
    return out["data"]


# ---------------------------------------------------------------- matching (pure)

def canonical(url: str) -> str:
    """One comparable form per source, so the same thread matches however it
    was copied (with or without query string, trailing slash, tracking
    parameters). Chat permalinks keep the thread parameter, because a reply's
    link points into its thread."""
    url = url.strip().rstrip(").,;>]'\"")
    if not url:
        return ""
    try:
        p = urllib.parse.urlsplit(url)
    except ValueError:
        return ""
    host = p.netloc.lower()
    path = p.path.rstrip("/")
    query = urllib.parse.parse_qs(p.query)
    keep = ""
    for name in ("thread_ts", "id", "issue", "p"):
        if name in query:
            keep = f"?{name}={query[name][0]}"
            break
    if p.fragment and re.fullmatch(r"(inbox|all|sent|search/[^/]+)/[A-Za-z0-9]+", p.fragment):
        # Web mail: the thread id is the last part of the fragment.
        return f"{host}#thread/{p.fragment.rsplit('/', 1)[-1]}"
    return f"{host}{path}{keep}"


def tokens(title: str) -> set[str]:
    words = re.findall(r"[a-z0-9]+|[^\x00-\x7f]", title.lower())
    return {w for w in words if w not in STOP and (len(w) > 2 or not w.isascii())}


def jaccard(a: set[str], b: set[str]) -> float:
    return len(a & b) / len(a | b) if a and b else 0.0


def is_open(issue: dict) -> bool:
    return issue["state"]["type"] not in ("completed", "canceled")


def issue_text(issue: dict) -> str:
    parts = [issue.get("description") or ""]
    parts += [a["url"] for a in issue.get("attachments", {}).get("nodes", [])]
    parts += [c["body"] for c in issue.get("comments", {}).get("nodes", [])]
    return "\n".join(parts)


def classify(pool: list[dict], urls: list[str], terms: list[str], title: str,
             cleared: set[str], exclude: set[str]) -> tuple[str, list[tuple[str, dict, str]]]:
    """Return (verdict, matches). Each match is (kind, issue, reason)."""
    wanted = {canonical(u) for u in urls if canonical(u)}
    title_t = tokens(title) if title else set()
    matches = []
    for issue in pool:
        key = issue["identifier"]
        if key in exclude:
            continue
        text = issue_text(issue)
        found = {c for c in wanted if c in {canonical(u) for u in URL_RE.findall(text)}}
        if found:
            matches.append(("SAME SOURCE", issue, "links " + ", ".join(sorted(found))))
            continue
        hay = (issue["title"] + "\n" + (issue.get("description") or "")).lower()
        hit = [t for t in terms if t.strip() and t.strip().lower() in hay]
        score = jaccard(title_t, tokens(issue["title"]))
        if hit or score >= 0.5:
            why = []
            if hit:
                why.append("mentions " + ", ".join(hit))
            if score >= 0.5:
                why.append(f"title overlap {score:.2f}")
            matches.append(("POSSIBLE", issue, "; ".join(why)))
    same_open = [m for m in matches if m[0] == "SAME SOURCE" and is_open(m[1])]
    if same_open:
        return f"UPDATE {same_open[0][1]['identifier']}", matches
    same_closed = [m for m in matches if m[0] == "SAME SOURCE"]
    if same_closed:
        # A new ask on a closed issue reopens or links that issue.
        return f"UPDATE {same_closed[0][1]['identifier']} (closed: reopen or link it)", matches
    open_possible = [m[1]["identifier"] for m in matches
                     if m[0] == "POSSIBLE" and m[1]["identifier"] not in cleared]
    if open_possible:
        return "CHECK " + " ".join(open_possible), matches
    return "CREATE", matches


# ---------------------------------------------------------------- reads

ISSUE_FIELDS = """
  id identifier title url description createdAt
  state { name type }
  parent { identifier }
  children(first: 1) { nodes { id } }
  attachments(first: 20) { nodes { url } }
  comments(first: 50) { nodes { body } }
"""


def fetch(team: str, filter_: dict) -> list[dict]:
    query = """query($f: IssueFilter, $after: String) {
      issues(filter: $f, first: 50, after: $after) {
        nodes { %s }
        pageInfo { hasNextPage endCursor }
      } }""" % ISSUE_FIELDS
    f = {"team": {"key": {"eq": team}}, **filter_}
    out, after = [], None
    while True:
        page = gql(query, {"f": f, "after": after})["issues"]
        out += page["nodes"]
        if not page["pageInfo"]["hasNextPage"]:
            return out
        after = page["pageInfo"]["endCursor"]


def pool(team: str, days: int) -> list[dict]:
    since = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)).isoformat()
    return fetch(team, {"or": [
        {"state": {"type": {"nin": ["completed", "canceled"]}}},
        {"updatedAt": {"gt": since}},
    ]})


def report(verdict: str, matches: list) -> None:
    for kind, issue, why in matches:
        print(f"{kind}: {issue['identifier']} [{issue['state']['name']}] {issue['title']} ({why})")
        if issue.get("parent"):
            print(f"HOME?: {issue['parent']['identifier']} (parent of {issue['identifier']})")
    print(f"VERDICT: {verdict}")


# ---------------------------------------------------------------- commands

def cmd_check(a) -> int:
    verdict, matches = classify(pool(a.team, a.days), a.url, a.term, a.title or "",
                                set(a.distinct_from), set(a.exclude))
    report(verdict, matches)
    return 0


def cmd_create(a) -> int:
    if not a.parent and not a.standalone:
        print("REFUSED: give --parent KEY, or --standalone REASON for a real one-off")
        return 5
    if a.distinct_from and not a.reason:
        print("REFUSED: --distinct-from needs --reason")
        return 4
    verdict, matches = classify(pool(a.team, a.days), a.url, a.term, a.title,
                                set(a.distinct_from), set())
    report(verdict, matches)
    if verdict.startswith("UPDATE"):
        print("REFUSED: comment on that issue instead of creating a new one")
        return 3
    if verdict.startswith("CHECK"):
        print("REFUSED: read the listed issues; create only for a different deliverable "
              "and pass --distinct-from KEY --reason TEXT")
        return 4

    team_id = gql("query($k: String!) { teams(filter: {key: {eq: $k}}) { nodes { id } } }",
                  {"k": a.team})["teams"]["nodes"][0]["id"]
    with open(a.description_file, encoding="utf-8") as fh:
        body = fh.read().rstrip()
    if a.standalone:
        body += f"\n\nStandalone: {a.standalone}"
    if a.distinct_from:
        body += f"\n\nDifferent deliverable from {', '.join(a.distinct_from)}: {a.reason}"
    body += f"\n\n{MARKER}"
    data = {"teamId": team_id, "title": a.title, "description": body}
    if a.parent:
        data["parentId"] = gql("query($id: String!) { issue(id: $id) { id } }",
                               {"id": a.parent})["issue"]["id"]
    if a.assignee_id:
        data["assigneeId"] = a.assignee_id
    if a.state:
        states = gql("""query($k: String!) { teams(filter: {key: {eq: $k}}) {
            nodes { states { nodes { id name } } } } }""", {"k": a.team})
        match = [s["id"] for s in states["teams"]["nodes"][0]["states"]["nodes"] if s["name"] == a.state]
        if not match:
            sys.exit(f"No state named {a.state!r} in team {a.team}")
        data["stateId"] = match[0]
    made = gql("""mutation($i: IssueCreateInput!) { issueCreate(input: $i) {
        success issue { id identifier url } } }""", {"i": data})["issueCreate"]
    if not made["success"]:
        sys.exit("issueCreate returned success=false")
    issue = made["issue"]
    for u in a.url:
        gql("""mutation($id: String!, $url: String!) {
            attachmentLinkURL(issueId: $id, url: $url) { success } }""", {"id": issue["id"], "url": u})
    back = gql("query($id: String!) { issue(id: $id) { identifier parent { identifier } "
               "attachments { nodes { url } } } }", {"id": issue["id"]})["issue"]
    print(f"CREATED: {back['identifier']} {issue['url']}")
    print(f"PARENT: {(back['parent'] or {}).get('identifier', 'none (standalone)')}")
    print(f"ATTACHED: {len(back['attachments']['nodes'])} link(s)")
    return 0


def cmd_orphans(a) -> int:
    since = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=a.hours)).isoformat()
    issues = fetch(a.team, {"createdAt": {"gt": since},
                            "state": {"type": {"nin": ["completed", "canceled"]}}})
    n = 0
    for i in issues:
        if i["parent"] or i["children"]["nodes"] or "\nStandalone:" in (i.get("description") or ""):
            continue
        n += 1
        print(f"ORPHAN: {i['identifier']} {i['title']}")
    print(f"ORPHANS: {n}")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def common(p):
        p.add_argument("--team", required=True, help="team key, for example PROJ")
        p.add_argument("--url", action="append", default=[], help="source link (repeat)")
        p.add_argument("--term", action="append", default=[], help="1-3 object terms (repeat)")
        p.add_argument("--days", type=int, default=14, help="also search issues closed this recently")
        p.add_argument("--distinct-from", action="append", default=[], metavar="KEY")

    c = sub.add_parser("check")
    common(c)
    c.add_argument("--title")
    c.add_argument("--exclude", action="append", default=[], metavar="KEY")
    c.set_defaults(fn=cmd_check)

    m = sub.add_parser("create")
    common(m)
    m.add_argument("--title", required=True)
    m.add_argument("--description-file", required=True)
    m.add_argument("--parent", metavar="KEY")
    m.add_argument("--standalone", metavar="REASON")
    m.add_argument("--reason", help="why this differs from each --distinct-from issue")
    m.add_argument("--state", help="workflow state name, for example Todo")
    m.add_argument("--assignee-id", help="user id of the owner")
    m.set_defaults(fn=cmd_create)

    o = sub.add_parser("orphans")
    o.add_argument("--team", required=True)
    o.add_argument("--hours", type=int, default=24)
    o.set_defaults(fn=cmd_orphans)

    a = ap.parse_args(argv)
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
