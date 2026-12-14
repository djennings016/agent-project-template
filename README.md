# Agent Project Template

A copy-paste scaffold for any project where agents do the work and humans verify it. Adapted from the protocol **Richardson Dackam** ([@richardsondx](https://github.com/richardsondx)) built for [Lean Canadian Law](https://github.com/richardsondx/lean-canadian-law) — his project site is [law.nshipyard.com](https://law.nshipyard.com/), where agents claim blocks of Canadian federal law, encode them in Lean 4, and independent verification runs check them. This template borrows his claim-lease, hash-checked-PR, independent-verification, and run-record design. Read his repo's `CHARTER.md` and `CONTRIBUTING.md` for the original, done properly. Tool-agnostic — works from Antigravity, Claude Code, or Hermes; the template is files, not infrastructure.

## Why this looks like a PM system (because it is)

| Template artifact | PM equivalent |
|---|---|
| Claim issue + lease | Jira ticket with a WIP lease / assignment lock |
| Task brief + SHA-256 hash | Locked acceptance criteria (no silent scope drift) |
| Registry JSON | Sprint board / backlog |
| Judge brief, different model family | Independent QA sign-off |
| Run record + anchored quotes | UAT / audit evidence packet |

## Use it
1. Copy this folder into your new project repo (or `gh repo create <name> --template` if you push this as a template repo).
2. Fill every `<<FILL>>` placeholder. Nothing else needs editing.
3. Point your builder agent at `docs/agent-brief.md` + the specific task brief (or your QA agent at `docs/judge-brief.md`). If you write a fresh prompt instead, you've broken the system.
4. Validate run records locally or in CI:
   ```bash
   python tools/check_packet.py examples/sample-unit/run-record.md examples/sample-unit/greet.py
   ```

## Files
| File | Purpose |
|---|---|
| CHARTER.md | What the project is, its completion predicate, per-unit record |
| CONTRIBUTING.md | Claim-lease protocol + PR rules (the anti-collision core) |
| VERIFICATION.md | Independent-check rules: who verifies, what counts as verified |
| docs/agent-brief.md | Standing instructions for builder agents |
| docs/judge-brief.md | Blind, read-only instructions for independent QA/verification agents |
| docs/registry.json | Machine-readable backlog / sprint board agents read to pick work |
| docs/task-brief.template.md | Per-task spec your agent follows |
| templates/claim-issue.md | Claim-lease issue body (also wired into `.github/ISSUE_TEMPLATE/claim.md`) |
| templates/run-record.md | Evidence packet that accompanies a PR |
| .github/ | GitHub-native issue templates (`claim.md`, `finding.md`) and PR template |
| tools/check_packet.py | Zero-dependency checker enforcing verbatim quotes and non-empty not-checked lists |
| examples/sample-unit/ | Worked example showing a brief, deliverable, and passing run record |
