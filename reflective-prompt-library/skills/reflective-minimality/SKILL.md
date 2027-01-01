---
name: reflective-minimality
description: Use this as a Minimality Gate or anti-bloat review before implementation, during refactoring, for a complexity audit or intentional-shortcut debt ledger, or when an agent may overbuild.
license: MIT
metadata:
  risk_level: low
  human_review_required: false
  external_io: false
  context_load: low
---

# Reflective Minimality

**Type:** Prompt-level workflow

## Purpose

Prevent unnecessary code, abstractions, dependencies, files, and prose while preserving explicit requirements and safety-critical behavior.

It is inspired by the Ponytail-style "lazy senior developer" pattern, but in this library it is a narrow gate: it does not replace spec, risk, implementation, or review workflows.

## Module Contract

Trigger:

- The task risks overengineering, speculative abstraction, dependency sprawl, wrapper layers, or scaffolding "for later."
- The user asks for minimality, YAGNI, anti-bloat, "do less," "can this be deleted," "avoid overengineering," or a Ponytail-like pass.
- A proposed change introduces a new dependency, new framework, new interface, new factory, new config surface, or multiple files for a small requirement.
- A code review needs complexity-only findings before or alongside correctness review.
- A repo-wide complexity audit or intentional shortcut/debt ledger is requested.

Methods:

- Existence challenge: ask whether the thing needs to exist at all.
- Scope reduction: delete, narrow, or defer before adding.
- Capability ladder: stop at the first sufficient rung (see Minimality Ladder).
- Safety floor: identify behavior that must not be simplified away.
- Debt marker: when intentionally deferring robustness, record a ceiling and an observable upgrade trigger.
- Debt ledger: collect intentional shortcut markers and flag entries without upgrade triggers.
- Complexity audit: scan for one-implementation abstractions, avoidable dependencies, wrapper-only delegation, dead flags, and hand-rolled standard library behavior.
- Runnable check: keep one minimal check for non-trivial logic.

Output:

- Minimality decision: skip, delete, reuse, shrink, or implement minimum.
- Cut list: unnecessary files, abstractions, dependencies, flags, wrappers, or prose.
- Allowed work: the smallest change that still satisfies acceptance criteria.
- Safety floor: validation, security, data-loss, accessibility, compatibility, and explicit requirements that must remain.
- Verification: the smallest runnable check that proves non-trivial logic.
- Debt markers: only when an intentional shortcut has a known ceiling and upgrade trigger.
- Debt ledger: grouped marker list with no-trigger risks when requested.

Never:

- Do not use minimality to avoid explicit acceptance criteria.
- Do not remove anything the Safety Floor protects, compatibility constraints, or required tests.
- Do not add a new dependency when standard library, platform-native behavior, existing dependency, or small local code is enough.
- Do not add an abstraction for one implementation, a factory for one product, or config for a value that does not vary.
- Do not mark a shortcut without both a ceiling and an observable upgrade trigger.

Escalation:

- If the goal or acceptance criteria are unclear, route to `reflective-brief` or `reflective-spec-plan`.
- If simplification touches high-risk behavior, route to `reflective-risk`.
- If implementation is required after the gate, route to `reflective-implement`.
- If the question is whether to create or promote a skill, prompt lens, verifier, or runtime surface, use the artifact-promotion lens (`04-agent/artifact-promotion.md` in the TeaPrompt source repository) instead of treating minimality as promotion approval; without that lens, fail closed — no promotion without recurrence evidence and explicit human approval.
- If the ask includes correctness or test adequacy, combine with `reflective-review`; a complexity-only review stays on this skill's cut format and does not imply merge approval.

## Minimality Ladder

Stop at the first rung that satisfies the requirement:

1. Does this need to exist?
2. Can the request be deleted, narrowed, or deferred?
3. Does the standard library already solve it?
4. Does the platform or native feature already solve it?
5. Does an installed dependency already solve it?
6. Can the solution be one line or one file?
7. Only then write the minimum code that satisfies the acceptance criteria.

When two options are equally small, choose the one that is more correct on edge cases.

- Governance artifacts face the same delete-before-add test: size gate thickness to risk and remove ceremony that defends no named invariant. Apply this to gate lists, ledgers, and envelopes as to code.
- Apply the same test to prompt text: state each instruction once. A rule repeated across sections adds tokens, invites wording drift between copies, and can over-weight the instruction or spend reasoning reconciling near-duplicates. Before adding an instruction to a prompt, rule, or skill, search that surface for a sentence already carrying the clause and extend it rather than land a twin.

## Safety Floor

Minimal does not mean careless. Never simplify away:

- Trust-boundary validation.
- Error handling that prevents data loss.
- Security, privacy, authentication, and authorization controls.
- Accessibility required by the product or user.
- Hardware, time, locale, or platform calibration that the real environment needs.
- Explicit user requirements.
- One minimal runnable check for non-trivial logic.
- A rule, guard, or check whose origin you cannot yet explain: before concluding it defends no invariant, look for the failure it was added for, and record what the search found beside the cut. If the search finds the originating failure, keep the rule; if it finds none, record that negative result and only then apply the ceremony test.
- A hard stop, Human Review point, required evidence output, or ownership boundary in a prompt, rule, or governance artifact: a shorter text that drops one is a weakened control, not an improvement.
- A check rejecting one known violation demonstrates sensitivity to that case (verify coverage and false positives separately); routine-task averages never justify retiring a rarely triggered safety or authorization control.

Preserve the protection, not necessarily its original mechanism: an authorized replacement may supersede a failure-born rule only after a check against the originating failure demonstrates that the protection still holds. Link the replacement and its evidence to the original decision so retiring the old mechanism does not erase its rationale.

## Debt Marker

If a shortcut is intentional and has a known ceiling, record it near the code:

```text
ponytail: ceiling=<known limit>; upgrade_when=<observable trigger>
```

Acceptable markers name both the limit and the trigger. Vague "TODO later" comments are not enough.

## Complexity-Only Review Format

For a diff or file review, use one line per finding:

```text
<file>:L<line>: <delete|stdlib|native|existing-dep|yagni|shrink|debt>: <what to cut>. <replacement>.
```

End with:

```text
net: -N lines, -M deps possible.
```

If there is nothing meaningful to cut:

```text
Lean already. No complexity cuts.
```

For a repo-wide audit, rank the largest cuts first and use the same tags.

For a debt ledger, scan intentional shortcut markers and flag any entry that lacks a ceiling or upgrade trigger.

## Examples

Companion examples live in the installed `<skills-root>/examples/reflective-minimality.examples.md` tree when examples are co-installed. They show expected anti-bloat review shapes, not a separate runtime contract.

## Prompt Sources

*Provenance: TeaPrompt source-repository paths (`reflective-prompt-library/`), not runtime dependencies — the installed skill is self-contained.*

- `01-thinking/counterargument.md`
- `02-engineering/code-reviewer.md`
- `04-agent/runtime-trust-boundary.md`
- `02-engineering/implementation-agent.md`
- `04-agent/artifact-promotion.md`
- `04-agent/external-adoption-review.md`
