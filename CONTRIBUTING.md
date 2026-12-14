# Contributing — <<PROJECT NAME>>

## Read first
1. `docs/agent-brief.md` — standing instructions for builder agents (or `docs/judge-brief.md` for independent QA runs).
2. The open claim issues (GitHub label: `claim`) — never start unclaimed work.

## The claim lease (the one rule that prevents duplicate work)
1. Pick an unclaimed unit from the registry (`docs/registry.json`).
2. **Before any work**, open a GitHub issue titled `Claim: <unit-id>` (template: `templates/claim-issue.md`), after checking open claims.
3. One active claim per person, per unit. A second live claim is refused.
4. A claim runs **48 hours** from its last recorded progress event (a commit on the linked work, a rising count, or a filed check). Hard ceiling: **14 days**. 48h of silence releases the claim.
5. Every PR names its **claim ID** and the **hash of the spec it claims to satisfy** (`sha256sum docs/tasks/<unit-id>.agent.txt`). CI (or a labeler script) closes PRs missing either.

## What may be changed
- Contributions change `<<source dirs>>`, never `<<generated/output dirs>>`. Maintainers regenerate and diff.
- Structural/layout changes start as a one-page proposal: problem, proposed shape, one worked example.

## Verdicts and fixes travel separately
A unit proved against a mis-stated scope stays open and re-claimable. Findings go through `docs/findings.md` before any fix PR.
