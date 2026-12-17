---
name: motion-react-animation
description: Motion（React 動畫）。當使用者要做「React 空間的版面轉場、列表進出（AnimatePresence）、手勢拖曳、捲動連動動畫」或提到 Motion（motiondivision/motion，前 Framer Motion）、流暢動畫、UI 動效時使用。
---

# Motion（React 動畫）

版本指紋：`30ed0096`

來源：https://github.com/motiondivision/motion（MIT）。用途：React 空間的版面轉場、列表進出（AnimatePresence）、手勢拖曳、捲動連動動畫。

## When to Use

- React 空間的版面轉場、列表進出（AnimatePresence）、手勢拖曳、捲動連動動畫。
- 需要流暢、可控、可驗證的前端動畫時。

## Prerequisites

- 專案可安裝 npm 套件（安裝前先問使用者：名稱/版本/用途，同意才裝）。
- 目標瀏覽器支援 transform/opacity 動畫與 requestAnimationFrame。

## Procedure

1. 安裝：`motion` 套件（React 用 `motion/react`）；先問同意。
2. 基本：`<motion.div animate={{ opacity: 1 }} transition={{ duration: .3 }} />`；variants 管理多狀態。
3. 進出動畫：`AnimatePresence` 包列表/彈窗，exit 動畫播完才移除節點。
4. 版面動畫：`layout` prop 自動補間位置/尺寸變化（列表重排、展開收合）。
5. 手勢：`drag`、`whileTap`、`whileHover`；拖曳邊界用 dragConstraints。
6. 捲動：`useScroll`＋`useTransform` 做視差/進度；`whileInView` 進場。
7. 效能：transform/opacity 為主；layout 動畫注意重排成本；reduced-motion 用 `useReducedMotion`。

## Pitfalls

- 忘記 AnimatePresence 導致 exit 不播、layout 動畫與固定定位衝突、每幀 setState 造成重渲染。
- 動畫只加回饋層、不改邏輯本身；結束回靜止，避免版面漂移。

## Verification

- 列表增刪有進出動畫、展開收合平滑、拖曳不跳位；手機實測無卡頓。
