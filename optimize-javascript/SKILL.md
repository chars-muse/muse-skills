---
name: optimize-javascript
description: Niche V8/Node.js hot-path optimization for JavaScript/TypeScript when profiling proves a tight loop, parser, or allocation/GC problem (e.g. a patrol/refresh script chewing many posts). Not for general page-load slowness, which is usually network/media/bundle — use performance-optimization and vercel-react-best-practices first.
---

# Optimize JavaScript（摘要整理版，小眾參考）

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`2749c387`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


來源：webpro（Knip 作者 Lars）https://github.com/webpro/skills （ISC，skills/optimize-javascript/SKILL.md），2026-12-11 使用者 截圖要求學習。驗證時 repo 僅約 18 stars（低，但作者為知名 JS 工具作者、內容對題），最近 push 2026-12-08。單一純 Markdown 檔，無腳本、無憑證存取，安全檢查通過。此為摘要版，實際使用時先讀上游 SKILL.md 全文。

## 核心原則（V8 快路徑）
1. 物件形狀一致：同屬性、同順序、不用 delete。
2. 型別穩定：函式參數不要混型別呼叫。
3. 減少配置：每個 {}、[]、spread 都是 GC 工作，熱路徑重用/避免中間陣列。
4. 簡單操作優先：indexOf/slice 掃描勝過 regex/split（簡單情境）、includes/startsWith 先擋掉不匹配。

## 工作流程
- benchmark 前確認機器狀態（電源、CPU 空閒、磁碟），條件不穩就停下來報告，不要拿噪音數字做決定。
- 先 profile 代表性工作量、驗證輸出等價，再改；只保留量測證明或漸近複雜度更好的改動。
- 避免 barrel files（index.ts 全 re-export）膨脹模組圖、拖慢啟動/載入。

## 對 使用者 / 粉絲空間 的應用（有限）
- 粉絲空間 轉圈主因是媒體載入與請求瀑布，不是 V8 熱路徑；本技能不解決那類問題。
- 適用場景：海巡/更新腳本大量解析貼文、翻譯佇列、去重比對等 CPU 熱點被 profile 證實時，再用形狀一致、減少配置、簡單掃描等手法。
- 不要為了微優化犧牲可讀性；沒量測證據不套用。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
