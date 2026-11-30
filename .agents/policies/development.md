# Development policy

This repository uses a single long-lived branch, `main`. There is no `develop`
branch.

- Start every change on a new branch from the latest `main`. Suggested names:
  `docs/<topic>`, `site/<topic>`, `chore/<topic>`.
- Open a pull request against `main`. Keep it to one topic where possible, and
  describe what changed in the way of working.
- Agents never merge, never push to `main`, and never enable auto-merge. The
  owner reviews and merges.
- Do not force-push a branch that someone else has reviewed. Add commits
  instead.
- Merging to `main` does not publish the site. Only a release does: a
  pull request that adds a version section to `docs/changelog.md`, opened when
  the owner asks for a release (`.agents/runbooks/release.md`). The owner's
  merge of that pull request is the publish approval, and the `release`
  workflow then deploys and tags it.
- Ordinary pull requests do not edit `docs/changelog.md`; the changelog is
  written only in release pull requests.
- Changing Pages settings or repository visibility, or running the `release`
  workflow by hand, still needs the owner's explicit approval.
