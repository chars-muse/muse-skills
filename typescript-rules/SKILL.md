---
name: typescript-rules
description: TypeScript 45 條規則參考（pproenca/dot-skills typescript 摘要版）。寫/審 TypeScript 空間程式碼、型別錯誤、tsconfig、async 寫法時查對應類別。注意：多數是編譯器/型別效能，不是頁面載入效能；載入慢先用 performance-optimization 與 vercel-react-best-practices。
---

# TypeScript Rules（摘要整理版）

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
