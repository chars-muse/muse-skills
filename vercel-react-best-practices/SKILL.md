---
name: vercel-react-best-practices
description: React/TypeScript performance rules for building or reviewing 使用者's spaces (粉絲空間 etc.): eliminate request waterfalls and bundle bloat first, then server/client fetching, re-renders, and rendering. Use when writing/reviewing React components or when a space loads slowly. Next.js-specific rules only apply if the stack actually is Next.js.
---

# Vercel React Best Practices（摘要整理版）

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
