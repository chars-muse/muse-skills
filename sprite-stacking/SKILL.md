---
name: sprite-stacking
description: 四視圖像素圖雕刻成可旋轉偽3D sprite（sprite stacking），適用地城遊戲道具/角色/場景。來源 danielwh2/sprite-stacking，MIT，2272 stars，2026-12-11 更新，2026-12-12 使用者 提供學習。
---
# Sprite Stacking（摘要整理版）

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`dbb7067d`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。

流程：top/side/front/back 四張正交像素視圖排一列 → voxel 只保留四視圖都覆蓋處（carve）→ 切成水平 slices strip（ground first）→ render 每層旋轉、pitch 壓縮、逐層抬 1px，得到可 360 度旋轉的偽 3D。
工具：skills/sprite-stacking/scripts/views_to_slices.py（Python3+Pillow+NumPy），--slices 15-20 粗獷/32-48 細緻，--round 圓塔/氣球，--colours 共享色盤，--normals/--emissive 輸出法線與自發光條，--html 產生 viewer（turntable/scene/play/16方向 sprite sheet 匯出）。
沒有生圖時 agent 自己用 Python 畫四視圖。完整 SKILL.md 與 scripts 使用時從 GitHub 原 repo 抓，不執行 npx 安裝。
用途：地城遊戲道具圖升級成可旋轉展示、Lovely/角色偽3D、像素場景。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
