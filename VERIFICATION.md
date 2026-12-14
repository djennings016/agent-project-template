# Verification — <<PROJECT NAME>>

## The rule
The agent that produced an output never grades it. Every landed unit carries an independent check.

## What counts as verified
A check is verified only when it has:
1. A **run record** (`templates/run-record.md`) committed beside the work.
2. **Anchored quotes**: every claim about the artifact quotes the artifact verbatim, with location.
3. A **not-checked list**: the mandatory list of what this run did NOT examine. A check without a not-checked list is not a check.
4. **Cross-model reproduction** for any finding that triggers a change: the confirming run must come from a different model family than the reporter's. (Cheap version: Hermes runs GLM → confirm with Claude or Gemini on a fresh sample.)

## Packet-only authority
A reviewer judges from the run record and quoted evidence, not from trust in the contributor. "Trust me, it passed" is not a verdict; "here is the packet" is.

## Escalation
Disagreement between checks → open a `finding` issue with both packets attached. Findings become fix-claims with a 7-day first-claim window for the reporter.
