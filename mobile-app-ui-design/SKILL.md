# Mobile App UI Design（行動 app 介面設計）

來源：github.com/ceorkm/mobile-app-ui-design（699 stars，MIT，2026-12-12 查證）。

## When to Use

- 設計手機 app 畫面、mockup、行動 UI 元件時。
- 改善既有 app 設計、設計 onboarding 流程或行動導航時。

## Procedure

- 五步流程：context → 結構 → 視覺 → 互動 → polish，每步有明確產出再往下。
- 核心設計律：
  - 60/30/10 配色：60% 中性、30% 輔助、10% 強調。
  - 8 點網格：所有間距可被 8 或 4 整除。
  - Peak-End Rule：使用者記得最高峰與結尾，關鍵時刻與收尾要設計好。
  - Thumb Zone：主要操作放在螢幕下 1/3 拇指熱區。
  - F-Pattern：閱讀掃描順序，重要資訊放掃描路徑上。
  - 字體層級：最多 4 種尺寸、2 種字重。
- 產業慣例：AI、Crypto、Finance、Health 等 9+ 產業各有設計慣例，先對齊產業再談個性。
- 情緒設計：意圖、流暢、個人化、有生命感；每個像素與間距都要有理由。
- 實作指引：React/Tailwind 元件模式，設計決策要能落到元件規格。

## Pitfalls

- 不要跑 npx skills add；讀方法直接套用。
- 60/30/10 與 8 點網格是起點不是鐵律，品牌色強的產品要調整比例但保持層級。

## Verification

- 主要操作落在拇指熱區；間距符合 8 點網格；字體層級 ≤4 尺寸 2 字重。
- 配色比例大致符合 60/30/10，強調色只用在關鍵動作。
