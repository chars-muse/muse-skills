# MengTo Three.js — WebGL 3D 場景

## 用途

- 在網頁上做互動式 WebGL 3D 場景：產品旋轉展示、互動主視覺、著色器／材質特效、3D 數據視覺化。
- 適用於需要完整控制、不只是背景特效的場合；要先預留資產管線與效能調校的時間。
- 不適用：只有簡單背景動畫、或不想處理模型／貼圖載入與效能的場合（那類需求改用較輕量的背景特效技能）。

## 開始前先問

- 這是裝飾性 3D（主視覺）還是功能性 3D（產品檢視器）？
- 目標裝置：要不要支援手機／較舊 iPhone？
- 有哪些資產可用（glTF、HDRI、貼圖），檔案大小上限是多少？
- 無障礙／減少動態（reduced motion）需求是什麼？

## 核心心智模型

- 一個場景由四件東西組成：`Scene`（根節點圖）、`Camera`（透視或正交）、`Renderer`（`WebGLRenderer`）、`Mesh`（`Geometry` + `Material`）；非自發光材質需要燈光。
- 渲染迴圈：`requestAnimationFrame` 每一幀先更新動畫、控制器與動畫混合器，再呼叫 `renderer.render(scene, camera)`。

## 關鍵做法

- 建立渲染器時傳入現有 canvas、開啟抗鋸齒；用 `setSize(width, height, false)`，並把像素比上限設為 2（`Math.min(window.devicePixelRatio, 2)`），避免手機 GPU 過載。
- 視窗改變時同步更新 `camera.aspect` 並呼叫 `camera.updateProjectionMatrix()`，否則畫面會拉伸或裁切。
- 載入資產：模型用 `GLTFLoader`，圖片用 `TextureLoader`，壓縮過的 glTF 用 `DRACOLoader`。
- 控制器：除錯／產品展示用 `OrbitControls`，第一人稱用 `PointerLockControls`，其餘用自訂指標處理。
- 單頁應用切換頁面時必須清理：`geometry.dispose()`、`material.dispose()`、`texture.dispose()`、`renderer.dispose()`，移除事件監聽、取消 RAF，否則會漏 WebGL 資源、多次切換後當掉。

## 常見陷阱

- 沒處理 resize → 畫面變形。
- 像素比設太高 → 手機 GPU 過熱／卡頓。
- 不釋放資源 → 切換路由後崩潰。
- 貼圖／模型太大 → 啟動太慢；改用壓縮貼圖、Draco／KTX2、較小的貼圖。
- 燈光與陰影太多 → 成本很高；能用烘焙貼圖假裝光影就用烘焙貼圖。

## 最小範例（旋轉立方體，概念）

- 建立 renderer、scene、45 度透視相機（位置 z=4）。
- 加一個 `BoxGeometry` + `MeshStandardMaterial` 的立方體、一盞環境光與一盞方向光。
- 寫一個 `resize()` 處理尺寸與像素比，掛到 `resize` 事件。
- 在 `animate(t)` 裡依時間旋轉立方體、渲染、再排下一幀。

## 減少動態

- 若使用者偏好 `prefers-reduced-motion: reduce`，只渲染靜態畫面（不跑 RAF）或放慢更新。

## 延伸參考

- 官方文件：https://threejs.org/docs/
- 同倉庫的進階 3D 子技能未收錄在本技能內，需要時再另外學，例如捲動式 3D 世界、超寫實水面、室內／地形／四季等主題（見下方「來源與限制」）。

## 來源與限制

- 來源：MengTo/Skills，MIT 授權；倉庫 https://github.com/MengTo/Skills
- 本技能對應的實際模組路徑：`agent-skills/web-design/threejs/`，內含 `SKILL.md` 與 `REFERENCES.md`；本檔是自行整理的簡潔摘要版，非逐字抄錄。
- `REFERENCES.md` 只有一行連結（Three.js 官方文件索引），沒有其他內容。
- 該模組沒有 demo、assets 或 scripts 子資料夾；沒有安裝步驟。
- 未收錄：倉庫內其他 3D 技能（例如 `agent-skills/3d/` 下的 41 個 3D 渲染技能、`build-threejs-scroll-worlds`、`threejs-landscape` 等），以及 `agent-skills/web-design/` 下的其他技能。
- 不需要密碼、API key 或 token；Three.js 本身是開源前端函式庫，執行時只在使用者瀏覽器內渲染，不會把資料傳到外部服務。
- 限制：本技能只讀了公開頁面文字，未執行安裝或測試腳本、未實際跑過範例；Three.js 版本、API 細節以官方文件為準，實作前請對照 https://threejs.org/docs/ 確認。

## 安全檢查（2026-12-11）

- 已讀 `SKILL.md` 全文（98 行）與 `REFERENCES.md`：只有 Three.js 場景建置教學與一段旋轉立方體範例程式碼，無要求密碼、API key、token，無對外傳輸資料，無可疑指令、無安裝腳本。
- 第三方掃描紀錄（agentmods.dev，引述）：該技能曾被評為 A 級、0 項發現；此為外部網站說法，僅供參考，非本人驗證。
- 結論：安全，可學習。
