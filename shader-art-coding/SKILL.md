---
name: shader-art-coding
description: Procedural GLSL（Shadertoy mainImage / WebGL2 GLSL ES 3.00）寫作、除錯與效能量測：先查經驗證的函式庫再寫、bundle 成單檔、checker 把關、debug-mode 看欄位、固定條件量測效能。
---

# Shader Art Coding（摘要整理版）

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`cc3edde8`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


來源：gokayfem/shader-skills（MIT，1,124 星）。本機副本 `~/workspace/shader-skills/skills/shader-art-coding/`：275 個 GLSL 函式、25 個模組、bundler＋checker（`scripts/glsl_tools.py`，純 Python 標準庫）、43 個互動研究與離線檢視器。

## When to Use

- 寫或改 procedural GLSL：SDF raymarching、程序紋理、地形、水、體積雲、光影、後處理、多通道回饋（multipass feedback）。
- 修 shader 錯誤：編譯失敗、畫面怪（SDF 符號錯、雙重 gamma、霧不吃天空色）、跨 GPU 不一致。
- 量測或優化 shader 效能（幀時間預算）。
- 不適用：HLSL、Unity ShaderLab、純 CSS 圖形、非圖形運算。

## Prerequisites

- 函式庫與工具在 `~/workspace/shader-skills/skills/shader-art-coding/`（`glsl/` 函式庫、`scripts/glsl_tools.py`、`templates/` 完整範例、`references/` 指南與函式索引）。
- Python 3（工具只用標準庫）；要真正編譯驗證需 `glslangValidator`（沒裝時 checker 只做 lint）。
- 預覽需 WebGL2 瀏覽器；`scripts/build_viewer.py` 產單檔離線預覽 HTML。
- 執行 repo 內任何腳本前先過安全檢查；工具鏈已於 2026-12-15 實測通過（見 Verification）。本機無 glslangValidator，編譯驗證改用 Xvfb＋Mesa 軟體 WebGL2 截圖。

## Procedure

1. **先定表現方式**：主題、構圖、材質、光線、動態。先找現成範例（`templates/`、`showcases/`、references/example-selection.md），對主題再核對授權、uniforms 與相依性。
2. **查函式庫，不憑記憶寫公式**：`python3 scripts/glsl_tools.py search <詞>`（依名稱、摘要、@use 標籤找函式，如 `search petal`、`search noise terrain`）；`examples <函式名>` 找實際呼叫點與 debug 檢視。讀最接近的實作，函式直接以名字呼叫（如 `sdRoundCone(...)`、`softShadow(...)`、`tonemapAgX(...)`），不要自己默寫公式——記錯公式、SDF 符號錯、sine hash 跨 GPU 不一致是常見災難。函式庫每個 SDF 都在 GPU 上驗證過：Lipschitz 界（可安全 raymarch）、表面投影精確度、內外符號、曲線與暴力距離對照；噪聲導數對有限差分、curl noise 零散度、顏色轉換往返、求交器對其 SDF。
3. **場景合約**：`vec2 map(vec3 p)` 回 `vec2(distance, materialId)`；`raymarch`、`calcNormal`、`softShadow`、`calcAO`、`sdfThickness` 都吃這個合約。座標慣例 `vec2 uv = (2.0 * fragCoord - iResolution.xy) / iResolution.y`。
4. **Debug 先看欄位再猜**：`#define DEBUG_MODE 0`，0 成品、1 距離場、2 法線、3 材質 id、4 步數、5 遮罩、6 光照項。問題先切到對應欄位檢視（形狀、接觸、動態先驗，再加細節），改根源後同視角重渲，再換第二角度/時間挑戰修復；注意移動邊緣、反轉與重置。
5. **Bundle 成單檔**：`python3 scripts/glsl_tools.py bundle shader.glsl -o out.glsl`——只內嵌實際用到的函式，傳遞解析相依並依宣告順序輸出，產出可直接貼上 Shadertoy 的自含檔案。可編輯源碼與輸出分開存放。
6. **Checker 把關**：`python3 scripts/glsl_tools.py check out.glsl --standalone`（`--standalone` 禁止它偷偷補缺函式；要強制編譯加 `--require-compiler`；`--variants` 編譯所有標註預設組合）。它抓：WebGL1 殘留（`gl_FragColor`、`texture2D`、`iGlobalTime`）、`#version` 行、sine hash（`fract(sin(...))`、`43758.5453` 常數）、`smoothstep` 邊遞減、缺 `mainImage`、無界迴圈，並用 glslangValidator 真編譯；對整個技能跑 check 還驗文件漂移（reference 片段引用函式庫名稱必須逐字相同）與 SDF 的 `@exact/@bound/@approx` 標籤。
7. **預覽**：`python3 scripts/build_viewer.py preview.html --shader out.glsl` 產單檔離線預覽；`// @render time=4.0` 設初始時間，`#define QUALITY`＋`// @variant` 註解給品質預設切換。
8. **效能實測（固定條件量測，不憑感覺）**：選典型視角、最慢視角、風險細節各一；固定解析度、相機、時間、輸入、種子、品質，停用自適應縮放。分清計時來源（GPU timestamp／CPU 提交時間／強制 readback 同步）分欄記錄，截圖不進計時迴圈。兩版都暖機，以「原版、候選、候選、原版」順序重複區塊；回報樣本數、median 與 p95（毫秒）、離散程度；重疊太多就重測或標 inconclusive。對齊裁切與移動邊緣比畫質；自適應行為與啟動成本分開測。節省百分比 = `100 × (original − candidate) / original`，但要量完整幀才知實際影響。常見槓桿：體積/光束半解析度、距離界跳過工作（terrain bound）、靜態 bake、依實際變化排程 pass、GPU 餘裕驅動像素數。

## Pitfalls

- **默寫公式**：agent 記錯公式、SDF 符號寫反、變形把 Lipschitz 推過 1 還全步 raymarch（要除距離或降 `stepScale`）。一律查函式庫並尊重 `@exact/@bound/@approx` 標籤。
- **sine hash**：`fract(sin(x)*43758.5453)` 跨 GPU 圖案不同、大輸入劣化；用整數格子 id 的 `hash12/hash22/hash33`，移植時比對密度與對比（換 hash 會換掉個別特徵）。
- **WebGL1 殘留與桌面 GLSL 習慣**：`gl_FragColor`、`texture2D`、`#version`、struct 三元運算子（`?:` 不可用在 struct，改 `vec2(dist,id)` 或 if）、整數字面量（寫 `2.0 * PI`、`clamp(x, 0.0, 1.0)`）。
- **顏色管線順序**：線性光照（挑色用 `srgbToLinear` 解碼）→ 曝光 → tonemap（預設 `tonemapAgX`，每 AA 樣本）→ 平均 → `linearToSrgb` 一次 → `ditherTPDF`。順序錯就是雙重 gamma 或霧色不對。
- **NaN 來源**：`atan(0,0)`、負數 `pow`/`sqrt`、`normalize(vec3(0))` 要守衛；`dFdx/fwidth` 不要放非一致分支或迴圈，改用明確像素尺寸。
- **smoothstep 邊必須遞增**：下降斜坡寫 `1.0 - smoothstep(lo, hi, x)`。
- **效能量測造假**：單一靜止 FPS 讀數藏住相機相依成本與卡頓；readback 同步時間混進 GPU 時間；沒暖機就量；只量單一 pass 就宣稱整幀變快。
- **授權**：Shadertoy 預設 CC BY-NC-SA，不可貼第三方 shader 程式碼；函式庫為原創實作，技法來源以 `@see` 與 CREDITS.md 標註。引用範例前核對授權。

## Verification

- 交付前證據：bundle 產出單檔、checker 通過（lint 無 error；有 glslangValidator 時編譯通過，`--standalone` 不補函式也過）、預覽截圖（成品＋至少一個 debug-mode 欄位圖）、效能宣稱附固定條件的 median/p95 與樣本數。
- SDF 新函式要附 GPU 性質測試（內外點、Lipschitz 界、表面投影精確度）——函式庫既有函式已通過此驗證，引用時在回報註明。
- 本機工具鏈實測（2026-12-15 執行，產物存於本機測試資料夾）：
  - **search 通過**：`search shadow` 找到 `softShadow`（raymarch 模組，k 控制銳利度）；`search petal`、`search fbm cloud` 均回傳正確函式與 @use 說明。
  - **bundle 通過**：`templates/raymarch-sdf.glsl` 打包成 437 行自含檔案（只內嵌用到的函式、依宣告順序）；自寫片段打包 210 行。
  - **check 通過（靜態 lint）**：`check --standalone` 對兩支打包檔均 0 error / 0 warning。`glslangValidator` 本機未安裝且 apt 無此套件，故未做 glslang 編譯；改以 WebGL2 實機編譯驗證（見下）。
  - **checker 抓到真 bug**：自寫片段初版 `smoothstep(0.09, 0.07, x)` 邊遞減被 checker 攔下（GLSL 未定義行為），改 `1.0 - smoothstep(0.07, 0.09, x)` 後通過。
  - **預覽渲染通過**：`build_viewer.py` 產單檔 HTML；本機 headless Firefox 無 GL 驅動（FEATURE_FAILURE_WEBGL_EXHAUSTED_DRIVERS）、meta-chromium 被 Hatch WebGL domain policy 擋，改用 Xvfb＋Mesa 軟體渲染（`LIBGL_ALWAYS_SOFTWARE=1`、Camoufox headful）取得 WebGL 2.0 並截圖：raymarch-sdf 模板正確渲染（SDF 平滑融合雕塑＋金環＋軟陰影，`raymarch-shot3.png`）。
  - **自寫片段驗證**：像素風天空 `pixel-sky.glsl`（函式庫 `fbm` 雙層雲＋`r2Dither` 有序抖動＋6 色階海報化＋90 列像素格）bundle/check 通過並渲染出雲塊與太陽（`pixel-sky-final.png`）。實測教訓：函式庫 `fbm` 回傳有正負號的梯度噪聲範圍，門檻前須先 `* 0.5 + 0.5` 重映射（debug 欄位圖 `pixel-sky-debug-shot.png` 證實）；viewer 會覆寫 `#define DEBUG_MODE`，自訂 debug 開關要改名（如 `SKY_DEBUG`）。
  - 結論：工具鏈在本機可用；缺 glslangValidator 時以 WebGL2 實機編譯＋截圖作為編譯證據。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
