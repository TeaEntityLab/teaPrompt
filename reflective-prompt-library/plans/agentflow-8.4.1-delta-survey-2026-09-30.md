# Agentflow 8.4.1 — Delta Survey — 2026-09-30

> **Status: decided — nine upstream candidates not adopted; one local recipe correction adopted (AF841-M1); no skill, routing, permission, dependency, or runtime change.** The delta starts at the 8.3.3 baseline `738d0b3f4aa1df870835813d9dcc015136628434`, recorded in the [2026-09-28 factory rethink panel](software-factory-rethink-panel-record-2026-09-28.md), downstream of the [8.3.2](agentflow-8.3.2-delta-survey-2026-09-22.md), [8.3.0](agentflow-8.3-delta-survey-2026-09-21.md), [8.2.0](agentflow-8.2-delta-survey-2026-09-13.md), and [2026-09-05](agentflow-survey-2026-09-05.md) surveys. The user authorized worthwhile doc/skill updates, not automatic promotion. The span carries 8.3.4, 8.4.0, and 8.4.1; the requested 8.4.1 patch itself is documentation/metadata-only. Existing guards cover the doc repair; no new paragraph-pin test is added.

> **Latest comparison:** [Agentflow 10.0.4](#agentflow-1004-delta--2027-01-01) follows [9.1.12](#agentflow-9112-delta--2026-11-17) and adds one optional [Git publication example](../02-engineering/test-designer.md#who-would-receive-the-deleted-note). The [November 4 observations](#agentflow-916-delta--2026-11-04), [October v9 refresh](#agentflow-9-refresh--2026-10-25) and v8 findings remain dated evidence, not current-host certifications. Firstmate remains separate, last checked here on 2026-10-22.

## Research Question and Scope

User instruction: "Fix advisor notes; Survey agfnow/agentflow v8.4.1; Survey https://github.com/google-research/rrsi; and if worth it then update docs or skills" (checked 2026-09-30). Which changes since the recorded 8.3.3 pin alter the methodology, which are host implementation or relocated prose, and does any concept expose a **verified local gap**? The conditional update direction permits a narrow worthwhile repair; it does not supply evidence that an upstream candidate's named promotion trigger fired.
Scope: resolve the immutable 8.4.1 identity from tags/commits/file
version/changelog (never assume current main — main is already 8.4.2);
inventory the **full 8.3.3→8.4.1 delta**, not only the newest patch; scope
8.4.2 as later identity/date context only; inspect notebook
ownership/permissions, closeout, worker/reviewer authority, and model/default
changes where actually present; separate prose, enforcing code, host
verification, and author preference. Failure: substituting current main for
8.4.1, reporting author benchmark numbers as replicated, or treating source/CI
presence as efficacy.

## Direct Recommendation (as of 2026-09-30)

- **Study — the goal-vs-method split and the review-only bounded checker.**
  The 8.3.4 host-obligation rewrite tells the host to infer outcome/user/
  success/limits, **distinguish those from a proposed method**, and stop an
  unsafe or infeasible method; the requirements advisor records any material
  goal–method gap with consequence plus an evidence-backed alternative **for
  the host to discuss, never silently promoted into a requirement**. The
  review-only closeout path is the same honesty instinct in enforcing code: a
  deliberately bounded intent matcher (unknown prose cannot authorize the
  exception), a captured Git baseline, a SHA-256 report binding, and a ban on
  replacing an existing file with review evidence. Both are clean external
  corroborations of TeaPrompt's evidence-tier and trust-boundary discipline —
  executed in host code; no qualifying local skill-contract gap was established.
- **Reproduce — bounded (settings boundary + CLI containment).** Two sandboxed
  native probes at the requested pin (below): template defaults
  (`notebook-ownership: off`, `threeways: better`), validate exit 0, bogus
  ownership rejected, `threeways: off` fails validation, `agf review` usage/
  outside-project refusal. Review-decision semantics themselves were not
  exercised (needs a full notebook fixture; upstream's own
  `review-only.test.js` covers that in-source and formal suites are parent's
  gate, skipped here). Every other behavior is source-tier at the pin.
- **Adopt — no upstream mechanism; repair one local recipe sentence.** Nine upstream candidates remain unadopted: three methodology corroborations, four host-runtime references, and two vendor-policy dispositions. AF841-M1 corrects the recipe's attribution of oracle sealing to the contract generator; the host owns enforcement. This is a documentation repair under the user's conditional direction, not adoption of Agentflow runtime behavior.
- **For citers:** 8.4.1 is now a **real git tag** (`v8.4.1` →
  `ab80a4db168742042afec790c5b446c745499ab4`), unlike all prior surveyed
  "versions," which were file labels with empty tag lists. Config schema stays
  **8**. License unchanged (Apache-2.0). The 8.4.1 release changes no user
  settings (changelog says so; the model-name edit touches README templates
  only). Speed/Windows claims for the new changes are explicitly **unproven**
  by the author's own changelog — not replicated here.

## Version and Source Identity

Checked 2026-09-30 (all identities from `git ls-remote` + local tag fetch):

| Identity | Observation | Tracking point |
| --- | --- | --- |
| Baseline (8.3.3) | `738d0b3f4aa1df870835813d9dcc015136628434`, 2026-09-22 ("release: agentflow @ a874dc0") | Bound by the 2026-09-28 panel record |
| 8.3.4 | `df6e7cac7e74e204ff07c0eb3d14a374ceac7dfd`, 2026-09-29 ("release: agentflow @ 14d636f") | Intermediate; read via diff |
| 8.4.0 | `d7310d7455159ff5c7593fbf931bc451c4000b3a`, 2026-09-30 14:10 +0800 ("release: agentflow @ a9b89e1") | Intermediate; read via diff |
| **Requested 8.4.1** | **`ab80a4db168742042afec790c5b446c745499ab4`**, 2026-09-30 15:49 +0800 ("release: agentflow @ 4e122a4"); `v8.4.1` tag → this commit; `plugin.json`/`README`/`SKILL.md` all read `8.4.1` | **Recheck `main`/tags before any later reliance** |
| Later 8.4.2 (context only) | `a20951b051822a38ba9b7bbe97c6152f28a0fe6f`, 2026-09-30 15:59 +0800; model-tier value changes + one `writing.md` line | **Not** the requested version; no behavior claimed from it |
| Upstream `main` | `a20951b` (i.e. 8.4.2) — ahead of the requested pin | Never substitute for 8.4.1 |
| Config schema | **8 — unchanged** across the whole span | Separate from the release version |
| License | Apache-2.0, unchanged (`LICENSE` diff empty) | Concepts restated in original prose |
| Delta size 8.3.3→8.4.1 | 62 files, +1643/−364; 8.4.0→8.4.1 alone is 5 files, +16/−8 (docs only) | Bulk is host scripts + tests |

Primary sources (immutable at the pins; checked 2026-09-30): [v8.4.1 tag](https://github.com/agfnow/agentflow/tree/v8.4.1),
[8.4.1 commit](https://github.com/agfnow/agentflow/commit/ab80a4db168742042afec790c5b446c745499ab4),
[`docs/CHANGELOG.md` @ 8.4.1](https://github.com/agfnow/agentflow/blob/ab80a4db168742042afec790c5b446c745499ab4/docs/CHANGELOG.md),
[`SKILL.md` @ 8.4.1](https://github.com/agfnow/agentflow/blob/ab80a4db168742042afec790c5b446c745499ab4/skills/agentflow/SKILL.md) (checked 2026-09-30),
plus per-release diffs read locally (`738d0b3..df6e7ca`, `df6e7ca..d7310d7`, `d7310d7..ab80a4d`, and `ab80a4d..a20951b` for 8.4.2 scope only).

## State Ledger and Changed Mechanisms

Entries are source-tier at the pin except the two sandboxed probes below.
"Author-claimed" = changelog/prose behavior text; "enforcing" = shipped code
that refuses/throws on violation.

### 8.3.3 → 8.3.4 (host hardening + obligation rewrite + review-only path)

| Change | Evidence at the pin | Status / limit | Disposition |
| --- | --- | --- | --- |
| I-062 host-obligation rewrite: infer outcome/user/success/limits, distinguish from method, challenge mistaken/unsafe/ineffective/complex methods, stop unsafe-or-infeasible, ask only on remaining material owner choice; no silent goal change | `SKILL.md` Scope-and-evidence diff | Verified source delta; prompt text | AF841-1, no change (held) |
| Scope-discipline rewrite: "authorized outcome and constraints"; host recommendation alone authorizes nothing; implementation wish may authorize file choice without naming files; material-choice hatch | `SKILL.md` diff | Verified source delta; prompt text | AF841-2, no change (held) |
| Acceptance advisor: `Outcome: BLOCKING` when a conforming implementation still cannot achieve the accepted goal in an ordinary user journey | `references/advisors/acceptance.md` diff | Verified source delta; prompt text | AF841-3, no change |
| Requirements advisor: record material goal–method gap + consequence + evidence-backed alternative; never silently promote it | `references/advisors/requirements.md` diff | Verified source delta; prompt text | Folds into AF841-1 |
| `agf review` read-only precheck (`--notebook`, `--host`, inside-project containment, usage errors) | `agf.js` `review_main` (absent at 8.3.3: `grep -c review_main` = 0; present at 8.3.4: 3; positive control holds) | Verified source delta + sandboxed run | AF841-5, record-only (host) |
| Review-only completion: `purpose: review-only` + `report_sha256`, truthful BLOCKING/UNRESOLVED closeout, bounded `review_only_intent` matcher, Git-baseline + no-replace guards, plain-stamp equivalence, host-attributed dispatch-record fallback | `closeout.md`, `round-linter.js`, `review-only.test.js` (+160), `review-only-journey.js` | Verified source delta; enforcing code read, semantics not executed here | AF841-4, record-only (host) |
| `pipeline-roles.threeways` tier role (default `better`, rejects `off`, no silent downgrade) | `ag.md`, `delegation.md`, `ag-settings.js` (18 `threeways` hits at 8.3.4 vs `notebook-ownership` count 0 — absence with positive control) | Verified source delta; vendor-tier half + no-downgrade half | AF841-7, rejected class |
| Windows portability (#15), hook idempotence (#14), historical RUN/WIP timestamps (#19), `inline-reply: off` delivery-receipt sentence | CHANGELOG 8.3.4; `SKILL.md`; `notebook-owner.js` 8.3-alias guard | Verified source delta; host mechanics | AF841-9, record-only (host) |

### 8.3.4 → 8.4.0 (optional notebook ownership)

| Change | Evidence at the pin | Status / limit | Disposition |
| --- | --- | --- | --- |
| `notebook-ownership: on\|off`, optional, defaults `off` incl. when absent; off skips owner checks/metadata but retains locks, safe paths, current-Ask checks, snapshots, routing; policy-change-during-op aborts; rename publication refused on settings drift | `SKILL.md`, `streams.md`, `looper.md`, `AG_GUIDE.md` + `.zh-tw`, `scripts/README.md`, `ag-settings.js`, `notebook-owner.js`; new `ownership-controls.test.js` (+171) + journey | Verified source delta; defaults + rejection paths sandboxed; full semantics not executed | AF841-6, record-only (host) |

### 8.4.0 → 8.4.1 (documentation only)

| Change | Evidence at the pin | Status / limit | Disposition |
| --- | --- | --- | --- |
| Codex coordinator recommendation `gpt-5.6-sol/low` → `gpt-6.1-sol/medium` (README EN + zh-tw, model name + effort + link; grammar fix "we recommends" → "we recommend"); release reminder to compare rendered READMEs; version labels | 5-file diff; CHANGELOG "This does not change user settings" | Verified source delta; prose only | AF841-8, rejected (vendor policy) |

### 8.4.2 (later identity/date context — not requested-version behavior)

8.4.2 (`a20951b`, 15:59 +0800, ~10 min after 8.4.1) retunes worker-tier
template values (`gpt-6.1-sol/high`, `gpt-6.1-sol/low`, `gpt-6-luna/high`),
touches one `writing.md` line, and bumps labels. Scoped here to identity/date
only; no 8.4.2 behavior is claimed or dispositioned.

## Candidate Adoption Ledger

The user permitted worthwhile doc/skill updates. Each upstream row still needs a verified local gap or its named reopening evidence; none was established here. IDs are AF841-* (no collision with AF/EP/AF82/AF83/AF832/SFR); AF841-M1 is the separate local documentation repair.

| ID | Candidate | Status | Evidence / local gap | Reopen trigger / falsifier |
| --- | --- | --- | --- | --- |
| AF841-1 | I-062 rewrite: infer outcome/user/success/limits; method-vs-goal split; stop unsafe/infeasible | No change | Held: `01-thinking/counterargument` (attack plan, lower-cost alternative, minimum viable) + `reflective-risk` stop rules; independent arrival is corroboration | A local case where installed text authorizes acting on a method that cannot achieve the stated goal |
| AF841-2 | Scope rewrite: authorized outcome/constraints; host recommendation authorizes nothing; wish may choose files | No change | Held: AF-2 (finding ≠ authorization), AF82-9 (question ≠ authorization), implement scope; the "wish may choose files" narrowing is consistent, not a gap | A local scope-widening via a host recommendation treated as authorization |
| AF841-3 | Acceptance `Outcome: BLOCKING` on goal-mismatch in an ordinary journey | No change | Methodology-shaped but prompt text; acceptance authority lives in `governed-delivery` gates; no local literal-implementation case | A local case where a conforming-but-goal-missing delivery passed a gate |
| AF841-4 | Review-only truthful closeout (bounded intent, baseline, SHA-256, no-replace) | Record-only (host) | Host closeout machinery; corroborates evidence-integrity + honesty-about-limits; TeaPrompt runs no review-record store | A user directs review-record scaffolding for a stateful agent (gated) |
| AF841-5 | `agf review` read-only precheck | Record-only (host) | Host CLI; containment + usage sandboxed below | Runtime remains a Standing Non-Goal |
| AF841-6 | `notebook-ownership: on\|off` default off + policy-drift guards | Record-only (host) | Runtime concurrency/lease option; lease parallels stay in `agent-governance-scaffold`; novelty alone per parent fires nothing | A user directs shared-notebook lease scaffolding (→ pack lease semantics, gated) |
| AF841-7 | `threeways` tier role; no silent downgrade on unavailable tier | Rejected (tier class) / held (no-downgrade half) | Tier values are vendor policy (AF82-7/AF83-7 stand); no-downgrade held by dispatch R4 + silent-downgrade semantics | Only the original named triggers reopen the tier rows |
| AF841-8 | Coordinator recommendation `gpt-6.1-sol/medium`; template tier values | Rejected | Vendor/operator policy; 8.4.1 changes no user settings by its own changelog | Only a named model-policy trigger reopens |
| AF841-9 | Windows portability, hook idempotence, timestamp tolerance, delivery-receipt sentence | Record-only (host) | Host mechanics; receipt sentence restates EP-1-adjacent packet-as-record substance | A local irreversible-cleanup or dropped-evidence case, not an upstream fix |
| AF841-M1 | **Local follow-through, not upstream adoption:** Factory recipe #2 attributed oracle sealing to governed-delivery, contradicting the pack's Methods/Never/Host Preconditions and recipe #4 | Adopted in place 2026-09-30 — docs-only | [Recipe](../04-agent/workflow-recipes.md#factory-composition-rules) now declares the oracle split, owner, host seal and change protocol; the host enforces the seal. No skill/pack/runtime change; SFR gates and R8 hold preserved | Reopen if a consumer attributes actual sealing to TeaPrompt again, or a future host integration changes the declared preconditions; repair that owning surface, not the core routing set |

Recurrence is `unknown`; three upstream releases are not local recurrence.
Prior AF/EP/AF82/AF83/SFR rows, pins, dates, and adopted sentences are
unchanged; ECT-2/4 (noise vs improvement; repeated selection vs untouched
final data) stand as parent-reported context, not re-litigated here.

## Evidence Actually Checked

- `git ls-remote` HEAD/main/tags (2026-09-30): HEAD = main = `a20951b`
  (8.4.2); `v8.4.1` → `ab80a4d`; `v8.4.0` → `d7310d7`; `v8.3.4` → `df6e7ca`.
  Local tag fetch confirmed all four pins with dates/messages.
- Per-release diffs read: full `738d0b3..ab80a4d` stat (62 files,
  +1643/−364); prose diffs (`SKILL.md`, `closeout.md`, `ag.md`,
  `delegation.md`, `streams.md`, `looper.md`, advisors, guides, READMEs);
  code diffs (`ag-settings.js`, `agf.js` `review_main`, `notebook-owner.js`,
  `round-linter.js` review-only path); `LICENSE` diff empty; schema
  `const schema_version = 8` at the pin; absence-with-control
  (`notebook-ownership` 0 hits at 8.3.4 settings vs present at 8.4.1;
  `review_main` 0 at 8.3.3 vs 3 at 8.3.4).
- Installed-surface mapping: `01-thinking/counterargument.md` acceptance
  criteria (lower-cost alternative, minimum viable) re-read; prior ledger
  rows cited, not re-derived.
- Not done: formal suites/lint/builds (parent's gate); review-decision
  end-to-end semantics; live hosts/providers; private source builds
  (`14d636f`, `a9b89e1`, `4e122a4` uninspected); 8.4.2 behavior.

### Local Documentation Repair and Consumer Map

The parent observed the incorrect sealing attribution before editing and changed only Factory Composition Rule #2. The [delivery contract](../skills/governed-delivery/SKILL.md#host-preconditions) already assigns sealing to the host. The repair preserves the existing unversioned-spec/unlocked-manifest stop and executor immutability requirement; no new guarantee is introduced.

| Consumer class | Coverage / boundary |
| --- | --- |
| Direct recipe reader | Corrected in place; run-note consumer smoke uses the actual recipe and delivery contract |
| Core skills, domain packs, installed entry points | Intentionally unchanged; their existing host-enforcement boundary is already correct |
| Generated discovery index | Rebuilt after integration; includes the edited recipe |
| Fixtures, persisted adoption rows, exact-string guards | Prior AF/SFR/RS-4/FM3/JL-9/XM-3 dispositions unchanged; existing affected checks run in the final repository gate |
| Documentation / decision trail | AF841-M1, this record, case ledger and Decision Index track the local repair separately from upstream candidates |

One stateless completion consumed the actual edited recipe and delivery contract; both saved inputs were checked against current repository bytes. Three synthetic run notes were classified correctly: declared seal fields without host observations → sealing unknown; an observed write-denial receipt with answers readable → sealing met but read isolation unmet; executor self-report alone → both unknown. All remained `artifact-complete` because the other host preconditions lacked evidence. **3/3 boundary cases passed**, saved in `local://af841-recipe-consumer-smoke.json`. This is sampled recipe consumption, not measured improvement, general adherence or host enforcement. Final repository commands/results are reported after integration.

## Native Smoke (observed at the requested pin)

Isolated scratch `/private/tmp/af841-smoke` (archived `ab80a4d` scripts
only; disposable). Both probes ran `env -i PATH=/usr/bin:/bin:/opt/homebrew/bin
HOME=<scratch> TMPDIR=<scratch>` under `sandbox-exec` (network denied,
`/Users` reads denied, writes confined to scratch). Node v25.1.0.

Probe 1 — settings boundary (`ag-settings.js` at 8.4.1):

```text
template notebook-ownership = "off"
template threeways tier = "better"
init done; ag.json present = true
valid ag.json for codex
validate template exit = 0
notebook-ownership: off → on
set ownership on exit = 0
bogus ownership rejected: "settings change rejected: configuration.switches.notebook-ownership must be one of on, off"
notebook-ownership: on → off
threeways-off errors = ["configuration.pipeline-roles.threeways: off is not supported"]
EXIT=0
```

Probe 2 — `agf review` containment (`agf.js` at 8.4.1, same sandbox):

```text
help exit = 1 | review listed = true        # --help renders usage incl. review line (exit 1 = usage-render convention)
review exit = 1 | msg = "review precheck failed: completed round has no Ask identifier for its review decision"
outside-notebook exit = 1 | msg = "review precheck failed: notebook must be a regular file inside the project"
unknown-subcommand exit = 1 | names it = true
EXIT=0
```

What this establishes: template defaults and validate-accept at the pin (positive controls), unsupported ownership and threeways values rejected by their validators, and the review entry refusing an outside-project path, an unknown subcommand, and an unready notebook. The ownership option arrived in 8.4.0; threeways arrived in 8.3.4. This does **not** establish review-decision correctness, ownership concurrency, Windows behavior, or efficacy. No hooks were installed or workers launched. Executed source wrote only inside scratch, which was removed after recording.

## Evidence vs Inference

- **Observed:** tag/commit identities and dates; per-release diff text and
  line counts; schema 8; Apache-2.0; both smoke transcripts above with exits.
- **Author-claimed / unexercised:** ownership mixing and full concurrency behavior, review-only truthfulness, hook idempotence, native Windows verification, and the "most stable coordinator" model recommendation. The changelog marks startup-speed gain and native Windows execution of the new changes **unproven**; no improvement was measured here.
- **[INFERENCE]:** that the span is "host-dominated with held methodology
  prose" — from changed-file families and the mapped local coverage, not from
  executing each path.
- **Unknown / not done:** recurrence; private source revs; full-suite status
  (two pre-existing skill-size/wording assertions remain unresolved per the
  changelog); live providers/hosts; 8.4.2 behavior.

## Falsifiability

- Wrong if any pin identity, date, schema-8, tag-exists, or "8.4.1 is
  docs-only" fact is misread — all are quoted from tags/commits/diffs at the
  pins above.
- Wrong if any AF841 row's "held" claim fails: the counterargument acceptance
  criteria, AF-2/AF82-9 scope sentences, or dispatch R4 no-downgrade text does
  not say what is cited — each is named to the file.
- Wrong if a recorded "host" row enforces a methodology duty TeaPrompt
  surfaces lack and a local case needs — that case, not this survey, reopens
  the row.
- AF841-M1 reopens if the recipe again attributes actual sealing to a TeaPrompt contract generator, or the contract's host-enforcement precondition changes. A successful generated artifact alone does not falsify the need for host evidence.

## Residual Risks

- Upstream default-off ownership normalizes mixed-session notebooks; if a
  future TeaPrompt surface ever leans on Agentflow notebooks, the lease
  assumption must be re-pinned — currently no such surface exists.
- The `threeways` role and model-template values will keep churning with
  vendor releases (8.4.2 already did); pin, don't track.
- A reported unavailable check is not a negative result: unrun semantics
  (review-decision, concurrency, Windows) stay unknown, not passing.

## Completion Ledger

| Item | Status | Evidence |
| --- | --- | --- |
| Immutable 8.4.1 pin resolved from tags/commits/files/changelog, main-ahead noted | done | Version and Source Identity |
| Full 8.3.3→8.4.1 delta inventoried per release; 8.4.2 scoped to context | done | State Ledger and Changed Mechanisms |
| Nine upstream candidates and one bounded local documentation repair decided | done | Candidate Adoption Ledger; AF841-M1 |
| Conditional doc/skill direction preserved without automatic mechanism promotion | done | Scope and local consumer map; no skill/runtime change |
| Sandboxed native smoke with positive + adversarial controls | done | Native Smoke |
| Owned upstream-probe scratch removed; no installation, worker launch or commit/push | done | Native Smoke; repository edits limited to the local documentation repair and survey/decision records |

## Latest-version refresh — 2026-10-22

Scope: latest default-branch and release/tag identities for `agfnow/agentflow` and the separate project `kunchenguid/firstmate` (Firstmate is its own survey object, not an Agentflow component). Two baselines are distinguished: this durable record's 8.4.1 pin, and a chat/session-only 2026-10-05 survey pinning Agentflow v8.4.14 and Firstmate `f470a01` without a repo record. Source/ref inspection only; no builds, tests, smokes, installs, commits, or adoption changes. All prior AF/AF82/AF83/AF841/SFR dispositions and AF841-M1 stand.

### Agentflow: prior baselines and latest identities

| Identity | Observation |
| --- | --- |
| Durable-record baseline | `v8.4.1` → `ab80a4db168742042afec790c5b446c745499ab4` (2026-09-30), config schema 8, Apache-2.0 |
| Chat-history baseline (session-only, 2026-10-05) | `v8.4.14` → `d0a6dd0a00d2d0914c900a0a5851764b32b50fb1` (2026-10-05); covered the 8.4.1→8.4.14 span (notebook archiving, inline-request recovery, message controls) with isolated CLI probes; no repo file changed |
| Latest checked `main` | `80fcd7f81e21b2c1cbcaeda53a40a0ede8fcab1d` (2026-10-09, "release: agentflow @ de0a13c") via `git ls-remote` |
| Latest release/tag | `v8.4.15` → tag object `a4642eb32b61cf3ef3ffa736180028a9442d9822` → commit `80fcd7f` (published 2026-10-09); `main` == `v8.4.15`, no ahead commits |
| Version split | Release 8.4.15; config schema still 8 (`schema_version = 8` at the latest pin); `plugin.json`/`SKILL.md` read 8.4.15; license Apache-2.0 |
| Delta since 8.4.14 | 25 files; branch/tag/release refs all queried 2026-10-22, no newer public release found |

### Agentflow: 8.4.14→8.4.15 change families (actual diffs read, not only notes)

1. **Claude prompt-capture downgrade to manual (#27).** `UserPromptSubmit` cannot reliably identify generated messages, so setup now removes owned Claude prompt hooks, `stop-hook.js` silently ignores stale Claude prompt calls (early `return 0`), Stop enforcement stays, and Codex automatic capture is unchanged. Startup reports `session_id` plus manual-capture instructions for Claude. The SKILL.md every-message rule now scopes automatic capture to Codex. This narrows a former automatic host mechanism to a manual owner step on one host; it does not change TeaPrompt methodology coverage.
2. **Init refuses damaged established notebooks (#28).** `init_main` validates an existing notebook (STATUS region, status block, open final Ask) before host detection or setup writes, and refuses reconstruction with restore/repair guidance. Additive fail-closed guard; host mechanics.
3. **Notebook-compact keeps the latest completed round even under force.** The archive loop now stops before the latest round with reply text (`findLastIndex`), so forced compaction retains one completed round beside the current Ask. The prior finding stands: `--include-answered true` still accepts only the literal `true` and still performs no mechanical check that the request was handled (latest `notebook-compact.js:88-181`); the added message text only advises verifying answers first.
4. **zh-TW setup fallback parity (#29)** plus version labels, changelog, and 8.4.7-template `away-gates` default flip in `ag-settings.js` (`off` → `on` in the host template; the persisted/absent default documented at 8.4.5 stays `off` unless explicitly set — template value vs documented default, not a behavior re-verification).

Sources in the following paragraph were checked 2026-10-22.
Effect on prior findings: the 8.4.14 chat baseline's core limits are confirmed at 8.4.15 — the answered-round override still bypasses retention without proving completeness, hash verification still protects bytes not intent, and the author still makes no full-suite-green claim (8.4.15 notes: "Three broader fixtures reproduce on the pre-change source"). No new methodology candidate; no gate fired. Inspected immutable links: [v8.4.15 tag](https://github.com/agfnow/agentflow/tree/v8.4.15), [8.4.15 commit](https://github.com/agfnow/agentflow/commit/80fcd7f81e21b2c1cbcaeda53a40a0ede8fcab1d), [CHANGELOG @ 8.4.15](https://github.com/agfnow/agentflow/blob/80fcd7f81e21b2c1cbcaeda53a40a0ede8fcab1d/CHANGELOG.md), [v8.4.15 release](https://github.com/agfnow/agentflow/releases/tag/v8.4.15). Untested: all runtime behavior (no smoke run in this refresh), live hosts, Windows.

### Firstmate (separate project): prior baseline and latest identity

| Identity | Observation |
| --- | --- |
| Chat-history baseline (session-only, 2026-10-05) | `main` → `f470a01c098c1536d83b802874bd954a2c04b506` (2026-10-04, "speed up remote-job sequence claim cleanup"); releases/tags empty then; no dedicated durable file exists |
| Latest checked `main` | `6eb8b7f8277dc37637e3ba58c2fc461d88dc4ff3` (2026-10-22, "withhold a child's PR-ready line until checks green behind an opt-in flag") via `git ls-remote` |
| Release/tag identity | Still none: `git ls-remote --tags` returns empty and the [releases page](https://github.com/kunchenguid/firstmate/releases) carries no releases (checked 2026-10-22). Commit identity only; MIT license unchanged |
| Delta since baseline | 105 commits, 307 files (+37955/−2132); families below from commit subjects plus pinned source reads |

Change families since `f470a01` (source-tier; no execution in this refresh): (a) **new worker/session adapters** — Commandcode (`bin/fm-commandcode-mod.ts`, harness adapter + verification doc), Polytoken (`bin/fm-polytoken-lib.sh`, adapter + verification doc), Paseo experimental session backend (`bin/backends/paseo.sh`, `docs/paseo-backend.md`, backend smokes); (b) **new forge/review rails** — `forge=external` never-push review rail (`bin/fm-external-review-lib.sh`, `docs/external-review-forge.md`), Forgejo/Gitea via `tea` CLI (`docs/forgejo-tea-integration.md`), Git push guard (`bin/fm-git-push-guard.sh`), review check (`bin/fm-review-check.sh`), PR-thread re-raise and PR-ready withholding behind opt-in flags; (c) **governance tightening** — self-repo boundary (`config/firstmate-role` maintainer opt-in required to publish upstream; `docs/configuration.md`), explicit authority for upstream contributions (#7172), unguarded Herdr lifecycle-brief refusal at spawn behind an opt-in flag, per-home worker tool exclusions; (d) **capacity/observability** — `bin/fm-capacity.sh` (open lanes + host headroom), per-project spawn capacity caps, pipeline spend recording, task-status-history archival, wedge-escalation caps and operator evidence guards; (e) **supervision/compat fixes** — Pi/OpenCode/Grok/Cursor/Opencode adapter fixes, secondmate busy-contract/convergence/relaunch fixes, stale-alarm bounds.

Sources in the following paragraph were checked 2026-10-22.
Former limits re-checked at the latest pin and still holding: the lease threat model is still explicitly confused-agent-grade — "A deliberately forging shell running as the same uid ... can evade any in-process discriminator ... adversarial-grade separation is explicitly out of scope" (`bin/fm-lease-lib.sh`); worker launch still defaults to bypass-grade permissions (`CLAUDE_PERMISSION_MODE=bypass` default in `bin/fm-spawn.sh`, `--dangerously-skip-permissions`); the worktree-is-not-a-sandbox boundary stands. Preserved contracts: `bin/fm-brief.sh` still refuses `--yolo` ("it is firstmate's merge authority, not a [worker input]") and still separates Captain's intent from generated spec; delivery-mode vs merge-authority split unchanged in the README. Effect: prior chat findings corroborated, none contradicted; the contract-separation patterns remain study/reference material, the fleet runtime remains non-adopted. Inspected immutable links: [latest commit](https://github.com/kunchenguid/firstmate/commit/6eb8b7f8277dc37637e3ba58c2fc461d88dc4ff3), [README @ latest](https://github.com/kunchenguid/firstmate/blob/6eb8b7f8277dc37637e3ba58c2fc461d88dc4ff3/README.md), [lease threat model @ latest](https://github.com/kunchenguid/firstmate/blob/6eb8b7f8277dc37637e3ba58c2fc461d88dc4ff3/bin/fm-lease-lib.sh), [brief yolo guard @ latest](https://github.com/kunchenguid/firstmate/blob/6eb8b7f8277dc37637e3ba58c2fc461d88dc4ff3/bin/fm-brief.sh). Untested: all runtime behavior; "zero-token watcher" and "restart-proof" remain author descriptions, not verified here.

## Agentflow 9 refresh — 2026-10-25

### Scope and direct recommendation

The maintainer authorized completing the documentation sync and committing it.
This addendum internalizes the source survey and bounded offline probe performed
on **2026-10-24**, then the **2026-10-25** ref/release freshness check. The earlier
survey was session-only; this record now carries its decision-bearing evidence
and limits without requiring that session to understand the recommendation.
It does not replace the dated v8 findings or re-survey Firstmate.

**Decision: documentation refresh only.** Preserve the v8/v9 lineage and the
changed enforcement boundary. No new skill, pack, runtime dependency, installation,
migration, provider qualification or campaign is adopted. All earlier
AF/EP/AF82/AF83/AF841/SFR dispositions and AF841-M1 remain unchanged.

### Version and source identity

Primary sources below were inspected at their immutable pins; current refs and
release metadata were checked on 2026-10-25.

| Surface | Observation and scope |
| --- | --- |
| Actually surveyed v8 baseline | Baseline ref checked 2026-10-24: v8.4.15 at `80fcd7f81e21b2c1cbcaeda53a40a0ede8fcab1d`, now preserved in [agfnow/agentflow-v8](https://github.com/agfnow/agentflow-v8/tree/80fcd7f81e21b2c1cbcaeda53a40a0ede8fcab1d). The original v8.4.1 and later v8 observations above are not relabeled as v9 evidence. |
| Surveyed v9 source | Source checked 2026-10-24; pinned text re-read 2026-10-25: [agfnow/agentflow at `1edfce9f805defd6493a800b91075e461d8540f4`](https://github.com/agfnow/agentflow/tree/1edfce9f805defd6493a800b91075e461d8540f4). The [README](https://github.com/agfnow/agentflow/blob/1edfce9f805defd6493a800b91075e461d8540f4/README.md) identifies stable Agentflow 9; the successor was developed as aglite. Existing installations are not replaced by the repository rename. |
| Stable release and branch | Checked 2026-10-25: [v9.0.0 release](https://github.com/agfnow/agentflow/releases/tag/v9.0.0), published and last updated `2026-10-23T00:37:45Z`; not a prerelease. Annotated tag object `32540a4be701f61bd30b3ed068b4b5c5140561ab` peels to the surveyed commit. `HEAD` and `main` still equal that commit. |
| Package, schema and license | Pinned files checked 2026-10-25: the [package manifest](https://github.com/agfnow/agentflow/blob/1edfce9f805defd6493a800b91075e461d8540f4/skills/agentflow/package.json) identifies private package `@agfnow/agentflow` version `9.0.0`; the [configuration template](https://github.com/agfnow/agentflow/blob/1edfce9f805defd6493a800b91075e461d8540f4/skills/agentflow/assets/.agentflow/ag.json) uses `"schema-version": 13`; the [source license](https://github.com/agfnow/agentflow/blob/1edfce9f805defd6493a800b91075e461d8540f4/LICENSE) is Apache-2.0. These are distinct identities, not installed-copy or npm-registry qualification. |

Freshness evidence (checked 2026-10-25): the following command and the
[releases API](https://api.github.com/repos/agfnow/agentflow/releases?per_page=3)
returned the same source/tag/release identities as the October 24 survey:

```sh
git ls-remote --symref https://github.com/agfnow/agentflow.git HEAD refs/heads/main 'refs/tags/v9*'
```

There is **no new source delta between those two checks**, so no upstream program
or smoke was rerun on October 25. A changed branch/tag/release identity or a new
local failure invalidates that freshness conclusion and requires another scoped
delta review.

### Material change families: v8.4.15 versus v9.0.0

The October 24 inventory compared these exact fixed trees, not a claimed linear
release ancestry:

```sh
git diff --name-status 80fcd7f81e21b2c1cbcaeda53a40a0ede8fcab1d 1edfce9f805defd6493a800b91075e461d8540f4
```

It found **174 changed paths: 39 added, 20 modified, 115 deleted**. An independent
comparison of pathname/mode/blob maps from `git ls-tree -r --full-tree` for both
commits confirmed that population. This is a complete changed-path inventory and
material-family review, not line-by-line certification of every changed file.
The [pinned public comparison](https://github.com/agfnow/agentflow/blob/1edfce9f805defd6493a800b91075e461d8540f4/skills/agentflow/docs/agv8-aglite-comparison.md)
(checked 2026-10-25) corroborates the following boundaries:

- **Ordinary runtime removed; obligations retained.** Startup, capture, notebook
  validation and closeout move from ordinary helpers/hooks to host-followed
  instructions. The legacy ordinary Stop-hook backstop is absent. The optional
  looper remains executable code; “no ordinary runtime” does not mean no runner.
- **CLI reuse is incompatible.** The actual
  [launcher](https://github.com/agfnow/agentflow/blob/1edfce9f805defd6493a800b91075e461d8540f4/skills/agentflow/scripts/agf.js)
  (checked 2026-10-25) accepts `agf loop run/status`; ordinary chat commands are not replacement shell
  subcommands for old startup/settings/closeout automation.
- **Migration is policy translation, not a schema-number edit.** Guarded
  owner-facing conversion must preserve effective restrictions, recoverable
  originals and foreign integrations. V8 queues are not runnable v9 queues.
  Allowlist/independence rules, reversed external-profile priority order and
  changed approval defaults cannot be preserved by copying keys alone.
- **Advisors and reference loading are task-specific.** Question-driven advisors
  replace the old fixed pipeline; `product-docs` and `final-audit` are source
  roles, not evidence of a missing TeaPrompt workflow.
- **Feature ownership and cleanup change.** Feature records/worktrees no longer
  use the old root-notebook coordination model; merge and cleanup are separate
  decisions. Neither native subagents nor group worktrees establish OS isolation.
- **The redesigned looper is still host machinery.** Queue schema 2 registers
  groups, task attempts and request identities; source implements bounded repair,
  native handoff and serialized integration. Native execution needs the live
  host; the coordinator is not an automatic restart or absent-host service.

Fewer helper files and retained prompt requirements do not establish preserved
enforcement, lower cost, better reliability or improved agent efficacy.

### Historical offline execution — 2026-10-24

The bounded probe used the pinned production exports and actual launcher against
a disposable synthetic Git fixture: one registered task/group, immutable request
bytes and owner content, explicit configuration and no remote/provider dispatch.
Historical invocation (the owned scratch and driver were subsequently removed):

```text
/usr/bin/sandbox-exec -f /private/tmp/teaprompt-agentflow9-survey-E0tAEw/smoke.sb /opt/homebrew/bin/node /private/tmp/teaprompt-agentflow9-survey-E0tAEw/smoke.cjs
```

| Exercised input set | Observed result |
| --- | --- |
| Eight direct-export configuration/path scenarios | Explicit saving/worker/repair choices preserved; missing or boolean saving mode, old schema, zero workers, canonical-root collision, absent selected role and parent-symlink write were refused in the exercised cases. |
| Five actual CLI scenarios | `loop status` reported planned work read-only; changed request digest, absent authority and missing route blocked `loop run` before claims/worktrees; status also exposed the request blocker. |
| Five containment controls | Scratch read/write succeeded; synthetic-canary read and out-of-scope write were denied; loopback returned `EPERM`; child processes inherited the file denials. These controls apply to this profile, not arbitrary malicious code or full confidentiality. |
| Native-run continuation | Stopped with exit **1** and `Cannot prove coordinator process identity`. The driver expected exit 2, so its overall result was failed, not a passing run. `/bin/ps` and PATH `ps` both failed with `spawnSync EPERM` under that profile. |
| Post-hold inspection | Queue remained `planned`; no coordinator claim or worktree existed; original request and owner bytes were preserved. |

Overall classification: **`INCOMPLETE_HOST_PRECONDITION`**. The completed
13 mechanism scenarios and five controls are bounded observations; they do not
turn the interrupted smoke into PASS or establish an upstream defect. Neither the
sandbox nor the expected result was weakened to make the continuation succeed.

Native mailbox execution, wrong-attempt/stopped-result handling, live-owner
takeover, concurrent claims, task checks/integration, crash recovery, real
providers and Windows were **not exercised**. Real-project migration, installed
host compliance and comparative cost/reliability/efficacy remain unknown.
The original `agentflow9-smoke-2026-10-24.json` receipt retains command/env,
source digests, driver/profile and outputs as supplementary session provenance;
the decision and failure classification above do not depend on opening it.

### V9 candidate dispositions

| ID | Candidate | Decision and checked destination | Counterargument / reopening evidence |
| --- | --- | --- | --- |
| AF9-DOC1 | Version/lineage and enforcement-boundary refresh | Applied here and in the existing adoption catalogue by maintainer direction; documentation only. | Dated v8 findings were not false. An additive refresh preserves their source and experiment scope rather than rewriting them. |
| AF9-SK1 | On-demand advisors/reference loading | Already covered by `reflective-dispatch` smallest-workflow and Context Load Deferral rules; no skill edit. | Reopen on a local selection/procedure-preservation failure, not a new advisor name. |
| AF9-SK2 | Planner/reviewer model diversity | Study only; `reflective-review` already distinguishes independent evidence channels and non-model high-risk verification. | Provider/model labels alone do not prove epistemic independence or better outcomes; controlled local evidence could change the decision. |
| AF9-SK3 | Product-doc ownership/final audit | No confirmed skill gap; `reflective-implement` already requires consumer coverage and observable verification, with review in `reflective-review`. | Reopen on a missing delivered instruction, not failure to perform an existing check. |
| AF9-SK4 | Config holds, request identity and integration | Existing CLI/preflight boundaries corroborated; coordinator operationalization remains host-owned under the standing runtime non-goal. | A local structural failure and explicit product-direction decision, not upstream existence, are needed to reopen ownership. |
| AF9-SK5 | Delete guards because v9 is lighter | Automatic guard deletion rejected; `reflective-minimality` retains its Safety Floor and originating-failure replacement check. | An authorized replacement must pass the originating failure while preserving the named protection. |

Only AF9-DOC1 changes repository documentation. No earlier adoption/hold is
superseded, no new recurrence is asserted, and Firstmate's separate October 22
snapshot remains unchanged. Future contrary source/runtime evidence or a
reproduced local contract gap reopens the corresponding recommendation; an
unchanged upstream pin does not clear the unexecuted host checks.

## Agentflow 9.1.6 delta — 2026-11-04

### Scope and direct recommendation

The owner's subsequent **"Update docs or skills if worth it"** instruction
authorizes this in-place supplement, catalogue discovery and publication checks.
**AF916-DOC1 adopts reference documentation only.** The research found useful
version, executable-boundary and failure-state changes, but no reproduced
TeaPrompt structural gap requiring a Skill change.

Earlier AF/AFP/AF82/AF83/AF841/SFR dispositions, AF841-M1 and AF9-DOC1/SK1–SK5
remain unchanged. No runtime, dependency, installation, routing, permission,
model campaign or guard removal is adopted. Firstmate is outside this delta.

### Version identity and delta coverage

Source identities were checked 2026-11-04 using `git ls-remote`, the latest-release
API and the pinned checkout, not inferred from a version string alone.

| Identity | Checked value |
| --- | --- |
| Accepted baseline | v9.0.0, `1edfce9f805defd6493a800b91075e461d8540f4` |
| Current main / peeled v9.1.6 tag / stable release source | `0e9f1e44d58836d9a8c3288d1cd8ae2948670774` |
| Annotated v9.1.6 tag object | `9841f81fb95a99b0737c37b166741a4196016838` |
| Release publication | `2026-11-02T21:53:14Z`; not a prerelease |
| Delta inventory | Four release commits; 53 diff records: 35 modified, 17 added, one rename; 54 path endpoints when both rename names are counted |

Checked 2026-11-04: [release](https://github.com/agfnow/agentflow/releases/tag/v9.1.6), [immutable source](https://github.com/agfnow/agentflow/tree/0e9f1e44d58836d9a8c3288d1cd8ae2948670774), [baseline comparison](https://github.com/agfnow/agentflow/compare/1edfce9f805defd6493a800b91075e461d8540f4...0e9f1e44d58836d9a8c3288d1cd8ae2948670774).
The `git diff --name-status` inventory was independently reconciled against
pathname/mode/blob maps from `git ls-tree -r --full-tree -z` at both pins,
including both rename endpoints. This establishes delta coverage, not complete
runtime qualification. Changed branch, tag or release identity invalidates
freshness; an installed copy is a separate artifact.

### Evidence vs inference — material source changes

Every source link in this table was checked 2026-11-04 at the current pin.
These are implementation or prompt requirements, not inferred host guarantees.

| Surface | Source-verified change and boundary |
| --- | --- |
| Executable entry points | Checked 2026-11-04: [launcher](https://github.com/agfnow/agentflow/blob/0e9f1e44d58836d9a8c3288d1cd8ae2948670774/skills/agentflow/scripts/agf.js#L11-L97) adds `agf init` and terminal feature lifecycle operations; `agf looper` replaces the earlier `agf loop` spelling. Initializer/feature CLI are runtime exceptions alongside the looper, not merely new prompt text. This is version evidence, not a migration recipe. |
| Ordinary review | Checked 2026-11-04: [source snapshot binding](https://github.com/agfnow/agentflow/blob/0e9f1e44d58836d9a8c3288d1cd8ae2948670774/skills/agentflow/scripts/looper.js#L329-L381) and [mailbox handling](https://github.com/agfnow/agentflow/blob/0e9f1e44d58836d9a8c3288d1cd8ae2948670774/skills/agentflow/scripts/looper.js#L622-L675) bind attempt, request ID/digest, HEAD and source hashes. Passing results are revalidated before commit/checks. No real model review or malicious-worker isolation was exercised. |
| Moving integration target | Checked 2026-11-04: [target adoption](https://github.com/agfnow/agentflow/blob/0e9f1e44d58836d9a8c3288d1cd8ae2948670774/skills/agentflow/scripts/looper-integration.js#L145-L191) permits a same-branch forward tip and records adoption; branch mismatch and non-descendant tips are rejected. The bounded execution below does not establish concurrent landing or crash recovery. |
| Feature checks and publication | Checked 2026-11-04: [merge check selection](https://github.com/agfnow/agentflow/blob/0e9f1e44d58836d9a8c3288d1cd8ae2948670774/skills/agentflow/scripts/feature-merge.js#L64-L76) can produce no checks when neither explicit checks nor a package test script exists; [configured auto-push](https://github.com/agfnow/agentflow/blob/0e9f1e44d58836d9a8c3288d1cd8ae2948670774/skills/agentflow/scripts/feature-merge.js#L111-L154) can publish main. The Git wrapper bypasses hooks. Source presence is not proof a project was tested or publication authorized; neither merge nor push was exercised. |
| Platform and recovery | Checked 2026-11-04: [preflight and claim disposal](https://github.com/agfnow/agentflow/blob/0e9f1e44d58836d9a8c3288d1cd8ae2948670774/skills/agentflow/scripts/feature-common.js#L113-L129) require recoverable Trash on macOS and reject Linux feature operations; Windows claim disposal uses unlink and [checkout removal](https://github.com/agfnow/agentflow/blob/0e9f1e44d58836d9a8c3288d1cd8ae2948670774/skills/agentflow/scripts/feature-common.js#L327-L350) is permanent recursive deletion. macOS recoverability is not a cross-platform guarantee. Linux/Windows branches were read, not executed. |
| Prompt-level methods | Checked 2026-11-04: [simple-check](https://github.com/agfnow/agentflow/blob/0e9f1e44d58836d9a8c3288d1cd8ae2948670774/skills/agentflow/references/simple-check.md) requests independent read-only plan review without a host fallback; [eli5](https://github.com/agfnow/agentflow/blob/0e9f1e44d58836d9a8c3288d1cd8ae2948670774/skills/agentflow/references/eli5.md) treats explanation payloads as data and specifies interactive, preferably self-contained HTML, accessibility fallbacks and Astra/high or Opus/high authoring. Neither model superiority, rendered quality nor learning efficacy was measured. |

### Executed offline observations

Three standalone Node drivers used the actual pinned CLI/exported functions in
synthetic Git repositories under macOS `sandbox-exec`. Network access and writes
outside scratch were denied; HOME and Git identity were synthetic, provider CLIs
were absent from PATH, and fixtures had no remotes. Five containment controls
passed: owned read/write, outside-read denial, outside-write denial, loopback
denial and inherited child-process denial. These controls qualify this profile,
not arbitrary hostile-code isolation.

| Driver / input set | Observed result and limit |
| --- | --- |
| Initial CLI driver — exit **1** | Before its failure, actual `init` created schema-13 zh-tw setup with empty provider routes; repeat preserved HEAD, files and locale. Old `loop` spelling, unsafe feature name, malformed locale and untracked owner instructions were refused. Valid unsupported locale `ja-jp` saved `en-us`, as documented. The later feature failure below keeps the overall driver failed, not PASS. |
| Boundary driver — exit **0** | Symlinked config parent and foreign setup claim were refused without fixture overwrite. Two simultaneous initializers yielded exits 0/1, one setup receipt and one setup commit; this is one schedule, not all-race proof. Missing-queue status/cleanup refused the invalid root. Read-only inspection of the failed feature found its worktree, branch and owner marker retained. |
| State-gate driver — exit **0** | Actual status displayed a planned queue and target identity; cleanup refused it. The historical-review counterexample below was reproduced through the actual cleanup CLI. Actual exported `adopt_target` accepted a forward commit and recorded one adoption; different-branch and non-descendant refs were rejected. Real Git refs were used, but queue/review receipts were synthetic. |

#### Reproduced cleanup-state inconsistency

An otherwise accepted completed synthetic queue with a latest passing ordinary
review was first accepted by `assert_completed`. Adding a **settled historical
blocked review**, without changing the latest passing result, caused both that
gate and the actual `agf looper cleanup` command to reject it:

```text
Cleanup: failed; inspect retained state before retrying
Unsettled ordinary review
```

The CLI exited **1** before acquiring a cleanup claim; queue bytes remained
unchanged. Checked 2026-11-04: [cleanup gate](https://github.com/agfnow/agentflow/blob/0e9f1e44d58836d9a8c3288d1cd8ae2948670774/skills/agentflow/scripts/looper-cleanup.js#L21-L55) checks every historical review for complete/cancelled state, whereas [ordinary-review handling](https://github.com/agfnow/agentflow/blob/0e9f1e44d58836d9a8c3288d1cd8ae2948670774/skills/agentflow/scripts/looper.js#L663-L675) can retain a blocked result before a later passing latest review.
This is a confirmed, bounded state-gate inconsistency, not a model-quality
finding. No end-to-end model run generated the fixture history, and no upstream
repair or cleanup bypass was applied.

#### Separate incomplete feature path

Actual `new-feature` created the worktree, branch and feature records, then
exited **1** while releasing the owner claim through `/usr/bin/trash`.
The diagnostic was `Claim retained: dispose through recoverable Trash`.
This is **`INCOMPLETE_HOST_PRECONDITION`** in the restricted sandbox with synthetic
HOME, not a completed create/merge/drop lifecycle or proof of universal failure
on a provisioned host. No Trash substitute, relaxed sandbox, retry, claim takeover
or manual claim deletion was used.

The October v9.0.0 process-identity failure also remains
**`INCOMPLETE_HOST_PRECONDITION`**; the release change did not rerun or clear it.
Successful feature merge/drop, completed-run Trash cleanup, real-host/model
review, installed shell/editor journeys, native Windows/Linux and cost or
learning benchmarks remain unexecuted. The upstream full test suite was not run.

Two read-only advisory reviews covered initializer/feature lifecycle and
looper/cleanup/integration. Parent source checks and the three drivers supplied
the observations above; reviewer agreement is not independent empirical
replication. Semantic search returned provider 403, so literal searches and
source reads were used; that outage is not evidence of missing functionality.

### Candidate Adoption Ledger — v9.1.6

| ID | Disposition / existing destination | Evidence, objection and reopening trigger |
| --- | --- | --- |
| AF916-DOC1 | **Adopted: documentation only**, this existing survey, catalogue and generated discovery; publication receipt in the delivery report. | The prior record ended at v9.0.0. CLI/runtime boundaries and the bounded cleanup counterexample merit durable reference coverage. A separate survey or operating-rule rewrite would duplicate the owning surface. Recheck changed upstream identity, a cleanup fix or contrary source/runtime evidence. |
| AF916-SK1 | **No Skill change** for independent review or compact evidence. Existing [reflective-review](../skills/reflective-review/SKILL.md) evidence-channel rules and [minimality Safety Floor](../skills/reflective-minimality/SKILL.md#safety-floor) cover the decision classes. | Upstream freshness and concise proof presentation are useful, but neither establishes missing delivered instructions or measured token savings. Reopen on a concrete local consumer failure or missing contract, not a new command name. |
| AF916-SK2 | **No Skill change** for interactive explanations. Existing [learning-coach](../05-domain/learning-coach.md#acceptance-criteria) requires observed mastery, delayed retention and application. | HTML, animation and model selection can support teaching but do not prove learning. Reopen on a demonstrated local teaching-contract gap; efficacy requires learner evidence. |
| AF916-RT1 | **No runtime adoption**; ownership remains with the host/product under the [runtime trust boundary](../04-agent/runtime-trust-boundary.md#acceptance-criteria) and the standing TeaPrompt non-goal. | Source-bound review/integration/recovery are executable mechanisms, not guarantees acquired by importing their prose. A product-direction change and local structural need require separate authority; an authorized host pilot would also need explicit check/push policy and platform/Trash/process-identity evidence. |

### Falsifiability and publication boundary

A new revision or changed check/push/platform behavior requires rechecking the
affected source claims. A correctly bound completed queue that retains the same
historical blocked review and now passes the cleanup gate would retire that
specific finding at the new pin, not retroactively rewrite this result.
An authorized provisioned-host run could resolve the Trash/process-identity
unknowns; source inspection or a green documentation gate cannot.

The survey's commands, inputs, driver/profile digests and outputs are retained
in the session receipt `agentflow-9.1.6-survey-2026-11-04.json` as supplementary
provenance. This section contains the decision-bearing identities, procedures,
results and limits without depending on scratch files. Publication verification
exercises the real composer/slug and catalogue paths plus existing generic
repository checks; it does not rerun upstream or add paragraph-pinning tests.
The observed publication results belong in the
[delivery receipt](../../review/final-report.md#agentflow-916-documentation-publication-2026-11-04).

## Agentflow 9.1.10 delta — 2026-11-12

### Research question and direct recommendation

What changed after v9.1.6, and does it alter TeaPrompt's no-Skill/no-runtime
decision? The owner's subsequent **"Update docs and check these files"**
authorizes publication of the November 12 source check in this existing record,
the catalogue and generated discovery. **AF9110-DOC1 adopts reference
documentation only.** No new local structural gap was demonstrated.
Earlier AF/AFP/AF82/AF83/AF841/SFR, AF9 and AF916 dispositions remain unchanged;
Firstmate is outside this delta. No install, model call, commit or push is
authorized by this supplement.

### Version / date context and evidence used

Checked 2026-11-12: [release and publication metadata](https://api.github.com/repos/agfnow/agentflow/releases/tags/v9.1.10), [pinned changelog](https://github.com/agfnow/agentflow/blob/39331e372c58ff36f6fce13b29897bb65beeddc8/CHANGELOG.md), [baseline comparison](https://github.com/agfnow/agentflow/compare/0e9f1e44d58836d9a8c3288d1cd8ae2948670774...39331e372c58ff36f6fce13b29897bb65beeddc8).

| Identity | Checked value |
| --- | --- |
| Prior durable baseline | v9.1.6, `0e9f1e44d58836d9a8c3288d1cd8ae2948670774` |
| Main / HEAD / peeled v9.1.10 | `39331e372c58ff36f6fce13b29897bb65beeddc8` |
| Annotated v9.1.10 tag object | `918f627a8a1083f6914a6f82973986cf194f232e` |
| Stable release publication | `2026-11-11T08:04:28Z`; draft/prerelease false |
| Configuration schema | Remains 13; publication does not migrate an installed copy |

`git ls-remote` and the exact-tag checkout agreed. Across these two pins,
`git diff --name-status BASE TIP` yielded 28 records: 26 modified, one added,
one rename. Independently comparing pathname/mode/type/blob maps from
`git ls-tree -r -z` at both pins yielded the same 29 changed pathname endpoints
(a rename has two). The relevant method/runtime/test patch was read; bilingual
guides and cheatsheets were checked through their diff inventory and change
summaries, not independently audited line by line. A changed branch, tag or
release invalidates freshness, not these immutable source observations.

### Evidence vs inference — source-only delta

All links below were checked 2026-11-12 at the pinned revision. **Verified**
means the stated source change was inspected, not that a model followed it.

| Release / surface | Verified source change | Boundary |
| --- | --- | --- |
| v9.1.7 writing | [Writing reference](https://github.com/agfnow/agentflow/blob/39331e372c58ff36f6fce13b29897bb65beeddc8/skills/agentflow/references/writing.md): reading paths/contents for long or multi-audience documents; CJK/English/number spacing. | No readability measurement; not a new local writing mandate. |
| v9.1.8 feature records | [Feature implementation](https://github.com/agfnow/agentflow/blob/39331e372c58ff36f6fce13b29897bb65beeddc8/skills/agentflow/scripts/feature.js) adds a retained-local-record guard before Git creation and checks the feature artifact namespace in ignore preflight. [Feature reference](https://github.com/agfnow/agentflow/blob/39331e372c58ff36f6fce13b29897bb65beeddc8/skills/agentflow/references/features.md) puts new managed artifacts under `<ag-dir>/features/<name>/artifacts/A-NNN/`, retaining historical paths. | The only changed non-test `scripts/*.js` file is `feature.js`. Added feature/merge tests were read, not run; constructed paths do not prove host creation behavior. |
| v9.1.9 work and answers | [Work reference](https://github.com/agfnow/agentflow/blob/39331e372c58ff36f6fce13b29897bb65beeddc8/skills/agentflow/references/work.md) requires observed focused red/green for executable changes, with a documented infeasibility exception. Writing guidance quotes the first 50 Unicode code points of each external-file question, or the whole shorter question. | Upstream conventions, not authority to impose universal red-first checks or quotation lengths on TeaPrompt. |
| v9.1.10 review | [Review routing](https://github.com/agfnow/agentflow/blob/39331e372c58ff36f6fce13b29897bb65beeddc8/skills/agentflow/references/review.md) distinguishes low/mid/high risk from findings/verdict. [Deep review](https://github.com/agfnow/agentflow/blob/39331e372c58ff36f6fce13b29897bb65beeddc8/skills/agentflow/references/deep-review.md) adds adaptive mid/high inspection, or explicit invocation at any risk; normally fresh-context read-only inspection, host verification and host-owned acceptance. | Existing host-only waivers remain. The procedure integrates with existing review, rather than adding an independent assurance channel by name. No measured benefit or deterministic enforcement shown. |
| v9.1.10 questions and authority | [Session reference](https://github.com/agfnow/agentflow/blob/39331e372c58ff36f6fce13b29897bb65beeddc8/skills/agentflow/references/session.md) centralizes owner questions/approval fields in the devlog with stable IDs, one answer field and recovery links, preserving history and exceptions. [Delivery](https://github.com/agfnow/agentflow/blob/39331e372c58ff36f6fce13b29897bb65beeddc8/skills/agentflow/references/delivery.md) keeps inferred goals as hypotheses and advice/agreement separate from execution authority. `browfield` is renamed `brownfield`. | Prompt-defined workflow, not filesystem enforcement. Ordinary authorized substeps remain authorized; inferred intent does not widen scope. |

### Prior findings and unexecuted boundaries

Exact mode/type/blob comparison with v9.1.6 found the relevant sources unchanged:

| Prior finding / limit | Unchanged source identity |
| --- | --- |
| Historical blocked-review cleanup inconsistency | `looper-cleanup.js`: `6695a6ea85ec3be95c99e083f1c4f0e3713922e7`; `looper.js`: `d5a96c305a6c7ca3e624a7276fa4fa93455fd247` |
| Restricted-host Trash/process-identity and merge/check/push limits | `feature-common.js`: `31fe6fdfe463c9ca9a9d3751ceba032c4b3f3d91`; `feature-merge.js`: `d788b2da15cf9ab0cd325b306108a11352873697` |

No repair to those sources is present in this delta. Their earlier observations
were **not rerun**, and the restricted-host failures remain
`INCOMPLETE_HOST_PRECONDITION`, not universal product failures. No upstream
suite, feature lifecycle, native Trash journey, model review, installed-host
journey, efficacy test or cost benchmark ran in this update check.

### Candidate Adoption Ledger — v9.1.10

| ID | Disposition / existing coverage | Reopen when |
| --- | --- | --- |
| AF9110-DOC1 | **Adopted: documentation only**, this supplement, catalogue and generated index; no new survey or operating surface. | A new pin or contrary source evidence changes the record. |
| AF9110-SK1 | **No Skill change.** [Reflective review](../skills/reflective-review/SKILL.md) owns evidence channels/risk escalation; [brief](../skills/reflective-brief/SKILL.md) owns assumptions and intent fidelity; [implement](../skills/reflective-implement/SKILL.md) owns scope and proportionate verification; [handoff/retro](../skills/reflective-handoff-retro/SKILL.md) owns canonical artifacts and promotion. Exact devlog layout, command names and quote lengths remain upstream conventions. | A delivered local contract gap or consumer failure is demonstrated; upstream novelty alone is insufficient. |
| AF9110-RT1 | **No runtime adoption or new authority.** Prior AF916-RT1, platform holds, runtime non-goal and adoption gates remain. | Separate owner authority, a local need, and relevant provisioned-host evidence exist. |

### Falsifiability and handoff

The source inventory, actual method patch, unchanged issue-owning blobs and
existing local contracts suffice for this bounded documentation decision.
They do not establish review effectiveness. A new source repair or an authorized
host reproduction can change a corresponding finding, without rewriting the
historical receipt. Documentation validation establishes discoverability and
record consistency only; it cannot clear runtime holds.

## Agentflow 9.1.12 delta — 2026-11-17

### Research question and direct recommendation

What changed after v9.1.10, and does it alter TeaPrompt's no-Skill/no-runtime
decision? The owner's "最近的Survey 還有要更新的嗎" follow-through authorizes
publication of the November 17 source check in this existing record, the
catalogue and generated discovery. **AF9112-DOC1 adopts reference documentation
only.** No new local structural gap was demonstrated. Earlier
AF/AFP/AF82/AF83/AF841/SFR, AF9, AF916 and AF9110 dispositions remain unchanged;
Firstmate is outside this delta. No install, model call, commit or push is
authorized by this supplement.

### Version / date context and evidence used

Checked 2026-11-17: [release v9.1.11](https://api.github.com/repos/agfnow/agentflow/releases/tags/v9.1.11), [release v9.1.12](https://api.github.com/repos/agfnow/agentflow/releases/tags/v9.1.12), [baseline comparison](https://github.com/agfnow/agentflow/compare/39331e372c58ff36f6fce13b29897bb65beeddc8...1e9fc320f6363adb34139563809d4735b34b6845).

| Identity | Checked value |
| --- | --- |
| Prior durable baseline | v9.1.10, `39331e372c58ff36f6fce13b29897bb65beeddc8` |
| Main / HEAD / peeled v9.1.12 | `1e9fc320f6363adb34139563809d4735b34b6845` |
| Annotated v9.1.12 tag object | `dedce4a2689672e6045f2a9aaa4ae55af571144e` |
| Intermediate release | v9.1.11, `255bb55243512f09d43d36d729cedba323d95aab`, published `2026-11-15T10:27:45Z` |
| Stable release publication | v9.1.12 `2026-11-17T08:28:26Z`; draft/prerelease false |
| Configuration schema | **13 → 14**; publication does not migrate an installed copy |

| Freshness re-check (2026-11-19) | `git ls-remote` HEAD still `1e9fc32`; latest GitHub release still v9.1.12 (`2026-11-17T08:28:26Z`) — **source unchanged, no new delta**. All AF9112 dispositions stand. |

`git ls-remote` and the exact-tag checkout agreed. Across the two pins,
`git diff --name-status BASE TIP` yielded 46 records: 42 modified, 4 added
(`references/spec-out*.md`, `references/ux-prototype.md`,
`references/verification.md`). The changed script files, the new verification
and spec-out references, and the configuration/session diff were read; bilingual
guides and cheatsheets were checked through their diff inventory and change
summaries, not independently audited line by line. A changed branch, tag or
release invalidates freshness, not these immutable source observations.

### Evidence vs inference — source-only delta

All paths below were checked 2026-11-17 at `1e9fc320`. **Verified** means the
stated source change was inspected, not that a model followed it.

| Release / surface | Verified source change | Boundary |
| --- | --- | --- |
| v9.1.11 spec-out / go-hunt | New `references/spec-out.md`, `spec-out-template.md`, `spec-out-github.md` add a staged specification procedure (interview → technical/design investigation → consolidation into one contract). `grill-me` is renamed `go-hunt`; the interview method is shared, explicitly bounded, and grants no implementation or publication authority. | Prompt-defined workflow, not filesystem enforcement. Stage-limited requests still stop; source files are treated as data not instructions — a principle TeaPrompt already holds. |
| v9.1.11 ux-prototype | New `references/ux-prototype.md` bounds prototype work to isolated synthetic data, matching reports and human acceptance. | Synthetic-data isolation is upstream convention; no local prototype procedure exists to compare against. |
| v9.1.11 `save-evidence` (schema 13, optional) | `configuration.md`/`session.md` add `save-evidence: on|off`, default `off`; storage choice, not a check or approval change. | Record-storage policy, not acceptance evidence. |
| v9.1.12 schema 14 and `save-evidence` required | `ag.json` → `schema-version: 14`; `feature-common.js` gains a 2-line migration insist + validation key; `looper.js` insists on `save-evidence` on|off before looper work. | Migration adds `off` only when absent and rejects invalid values — host-bounded, no silent flip. |
| v9.1.12 adaptive verification | New `references/verification.md` shares failure-driven check selection across planning, implementation, ordinary/deep review, acceptance, final audit, brownfield and looper prompts: name a plausible violation, pick the cheapest discriminating check, derive expected results from accepted requirements; alternatives list properties, differential/metamorphic, fuzzing, targeted mutation, integration/faults; inconclusive output is not a pass. `looper.js` inlines this reference into repair/review/acceptance worker prompts. | Explicitly "add[s] no stage, worker, gate or authority" — a prompt-policy layer, not host enforcement. No measured reliability claim; upstream convention. |
| v9.1.12 review trace and repair bound | Implementation reviews must trace intent and consequential decisions to accepted requirements; verification repairs are bounded by existing authority; machine-facing worker prompts stay English while user-facing text follows configured locale. | Consistent with existing review routing; no new authority granted. |

### Prior findings and unexecuted boundaries

| Prior finding / limit | Source identity at v9.1.12 |
| --- | --- |
| Historical blocked-review cleanup inconsistency | `looper-cleanup.js` unchanged: `6695a6ea85ec3be95c99e083f1c4f0e3713922e7` |
| Restricted-host Trash/process-identity and merge/check/push limits | `feature-merge.js` unchanged: `d788b2da15cf9ab0cd325b306108a11352873697`; `feature-common.js` moved to `4ac408d…` for a 2-line schema-14 hunk only — Trash/process-identity code paths untouched (0 matches in hunk context) |
| `looper.js` dispatch paths | Moved `d5a96c3…` → `5eeb07a…`: `save-evidence` insist + verification.md prompt injection + locale wording; no merge/check/push logic change |

The earlier restricted-host failures remain `INCOMPLETE_HOST_PRECONDITION` —
the issue-owning code paths are source-identical; only config validation moved.
No upstream suite, feature lifecycle, looper journey, model review,
installed-host journey, efficacy test or cost benchmark ran in this update
check.

### Candidate Adoption Ledger — v9.1.12

| ID | Disposition / existing coverage | Reopen when |
| --- | --- | --- |
| AF9112-DOC1 | **Adopted: documentation only**, this supplement, catalogue and generated index; no new survey or operating surface. | A new pin or contrary source evidence changes the record. |
| AF9112-SK1 | **No Skill change.** The adaptive-verification alternative list (properties/differential/fuzzing/mutation/integration) maps to named local surfaces: [reflective-review](../skills/reflective-review/SKILL.md) owns evidence tiers and risk escalation; [reflective-implement](../skills/reflective-implement/SKILL.md) owns proportionate verification; the old-bytes differential driver in the 2026-10-01 advisory pass already runs the mutation/differential class; [reflective-spec-plan](../skills/reflective-spec-plan/SKILL.md) owns spec contracts; `spec-out`'s interview-then-contract flow restates [reflective-brief](../skills/reflective-brief/SKILL.md). Upstream command names, schema keys and prompt layouts remain upstream conventions. | A delivered local contract gap or consumer failure is demonstrated; upstream novelty alone is insufficient. |
| AF9112-RT1 | **No runtime adoption or new authority.** Prior AF9110-RT1, platform holds, runtime non-goal and adoption gates remain; unpinned `npx skills add` and unshipped `eval/`/`release/` paths are unchanged (AF-15/16/17 stands). | Separate owner authority, a local need, and relevant provisioned-host evidence exist. |

### Falsifiability and handoff

The 46-record diff inventory, read method/reference patches, unchanged
issue-owning blobs and existing local contracts suffice for this bounded
documentation decision. They do not establish verification effectiveness or
spec-out quality — these are prompt policies, not measured mechanisms. A new
source repair or an authorized host reproduction can change a corresponding
finding, without rewriting the historical receipt. Documentation validation
establishes discoverability and record consistency only; it cannot clear
runtime holds.

## Agentflow 10.0.4 delta — 2027-01-01

**What would a push disclose if the final files look safe?** A recipient can
read a note in an earlier commit even after a later commit deletes it.
[Who would receive the deleted note?](../02-engineering/test-designer.md#who-would-receive-the-deleted-note)
adds that case to Test Designer. No change to Skills, routing or runtime.

### Evidence Actually Checked

`git ls-remote` resolved the original repository's tags to the commits below.
The [comparison from 9.1.12](https://github.com/agfnow/agentflow/compare/1e9fc320f6363adb34139563809d4735b34b6845...2fe453fbb32fae0b2ecb8d3b963e60f6802a6ec1) lists 108 file changes, including two renames (checked 2027-01-01).
The changed paths matched the source archives when counting both sides of
each rename. Review covered selected guides, implementations and test
assertions, not every changed line. These are comparison points, not required
upgrade steps.

| Core revision | What distinguishes it? |
| --- | --- |
| [9.1.12 · `1e9fc32`](https://github.com/agfnow/agentflow/blob/1e9fc320f6363adb34139563809d4735b34b6845/skills/agentflow/assets/.agentflow/ag.json#L1-L12) | Previous survey baseline. Settings schema 14. |
| [9.2.5 · `1e1baa1`](https://github.com/agfnow/agentflow/blob/1e1baa14657e9358cf58c3503384a89574a3b642/skills/agentflow/assets/.agentflow/ag.json#L1-L23) | Already schema 15. The [delivery guide](https://github.com/agfnow/agentflow/blob/1e1baa14657e9358cf58c3503384a89574a3b642/skills/agentflow/references/delivery.md#L74-L82) already asks the host to inspect every outgoing commit (checked 2027-01-01). |
| [10.0.4 · `2fe453f`](https://github.com/agfnow/agentflow/blob/2fe453fbb32fae0b2ecb8d3b963e60f6802a6ec1/skills/agentflow/assets/.agentflow/ag.json#L1-L23) | `main`, HEAD and the peeled `agentflow-v10.0.4` tag agreed. Still schema 15, now with `assist-mode` and `writing-guide`. Both 9.2.5 and 10.0.4 default automatic commits and pushes to on. Defaults do not confer permission. |

The [release](https://github.com/agfnow/agentflow/releases/tag/agentflow-v10.0.4) was published 2026-12-31 (checked 2027-01-01).
All 63 files in `agentflow-10.0.4.zip` matched the relative paths and bytes
under `skills/agentflow/` at that commit, including hidden files. ZIP SHA-256:
`e04f0ba38f937e4c7441f6b1da74fcaa38c8251988cbb43996398866a673b896`.
That identifies the download, not a user's installed or loaded copy.

**Which update?** The [maintainer's guide](https://github.com/agfnow/agentflow/blob/2fe453fbb32fae0b2ecb8d3b963e60f6802a6ec1/README.md#L17-L23) says Git and plugin installs tracking the original source move to v10 when updated. For v9 it points to [agentflow-v9](https://github.com/agfnow/agentflow-v9/blob/df7e62f96eb1eb18a50dbe2b800e25d3c9548e66/README.md#L1-L3), also labeled 9.2.5 but with a different update source (checked 2027-01-01).
A [migration check](https://github.com/agfnow/agentflow/blob/2fe453fbb32fae0b2ecb8d3b963e60f6802a6ec1/skills/agentflow/scripts/migrate.js#L19-L42) can report `current` before reading notebook history. It covers settings and Git exclusion of the owner marker, not [startup instructions, hooks or queue conversion](https://github.com/agfnow/agentflow/blob/2fe453fbb32fae0b2ecb8d3b963e60f6802a6ec1/skills/agentflow/references/migration.md#L3-L5).
For new projects, [9.2.5](https://github.com/agfnow/agentflow/blob/1e1baa14657e9358cf58c3503384a89574a3b642/skills/agentflow/scripts/init.js#L30-L35) consults the environment when no language is supplied. The [10.0.4 test](https://github.com/agfnow/agentflow/blob/2fe453fbb32fae0b2ecb8d3b963e60f6802a6ec1/skills/agentflow/scripts/init.test.js#L349-L357) expects `zh-tw` across three environment settings (checked 2027-01-01). This says nothing about translating existing notes.

#### Which commits would the recipient get?

The [Git guide](https://github.com/agfnow/agentflow/blob/2fe453fbb32fae0b2ecb8d3b963e60f6802a6ec1/skills/agentflow/references/git.md#L15-L25) distinguishes permission to send code from permission to share records with each actual recipient, including records at old paths (checked 2027-01-01).
Two different paths illustrate why this matters:

- [Ordinary inspection](https://github.com/agfnow/agentflow/blob/2fe453fbb32fae0b2ecb8d3b963e60f6802a6ec1/skills/agentflow/scripts/delivery.js#L5-L39) checks a supplied linear history commit by commit. For `.agentflow` or the configured directory, the [add-then-delete test](https://github.com/agfnow/agentflow/blob/2fe453fbb32fae0b2ecb8d3b963e60f6802a6ec1/skills/agentflow/scripts/notebook.test.js#L235-L250) expects missing permission and the string `"true"` to fail. Boolean `true` yields counts. The helper neither obtains consent nor pushes (checked 2027-01-01).
- [Feature delivery](https://github.com/agfnow/agentflow/blob/2fe453fbb32fae0b2ecb8d3b963e60f6802a6ec1/skills/agentflow/scripts/feature-merge.js#L171-L197) rechecks the destination before invoking Git. The [redirect test](https://github.com/agfnow/agentflow/blob/2fe453fbb32fae0b2ecb8d3b963e60f6802a6ec1/skills/agentflow/scripts/feature-merge.test.js#L738-L763) expects a destination error and unchanged remote tips. After restoring the destination and renewing permission it compares the first tip with local `main` and the second with its original value (checked 2027-01-01).

Neither assertion set proves that no send was attempted. The TeaPrompt
example adds a final code-only commit, an allowed control and an observation
of both the request and the actual ref changes. It does not describe an
end-to-end test run against Agentflow.

#### Can a verified receipt leave a decision open?

Yes. The [restart test](https://github.com/agfnow/agentflow/blob/2fe453fbb32fae0b2ecb8d3b963e60f6802a6ec1/skills/agentflow/scripts/notebook.test.js#L322-L349) expects a verified receipt for `A-002` after checking local `HEAD`, yet the next intake still reports `Q-002-1` unanswered (checked 2027-01-01).
The [ordinary check](https://github.com/agfnow/agentflow/blob/2fe453fbb32fae0b2ecb8d3b963e60f6802a6ec1/skills/agentflow/scripts/notebook.js#L226-L240) checks the supplied digest, [round structure](https://github.com/agfnow/agentflow/blob/2fe453fbb32fae0b2ecb8d3b963e60f6802a6ec1/skills/agentflow/scripts/rounds.js#L48-L62) and stable reread. `--head` adds local notebook blob equality; `--released` checks that the owner marker is absent.
[Separate assertions](https://github.com/agfnow/agentflow/blob/2fe453fbb32fae0b2ecb8d3b963e60f6802a6ec1/skills/agentflow/scripts/notebook.test.js#L252-L278) expect plain verification to succeed before either extra check passes. The [record guide](https://github.com/agfnow/agentflow/blob/2fe453fbb32fae0b2ecb8d3b963e60f6802a6ec1/skills/agentflow/references/records.md#L29-L37) explicitly allows receipts for pending updates (checked 2027-01-01).
In a [handoff](../AGENT_KNOWLEDGE_CONSTRAINTS_AND_ACCEPTANCE.md#worked-reference-what-survives-a-session-cleanup),
keep the save closed and the decision open. Match the answer and deliverable
to the request before accepting the work. None of these checks proves a push.

#### Did the split settle the earlier failures?

The [separate queue Skill](https://github.com/agfnow/agf-looper/blob/d4fbad4cca2bbe4bb3d03da0d59fe1734876a11b/skills/agf-looper/SKILL.md#L1-L8) labels itself 10.0.0, not the core release number (checked 2027-01-01).
It can [record a blocked review](https://github.com/agfnow/agf-looper/blob/d4fbad4cca2bbe4bb3d03da0d59fe1734876a11b/skills/agf-looper/scripts/looper.js#L672-L685). The [pass check](https://github.com/agfnow/agf-looper/blob/d4fbad4cca2bbe4bb3d03da0d59fe1734876a11b/skills/agf-looper/scripts/looper.js#L337-L355) considers the latest success, source and outstanding reviews. [Cleanup](https://github.com/agfnow/agf-looper/blob/d4fbad4cca2bbe4bb3d03da0d59fe1734876a11b/skills/agf-looper/scripts/looper-cleanup.js#L48-L55) requires every retained ordinary review to be complete or cancelled, with a result and no errors.
That difference does not show whether the [9.1.6 synthetic history](#reproduced-cleanup-state-inconsistency)
can arise and persist through a complete standalone run. On macOS,
[ordinary finish](https://github.com/agfnow/agentflow/blob/2fe453fbb32fae0b2ecb8d3b963e60f6802a6ec1/skills/agentflow/scripts/notebook.js#L145-L185) retires the marker locally, but the [feature path](https://github.com/agfnow/agentflow/blob/2fe453fbb32fae0b2ecb8d3b963e60f6802a6ec1/skills/agentflow/scripts/feature-common.js#L84-L94) still checks Trash access (checked 2027-01-01).
The [earlier incomplete run](#separate-incomplete-feature-path) remains
`INCOMPLETE_HOST_PRECONDITION`, not a result for this release.

### Panel Consensus

Four parallel, read-only reviews of the proposal against TeaPrompt `e0035e6`
returned **AGREE WITH CHANGES**. All saw the same evidence and proposed
direction. This was a critique, not a blind comparison or four replications.
Study the checks and adopt one illustration, not the software.

#### Required Wording Changes

| Perspective | Question that changed the recommendation or wording |
| --- | --- |
| Scope and readership | Would a reader with only the installed Skill see the example? No. Its authority rules must stand alone. The [merge example](../02-engineering/test-designer.md#did-the-merge-wait-for-approval) already catches a substituted commit, so keep the tip fixed when changing permission or recipient. |
| Git test design | Could a last-commit check pass the upstream example? Yes, the deletion is last. End with a code edit and distinguish deliberate holds from failed attempts. |
| Handoff | Could a real receipt coexist with unfinished work? Yes. Show the unanswered question, not just the weaker pre-commit check. |
| Release evidence | Does a matching ZIP establish which version the host ran? No. Identify each source separately and preserve the earlier limits. |

#### Shared Findings

The [portable risk Skill](../skills/reflective-risk/SKILL.md#rules) already
requires authorization for this work and binds external effects to exact
parameters and scope. The gap is a test example, not a missing duty.
For reviews, [deriving a counterexample before reading the author's case](https://github.com/agfnow/agentflow/blob/2fe453fbb32fae0b2ecb8d3b963e60f6802a6ec1/skills/agentflow/references/accept.md#L17) and [pairing a fresh variant with a legitimate control](https://github.com/agfnow/agentflow/blob/2fe453fbb32fae0b2ecb8d3b963e60f6802a6ec1/skills/agentflow/references/verification.md#L7) are upstream guidance (checked 2027-01-01).
TeaPrompt already illustrates [initial judgment before seeing a verdict](../04-agent/review-rating-fix.md).
No comparison here measured review quality.

#### Disagreements / Residual Risks

[INFERENCE] The strongest case for keeping everything in the survey is that
the merge example already checks identity. But a checker could enforce the
approved commit ID exactly and still publish a note in its ancestry to the
wrong recipient. The handoff example, by contrast, already asks which part
of the request remains open. No installation, upstream tests, live delivery,
concurrency or cross-platform recovery was exercised in this comparison.

### Candidate Adoption Ledger — v10.0.4

| ID | Candidate | Decision and evidence | Reopen when |
| --- | --- | --- | --- |
| AF1004-DOC1 | Publication example and source refresh | Adopted in Test Designer, this supplement, the catalogue and generated index. A final diff omits earlier disclosures. | Another example catches both the historical note and a redirected recipient, or the source changes. |
| AF1004-SK1 | New approval, review or handoff rule | Not adopted. Existing scope and [acceptance distinctions](../AGENT_KNOWLEDGE_CONSTRAINTS_AND_ACCEPTANCE.md) cover the duties. | A standalone consumer can follow the contract yet treat a changed recipient as authorized or close a pending decision on a save receipt alone. |
| AF1004-RT1 | Automatic publishing or queue integration | Not adopted. Execution and recovery belong to the host. Prior holds stand. | A demonstrated local need, explicit owner authorization and relevant host evidence, including blocked → pass → cleanup and genuinely unsettled controls. |

### Falsifiability and checks

A last-diff check, a check of the remote name alone and an unconditional
refusal must each fail a different case. A rejected send or a reverted update
must not count as a hold.

A local Git demonstration with two bare receivers and file transport only
matched all four expected traces and detected all seven counterexamples:
last commit only, remote name only, blanket refusal, rejected push, reverted
update, queued request and timeout. After the approved push, A could read
the deleted note at `main~2`. The driver simulated approval decisions,
queueing and timeout; it did not run Agentflow.

The engineering prompt and composer tests cover the reading surface; the
link, record-hygiene and index checks cover discovery. They cannot establish
enforcement or reader outcomes.
