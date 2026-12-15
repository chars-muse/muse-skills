---
name: responsive-image-pipeline
description: Responsive image pipeline for photo-heavy spaces (粉絲空間 photo wall, Stories, galleries): generate sized WebP/AVIF variants and tiny placeholders at ingest time, serve srcset/sizes with priority for above-the-fold images, lazy-load the rest. Use when image bytes dominate page weight or LCP.
---

# Responsive Image Pipeline（摘要整理版）

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`5d77c849`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


來源：lovell/sharp https://github.com/lovell/sharp （Apache-2.0，libvips 高速圖片處理；2026-12-13 查證 32,917 stars、最近 commit 2026-12-07）＋ johannschopplich/unlazy https://github.com/johannschopplich/unlazy （MIT，BlurHash/ThumbHash placeholder 與原生 lazy loading；查證 891 stars、最近 commit 2026-12-07）。ThumbHash 演算法本身出自 evanw/thumbhash（4,252 stars，但 2024-01 後未更新，經 unlazy 的實作使用，不單獨依賴原 repo）。安全檢查：未執行任何 install/test；sharp 以 npm optional dependencies 提供原生預編譯 binary，導入時須鎖定版本並檢查 lockfile；兩者皆不存取憑證。此為方法摘要，未安裝上游套件；真要導入空間時先確認執行環境（建置期/後端/海巡腳本）能跑原生模組，並量測前後位元組數。

## When to Use

- 照片型空間（粉絲空間 照片牆、限動、動態配圖）首屏圖片位元組數或 LCP 被量測證明是瓶頸時（先走 performance-optimization 的量測流程）。
- 海巡抓到新照片要入庫時：在寫入當下就產生縮圖變體，而不是每次顯示才即時縮放。
- 頁面捲動時圖片一張張跳出、版面抖動（CLS）時。

## Prerequisites

- 原圖來源與儲存位置明確（入庫流程有一個「處理新圖」的步驟可以掛管線）。
- 每張圖的記錄能多存：變體 URL 清單、寬高、placeholder 字串（ThumbHash 約 25 bytes）。
- 先有首屏預算共識（例：首屏圖片 ≤8 張、≤1.5MB），管線的產出要能對照預算驗收。

## Procedure

1. **入庫時產生變體（sharp）**：每張原圖產生多寬度版本（例 320/640/960/1280，依版面欄寬決定，不要產用不到的尺寸）；格式 AVIF + WebP + JPEG fallback；`autoOrient` 處理 EXIF 方向後移除其餘 EXIF；不放大（原圖比目標寬度小就跳過該尺寸）；品質用感知參數（WebP q≈75–82、AVIF q≈50–60 起步，逐張抽查）。
2. **產生 placeholder**：用 ThumbHash（或 BlurHash）把縮小圖編成約 25 bytes 字串存進記錄；前端先渲染模糊預覽，圖載入後淡入替換，避免白閃與跳版。
3. **前端標記正確**：`<img>` 給 `srcset`（各寬度變體）+ `sizes`（依欄寬，如 `(max-width: 600px) 50vw, 320px`）+ 明確 `width`/`height`（或 aspect-ratio）防 CLS；用 `<picture>` 做格式選擇。
4. **載入優先序分流**：首屏第一批圖 `loading="eager"` + `fetchpriority="high"`；其餘 `loading="lazy"` + `decoding="async"`。unlazy 的 dev-mode LCP 警告就是防「把 hero 圖誤設 lazy」——首屏圖永遠不 lazy。
5. **分批載入維持**：管線解決「每張多重」，分批/虛擬化解決「同時幾張」（見 list-virtualization）；兩者一起用，首批數量守預算。
6. **量測驗收**：記錄改版前後首屏請求數、圖片總 MB、LCP、CLS；變體平均大小與原圖對照；抽查 placeholder 是否先於原圖出現。

## Pitfalls

- 不要把 LCP/首屏主圖設 lazy，會直接拖慢 LCP。
- AVIF 編碼慢：放在入庫/背景處理，不要在使用者請求當下即時轉。
- placeholder 的 data URI 會增加 HTML 位元組：ThumbHash 夠小才划算，不要用大張 base64 縮圖當 placeholder。
- 已是 CDN 優化過的圖不要無腦重壓；先量測再決定是否進管線。
- 動畫 GIF/WebP、透明 PNG 要保留對應格式處理，不要一律轉 JPEG 丟失透明與動畫。
- sharp 是原生模組：Muse 空間若不能引入原生套件，管線跑在海巡/同步腳本端產出變體，空間只讀變體 URL，不要硬塞進前端 bundle。

## Verification

- 每張入庫圖：變體清單齊全、placeholder 可解碼、寬高與實際檔案一致（抽查 5 張）。
- 首屏：圖片請求數與總 MB 在預算內，LCP/CLS 改版前後數字寫進報告。
- 手機尺寸實看：捲動時 placeholder 先出現、圖片淡入不跳版、點開大圖載的是大尺寸變體不是縮圖放大。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
