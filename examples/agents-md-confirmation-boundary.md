# AGENTS.md rule: stop work from dying in "waiting for confirmation"

AI agents often stall not because the task is hard, but because nobody wrote
down where they may decide alone. Add this block to your `AGENTS.md` and
adapt the lists to your project:

```markdown
## Decision boundaries

Decide without asking:
- Reversible changes inside this repository (docs, tests, refactors with
  passing tests).
- Choosing between equivalent implementations; note the choice in the PR.

Ask first, and only for these:
- Spending money, signing contracts, or sending messages to specific people.
- Deleting data or history, or anything irreversible.
- Using secrets or connecting a new external service.

When blocked:
- State the blocker in one line, name which list above it falls under,
  and continue every other part of the task that does not depend on it.
- "Waiting for confirmation" without a named boundary is not a valid
  stopping state.

Done means:
- The change is committed, tests pass, and the result is read back from
  where it was published (not just from the local copy).
```

Why it works: the agent no longer has to guess whether silence means
"proceed" or "stop". The ask-first list is short and explicit, everything
else defaults to action, and a blocker must name its boundary instead of
parking the whole task.

Check your own file with the linter in this repository:

    python3 agents_md_checker.py path/to/AGENTS.md
