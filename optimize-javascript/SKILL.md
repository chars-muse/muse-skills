---
name: optimize-javascript
description: Niche V8/Node.js hot-path optimization for JavaScript/TypeScript when profiling proves a tight loop, parser, or allocation/GC problem (e.g. a patrol/refresh script chewing many posts). Not for general page-load slowness, which is usually network/media/bundle — use performance-optimization and vercel-react-best-practices first.
---

# Optimize JavaScript（摘要整理版，小眾參考）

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
