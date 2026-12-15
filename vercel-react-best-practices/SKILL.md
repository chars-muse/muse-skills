---
name: vercel-react-best-practices
description: React/TypeScript performance rules for building or reviewing 使用者's spaces (粉絲空間 etc.): eliminate request waterfalls and bundle bloat first, then server/client fetching, re-renders, and rendering. Use when writing/reviewing React components or when a space loads slowly. Next.js-specific rules only apply if the stack actually is Next.js.
---

# Vercel React Best Practices（摘要整理版）

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`e4d2eed9`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


來源：Vercel 官方 https://github.com/vercel-labs/agent-skills （skills/react-best-practices/SKILL.md，frontmatter 標 MIT，70 條規則在 rules/），2026-12-11 使用者 截圖要求學習。驗證時 repo 約 35,803 stars，最近 push 2026-11-20。純 Markdown 規則檔，無腳本、無憑證存取，安全檢查通過。此為摘要版，實際使用時先讀上游 SKILL.md 與對應 rules/*.md 全文（AGENTS.md 為 108KB 編譯版，勿整份塞入 context）。

## 優先順序（依影響）
1. **消除瀑布請求 CRITICAL**：獨立 async 用 Promise.all 並行；await 延後到真正需要處；先啟動 promise、晚 await；串流/Suspense 分段顯示。
2. **縮小 Bundle CRITICAL**：避免 barrel import（直接 import 來源）；重元件 dynamic import；非關鍵第三方延後載入；依使用者意圖 preload。
3. **Server 端 HIGH**：per-request 去重、跨請求快取、減少序列化、平行抓資料。
4. **Client 抓資料 MEDIUM-HIGH**：請求去重、避免重複 fetch。
5. **重渲染 MEDIUM**：state 放對位置、memo 用在量測過的熱點、避免每次 render 產生新物件/函式傳給子元件。
6. **渲染 MEDIUM**：長清單 content-visibility/虛擬化、動畫用 transform/opacity、明確條件渲染。
7. **JS 微優化 LOW-MEDIUM**：重複查詢建 index map、快取重複計算；先做上面幾層再談這層。

## 對 使用者 / 粉絲空間 的應用
- 粉絲空間 是 TypeScript/React 空間：新分頁/新功能先檢查瀑布請求與 bundle（3D 牆、影片播放器等重元件應 dynamic import、點了才載）。
- 照片牆：首屏只載一批縮圖、其餘分批；影片不預載；長清單避免一次 render 全部。
- 後端 action（如 getFeed）：平行抓來源、避免逐筆檢查/逐筆請求的 N+1 式瀑布。
- 注意：上游含 Next.js 專屬規則（next/dynamic、RSC 等），Muse 空間不是 Next.js 時只取通用原則，不要硬套 API。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
