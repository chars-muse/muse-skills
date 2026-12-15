---
name: typescript-rules
description: TypeScript 45 條規則參考（pproenca/dot-skills typescript 摘要版）。寫/審 TypeScript 空間程式碼、型別錯誤、tsconfig、async 寫法時查對應類別。注意：多數是編譯器/型別效能，不是頁面載入效能；載入慢先用 performance-optimization 與 vercel-react-best-practices。
---

# TypeScript Rules（摘要整理版）

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`81f7fdc4`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


來源：pproenca https://github.com/pproenca/dot-skills （MIT，skills/.curated/typescript/SKILL.md + references/ 45 條規則），2026-12-11 使用者 截圖要求學習。驗證時 repo 約 233 stars，最近 commit 2026-08-15（整庫 8,416 檔的大雜燴，只挑 typescript 技能，未整包安裝；截圖的 npx 安裝指令未執行）。typescript 技能本身純 Markdown、無腳本、無憑證存取。此為摘要版，實際使用時先讀上游 SKILL.md 與對應 reference 全文；其宣稱的加速百分比未經我們驗證，不要當實測數字引用。

## 八大類（依上游優先序）
1. **型別系統效能**：exported 函數寫明 return type、避免深巢狀 generic/大 union、conditional type 抽成命名 alias 供快取、interface 優先於 intersection、簡化 mapped type。
2. **tsconfig**：include/exclude 收窄、incremental、isolatedModules/isolatedDeclarations、erasableSyntaxOnly（Node type stripping）、project references（大型 codebase）；skipLibCheck 是取捨不是免費午餐，Muse 空間 tsconfig 由平台管，多半用不上。
3. **Async**：不要在 loop 裡逐一 await 獨立工作、Promise.all 並行、defer await 到真正需要時、避免多餘 async 包裝。（與 vercel-react-best-practices 瀑布請求原則重疊，以該技能為主。）
4. **模組**：避免 barrel import、循環依賴、控制 @types 引入、大模組 dynamic import、type-only import 用 import type。
5. **型別安全**：unknown 代 any、type guard、exhaustive check、strict null checks、noUncheckedIndexedAccess、const assertion、assertion function。
6. **記憶體**：清 event listener/timer、避免 closure leak 與全域狀態、WeakMap 存 metadata。
7. **執行期**：Set 查表、for-of、避免 loop 內 object spread、快取 property access。（與 optimize-javascript 熱路徑原則重疊，只在 profile 證實時用。）
8. **進階型別**：branded type、satisfies、template literal type。

## 對 使用者 / 粉絲空間 的應用
- 空間程式碼品質：unknown+guard 處理外部資料（Threads/IG 回傳）、exhaustive check 處理成員/媒體型別、避免 any 擴散。
- 不要拿它解照片牆轉圈：那是媒體/請求量問題，已由 performance-optimization 處理。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
