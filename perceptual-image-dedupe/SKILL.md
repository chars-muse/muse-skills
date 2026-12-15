---
name: perceptual-image-dedupe
description: Near-duplicate photo detection for fan-photo walls and media ingestion: compute a 64-bit perceptual hash (dHash by default, DCT pHash when needed) at ingest, compare by Hamming distance, auto-merge only clear duplicates, and send the ambiguous band to review. Use when the same photo arrives resized, recompressed, or reposted across X/Threads/TikTok.
---

# Perceptual Image Dedupe（摘要整理版）

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`76f1fb8a`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


來源：jenssegers/imagehash https://github.com/jenssegers/imagehash （MIT，感知雜湊實作集合，官方推薦 DifferenceHash 為預設；2026-12-14 查證 2,059 stars、最近 commit 2026-09-17）＋ aetilius/pHash https://github.com/aetilius/pHash （感知雜湊原始函式庫，DCT/Radish/MH 等雜湊家族與 Hamming 距離定義；查證 665 stars、最近 commit 2026-06-09）。授權限制：pHash 為 GPL v3——只學演算法方法，不複製、不打包其程式碼進空間或腳本；實作走 clean-room 自行撰寫（dHash/DCT 步驟為公開演算法）並以 sharp（見 responsive-image-pipeline）做灰階縮圖前處理。安全檢查：未執行任何 install/build（pHash 的 sudo make install 未執行）；兩者皆不存取憑證。未評估為錨點的同類 repo：corona10/goimagehash（841 stars 但 2024-01 後未更新）、btd/sharp-phash（67 stars、2024-10）——星數或維護不足，不作為方法依據。

## When to Use

- 粉絲照片牆從多平台（X/Threads/TikTok/IG）收圖，同一張照片被轉發、裁切、壓縮後重複進牆時。
- 海巡入庫要判斷「這張是不是已經有了」而外部 id 不同、檔案位元組也不同時（精確雜湊抓不到的情況）。
- 照片牆出現視覺上重複、只差尺寸或畫質的照片，需要清牆時。

## Prerequisites

- 入庫流程能在寫入當下算好感知雜湊並存進記錄（與 ThumbHash placeholder、變體清單同一趟，見 responsive-image-pipeline）。
- 先有校準集：從現有照片牆挑已知重複對與已知不同對（各至少 20 對），用來訂門檻，不要直接套用別人的數字。
- 保留原圖與來源資訊：合併重複時要能選「留解析度最高的那張」並保留其餘來源連結，不要直接刪檔。

## Procedure

1. **兩段式去重**：先比精確雜湊（檔案 SHA/內容雜湊，抓位元組完全相同）與外部 id（見 idempotent-data-ingestion）；沒命中才進感知比對。感知比對只處理「看起來一樣但檔案不同」的情況。
2. **算 dHash（預設）**：圖片轉灰階、縮到 9×8，逐列比較相鄰像素亮度（左 > 右記 1），得 64-bit 雜湊。dHash 對縮放、重壓縮、輕微亮度變化穩定，計算便宜；jenssegers 官方亦推薦 DifferenceHash 為預設選擇。
3. **需要更強時升級 DCT pHash**：若校準顯示 dHash 誤判多（例如大量同場景連拍），改用 DCT pHash：灰階縮 32×32 → 二維 DCT → 取左上 8×8 低頻係數與中位數比較得 64-bit。旋轉/裁切多的來源才考慮 MH 或 Radish 類雜湊（pHash 函式庫的對應家族），不要一開始就上最重的。
4. **Hamming 距離分三區**：距離 = 兩雜湊不同 bit 數。起步門檻（必須以校準集修正）：≤5 視為近重複自動合併；6–10 進人工/助理複核佇列；>10 視為不同照片。門檻訂定要看校準集的距離分佈，不要用單一數字拍腦袋。
5. **合併規則**：同組近重複只留一張主圖——選解析度最高、畫質最好者；其餘記錄標記 merged-into 主圖 id 並保留來源連結與抓取時間，不硬刪（可還原、可稽核）。成員標籤取聯集後人工確認，不要自動丟棄標籤。
6. **比對效率**：照片數百張以內可逐一比對（每張新圖比對全牆 64-bit 整數運算很便宜）；上千張後用分段索引（把 64-bit 切成數段，任一段相同才進完整比對）或 BK-tree，避免 O(n²) 全比。
7. **入庫時機**：感知雜湊在入庫管線算一次存好（16 hex 字元），之後比對只讀雜湊不重讀圖檔；舊照片補算走同一條管線分批跑，不要寫一次性特例腳本。
8. **每輪計數**：記錄 exact-dup / perceptual-auto-merged / review-queued / kept-new，複核佇列積壓要看得見（接 observability-and-instrumentation）。

## Pitfalls

- 同場景連拍（同成員、同舞台、角度接近）感知距離可能很小但其實是不同照片：自動合併門檻寧可保守，模糊區一律進複核，不要為了清牆誤殺好照片。
- 大幅裁切、旋轉、加浮水印會拉大距離：這類來源的門檻要另外校準，或先做方向正規化（EXIF autoOrient）再算雜湊。
- 雜湊只比「視覺相似」，不驗證內容真偽：成員是否清楚可見仍要走既有的視覺驗證（店面/周邊/海報照樣拒絕），去重不能取代內容審核。
- 不要用感知雜湊當安全用途（它刻意容忍變化，與密碼學雜湊相反）。
- GPL 限制：不要把 pHash 的 C++ 程式碼或其衍生實作複製進專案；演算法步驟自行實作並在程式碼註解標明方法來源即可。
- 動畫 GIF/影片幀不要直接套靜態圖雜湊：影片取關鍵幀序列另行處理（pHash 的 video 家族是 keyframe 雜湊序列比對）。

## Verification

- 校準集驗收：已知重複對距離應落在自動合併區、已知不同對落在不同區；誤判對逐一檢視並調整門檻後重測，記錄最終門檻與誤判率。
- 拿同一張照片做縮放 50%、JPEG 重壓、亮度 ±10% 三種變化：三者都應被判近重複。
- 入庫跑兩次同一批：第二次新增 0、合併計數正確、主圖選擇為最高解析度那張。
- 抽查複核佇列 10 筆：確認模糊區真的需要人看（不是門檻太嚴把明顯重複都丟進來）。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
