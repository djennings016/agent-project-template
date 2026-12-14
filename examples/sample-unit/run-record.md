# Run Record — example-unit-001 — run 1

- **Claim:** #1 (illustrative)
- **Runner / model family:** example-bot / GLM family (reproducer must differ)
- **Brief:** `examples/sample-unit/brief.agent.txt` (hash `8529e0907f0b726beb115a53d00dcfb2abc83fc4aa4b7a55dbfc0c4f6348a898`)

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
