# Repository Reference

## Repositories

| Repo | URL | Purpose |
|------|-----|---------|
| sre.actions.release | `enverus-ea/sre.actions.release` | Composite GitHub Action wrapping semantic-release |
| sre.test-application | `enverus-ea/sre.test-application` | Next.js test app for validating the release action |

## Local Paths

```
sem-rel-workspace/
├── sre.actions.release/    # Action source
│   ├── action.yaml         # Composite action definition (inputs/outputs)
│   ├── README.md           # Usage docs, upgrade guide
│   └── scripts/steps/      # Shell scripts invoked by the action
└── sre.test-application/   # Test consumer
    └── .github/workflows/
        ├── release.yml             # Uses sre.actions.release@vX.Y.Z
        └── pr-title-validation.yml # Conventional commit enforcement
```

## Key File: release.yml

The version tag to bump is on the `uses:` line:

```yaml
- name: Version App
  uses: enverus-ea/sre.actions.release@vX.Y.Z
```

## gh CLI Patterns

```bash
# Latest release
gh release list --repo enverus-ea/sre.actions.release --limit 1

# Compare tags
git -C sre.actions.release log --oneline vOLD..vNEW

# Create PR
gh pr create --repo enverus-ea/sre.test-application \
  --title "chore(deps): bump sre.actions.release to vX.Y.Z" \
  --body "..."

# Check workflow run
gh run list --repo enverus-ea/sre.test-application --workflow release.yml --limit 3

# Failed run logs
gh run view <run-id> --repo enverus-ea/sre.test-application --log-failed
```

## Version Format

Tags follow semver: `vMAJOR.MINOR.PATCH` (e.g., `v3.0.2`)

## Known Workaround

The `config: '{"branches": ["main"]}'` input is required because semantic-release v20.1.0 defaults `branches` to `["master"]`. Tracked in issue #80 on sre.actions.release.
