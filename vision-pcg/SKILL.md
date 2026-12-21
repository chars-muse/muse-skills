---
name: vision-pcg
description: 使用者說「一鍵生成 3D 地圖」「不用 token 生 3D 場景」「幫遊戲做 3D 場景底圖」「Three.js 地圖生成」「程序化生成世界」「快速做個 3D 森林/雪山/火山場景」時使用。用 Vision PCG（visionpcg.com）免費免登入在瀏覽器本地生成 3D 地圖，匯出 Three.js 專案嵌入遊戲或空間當場景底圖。適用地城冒險、地產大亨等 Three.js 遊戲的場景快速打底。
---

# Vision PCG 3D 場景生成

Vision PCG（https://visionpcg.com/）是瀏覽器本地運算的程序化 3D 世界生成工具：選模板、調參數、按 Generate World，數秒生成一張獨一無二的 3D 地圖，可匯出單一 HTML 或 Three.js Project zip。免登入、免付費、不消耗 AI token，生成在本地進行、參數不上傳伺服器（2026-12-19 實查 v0.1.0）。

## When to Use

- 使用者要快速做 3D 場景底圖：森林山谷、黑暗森林、雪山、火山熔岩等自然地形。
- Three.js 遊戲（地城冒險、地產大亨、蒸汽城防線等）需要場景地形打底，先有地圖再疊玩法。
- 不想花 AI token 或 Flow 點數生場景圖，要可互動的真 3D 地圖而非平面圖。
- 需要可重現的地圖：固定 seed 每次生成同一張，方便版本控管與多人一致。

不適用：城市街景、室內場景、精確手工關卡設計（PCG 是程序化隨機地形，細節不可逐格控制）；需要 GLB/OBJ 進 Blender/Unity 的工作流（無此匯出格式）；手機上生成（官方建議桌機，手機僅基本觸控）。

## Prerequisites

- 桌機瀏覽器（WebGL 支援，網站自動偵測）；生成前關閉其他 3D 分頁避免卡頓。
- 無需帳號、無需安裝；目前免費，但官方 FAQ 明言未來可能調整，長期免費不保證。
- 嵌入目標專案需有 Three.js 環境（或直接用匯出的 HTML 單檔展示）。
- 授權認知：匯出世界可商用、可修改、不需標示出處；但不得把原始匯出資產單獨販售成資產包、不得用於競爭性 PCG 工具、須嵌入較大的專案或體驗中（Terms of Service 的 Vision PCG Asset License，2026-12-19 實查）。

## Procedure

### 1. 選模板與情緒預設

4 個模板（皆 Semi-realistic），各 3 個 Mood Preset：

| 模板 | Mood Preset | 適合場景 |
|---|---|---|
| Forest Valley | Deep Woods / Alpine Gorge / Winding Delta（2026-12-19 實測網站實際選項） | 明亮山谷、河流、木橋——新手村、療癒場景 |
| Dark Forest | Spore Hollow / Soulshard Wastes / Wisp Labyrinth | 夜晚奇幻森林、發光蘑菇、極光——地城、神秘關卡 |
| Frost Peaks | Glacier Basin / Blizzard Crags / Aurora Tundra | 雪山、冰川、極光苔原（天氣為雪類選項） |
| Obsidian Caldera | Molten Rift / Obsidian Spires / Ashen Woods | 火山熔岩、黑曜石尖塔——BOSS 關卡、末日場景 |

產生器網址格式：https://visionpcg.com/generator/<模板 slug>（forest-valley、dark-forest、frost-peaks、obsidian-caldera）。

### 2. 設定參數

- World Size：最小 128×128（2026-12-19 實測：網站無 64×64 選項，128×128 為最小尺寸），往上 192×192 / 256×256。越大越慢，先用 128 驗證風格再放大。
- Time / Weather：2026-12-19 實測生成器無此控制項，預覽預設即明亮日光、晴朗天空；需要不同時段/天氣氛圍要在嵌入後用專案自己的光照與天氣系統處理，不要答應使用者能在生成器裡選。
- Camera：Overview / Exploration / Top-Down / Minimap / Showcase / Cinematic。
- Advanced Settings（依模板略有不同）：分布方式（Even Spread / Valley Basin / Outer Ring）、Seed（隨機或重用固定值）、地形高度與噪聲、河流數量與寬深、道路、植被密度、野生動物、資源節點、粒子效果。
- 固定 seed 並記錄下來：同一 seed＋同一參數可重現同一張地圖，專案版控與跨副本一致性靠它。

### 3. 生成與預覽檢查

- 按 Generate World，進度顯示各階段（如 Flora generation 58%），128×128 實測數秒完成。
- 3D 預覽：拖曳旋轉、滾輪縮放；可用 Wireframe、圖層開關（Terrain / Rivers / Roads / Trees / Bushes / Grass / Flowers / Rocks / Resources）逐層檢查地形是否合理。
- Quality（Low / Medium / High / Ultra）與 Advanced Graphics（陰影品質、像素比、FOV、霧效、曝光）先在預覽調到目標裝置跑得動的等級。
- 不滿意就改 seed 或參數按 New Generation 重生；生成在本地，重生不花點數。

### 4. 匯出

按 Export World，只有 2 種格式：

- HTML（.html）：單一自包含檔案，現代瀏覽器直接開、可離線檢視與分享——適合快速展示、給朋友看效果。
- Three.js Project（.zip）：含 world.json、geometry.bin、VisionPCG.js、材質檔（如 ForestMaterials.js）、README、preview.html——嵌入既有 Three.js 專案用。2026-12-19 實測（Forest Valley 128×128、Deep Woods、地形高度 20m、粗糙度 35%、平滑 50%、Even Spread、河流 0、道路 2 開 Branching、植被密度 50%、粒子全關）：zip 10.3 MB，解開後 geometry.bin 18.4 MB（19,282,952 bytes）佔絕大部分，world.json 約 66 KB、VisionPCG.js 約 263 KB、ForestMaterials.js 約 247 KB、preview.html 約 1.28 MB。生成耗時數十秒（不到 1 分鐘）顯示 Generation Complete。
- 沒有 glTF/GLB、OBJ、FBX、Unity、Unreal 匯出；需要這些格式的工作流不要選這工具。
- **生成完立刻匯出**：世界不存伺服器，未匯出就離開頁面成果可能遺失。

### 5. 嵌入專案並量測

- 解壓 Three.js Project，照 README 把 VisionPCG.js 與材質檔載入專案，world.json＋geometry.bin 是地圖資料。
- 量測三件事再交付：匯出檔大小（zip 與解壓後）、嵌入後首屏載入時間、目標裝置（手機）FPS；卡頓先降 Quality、關粒子與部分圖層（Grass/Flowers 最吃效能）。
- 手機遊戲場景以最小尺寸 128×128 起步，量測後再往上加。
- 2026-12-19 嵌入實測（地產大亨式 28 格棋盤環路測試）：場景原始約 70 萬三角形，隱藏外圍植被/地標層後約 27 萬；審查環境首載桌面 3.5–4.3 秒、手機約 7.9 秒（軟體 WebGL 審查環境，真機 FPS 需實機驗證）。
- 疊加玩法物件（如棋盤環路、建築、路徑）時先找平坦區：地圖中央可能是山脊、高差過大不適合放環路；實測把 28 格環路放在西南草甸平坦區，每格逐格貼地形高度（取該格地形 Y 座標放磚），棋子逐格跳動才不會穿地或浮空。

## 實測結論（2026-12-19 使用後驗證）

- **定位：適合製作遊戲場景（大地圖/環境底圖），不適合直接當桌遊棋盤底。** 地形與植被質感好、生成快、匯出可嵌入 Three.js；但 128×128 最小地圖的 geometry 就 18.4 MB、原始約 70 萬三角形，當棋盤底太重，必須先減面＋壓縮（見下方手機載入教訓）才堪用。
- 適合：地城/冒險遊戲的世界地圖與關卡環境、療癒場景底圖、快速打樣看場景氛圍。
- 不適合：需要輕量快速載入的棋盤/小品遊戲直接套用原始匯出；精確關卡動線（程序化地形不可逐格控制）。

## Pitfalls

- **未匯出就離開＝成果遺失**：生成在瀏覽器本地、伺服器不保存，重新整理或關分頁前務必先匯出。
- **匯出格式只有 HTML 與 Three.js zip**：沒有 GLB/OBJ，別答應使用者能進 Blender/Unity 編輯。
- **授權紅線**：可商用可修改，但原始匯出資產不得單獨販售或重新分發成資產包、不得做競爭 PCG 工具、須嵌入較大專案；工具程式碼屬 Vision Party，服務以現況提供不保證。
- **免費不保證永久**：v0.1.0 於 2026-12-19 上線，FAQ 明言未來可能調整收費；重要專案把匯出檔與 seed 參數存進專案版控，不要依賴網站隨時可重生。
- **大地圖效能**：256×256＋高密度植被在手機會卡；介面無 FPS 計數器，嵌入後自己量。
- **手機載入會卡在原始 geometry（2026-12-19 實測教訓）**：18.4 MB 的 geometry.bin 在手機 4G 下載幾乎不動、進度條卡住。解法是重新編碼壓縮後再傳輸：幾何量化打包＋索引 delta 編碼＋貼圖轉 WebP＋整包 gzip，實測壓到 2.82 MB（2,962,205 bytes，約原本 1/6.5；Node 端完整解碼驗證 535 個陣列、索引與原檔逐一一致，浮點量化最大誤差 4.1 公分，遠景地形可接受），前端串流下載後解壓還原。手機精簡模式：隱藏草、花、灌木與裝飾層，解析度上限 1.25x，棋盤與地形優先可見；桌面維持完整植被。載入畫面即時顯示已下載 MB／總 MB 與百分比，超過 60 秒未完成中止並顯示失敗原因與「重試載入」按鈕，不要無限卡住。交付手機場景時傳輸量目標 5 MB 以下。
- **程序化隨機的控制上限**：地形、河流、道路位置由 seed 與參數決定，無法逐格指定關卡動線；需要精確關卡設計時 PCG 只當底圖，玩法物件另外疊。
- **手機不適合生成**：官方建議桌機瀏覽器生成，手機僅基本觸控支援；交付給手機玩的場景在桌機生成匯出後再嵌入量測。

## Verification

交付場景時附可檢查證據，缺一項不算完成：

1. 生成證據：3D 預覽截圖（含模板名、seed、尺寸、時間/天氣設定），或生成進度完成畫面。
2. 匯出證據：匯出檔清單與大小（HTML 單檔 KB 數，或 zip 內容：world.json、geometry.bin、VisionPCG.js、材質檔、preview.html 各檔大小）。
3. 嵌入證據：嵌入專案後的實際畫面截圖（桌機＋手機寬度各一），證明地圖有正確載入、非空白或破圖。
4. 效能量測：目標裝置 FPS 數字與首屏載入時間，量測條件寫明（地圖尺寸、Quality 等級、裝置）；卡頓時附降級前後對照數字。手機交付另附壓縮前後傳輸量對照（原始 geometry bytes → 壓縮包 bytes）與手機精簡模式截圖（地形與玩法物件可見、裝飾層隱藏）。
5. 重現紀錄：seed＋完整參數清單存入專案（同參數重生應得到同一張地圖）。
6. 授權確認：交付說明註明依 Vision PCG Asset License 使用（商用可、須嵌入專案、不得單獨販售原始資產）。
