# Mission Control Dev Notes

## Immediate next backend upgrades

1. Add Alembic migrations instead of startup `create_all`.
2. Add auth for operator actions.
3. Add CommandQueue as generalized command model.
4. Have `mc-agent` claim commands transactionally.
5. Add real filesystem dry-run output.
6. Add git-backed identity editor.
7. Add Server-Sent Events for live feed instead of polling.

## Suggested local directories

```text
~/Splibit/mission-control/
~/Splibit/skills/
~/Splibit/identity/
~/Obsidian.Vaults/Kilroy/Angels/
```
