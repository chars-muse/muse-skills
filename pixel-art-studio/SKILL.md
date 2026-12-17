---
name: pixel-art-studio
description: "Use when 要完全掌控、可重現可微調的像素素材（角色、道具、瓦片、動畫），或把 AI 生成的髒圖清成鎖色票的乾淨像素圖：LLM 逐像素手繪、渲染後看圖迭代。像素手繪、pixel art。"
---

# Pixel Art Studio（逐像素手繪工作室）

> 技能版本：2026-12-17（frontmatter 觸發修復版）｜版本指紋：`f6834761`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 補 YAML frontmatter（name＋觸發情境 description，Superpowers 技能寫法）：修復自然問法搜不到本技能的問題（2026-12-17 實測 verify_production_delivery、remotion 等以自然問法查無結果）。
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


來源：github.com/Gamezxz/pixel-art-studio（144 stars，MIT，2026-12-12 查證）。不用 Aseprite、不用 MCP、不用擴散模型：LLM 本人當畫師，用 Python/Pillow 逐像素下決策，渲染後自己看圖批評、迭代到可交付。建置腳本就是作品本身（確定性、可 diff、可重渲染）。

## When to Use

- 要完全掌控的像素素材：角色、道具、瓦片、動畫，且希望可重現、可微調。
- 技能庫 MMORPG：手繪 다현 像素小人（逐像素放、看圖迭代）、技能圖示精修、把 AI 生成的髒圖清成鎖色票的乾淨像素圖（pixelpipe）。
- 學某種參考風格：study.py 分析參考圖→寫風格卡→之後照卡作畫。

## Prerequisites

- Python＋Pillow。使用前先審 scripts/（pixelstudio.py 繪圖引擎、study.py 分析、pixelpipe.py 清洗）再跑。

## Procedure

- 看→批評→修循環：渲染 contact-sheet 預覽 → 用視覺讀圖 → 對照 references/validations.md 檢查清單批評 → 改建置腳本 → 重渲染；至少 2–3 輪才交付。
- 逐像素作畫：Sprite 幀×圖層、色票鎖定、hue-shifted ramp() 五階色階、Bayer 抖動、選擇性描邊（selout）、鏡射/位移；動畫幀是參數化函式呼叫（squash/bob/pose），不是手抄像素。
- 剪影先行：先定比例與剪影（最深色定形），再往光源方向疊淺色，最後選擇性描邊。
- 學參考風格：study.py 還原真實解析度（連粗糙放大圖都行）、去烘焙棋盤格、抽色票/色階/描邊/抖動統計；把規則寫成風格卡存 references/learned/，之後同風格照卡作畫。
- 混合管線 pixelpipe：AI 生成圖→還原真格線（block-sampling 抗粗糙放大、無 mixels）→去棋盤格→alpha 硬化→去噪→色票鎖定（全素材共用一色票，整隊像同一個遊戲）→輸出 clean.png＋可重生的 build.py，之後可確定性編輯與動畫。
- LPC 人形：lpc.py 把幀組到 Liberated Pixel Cup 64×64 規格（walk/slash/thrust/spellcast/shoot/hurt），姿勢在小座標作畫、邊距畫布平移避免武器出框。
- 匯出：PNG、動畫 GIF、spritesheet＋Aseprite 相容 JSON。

## Pitfalls

- 只渲染不看圖就交付是最常見失敗；沒有看→批評→修循環，品質不會自己變好。
- 擴散模型產的「像素風」不守格線；要嘛逐像素手繪，要嘛走 pixelpipe 清洗鎖定，不要直接用。
- 色票不鎖，整組素材會像不同遊戲拼貼。

## Verification

- 至少 2–3 輪看圖迭代紀錄；stats 檢查色數與尺寸；放大檢視無 mixels、無孤兒噪點；GIF 循環乾淨。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
