---
name: superpowers-methodology
description: Agent 技能方法論（obra/superpowers 摘要版）：技能先行觸發、腦力激盪→計畫→TDD→審查的開發流程與技能寫法規則。
---

# Superpowers Methodology（摘要整理版）

上游：obra/superpowers（MIT，339,260★，2026-12-16 更新）。學方法不裝本體；本體是多 harness 外掛（Claude Code/Codex/Cursor/Hermes/Muse 等），我們取其流程與寫法規則。

## When to Use
寫新技能、規劃大型建置、或覺得 agent 跳步偷懶時：套用「技能先行」與分段流程。

## Prerequisites
無。我們已有技能庫與家規；本技能是方法對照，不取代既有流程。

## Procedure
1. **技能先行**：任何回應或動作前先檢查有無適用技能（哪怕 1% 可能）；適用就先讀技能再動手，並宣告「用 X 技能做 Y」。澄清問題、查檔案都排在技能檢查之後。
2. **流程技能優先**：多技能適用時，先用流程類（brainstorming、systematic-debugging）定方法，再用實作類（frontend-design 等）執行。
3. **開發流程七步**：brainstorming（問出真正需求、分段呈現設計）→ writing-plans（切小任務、每步含檔案路徑與驗證）→ using-git-worktrees（隔離工作區、先驗測試基線）→ subagent-driven-development（每任務新 subagent＋逐項審查）或 executing-plans → test-driven-development（RED-GREEN-REFACTOR，先寫失敗測試）→ requesting-code-review（依計畫審查、嚴重度分級）→ finishing-a-development-branch（驗測試、給合併/PR/保留選項）。
4. **技能寫法**：frontmatter 只放 name＋description；description 以「Use when…」開頭寫觸發時機（不是摘要功能）；內文寫規則與紅旗表（常見藉口→事實對照），讓 agent 無法自我合理化跳過。
5. **反藉口清單**：把「這只是小問題」「先看一下檔案」「我記得這技能」列為紅旗——檢查技能永遠先於行動。

## Pitfalls
- 本體安裝會注入 SessionStart bootstrap 強制觸發，token 成本高；我們只學方法，不裝外掛。
- TDD「刪掉先寫的程式碼」在空間建置情境不完全適用；取其「先驗證基線、每步可驗」精神。
- description 寫成功能摘要會降低觸發率；必須寫觸發情境。

## Verification
實測：以其 frontmatter 規則掃描我們 91 個技能，52 個符合 name+description 標準格式、39 個非標準（多為舊摘要版格式）——寫法規則可直接套用改善觸發率（2026-12-17 實測）。
