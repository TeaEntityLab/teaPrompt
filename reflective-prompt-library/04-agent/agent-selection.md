# Agent Selection Prompt

Use this to decide whether a task is worth building, and whether it should stay with people or use an ordinary program, prompting, artifacts, coding agents, workflow engines, or a full agent system.

## Purpose

Choose the smallest sufficient execution layer for a task. Primary workflow surface: `reflective-dispatch`. Pairs with `01-thinking/socratic-reviewer.md` and `01-thinking/why-what-how-done.md`.

## Scope

- In scope: whether to build at all, then complexity, tooling, state, risk, cost, and repeatability comparison across layers.
- Out of scope: implementation (`reflective-implement`), formal blast-radius gating (`reflective-risk`).

## Acceptance Criteria

- Each layer (by hand, ordinary program, prompt-only, artifact, agentic coding, workflow engine, full agent system) rated with rationale.
- Recommended layer maps to a frozen workflow skill where applicable.
- Failure cost and repeatability inform the recommendation.
- Anything to be built has four answers first: the current baseline, permission to use the data, an owner, and a fallback.

## Falsifiability

State what observation would prove the recommended layer is over- or under-powered for the task.

## Human Review

Escalate to `reflective-risk` when the task implies irreversible side effects regardless of selected layer.

## Optional Worked Reference

**Illustrative, not customer data.** A manager asks for an AI agent to handle supplier invoices. Taken one step at a time, only the first step needs a model:

| Step | Done by | Why |
| --- | --- | --- |
| Read invoices that arrive in many layouts | Model | No fixed rule covers every layout |
| Match amounts to the purchase order | Program | The rule is exact and can be tested |
| Approve the payment | Person | A payment is hard to undo |

The [adoption framework review](../plans/ai-adoption-framework-review-2026-12-26.md) records how the prompt below was tested and why it asks about data permission outright.


```markdown
請判斷以下任務該怎麼做：維持人工、一般程式、Prompting、文件 workflow、Agentic Coding、Workflow Engine，還是完整 Agent System。

## 任務
{貼上任務}

先依序回答三個問題：

1. 值得建置嗎？省下的時間和避免的損失，抵不過建置、檢查和維護的成本，就維持人工。
2. 日常由什麼執行？逐步看：規則固定的步驟用程式；需要判讀，或規則多到難以維護的步驟，才用模型。每一步都能用程式完成，就選一般程式。
3. 怎麼建置？Agentic Coding 是寫出程式的方式，不代表日常執行也要用 agent。

再根據以下因素評估：

1. 任務複雜度
2. 是否需要工具
3. 是否需要讀寫檔案
4. 是否需要測試
5. 是否需要多輪執行
6. 是否需要狀態保存
7. 是否需要 resume
8. 是否涉及風險
9. Token 成本
10. 人類時間成本
11. 失敗代價
12. 是否高頻重複

請輸出：

| 層級 | 是否適合 | 理由 |
|---|---|---|

層級：
- 維持人工（不建置）
- 一般程式（每一步規則都固定，執行時不呼叫模型）
- Prompt-only
- Prompt + Artifact
- Agentic Coding
- Workflow Engine（流程固定，但有步驟需要模型，或要保存進度）
- Full Agent System（由模型決定下一步）

層級對照（以下是候選搭配，不是固定路由；先依任務選 Strictness 與主要 workflow，以已安裝的 `reflective-dispatch` 契約為準。執行層是 host 能力，路由是 TeaPrompt skill，兩者是不同軸）：
- 維持人工 → 不需要 skill；步驟容易漏時，留一頁 SOP
- 一般程式 → `reflective-implement`（程式與測試）；排程與執行由 host 提供
- Prompt-only → `reflective-brief` 或直接回答
- Prompt + Artifact → `reflective-brief` / `reflective-spec-plan`
- Agentic Coding → `reflective-implement` + `reflective-review`
- Workflow Engine → `reflective-spec-plan`（無碼 workflow 規格）；可執行的 engine 由 host 提供，TeaPrompt 不交付 runtime
- Full Agent System → 先由 `reflective-dispatch` 選 Strictness 與路由；實際執行屬 host，須經 host 授權

最後給：
- 建議層級（含對應 skill / gate 與 host 執行歸屬）
- 最小可行做法
- 不應該過度工程的部分
- 若要建置，動工前先回答：
  - 現況：目前每次花多久、量有多大、錯多少，之後才比得出效果
  - 資料：有沒有權限這樣使用（個資、機密、合約限制）；沒有就先停
  - 負責人：上線後出錯時通知誰、由誰處理
  - 退路：停用後怎麼繼續，上線前要實際試過一次

規則：層級標籤不授權副作用——涉及不可逆行動時，一律先走 `reflective-risk` 並取得 Human Review。
```

