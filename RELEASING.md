# Releasing

Releases are published by OleJoik through the protected GitHub Actions workflow.

## Before releasing

- Ensure the intended commit is on `main` and CI passes.
- Add the new stable version as the first section after `Unreleased` in `CHANGELOG.md`.
- Ensure that version is greater than the latest `vX.Y.Z` tag.
- Summarize user-visible changes in that changelog section.

## Publish a release

1. Open **Actions**, select **Release**, and choose **Run workflow**.
2. Select the `main` branch and start the workflow.
3. Wait while it detects the changelog version and runs the unit tests.
4. Review and approve the pending deployment to the `release` environment.
5. Verify the tag, GitHub Release, and notes copied from the changelog.

## Security

The validation job is restricted to OleJoik on `main` and has read-only access.
Only the environment-protected publish job receives `contents: write` permission.
Do not add release credentials or write permission to pull-request workflows.

## Failed releases

- Check the repository's Tags and Releases pages before retrying.
- If neither the tag nor release exists, start a new workflow run with the same version.
- After changing the workflow, commit it to `main` and start a new run; rerunning an old job uses its old workflow definition.
- Never move or reuse a published version tag. Make a corrective patch release instead.
