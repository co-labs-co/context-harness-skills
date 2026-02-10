---
name: bump-release-action
description: Bump the sre.actions.release version tag in sre.test-application's release workflow. Use when (1) a new version of sre.actions.release has been published, (2) user says "bump the action", "update the release action", "new version of the action", (3) user wants to test a new release of sre.actions.release against the test application. This skill handles detection, breaking-change review, version bump, branch creation, PR, and post-merge verification.
---

# Bump Release Action

Workflow for bumping the `enverus-ea/sre.actions.release` version tag in `sre.test-application` after a new release.

## Repository Paths

See `references/repo-reference.md` for repository URLs, key file paths, and gh CLI patterns.

## Context Window Strategy

Steps 1, 2, and 5 are **read-only validation** — delegate these to subagents to avoid consuming primary agent context on large diffs, logs, and release notes. The primary agent only acts on the structured results returned.

## Workflow

### Step 1: Detect New Version → SUBAGENT

**Delegate to**: `explore` subagent

**Prompt template**:
```
Detect the current and latest versions of sre.actions.release for a version bump.

Do the following:
1. Run: gh release list --repo enverus-ea/sre.actions.release --limit 1
   Extract the latest version tag (e.g., v3.0.4)
2. Read the file: {workspace}/sre.test-application/.github/workflows/release.yml
   Find the line containing "enverus-ea/sre.actions.release@" and extract the current version tag
3. Compare the two versions

Return a JSON object with exactly these fields:
{
  "latest_version": "vX.Y.Z",
  "current_version": "vX.Y.Z",
  "needs_bump": true/false
}

If needs_bump is false, include: "reason": "already up to date"
```

**Primary agent action**:
- If `needs_bump` is false → report "already up to date" and stop
- If `needs_bump` is true → proceed to Step 2

### Step 2: Check for Breaking Changes → SUBAGENT

**Delegate to**: `explore` subagent

**Prompt template**:
```
Check for breaking changes in sre.actions.release between {current_version} and {latest_version}.

Working directory: {workspace}/sre.actions.release

Do ALL of the following:
1. Run: git fetch --tags && git log --oneline {current_version}..{latest_version}
   List all commits between versions
2. Run: gh release view {latest_version} --repo enverus-ea/sre.actions.release
   Get the release notes
3. Run: git diff {current_version}..{latest_version} -- action.yaml
   Check for changes to inputs, outputs, or defaults
4. Scan commit messages for any "feat!:", "BREAKING CHANGE:", or "!" after type/scope

Return a JSON object with exactly these fields:
{
  "has_breaking_changes": true/false,
  "commit_count": N,
  "commits": ["<short descriptions>"],
  "action_yaml_changed": true/false,
  "action_yaml_changes": "<summary of input/output/default changes, or 'none'>",
  "release_notes_summary": "<1-2 sentence summary>",
  "risk_level": "low|medium|high",
  "warnings": ["<any concerns>"] or []
}

Risk levels:
- low: only dev deps, docs, or internal pin updates
- medium: non-breaking runtime changes (new optional inputs, behavior tweaks)
- high: breaking changes detected (feat!, removed inputs, changed defaults)
```

**Primary agent action**:
- If `risk_level` is "high" → report breaking changes to user, ask for confirmation
- If `risk_level` is "low" or "medium" → proceed to Step 3

### Step 3: Bump Version in release.yml → PRIMARY AGENT

Pull latest `sre.test-application`:

```bash
git -C sre.test-application checkout main && git -C sre.test-application pull
```

Read `.github/workflows/release.yml`, replace the version tag:

```
enverus-ea/sre.actions.release@{current_version}
→
enverus-ea/sre.actions.release@{latest_version}
```

If Step 2 reported `action_yaml_changed: true` with input/default changes, also update the workflow inputs accordingly.

### Step 4: Create Branch, Commit, Push, PR → PRIMARY AGENT

```bash
git -C sre.test-application checkout -b chore/bump-release-action-{latest_version}
git -C sre.test-application add .github/workflows/release.yml
git -C sre.test-application commit -m "chore(deps): bump sre.actions.release to {latest_version}"
git -C sre.test-application push -u origin chore/bump-release-action-{latest_version}
```

Create PR with body including the `release_notes_summary` and `commits` from Step 2:

```bash
gh pr create \
  --repo enverus-ea/sre.test-application \
  --title "chore(deps): bump sre.actions.release to {latest_version}" \
  --body "## Summary
Bumps enverus-ea/sre.actions.release from {current_version} to {latest_version}.

### Changes
{release_notes_summary}

{commits as bullet list}

[Release notes](https://github.com/enverus-ea/sre.actions.release/releases/tag/{latest_version})"
```

### Step 5: Post-Merge Verification → SUBAGENT

**Delegate to**: `explore` subagent

**Prompt template**:
```
Verify the release pipeline for sre.test-application after merging a version bump PR.

Do ALL of the following:
1. Run: gh run list --repo enverus-ea/sre.test-application --workflow release.yml --limit 3
   Find the most recent run triggered by a push to main
2. Run: gh run view {run_id} --repo enverus-ea/sre.test-application
   Check job status and annotations
3. Run: gh release list --repo enverus-ea/sre.test-application --limit 3
   Confirm a new release was created
4. If the run failed, also run:
   gh run view {run_id} --repo enverus-ea/sre.test-application --log-failed

Return a JSON object with exactly these fields:
{
  "run_id": "N",
  "run_status": "completed|failed|in_progress",
  "job_status": "success|failure",
  "job_duration": "Xm Ys",
  "new_release_version": "vX.Y.Z" or null,
  "action_version_used": "vX.Y.Z" (from annotations if visible),
  "annotations": ["<key annotations>"],
  "errors": ["<error details>"] or [],
  "pipeline_healthy": true/false
}
```

**Primary agent action**:
- If `pipeline_healthy` is true → report success with version
- If `pipeline_healthy` is false → report errors, suggest next steps

## Important Notes

- The test app uses `config: '{"branches": ["main"]}'` to work around semantic-release v20.1.0 defaulting to `["master"]`. Keep this unless the action fixes issue #80.
- Branch naming convention: `chore/bump-release-action-vX.Y.Z`
- PR title must follow conventional commits: `chore(deps): bump sre.actions.release to vX.Y.Z`
- Always pull latest on both repos before starting
- Subagent results are structured JSON — parse and act on them, don't re-validate
