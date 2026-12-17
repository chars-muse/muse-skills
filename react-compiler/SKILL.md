---
name: react-compiler
description: Adopt React Compiler 1.0 (build-time automatic memoization) safely — verify the build pipeline supports the Babel plugin, enable it incrementally with lint diagnostics first, fix Rules-of-React violations it surfaces, and prove the win with before/after render measurements instead of hand-placing useMemo everywhere.
---

# React Compiler（自動 memo 化導入，摘要整理版）

> 技能版本：2026-12-17（初版）｜版本指紋：`e5d2db2b`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-17）
- 初版：把 React Compiler 1.0 的導入方法整理成空間可用的效能技能。起因是既有 React 效能守則只教「memo 用在量測過的熱點」的手動做法；編譯器把 memo 化自動化後，工作重心從「到處加 useMemo」轉成「讓程式碼符合 Rules of React、漸進開啟、量測驗證」，需要一套對應流程。

來源（2026-12-17 查證）：
- facebook/react 的 compiler/ 目錄（MIT；README 明言：編譯器最佳化 React 應用、確保狀態改變時只有最小部分重渲染，並驗證元件與 hooks 符合 Rules of React）https://github.com/facebook/react/tree/main/compiler
- React 官方 1.0 發布文（2025-10-07，首個穩定版；`babel-plugin-react-compiler@1.0.0`，支援 React 17 以上）https://react.dev/blog/2025/10/07/react-compiler-1
- 2026-12 查證的導入現況：npm `latest` 仍為 1.0.0；lint 規則已併入 `eslint-plugin-react-hooks` v7 的 recommended preset；Next.js 16 起 `reactCompiler: true` 為穩定頂層選項；Vite + `@vitejs/plugin-react` v6 起改以 `@rolldown/plugin-babel` 執行 `reactCompilerPreset()`（舊版 plugin 用 `babel: { plugins: [...] }`），兩種寫法跨大版本不相容；React 17/18 需另加 `react-compiler-runtime` 與 target 設定。
安全檢查：只讀上游 README、package.json 與官方文件文字，未執行任何 install/test，未安裝上游套件。編譯器為建置期 Babel 插件，執行期不存取憑證、不連網；風險在「建置管線相容性」與「不符合 Rules of React 的程式碼被 memo 化後行為改變」，本技能的流程即針對這兩點設防。

## When to Use

- React 空間量測到重渲染熱點（清單、照片牆、即時面板），且手動 memo 已散布多處、維護成本高時。
- 新空間從零開始、想預設得到自動 memo 化時（先確認建置管線支援，見 Prerequisites）。
- 與既有技能分工：performance-optimization 管「先量測找瓶頸」的總流程；vercel-react-best-practices 管請求瀑布、bundle、載入策略；本技能只管「編譯器導入與 Rules of React 衛生」，三者順序是先量測、再守則、最後編譯器。

不適用：瓶頸在網路/後端/圖片位元組而非重渲染時（先修真正的瓶頸）；建置管線無法加入 Babel 插件的環境（見 Prerequisites 的退路）；程式碼大量違反 Rules of React 且無測試覆蓋時（先補 lint 與測試，不要直接全開編譯器）。

## Prerequisites

- 先確認建置管線能跑 Babel 插件：自建 Vite/Next 專案可直接設定；平台代建置的空間先查建置設定是否開放 Babel/插件選項，開放不了就走退路——只啟用 `eslint-plugin-react-hooks` 的編譯器 lint 規則修 Rules of React 違規＋在量測過的熱點手動 memo，並在交付說明寫明編譯器未啟用的原因，不假裝已套用。
- 量測基線先行：導入前用 React DevTools Profiler 或 render 計數記錄熱點元件的重渲染次數與互動延遲，導入後同場景重測；沒有前後數字不算導入完成（沿用效能技能的量測硬規則）。
- 版本鎖定：`babel-plugin-react-compiler` 以 `--save-exact` 鎖定確切版本（上游建議）；升級編譯器視為行為變更，升級前重跑驗證清單。

## Procedure

### 導入（漸進，不全開）
1. 先開 lint 不開編譯：把 `eslint-plugin-react-hooks` v7 recommended（含編譯器診斷規則）跑全專案，修掉或逐項記錄 Rules of React 違規（render 中改外部狀態、mutation props/state、條件式 hooks、effect 寫法錯誤）。這一步不改變執行行為，先把地基清乾淨。
2. 確認 React 版本路徑：React 19 直接支援；17/18 加裝 `react-compiler-runtime` 並在編譯器設定指定 target。版本對不上是導入失敗的常見原因，先核對再動設定。
3. 以註解模式（annotation mode）或 sources 限定範圍小步啟用：只編譯標記 `"use memo"` 的檔案或指定目錄，先挑一個量測過的熱點模組（例如照片牆清單），驗證後再擴大；出問題的檔案用 `"use no memo"` 明確退出並記錄原因，不要默默關掉全域。
4. 插件順序：`babel-plugin-react-compiler` 必須排在 Babel 插件鏈最前面（它要看到未被其他 transform 改寫的原始碼）；Next.js 用框架選項啟用時不要再手動加插件，避免重複編譯；Vite 依 `@vitejs/plugin-react` 大版本選對應寫法（v6+ 用 preset＋@rolldown/plugin-babel，舊版用 babel.plugins），寫錯版本會靜默不生效，啟用後必須驗證（見 Verification）。
5. 移除被編譯器接管的手動 memo：編譯範圍內的 `useMemo`/`useCallback`/`React.memo` 逐一評估——編譯器已自動 memo 化的可移除以降低維護成本；保留的要寫理由（例如刻意控制 effect 依賴語意）。不要在未編譯範圍亂刪手動 memo。

### 驗證與守護
6. 同場景重測：導入前後各跑一次 Profiler/render 計數，附數字對照（重渲染次數、互動延遲、bundle 變化）；數字沒變好先查編譯是否真的生效（看產出程式碼是否有 memo cache 寫入），不要宣稱已最佳化。
7. 行為回歸：編譯器假設程式碼符合 Rules of React；靜態分析抓不到的違規（render 中 mutation 共用物件、impure render）被 memo 化後可能讓 effect 過度或不足觸發。導入範圍內的互動（開關、篩選、捲動載入、表單）逐項實跑，特別檢查 effect 觸發次數變化。
8. 建置成本記錄：編譯器會拉長 dev/build 時間，記錄導入前後建置秒數；慢到影響開發節奏時縮小 sources 範圍而非全關。

## Pitfalls

- 插件順序放錯或版本寫法不符：編譯靜默不生效、畫面照常跑，誤以為已最佳化。啟用後必須看產出證據（Verification 第 1 項）。
- 全域一次全開：違規程式碼被 memo 化後行為漂移，出問題無從定位。永遠 annotation/sources 漸進。
- 把編譯器當效能萬靈丹：它只處理重渲染；請求瀑布、bundle 過大、圖片未分頁的問題它不解，量測先行、瓶頸對症。
- 升級編譯器不重測：memo 化決策會隨版本改變；鎖版＋升級重跑驗證清單。
- 在平台代建置空間硬塞設定：建置管線不支援時硬改設定只會讓建置失敗或被忽略；走 lint＋手動 memo 退路並明說。
- 刪手動 memo 刪過頭：編譯範圍外的 memo 仍在工作，刪之前先確認該檔案真的被編譯（產出證據），逐檔來。

## Verification

- 生效證據：編譯產出中能指出 memo cache 寫入（或 React DevTools 顯示元件已被編譯器 memo 化），附檔案與片段；沒有證據視同未啟用。
- 前後數字：同一場景導入前後的重渲染次數/互動延遲對照表，數字標明量測方式（Profiler 錄製或 render 計數器），不接受「感覺變快」。
- 行為回歸清單：導入範圍內的互動逐項實跑結果，含 effect 觸發次數檢查；異常項有 `"use no memo"` 退出紀錄與原因。
- lint 乾淨度：編譯器診斷規則的違規數導入前後對照，剩餘違規逐項有處置（已修/已退出/已記錄）。
- 建置成本：導入前後 build 秒數對照，超標時有 sources 縮小紀錄。
- 版本鎖定：lockfile 中 `babel-plugin-react-compiler` 為確切版本，React 版本與 runtime/target 設定對應正確（17/18 有 runtime、19 無多餘設定）。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
