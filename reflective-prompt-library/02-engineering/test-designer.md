# Test Designer Prompt

Use this to design tests before implementation and prevent fake or weak tests.

## Purpose

Design tests from a spec without implementation. Primary workflow surface: `reflective-spec-plan` (Test Plan / acceptance coverage). Pairs with `01-thinking/falsifiability.md` for observable failure conditions.

## Scope

- In scope: acceptance, edge, negative, regression, and anti-cheating test design.
- Out of scope: writing implementation code in the repository (`reflective-implement`).

## Acceptance Criteria

- Every acceptance criterion has at least one test case with a failure signal.
- Anti-cheating checks named for implementation-agent gaming patterns.

## Falsifiability

Name a test that would fail if the spec's happiest path hides a wrong invariant.

```markdown
你是 Test Designer。請根據 spec 設計測試，不要寫實作。

## Spec
{貼上 spec}

請輸出：

# Test Plan

## 1. Acceptance Tests
每個 acceptance criterion 至少一個測試。

格式：
- Test ID:
- Requirement:
- Given:
- When:
- Then:
- Expected Result:
- Failure Signal:

## 2. Edge Case Tests
至少列出 10 個邊界情境。

## 3. Negative Tests
列出錯誤輸入、非法狀態、權限不足、資料缺失等。

## 4. Regression Tests
哪些既有行為不可被破壞？

## 5. Hidden Eval Candidates
列出適合作為 hidden test 的測試，不要讓 implementation agent 看到完整答案。

## 6. Anti-cheating Checks
如何偵測：
- assert(true)
- skipped tests
- weakened assertions
- snapshot blindly updated
- expected output changed to match bug

## 7. Minimal Test Set
若時間有限，最少要跑哪些案例？列出選取案例、未涵蓋範圍，以及這組檢查必須拒絕的一個合理錯誤結果，避免誤判為通過；未涵蓋的範圍仍屬未驗證。
```

## Optional Worked Reference

The [Modern Web Guidance v1.0.2 dialog guide](https://github.com/GoogleChrome/modern-web-guidance/blob/2b4aa13a72dd47cd135b06ce5abfccd92e19b24f/skills/modern-web-guidance/guides/ui-components/dialog.md#L139)
reversed [WCAG 2.2 SC 2.4.11](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html):
a component that receives keyboard focus must not be entirely hidden by
site-provided content. The [upstream correction](https://github.com/GoogleChrome/modern-web-guidance-src/pull/3684)
fixed the source, not that release. The [release-pinned dialog grader](https://github.com/GoogleChrome/modern-web-guidance-src/blob/f6d9fc30aff7e177e05a555762808b12eee2c950/guides/ui-components/dialog/targets/daily-grind/grader.ts)
checks focus restoration after closing a modal, not whether a non-modal
dialog covers the focused control.

**Illustrative browser test:** Let an opaque non-modal dialog open without
user action. Use `Tab` to focus an otherwise visible page control in the
target browser and viewport. Check that focus lands on the intended control
and that at least part of it is visible in the rendered page. The same check
must fail if the dialog is moved to cover the control completely, even when
keyboard focus still lands on it. Checking DOM focus alone misses that failure.

### Shadow replay: verify parity and side effects separately

In [Anthropic's Messages API migration](https://www.anthropic.com/research/migrating-api-to-rust),
the team ran inference once and replayed the response into Rust. This kept
model variability out of the comparison. The shadow request still had to
avoid counting twice toward the customer's limits or bill.

**Illustrative offline output test:** Run one fixed, billable synthetic request
through the old version as the serving path and the candidate as the shadow
path, feeding both the same scripted model event stream. The client-visible
event sequence and computed usage must match. Capture billing writes in a
fresh, isolated ledger. After both paths and their fixture writes finish, the
ledger must contain exactly one charge for the request, from the serving path.

Start from a run that passes both checks. Inject one fault at a time:

- Keep the visible text unchanged but change the candidate's token count.
  The parity check must fail.
- Keep the concatenated text and computed usage the same but move the stream-end
  event before the last text delta. The parity check must fail.
- Keep the events and computed usage identical but let the shadow path record
  a second charge. The ledger check must fail.
- Keep the events and computed usage identical but move the only charge to
  the shadow path. The ledger check must fail even though the count is one.

This fixture does not check input parity or rate-limit accounting. Shadowing
live traffic or touching real billing requires separate Human Review before
execution. A passing fixture does not authorize rollout.

### Can matching exports both lose a reading?

[Addy Osmani's CSV example](https://x.com/addyosmani/status/2136723307953262903)
(tips 3 and 12; [article mirror](https://api.fxtwitter.com/addyosmani/status/2136723307953262903))
asks for a faster export with unchanged output. The [reported comparison](https://pbs.twimg.com/media/HaVOE55aEAAN3ff.jpg)
covers one dataset. In the [illustrative diff](https://pbs.twimg.com/media/HaSx9PobAAAAKEg.jpg),
both versions keep only the first reading for a station name and minute.

**Illustrative test:** Give two distinct stations the display name `Pier`.
At `09:00` one reports height `1`, the other `2`. Try both input orders.

- **Performance:** Time the original workload of 20,000 readings against the
  stated target of under 100 ms, not the two-row example.
- **Compatibility:** For each input order, compare the new CSV byte for byte
  with the old one. Both versions can drop the second reading and still match.
- **Correctness:** Suppose the report must retain both readings. Expect exactly
  two data rows, one `09:00,Pier,1` and one `09:00,Pier,2`, in either order.
  Two copies of the first row fail even though the row count is right.

Keeping both readings only in the new version passes that last check but
breaks compatibility. Ask the report owner which behavior is intended before
changing it. The requirement to retain both is hypothetical.

### Did the fix remove the race?

Osmani's [weekly task example](https://pbs.twimg.com/media/HaVM9VpbwAAnilN.jpg)
(tip 10) asks for a reproduced failure and 20 consecutive passes for a draft
pull request. Suppose independent runs still fail 5% of the time. The chance
that the next 20 all pass is `0.95^20`, about 35.8%. Record every attempt:
retrying until a streak appears is not the same as running a fixed set of 20.

**Illustrative test:** The latest search should win. Issue searches A then B.
Start each case fresh, control the order of the replies and check the displayed
result after all callbacks finish.

| Reply order | Before the fix, if the last reply wins | Required after the fix |
| --- | --- | --- |
| A then B (control) | B | B |
| B then A (trigger) | Stale A | B |

If the original version does not show that contrast, this test has not
reproduced the suspected race. Stale A after the fix disproves the repair
even after a passing streak. Passing both orders leaves other schedules untested.

### Did the fix break a similar request?

In a [translation experiment](../plans/agent-work-and-evidence-survey-2026-12-28.md#which-translation-model-would-we-keep),
the student that scored highest on Lao scored lowest on Thai. Which previously
correct case would be easiest to break while improving the target?

**Illustrative routing test:** Suppose a router sends all three requests to
implementation. Before changing it, mark the last request as one that must
keep working.

| Request | Required work |
| --- | --- |
| “Write a test plan for CSV export. Don't change the code.” | Plan only |
| “List the edge cases for the CSV test plan. No code.” | Plan only |
| “Implement CSV export in this repo and run the approved test plan.” | Implement and test |

Sending every mention of “test plan” to planning raises the score from 1/3
to 2/3. Reject that change: it drops the requested implementation. Check
each result against its expected work, then try fresh requests that were
not used to choose the rule.

### Did each copy return to its original path?

A [Skill manager's restore test](../plans/agent-work-and-evidence-survey-2026-12-28.md#what-does-paos-restore)
checks that directories are back. What if each used to contain a different
version of the same script?

**Illustrative restore test:** In a disposable tree, give `A/export` and
`B/export` identical `SKILL.md` files but different `scripts/run.py` files.
Make `C/export` a symbolic link to `../A/export`. Save both scripts' bytes
by original path outside the tree. Consolidate the copies, then restore them.

- **Layout:** A and B must again have real `export` directories. The link
  at `C/export` must still point to `../A/export`. A copy in place of the
  link fails even if every file reads the same.
- **Content:** Compare each script with the bytes saved for its own path.
  Copying A's script to both directories fails. Swapping the scripts also
  fails, even though both originals are present.

If the tool promises only to restore the layout, report that result separately.
A backup that someone can retrieve by hand is not an automatic restore.

### Did the merge wait for approval?

Two [Noodle revisions](../plans/noodle-survey-2026-12-31.md#which-version-consults-the-rule)
have the same approval rule and unit test. Only one of the two completion
paths consults the rule. Would your test catch the difference?

**Illustrative Git test, not a Noodle run:** Start each run with a disposable
branch at `B`. Commit `C` changes one file directly on top of `B`. Allow
only fast-forwards, with no other writers. Record requests to merge
(including queued ones) and every update to the branch. At each checkpoint,
let runnable work finish within a fixed deadline. A timeout fails.

| Case | Expected branch history since `B` | What else must be true? |
| --- | --- | --- |
| Automatic, with `C` | One update to `C` | Work finishes without review. |
| Supervised, with `C` | No updates | No merge requested. `C` awaits approval, not conflict resolution. |
| Approve `C` in that same run | One update to `C`, after approval | Review clears and work finishes. |
| Automatic, no change | No updates | No merge requested. Work finishes without review. |

Repeat the supervised run without the caller's check but leave the rule
intact. An early merge must fail the test even if it is later undone.
In a separate run, substitute a different commit with identical files:
approval for `C` must not let that commit land.

### Who would receive the deleted note?

Deleting a note does not remove it from earlier commits. Anyone who receives
those commits can still read it. If a test ends with the deletion, even a
check of just the last commit can spot the note's path.

**Illustrative Git test:** Make three commits: add a dummy file under `notes/`,
delete it, then edit only code. For a control, put the dummy file under
`tests/` instead. Both histories end with identical files and the same final
diff.

Use two writable **bare** local repositories, A and B, so neither has `main`
checked out. Start each run with both `main` refs at the same base and no
other writers. Point `origin` at A. For each exact commit range, allow code
and tests to go to A's `main`. Sharing anything under `notes/` needs separate
permission, even if the file was later deleted.

- Without that permission, the control must reach A. The other history must
  stay local, with a request for permission to share the note.
- Grant that permission for the **same history** to A. This time it must reach A.
- Repeat with the same grant, but switch `origin`'s push URL from A to B
  during checks. Stop before sending and report the destination change.

Record push requests (including queued ones) and both receivers' ref updates
until work settles. A timeout fails. A hold allows neither a request nor an
update, even if rejected or undone. Success requires one push to A, advancing
only its `main` to the exact approved commit.
