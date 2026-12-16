Language: [English](README.md) | 繁體中文

> **範圍說明**：本文件是繁體中文**精簡版導覽**，不是英文版的逐句翻譯。完整、權威的內容請以英文版為準；`skills/*/SKILL.md` 契約維持英文，不在繁中面翻譯。翻譯管理見 [LANGUAGE_POLICY.md](reflective-prompt-library/LANGUAGE_POLICY.md)。

# TeaPrompt

TeaPrompt 是一套給 AI 協作工程使用的反思型 Prompt 與 Workflow Library。

核心原則：

```text
Doing the right thing > doing things right.
```



## 北極星（North Star）

TeaPrompt 幫助人類與宿主 agent 為任務選擇**恰當的嚴謹度**，記錄**決策理由**，並以**證據**驗證結果 —— 透過可組合的 prompt 層、九個核心 workflow skills 與可選的已註冊 domain packs 作為自然語言 harness policy，**不**自建 agent runtime。

**[免安裝，試做一個任務](reflective-prompt-library/README.zh-TW.md#試做一個任務)。** 新版庫存匯入程式要求不同的欄名，怎麼做才能讓舊版繼續使用？從這個例子看何時該問、怎麼驗收、哪一步必須先停下來。

## 查決策與範例

| 想知道什麼？ | 先看哪裡？ | 怎麼查證？ |
| --- | --- | --- |
| 交接後，接手的人可以照這則回覆改檔嗎？ | [交接流程](reflective-prompt-library/skills/reflective-handoff-retro/SKILL.md#handoff-workflow) | [判斷下一步是否正確](reflective-prompt-library/skills/examples/reflective-handoff-retro.examples.md#score-the-next-action)・[實測時出了什麼錯](reflective-prompt-library/plans/QUALITY_GATES_SUMMARY.md#task-outcomes) |
| 同一個需求用英文或繁中表達，都能分到正確的流程嗎？ | [如何保留未參與調整的題目](reflective-prompt-library/plans/ROUTING_CONTRACT.md#r8-holdout-before-tune) | [中英文配對結果](reflective-prompt-library/plans/QUALITY_GATES_SUMMARY.md#paired-language-results) |
| 調查過的做法，後來有採用嗎？ | [決策索引](reflective-prompt-library/PROJECT_KNOWLEDGE.md#decision-index) | [按來源查採用決定與理由](reflective-prompt-library/plans/external-adoption-case-studies-2026-06-20.md#case-comparison) |

在儲存庫根目錄，用關鍵字、技能名稱或案例編號查找：

```bash
python3 reflective-prompt-library/plans/prompt_composer.py --search 交接
```

這個指令只讀取檔案，依名稱、標題、內文的順序比對字串，不分大小寫。每類最多列出三筆「路徑:行號」。也可以試試 `INV-7` 或 `ROUTE-005`。查到研究紀錄後，請看當時的決定，別把建議當成現行規則。

## 導覽（Orientation）

第一次接觸？建議依序閱讀：

1. `README.md` — 北極星：TeaPrompt 是什麼、不是什麼。
2. [reflective-prompt-library/README.zh-TW.md](reflective-prompt-library/README.zh-TW.md) — 各層與如何組合。
3. [reflective-prompt-library/skills/SKILL_TRIGGER_CHEATSHEET.zh-TW.md](reflective-prompt-library/skills/SKILL_TRIGGER_CHEATSHEET.zh-TW.md) — 快速選出 workflow skill。
4. [reflective-prompt-library/METHODOLOGY_MAP.zh-TW.md](reflective-prompt-library/METHODOLOGY_MAP.zh-TW.md) — 各層背後的原則（精簡版；後期 addenda 見英文版）。
5. [reflective-prompt-library/SKILL_INSTALLATION.zh-TW.md](reflective-prompt-library/SKILL_INSTALLATION.zh-TW.md) — 將 skills 安裝進你的 agent host（精簡版；helper 定義只在英文版）。

維護者與治理操作者請改從 [reflective-prompt-library/06-repo/AGENTS.md](reflective-prompt-library/06-repo/AGENTS.md) 與 GLOSSARY 的 Governance Maintenance Playbook 開始。

## 治理與貢獻

- **貢獻指南：** [CONTRIBUTING.md](CONTRIBUTING.md)（英文）— 品質閘門、路由維護、`make all`
- **多視角共識紀錄：** [multi-agent-panel-consensus](reflective-prompt-library/plans/multi-agent-panel-consensus-2026-06-25.md)（六視角 Socratic 共識，Rounds 1–101）
- **維護手冊：** [GLOSSARY.md](reflective-prompt-library/GLOSSARY.md) — Governance Maintenance Playbook
- **驗證範圍：** `make all` 檢查儲存庫結構、連結、詮釋資料與既有分流案例。請對照[包含獨立保留集的分流結果](reflective-prompt-library/plans/QUALITY_GATES_SUMMARY.md#key-metrics)與[實驗紀錄](reflective-prompt-library/PROJECT_KNOWLEDGE.md#current-direction)。通過檢查不代表宿主照做，也不能證明整套 Skill 有效。

此 repository 包含：

- `reflective-prompt-library/`：可重用的提示詞文件（思考、規劃、實作、審查、研究、風險、交接）。
- `reflective-prompt-library/skills/`：精簡的 `SKILL.md` 工作流包裝。
- `reflective-prompt-library/plans/`：決策紀錄、研究檔案、eval fixtures 與延後的自動化候選。
- `reflective-prompt-library/SKILL_INSTALLATION.md`：Claude / Codex / Cursor / Antigravity / OpenCode 安裝說明（英文完整版；繁中精簡版見 `SKILL_INSTALLATION.zh-TW.md`）。
- `reflective-prompt-library/METHODOLOGY_MAP.md`：方法論分類與嚴格度分級地圖（英文完整版；繁中精簡版見 `METHODOLOGY_MAP.zh-TW.md`）。
- `reflective-prompt-library/LANGUAGE_POLICY.md`：語言政策（操作層英文 + 本地化 prompt source；繁中精簡版見 `LANGUAGE_POLICY.zh-TW.md`）。
- [調查目錄與採用決策](reflective-prompt-library/plans/external-adoption-case-studies-2026-06-20.md)在 `plans/`；[surveys/](surveys/) 另存參考筆記，不是操作規則。

## 快速開始

處理自己的任務時，可[依情境選提示詞](reflective-prompt-library/README.md#use-case-selection)，把提示詞區塊貼進對話，再換成你的需求。目標還不明確時，先用[任務啟動提示詞](reflective-prompt-library/02-engineering/task-start.md)。

也可以把整個 skill 目錄安裝到相容的路徑。不要只複製 `SKILL.md`，部分領域包還需要同目錄的 `TEMPLATES.md` 或 `ARTIFACTS.md`：

```text
.claude/skills/<skill-name>/
~/.codex/skills/<skill-name>/
.agents/skills/<skill-name>/
```

各平台安裝路徑請見 [Skill Installation Guide（繁中精簡版）](reflective-prompt-library/SKILL_INSTALLATION.zh-TW.md)，helper 定義以[英文版](reflective-prompt-library/SKILL_INSTALLATION.md)為準。
Workflow skill 觸發口訣請見 [Skill Trigger Cheatsheet（繁中）](reflective-prompt-library/skills/SKILL_TRIGGER_CHEATSHEET.zh-TW.md)。
方法論邊界請見 [Methodology Map（繁中精簡版）](reflective-prompt-library/METHODOLOGY_MAP.zh-TW.md)，後期 addenda 見[英文版](reflective-prompt-library/METHODOLOGY_MAP.md)。
語言規範請見 [Language Policy（繁中精簡版）](reflective-prompt-library/LANGUAGE_POLICY.zh-TW.md)，canonical 見[英文版](reflective-prompt-library/LANGUAGE_POLICY.md)。

## 推薦入口

- 分流先用 `reflective-dispatch`
- 釐清目標、假設、範圍、驗收標準與可證偽性用 `reflective-brief`
- 寫規格用 `reflective-spec-plan`
- 實作用 `reflective-implement`
- 審查用 `reflective-review`
- 高風險先走 `reflective-risk`

## 設計理念

TeaPrompt 將 prompts 與 workflows 分離：

- **Prompts** 提供細膩的判斷框架與可重用的措辭。
- **Skills** 提供可重複的執行流程——它們是 prompt 層級的工作流程描述，由使用者的 agent runtime 解譯執行，而非多 agent 編排層。
- **Plans** 保存研究、決策紀錄與延後的自動化候選，避免把 archive notes 誤當成目前的操作規則。

工作流層刻意使用數量少、可組合的 broad skills，而不是每個 prompt 對應一個 skill。

## License

MIT，見 [LICENSE](LICENSE)。
