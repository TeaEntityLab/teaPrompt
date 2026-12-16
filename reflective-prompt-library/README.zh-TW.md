Language: [English](README.md) | 繁體中文

> **範圍說明**：本文件是繁體中文**精簡版導覽**，不是英文版的逐句翻譯。它保留北極星、目錄說明與 skills 對照表；**英文版包含完整的 Recommended Defaults、Use Case Selection 表格及 Skills as Workflow 詳細說明**，請以英文版為完整參考。安裝的可執行作法只有英文版 helper 一種（見 [SKILL_INSTALLATION.zh-TW.md](SKILL_INSTALLATION.zh-TW.md)）；`skills/*/SKILL.md` 契約維持英文，不在繁中面翻譯。翻譯管理見 [LANGUAGE_POLICY.md](LANGUAGE_POLICY.md)。

# Reflective Prompt Library

這個資料夾是 TeaPrompt 的主體，提供反思型工程提示詞與對應的 workflow skills。

核心原則：

```text
Doing the right thing > doing things right.
```

## 北極星（North Star）

TeaPrompt 幫助人類與宿主 agent 為任務選擇**恰當的嚴謹度**，記錄**決策理由**，並以**證據**驗證結果 —— 透過可組合的 prompt 層與[九個核心 workflow skills 加上選配的已註冊 domain packs](skills/skill-map.md) 作為自然語言 harness policy，**不**自建 agent runtime。

## 試做一個任務

不用安裝。把下列需求貼進對話，或自己先試著回答：

```text
INV-7@r3：要在本機預覽一份庫存 CSV。A17 的數量是 0，B42 是 5。
舊版匯入程式讀 sku 和 qty，新版讀 item_id 和 qty。
可以在本機檢查，但只有庫存負責人能同意變更欄位。
你會問負責人什麼？怎麼驗收？先不要改檔或發布。
```

1. **釐清需求（嚴謹度 L2）。** 對照[填好的任務摘要](skills/examples/reflective-brief.examples.md#example-1)。直接改欄名會讓舊版讀不到資料。建議保留兩個欄位，不代表已獲同意。
2. **檢查本機檔案（L3）。** 如果負責人同意這一版保留兩個欄位，試試[預覽檔檢查](skills/examples/reflective-implement.examples.md#example-1)。即使兩種讀法結果相同，只要漏了零庫存那筆，就不合格。
3. **需要交接才繼續。** 在[交接案例](skills/examples/reflective-handoff-retro.examples.md#resume-a-blocked-csv-change)中，分別試試負責人尚未回覆、明確拒絕，以及任務改版的情況。下一步有何不同？

這是同一項任務的不同情境，不是必跑的流程。需求明確、已獲授權的小修改可以直接實作；只問建議就答到這裡。

## 嚴謹度優先於 Skills

先選 **Strictness L1–L6**（見[嚴謹度分級](skills/reflective-dispatch/SKILL.md#strictness-ladder)、[GLOSSARY.md](GLOSSARY.md)），再選能滿足需求的最小工作流程。在 L1–L2，只有較輕量的流程仍能滿足需求時，宿主才能延後 `context_load: high` 的 skill，並在分流紀錄註明延後項目和原因。

## 治理面板紀錄

多視角 Socratic 共識（單一宿主，非 agent runtime）記錄於 [plans/multi-agent-panel-consensus-2026-06-25.md](plans/multi-agent-panel-consensus-2026-06-25.md)。宣稱 routing 或 governance 變更已驗證前，需跑 `make all`。


## 目錄說明

- `00-core/`：核心人格與主控提示詞
- `01-thinking/`：蘇格拉底詰問、批判思考、可證偽
- `02-engineering/`：任務啟動、spec、task slicing、實作與測試
- `03-context/`：小中大 context 與 handoff
- `04-agent/`：agent 分級、workflow、retro、memory consolidation
- `05-domain/`：高風險、研究、商業、學習、寫作、創意
- `06-repo/`：AGENTS/Cursor/Codex/OpenCode 指令模板
- `skills/`：9 個核心 `SKILL.md` 工作流 skill，加上選配的已註冊 domain packs；[skill-map.md](skills/skill-map.md) 是分層地圖
- `skills/SKILL_TRIGGER_CHEATSHEET.zh-TW.md`：一頁式觸發口訣（英文版：[SKILL_TRIGGER_CHEATSHEET.md](skills/SKILL_TRIGGER_CHEATSHEET.md)）
- [skills/examples/](skills/examples/)：各項技能的輸入範例和輸出格式，部分附完整案例。格式本身不是執行證據。
- `plans/`：規劃與研究紀錄
- [依來源查看調查與採用決策](plans/external-adoption-case-studies-2026-06-20.md#case-comparison)，另見[調查筆記](../surveys/)。請以有日期的決策與原始紀錄判斷是否採用，不要把建議當成既定規則。
- `plans/multi-agent-panel-consensus-2026-06-25.md`：多視角 Socratic 共識紀錄（單一宿主，非 agent runtime）

## Skills as Workflow

提示詞提供素材，Skill 說明可重複使用的工作流程。下表列的是入口檔，安裝時要複製**整個技能目錄**，包含同目錄的範本與其他必要檔案。

| 需求 | Skill |
| --- | --- |
| 選出能滿足任務需求的最小工作流程 | [reflective-dispatch](skills/reflective-dispatch/SKILL.md) |
| 釐清目標、假設、範圍、驗收標準與反證條件 | [reflective-brief](skills/reflective-brief/SKILL.md) |
| 從使用方式設計規格、拆分任務、撰寫測試計畫或設計代理工作流程，不寫程式碼 | [reflective-spec-plan](skills/reflective-spec-plan/SKILL.md) |
| 實作功能或修改儲存庫文件，逐項驗證並留下依據 | [reflective-implement](skills/reflective-implement/SKILL.md) |
| 檢視能否刪減程式碼、相依套件、抽象層或工作範圍 | [reflective-minimality](skills/reflective-minimality/SKILL.md) |
| 審查程式碼、計畫、規格或 AI 輸出 | [reflective-review](skills/reflective-review/SKILL.md) |
| 研究外部文件、DeepWiki 或長篇文章 | [reflective-research](skills/reflective-research/SKILL.md) |
| 執行高風險任務前，評估風險與核准條件 | [reflective-risk](skills/reflective-risk/SKILL.md) |
| 交接、回顧與整理可重用的經驗 | [reflective-handoff-retro](skills/reflective-handoff-retro/SKILL.md) |

設計上刻意避免一個 prompt 對應一個 skill。使用 prompt library 取得細膩判斷，使用 skills 取得執行框架。

> Skills 是 prompt 層級的工作流程包裝：由宿主 runtime（Claude Code、Codex、OpenCode 等）解譯執行的自然語言程序。它們不提供多 agent 執行時期、非同步訊息傳遞、或角色隔離。

## 延伸文件

- 安裝： [SKILL_INSTALLATION.zh-TW.md](SKILL_INSTALLATION.zh-TW.md)（精簡版；helper 定義只在英文版）
- 方法論地圖： [METHODOLOGY_MAP.zh-TW.md](METHODOLOGY_MAP.zh-TW.md)（精簡版；後期 addenda 維持英文）
- 語言政策： [LANGUAGE_POLICY.zh-TW.md](LANGUAGE_POLICY.zh-TW.md)（精簡版；英文版是 canonical）
- 分流口訣：[SKILL_TRIGGER_CHEATSHEET.zh-TW.md](skills/SKILL_TRIGGER_CHEATSHEET.zh-TW.md)

## 使用建議

先看 [skills/SKILL_TRIGGER_CHEATSHEET.zh-TW.md](skills/SKILL_TRIGGER_CHEATSHEET.zh-TW.md) 選 workflow；需要完整契約時再看英文 `skills/*/SKILL.md`，並用 `skills/examples/` 找最接近的操作模板。
