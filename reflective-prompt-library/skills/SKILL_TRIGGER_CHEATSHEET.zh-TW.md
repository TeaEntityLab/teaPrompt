Language: [English](SKILL_TRIGGER_CHEATSHEET.md) | 繁體中文

> **翻譯一致性說明**：本文件為繁體中文翻譯，可能與[英文版](SKILL_TRIGGER_CHEATSHEET.md)存在差異。完整、權威的內容請以英文版為準。翻譯管理見 [LANGUAGE_POLICY.md](../LANGUAGE_POLICY.md)。

# Skill 觸發口訣（速查版）

這份是 9 個 **core** workflow skills 的一頁式選用指南；可選的 host-invoked domain packs 見下方[領域包](#領域包host-直接呼叫不屬於核心路由)一節。

> **輸出慣例**：精簡的交付規格應放在 Module Contract 的 `Output:` 欄位。僅當 skill 產生實質的輸出範本（例如 markdown 區塊、多欄位結構）時，才額外加入獨立的 `## Output` 區段。具有程序步驟（before/during/after）的 skill 通常不需要獨立的 Output 區段。

Skill 契約語言：
- 九個 core `skills/reflective-*/SKILL.md` 以**英文**為權威；registered domain packs 不屬於 core 分流。完整 domain-pack 契約見各 pack 的 `SKILL.md` 與 [skill-map.md](skill-map.md#registered-domain-packs-not-core-routing)；本繁中 cheatsheet 與 [GLOSSARY.md](../GLOSSARY.md) 供 L1–L2 分流與成本決策，不取代完整 skill 契約。

分流公平性說明：
- 各 skill frontmatter 含 `context_load: low|medium|high`，供成本敏感分流。
- 下面的觸發提示只是範例，不是必要措辭。
- 相近意圖即使措辭不同，也應該獲得相近的分流結果。
- 允許快速關鍵字分流，但不能因此對相近意圖靜默降低品質。
- ROUTE-002 檢查既有繁中案例，不能證明所有說法都能公平分流。完整技能契約仍以英文 `SKILL.md` 為準。
- 在嚴謹度 L1–L2，只有較輕量的流程仍符合意圖、風險限制、驗收標準與明確要求時，才可延後 `context_load: high` 的技能。在 `Enhancements Available` 逐項註明延後的技能與理由。

若任務包含外部內容、工具輸出、entity-like records 或有副作用的行動，請把 `04-agent/runtime-trust-boundary.md` 作為所選 skill 的輔助檢查鏡頭。


邊界速查（ROUTE-002 holdout + ROUTE-003 adversarial）：
- **僅規劃不寫程式** → `reflective-spec-plan` — 工單、驗收標準或 rollout 計畫且明確不要改程式。
- **非正式環境審查** → `reflective-review` — 審查 PR/diff 可讀性或 regression，且明確排除正式環境風險評估。
- **已核准規格落地** → `reflective-implement` — 在 repository 實作或落地已核准 spec；不是僅規劃。
- **規劃前先釐清** → `reflective-brief` — 在 PRD/工單前先收窄 scope 或對齊利害關係人。
- **研究不是釐清** → `reflective-research` — 多視角辯論或來源查證，不是 goal clarification。
- **小修不是審查** → `reflective-implement` — repo 內小 patch，不是 diff review。
- **正式環境風險不是一般審查** → `reflective-risk` — auth/production/billing 變更需要 risk gate。
- **重複性且有客觀判定** → 主 workflow + `verifier/test` artifact（Acquisition L3）— 除非需要 prompt 做不到的保證，才升級到 runner。
- **文件修訂不是審查** → `reflective-implement` — 依驗收標準修訂 repo 內文件或內容；僅評論仍走 `reflective-review`。
- **原型／spike（標準邊做邊浮現）** → 先 `reflective-brief` — 把 spike 定義成可證偽的問題加上 timebox，再以可拋棄產物標記走 `reflective-implement`；方向穩定後才進 `reflective-spec-plan`。
- **既有計畫／規格審查（R13）** → `reflective-review` — 以審查動詞針對既有 spec、plan、PRD 或 roadmap 的請求走審查；撰寫、落地實作、目錄查詢、最小化詞彙與正式環境／安全風險仍維持各自路由。

## `reflective-dispatch`

何時用：

- 先分流，不確定用 prompt 還是 workflow
- 任務混合規劃、實作、風險
- 任務包含外部資料、工具結果或行動權限問題

- 「這個函式庫的 session handoff 由哪個 skill 處理？」
- 「這個函式庫任務該由哪個 workflow skill 執行？」
- 「handoff retro 由哪個 reflective workflow skill 涵蓋？」
- 「純路由的混合意圖適合哪個 reflective workflow skill？」
- 「純路由的混合意圖該由哪個 reflective workflow skill 處理？」

不要用在：

- 任務已明確只需單一 skill
- 只需最終執行，無需分流決策

L1 快速路徑：

- Strictness 為 L1、任務瑣碎，且沒有高風險、信任邊界或副作用授權訊號時，直接回答並附完整十欄路由軌跡（值可精簡），不必另走 `reflective-brief`。任一訊號不明確時，改走 `reflective-brief`。

## `reflective-brief`

何時用：

- 需求模糊，需要先定義 goal/scope/acceptance
- 需要先釐清 goal、scope、assumptions、acceptance criteria。
- 規劃前需要定義 failure conditions 與 falsifiability。

- 「寫 PRD 前先收斂範圍與假設。」
- 「選架構前先對齊 stakeholder。」
- 「寫工單前先對齊 stakeholder 目標。」
- 「先把目標講清楚，再決定要不要拆成工單。」

不要用在：

- 已有完整 spec 且可直接執行
- 任務僅為快速事實查詢

## `reflective-spec-plan`

何時用：

- 需要 spec、usage-first、task slicing
- 要從 spec 設計嚴謹 Test Plan，但不寫實作程式碼
- 需要規劃工具 gate、權限邊界或副作用
- 只設計可恢復 workflow、state model 或 orchestration plan，不寫 runtime code
- 「從已核准 spec 開 tickets，但不要實作。」
- 「規劃已核准 spec，但不要更動 repo。」
- 「從已核准 spec 草擬 rollout plan，但不要編輯 repo。」

- 「寫 tickets 與驗收條件，但不要動 repo。」
- 「只在紙上比較兩個 API 設計，不要實作。」
- 「在紙上比較 API 設計，不要動 repository。」
- 「在紙上比較 API 設計選項，不要動 repository。」
- 「兩個 API 方案只做紙上對照，不寫實作。」
- 「把規格整理成文件，程式先不要動。」
- 「設計 handoff workflow 規格，但不要寫 runtime code。」
- 「把這個想法拆成工單並附驗收標準，先不要實作。」

不要用在：

- DoR 不足（先回 `reflective-brief`）
- 僅是批判現有 plan → 用 `reflective-review`
- 要新增可執行測試或修改程式碼 → 該階段用 `reflective-implement`

## `reflective-implement`

何時用：

- 要實作、除錯、重構並驗證
- 「在 repo 實作這個變更。」
- 「實作已核准 spec 到 repository。」
- 「把已核准的規格寫進 repo。」
- 「把已核准規格合併進程式庫。」
- 「用驗收標準與測試重構或除錯。」
- 「交付最小安全修補並附驗證。」
- 「在程式裡修補這個 trivial null check。」
- 「請直接改掉這個很小的空值檢查，並跑測試。」
- 「把重複的人工 release 檢查自動化成 repo 裡的確定性測試。」
- 「持續修到 test/auth 的每個測試都通過。」
- 「寫一個 bash 迴圈，重跑 agent 直到 verifier 通過。」
- 「一直改到整包測試都變綠。」

Minimality 訊號掃描（skill 內建）：

- 出現膨脹訊號（新 dependency、多餘檔案、新抽象層）時，編輯前先跑 skill 內 Minimality Signal Scan；爭議時升級到 `reflective-minimality`。

不要用在：

- 高風險尚未過 gate（先 `reflective-risk`）
- 需求仍然不明確 → 先走 `reflective-brief` 或 `reflective-spec-plan`

## `reflective-minimality`

何時用：

- 要避免過度設計、膨脹、樣板碼或不必要 dependency
- 要判斷是否可刪除、縮小、延後，或用 stdlib / native capability 解決
- 實作前需要 YAGNI / minimality / Ponytail-style gate
- 只想從 diff 裡找可刪的複雜度

- 「這個 module 可以移除哪些 dependency？」
- 「審查這個 module 的 dependency 移除。」

不要用在：

- 需求仍不清楚（先 `reflective-brief` 或 `reflective-spec-plan`）
- 簡化可能移除 security / privacy / auth / data-loss prevention / accessibility / compatibility / explicit requirements
- 需要完整 correctness review（應搭配 `reflective-review`）

## `reflective-review`

何時用：

- 要 review code / plan / spec / AI output
- 要審查既有計畫時，交付的是審查意見，不是新計畫（R13）。另擬計畫才走規劃；直接修改儲存庫則走實作。
- 要找出風險、regression、缺漏測試與證據品質問題
- 要檢查外部內容是否被當成資料而不是指令

- 「審查 README 的清晰度，不是安全性。」
- 「檢查 diff 的可讀性，不是 production 部署。」
- 「看 README 好不好懂，這次不評估安全。」
- 「merge 前檢查這個 patch 有沒有 regression。」

不要用在：

- 只是要產生第一版草稿
- 純實作且無審查要求

## `reflective-research`

何時用：

- 要做來源查證、DeepWiki 檢視、方法論盤點
- 要比較官方文件、第三方鏡像與社群分析
- 要判斷 prompt leak / mirror 是否可信、是否可移植，並比較官方文件與第三方 scaffold
- 要研究目前 workflow framework 或 orchestration pattern
- 多視角戰略重思（使用 skill 內 Optional Method: Multi-Voice Panel）
- 「用六個視角辯論是否合併這些 skills。」
- 「決定前先比較兩個函式庫的官方文件。」

不要用在：

- 完全 repo-local、不需要外部證據
- 僅為 repo-local dependency removal 或 anti-bloat → 用 `reflective-minimality`；僅紙上架構取捨 → 用 `reflective-spec-plan`

## `reflective-risk`

何時用：

- auth / privacy / money / deletion / prod 等高風險
- 需要 dry-run、rollback、approval gate 或 blast-radius 評估
- 工具行動可能受到不可信或不完整資料影響
- 「驗證 production auth 變更不會洩漏 secrets。」

不要用在：

- 低風險可逆任務
- 試圖以此取代正常的實作規劃

## `reflective-handoff-retro`

何時用：

- 要交接、復盤、沉澱規則
- 「這個 sprint 結束後做 lessons learned retro。」

不要用在：

- 還在進行中的實作主線
- 只需要程式碼審查結論

## 快速順序

先選嚴謹度。不確定時，按下列順序找出**一個主要工作流程**，再加上必要的檢查，不必逐項執行。

1. `reflective-dispatch`
2. `reflective-risk`（若有高風險或副作用權限訊號）
3. `reflective-brief` / `reflective-spec-plan`
4. `reflective-research`（若外部最新來源、來源查證、多視角綜合或 scaffold provenance 是關鍵證據）
5. `reflective-minimality`（若有膨脹、dependency、抽象層或 scope creep 風險）
6. `reflective-implement`
7. `reflective-review`
8. `reflective-handoff-retro`

不確定且低風險時：
- 優先選擇可見的向上分流（default-up），而不是靜默降級。
- 主動提示可加入的強化環節，例如測試、安全審查、效能檢查。

## 領域包（host 直接呼叫；不屬於核心路由）

- **可執行的一次性流程腳本** → `flow-control-generator` — 串接、pipeline、fan-out、DAG、把 agent CLI 步驟編排成腳本；純工作流程設計（不產腳本）仍走 `reflective-spec-plan`。
- **可執行的迴圈腳本** → `flow-loop-harness` — loop until、ralph、fix-until-green 搭配外部驗證器；若要的是主要工作流程上的 repo 內 `verifier/test` 產物，走上方的 Acquisition L3 速查。
- **為會產生外部效果的 agent 產生治理骨架** → `agent-governance-scaffold` — 分離提案／授權／效果／驗收四權、capability token、broker 收據、以租約為鍵的效果預算、憲法路徑；產出 host 執行的契約，本身不強制執行；高風險工件仍走 `reflective-risk`。
- **在治理之下端到端交付（軟體工廠／AI 原生 SDLC）** → `governed-delivery` — 自主或無人值守的交付執行，含閘門序列、oracle 清單、任務封包、失敗特徵退出、去相關驗證、證據帳本與具名驗收；產出 host 執行的交付契約組，本身不強制執行；副作用仍先走 `reflective-risk`。
- **為產品 repo 產生 agent 可驅動的驗證介面** → `verification-map-generator` — 在產品 repo 內產出 VERIFY.md + features/ 地圖 + 可選的鎖定驗收規格，讓全新 agent 能驗證並分類失敗（產品回歸／文件漂移／規格或 oracle 錯誤／harness 故障）；不是迴圈腳本（`flow-loop-harness`）也不是無碼測試計畫（`reflective-spec-plan`）。
- **以 headless 方式呼叫指定的 agent CLI** → `headless-agent-cli-contract` — 先做零成本清點探針，再產出各 provider 的呼叫配方（prompt 傳輸方式、權限旗標、輸出隔離、需剝除的 side-channel）；無非互動模式時輸出 `BLOCKED`；絕不自動核准擴權旗標。
- **需要盲測評分的 with/without-skill 試驗** → `arm-blinded-eval-harness` — 去除組別標籤、封存組別對照表、檢查洩漏、另記捨棄的呼叫。僅保證建構時的盲評設計；評分環境是否隔離、內容是否透露組別，須另行驗證。
- **檢查 repo 的 REQ/AC 驗收面完整性** → `acceptance-join-validator` — 每個 ID 都對到鎖定的可執行檢查；純靜態，不執行。
- **在基準任務集上比較有無使用 Skill 的結果** → `golden-benchmark-runner` — 成對評分並記錄干擾因素。每組只跑一次，只能看方向（`directional`）；重複結果一致才能稱為穩定（`stable`）。若連模型或環境也不同，須標為混合效果（`composite`），不能單獨歸因於技能。
- **檢查分流紀錄是否符合 Router Output Contract** → `router-trace-linter` — 欄位齊全、信心程度可解析、降級或延後有理由（R5/R7）、高風險需要人工審查（R4）。通過只代表紀錄符合要求，不代表選對流程。
- **工作流程選擇／函式庫路由** → 仍是 `reflective-dispatch`；本節不取代九技能 Fast Routing Rule。
