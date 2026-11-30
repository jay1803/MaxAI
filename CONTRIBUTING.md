# Contributing

## How a change lands

1. Create a branch from `main`.
2. Make the change. Keep one topic per pull request when possible. Every
   page starts with a `summary:` line in its front matter; the home page and
   the page header show it.
3. Run the checks:

   ```bash
   python3 scripts/check_public.py
   python3 scripts/check_lists.py
   .venv/bin/mkdocs build --strict
   ```

4. Open a pull request against `main`. Fill in the template checklist.
5. The owner reviews and merges. Agents never merge in this repository.
   Merging does not publish: changes wait on `main` for the next release.

Every update to the way of working is a new pull request, so the pull request
history doubles as the change history of the method. Do not edit
[`docs/changelog.md`](docs/changelog.md) in an ordinary pull request.

## Releases

The site is published only by a release. A release is a pull request that
adds a new version section (`## YYYY.MM.DD`) to the top of
`docs/changelog.md`, summarizing what was merged since the last release
(`python3 scripts/release_notes.py pending` lists it). When the owner merges
it, the `release` workflow builds and deploys the site, tags the commit and
creates a GitHub release with that section as its notes. Full steps:
[`.agents/runbooks/release.md`](.agents/runbooks/release.md).

## What may appear here

This repository is meant to become public. Write only what another person can
reuse. Do not include:

- names, handles, emails, phone numbers or photos of the owner or anyone else;
- employer names, product names, customers, partners, prices, metrics or plans;
- internal URLs, workspace names, channel names, user IDs, issue keys or
  database IDs from any real system;
- credentials, tokens, signed URLs or local file paths from a real machine;
- quotes from private conversations, even anonymized ones, when the content
  itself is internal.

Use neutral placeholders instead: `the owner`, `a colleague`, `PROJ-123`,
`<team>`, `<channel>`, `example.com`.

Public product names of tools (Linear, Slack, Git, GitHub, Claude Code,
ChatGPT and similar) are fine.

## The public-safety check

`scripts/check_public.py` scans tracked text files for generic leak patterns
(emails, tokens, signed URLs, local paths, chat-tool user IDs, UUIDs, real issue
keys). It also reads an optional private term list:

- locally from the file named in `PRIVATE_TERMS_FILE`, one term per line;
- in CI from the `PRIVATE_TERMS` repository secret, one term per line.

Terms match case-insensitively. Prefix a term with `=` to match its exact
case, for names that are also ordinary words (`=Will` matches the name
Will but not the word "will").

The private term list never goes into the repository, because the list itself
would be a leak. A failing check blocks the pull request.
