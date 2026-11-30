# Release runbook

Merging a pull request to `main` does not publish the site. Changes collect on
`main` until a release. A release publishes everything merged since the last
one and is the only time the changelog is written.

## When

Only when the owner asks for a release. Agents never start one on their own.

## Steps

1. Update `main` and list what is waiting:

    ```bash
    git fetch origin --tags
    python3 scripts/release_notes.py pending
    ```

    If nothing is listed, there is nothing to release; say so and stop.

2. On a branch `release/<version>`, add a section at the top of
   `docs/changelog.md`, under the intro, using the suggested version:

    ```markdown
    ## 2026.12.01

    - One line per change a reader would notice, in plain words.
    ```

    Write for readers of the site: what changed in the way of working. Merge
    several pull requests into one line when they are one change. Leave out
    changes that readers cannot see (checks, workflow and repository
    upkeep), unless one changes how people contribute.

3. Run the checks in `.agents/policies/validation.md` and open a pull request
   titled `Release <version>`, listing the merged pull requests it covers.

4. The owner merges it. That merge is the publish approval. The `release`
   workflow sees the new version, runs the checks, builds and deploys the
   site, then tags the commit `v<version>` and creates a GitHub release with
   the section as notes.

5. Verify: the `release` run succeeded, the tag and GitHub release exist, and
   the live site shows the change. Report the run and release links.

## If it fails

- If the build or deploy fails, no tag is created. Fix the cause in a new
  pull request; the next run, or a manual run of the `release` workflow from
  `main`, publishes the same version.
- A manual run of the `release` workflow publishes only when the newest
  changelog version has no tag. It is not a way to publish without a
  changelog section.
