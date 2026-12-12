# Mobile Design System（行動端硬門檻規範）

來源：github.com/Ludi-Herry/mobile-design-system-skill（69 stars，MIT，2026-12-12 查證）。把 iOS HIG、Material 3 與行動工程踩坑法則轉成 AI 可執行的硬規則。

## When to Use

- 做手機優先的 web app / 空間 / H5 介面時，特別是底部固定欄、輸入框、底部抽屜。
- 審查行動介面有沒有踩到安全區、鍵盤、觸控熱區等硬傷時。

## Procedure（硬門檻）

- 安全區：env(safe-area-inset-*) 全面避讓；底部固定按鈕不得被 Home Indicator 遮擋；頂部狀態欄 44–62pt、底部 34pt。
- 觸控熱區：iOS ≥44×44pt、Android ≥48×48dp；小圖示用容器或 ::after 擴大觸控面；核心操作沉底至拇指舒適區。
- 軟鍵盤防遮擋：輸入框聚焦 scrollIntoView({block:'center'})；容器底部預留 ≥300px 緩衝；inputmode 精準映射（tel/numeric/email/search）、one-time-code 自動填充。
- 底部抽屜：30%/60%/80% 三檔高度；36×4pt 拖拽指示條；浮層開啟時 position:fixed 鎖死底層捲動防穿透；表單類浮層禁止點遮罩靜默關閉。
- 跨平台：iOS 左緣右滑返回與橫向輪播手勢衝突要處理；iOS 導航列居中/大標題 vs Android 靠左/溢出選單。
- i18n：底部操作欄百分比切割（輔助區五檔寬度＋按鈕 flex:1），防歐系語言膨脹撐爆；長詞降級為動詞或圖示；泰/越/阿語行高 ≥1.5 防音標削頂，禁 overflow:hidden 削字。
- 細節：0.5px 精細邊框、pt/dp 與渲染倍率換算、手機禁止照搬桌面多列表格（改卡片/單列）。

## Pitfalls

- 這些是硬門檻不是建議；違反任何一條在真機上就是 bug。
- 桌面表格直接搬到手機會造成橫向晃動災難，必須改單列卡片。

## Verification

- 真機或模擬檢查：底部按鈕不被 Home 條遮、鍵盤彈起看得見輸入框、抽屜滑動底層不晃、最小觸控面 ≥44pt。
