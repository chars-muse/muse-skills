# Pixel Art Studio（逐像素手繪工作室）

來源：github.com/Gamezxz/pixel-art-studio（144 stars，MIT，2026-12-12 查證）。不用 Aseprite、不用 MCP、不用擴散模型：LLM 本人當畫師，用 Python/Pillow 逐像素下決策，渲染後自己看圖批評、迭代到可交付。建置腳本就是作品本身（確定性、可 diff、可重渲染）。

## When to Use

- 要完全掌控的像素素材：角色、道具、瓦片、動畫，且希望可重現、可微調。
- 技能庫 MMORPG：手繪 助理角色 像素小人（逐像素放、看圖迭代）、技能圖示精修、把 AI 生成的髒圖清成鎖色票的乾淨像素圖（pixelpipe）。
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
