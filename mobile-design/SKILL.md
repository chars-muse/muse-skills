# Mobile Design（資深行動產品設計師工作流）

來源：github.com/RubenGlez/mobile-design（13 stars，2026-12-12 查證；星數低但內容完整，學方法不跑安裝指令）。

## When to Use

- 設計或改版手機 app / 行動網頁的畫面與流程時。
- 要審查（critique）既有行動介面、打磨細節、補齊狀態與邊界情況時。
- 把設計跨平台適配（iPhone→Android、手機→平板）時。

## Procedure

- 六種模式各有 playbook：Shape（定形需求）、Design（設計）、Critique（審查）、Refine（polish/bolder/quieter/distill）、Harden（補狀態與邊界）、Adapt（跨平台適配）。先選模式再動手。
- Craft floor 三層：Floor（不可妥協：無障礙、平台完整性、狀態安全、誠實）、Reflexes（生成式 UI 的常見破綻，每個配一個更好的起點）、Finish（工藝檢查）。
- Specificity over templates：先寫 design read（這個產品是什麼感覺）、material inventory、signature object、mirror test，避免設計變成可互換的模板。
- 熟悉感放在對的地方：導航與控制用平台慣例；個性放在色彩、字體、影像、語氣、動態與一個 signature 元素。
- 結構化審查：第一印象、specificity 判定、五個有序鏡頭、trunk test、Nielsen 評分、認知負荷、personas、goodwill meter、P0–P3 嚴重度、穩定 rule ID、結論。
- 狀態與邊界：四種資料狀態、最壞內容、載入時機、樂觀更新、離線、高風險能力的 preflight。
- Motion as design：頻率門檻、可中斷性、用 damping/response 描述彈簧、手勢階段、觸覺規則、動態規格寫法。
- 輸出平台中立的設計決策（結構、規格、tokens、文案、動態、審查），適用任何實作技術。

## Pitfalls

- 星數低（13），當方法參考，不要當權威規範；與平台官方 HIG/Material 衝突時以官方為準。
- 不要跑 npx skills add 安裝；直接讀方法套用。

## Verification

- 審查輸出含嚴重度分級與具體修正方向，不是泛泛的「不好看」。
- 設計交付含空/載入/錯誤狀態，不只 happy path。
