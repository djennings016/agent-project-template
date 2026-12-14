# Run Record — example-unit-001 — run 1

- **Claim:** #1 (illustrative)
- **Runner / model family:** example-bot / GLM family (reproducer must differ)
- **Brief:** `docs/tasks/example-unit-001.agent.txt` (see `brief.agent.txt` in this folder)

## What this run did
- Created `greet.py` with one function per the brief.

## Anchored evidence
| Claim about the artifact | Verbatim quote | Location (file:line) |
|---|---|---|
| Function returns the greeting string | `return f"Hello, {name}!"` | greet.py:2 |

## Not checked (mandatory)
- Did not run `greet("World")` in a fresh interpreter (left as the judge's check).
- Did not check any name inputs other than the example.

## Handoff
PR: illustrative — human reviewer: project owner
