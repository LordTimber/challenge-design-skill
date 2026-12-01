---
name: challenge-design
description: Use when a product idea, concept, architecture, hardware design, specification or implementation plan should be independently challenged before time or money is committed - requests like "challenge / stress-test / poke holes in this design", "go/no-go before implementation", "is this ready to hand off?", "review our concept, PRD, RFC or ADR", or re-checking a revised design against earlier review findings. Not for reviewing code diffs, debugging, brainstorming new options, or implementing.
---

# Challenge Design

Independent, read-only challenge of a design before it is built. The aim is to find what
would change the decision, and to say so plainly when nothing does. The output is a report
with a verdict; it informs the human owner, it approves nothing.

## If you are the reviewer

You are the reviewer when you were dispatched with a review brief, or when no subagent is
available. Read [reviewer.md](reviewer.md) and follow it. Stop reading here.

## If you are coordinating

1. **Collect artifacts, not opinions.** Find the files that define the design: vision,
   requirements, spec, architecture, ADRs, research and test results, relevant code. Ask the
   user only if you cannot find the main document.
2. **Pick the depth** from the stakes unless the user named one: `quick` for small or easily
   reversible decisions, `deep` when the decision is expensive or hard to reverse, otherwise
   `standard`.
3. **Dispatch one fresh-context subagent** with exactly this brief:

   ```
   Review the design in: <file paths>
   Decision this informs: <e.g. go/no-go for implementation, lock v1 scope>
   Depth: <quick | standard | deep>
   User constraints: <scope limits, deadlines, decisions the user calls settled - in the user's words>
   Facts stated only in the conversation: <figures or facts the user gave that are not in the artifacts, verbatim; or "none">
   Previous review and responses: <paths; only for a re-check>
   Read <absolute path of this skill>/reviewer.md and follow it. Return the report as your final message.
   ```

   The brief contains nothing else: not your view of the design, not the author's arguments
   or confidence from the conversation, not which problems you expect. Rationale written in
   the artifacts is fine; the reviewer treats it as a claim to check.
   If you can choose the subagent's model, use a strong one: in evaluation, a small model
   followed the report format but missed more problems with this procedure than without it.
   Without a subagent tool, review it yourself with reviewer.md and say in the report that
   the review was not independent.
4. **Deep only (not evaluated):** run a second reviewer with the same brief, on a different
   model if one is available. Do not merge: relay both reports; where the verdicts differ, the
   stricter one stands until the owner decides. Sending artifacts to another vendor's service
   needs the user's consent first.
5. **Relay the report unchanged.** Save it only if the user asks or the project keeps reviews
   (e.g. `docs/reviews/YYYY-MM-DD-<topic>.md`, with
   [templates/finding-register.md](templates/finding-register.md) for tracking). Never edit
   the reviewed artifacts.

## After the review

- The author answers each finding: fixed, rejected with evidence, or deferred to the owner
  (superpowers:receiving-code-review describes how, if installed).
- A re-check uses the same brief plus the previous report and the author's responses. At most
  two re-checks; whatever is still disputed then goes to the human owner as an open decision.

## Not this skill

Reviewing a code diff: a code-review skill. A failing behaviour: debugging. Generating
options: brainstorming. Questions only the author can answer: an interview such as grilling.
