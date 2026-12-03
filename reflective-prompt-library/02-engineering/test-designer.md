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
