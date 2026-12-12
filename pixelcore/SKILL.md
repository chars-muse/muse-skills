# Pixelcore（WebGL2 像素光影引擎）

來源：github.com/xikhar/pixelcore（2,657 stars，MIT，2026-12-12 查證；repo 2026-12-04 建立、僅 2 commits，星數高但很新，方法可學、引擎採用前先審）。零依賴 WebGL2 引擎：不從精靈表作畫，每幀由深度平面、形狀/形體/材質表面、光運算子（主光/補光/燈/投影/接觸陰影/霧/反射/泛光）與運動運算子組成，光由引擎計算不手畫，最後吸附到刻意色票。

## When to Use

- 做有光影氛圍的像素場景：像素遊戲畫面、無縫循環動畫、海報、UI 背景、角色展示。
- 技能庫 MMORPG 模式進階版：角色面板背景做成有燈光與視差的像素場景（助理角色 站在像素房間/舞台，升級時光效變化），而非靜態深色底。
- 地城遊戲的像素場景與戰鬥演出（單一 HTML 匯出）。

## Prerequisites

- 觀看需 WebGL2 瀏覽器；跑腳本需 Node 22+ 與 Chrome/Chromium，MP4/GIF 匯出需 ffmpeg。無 npm 套件依賴。使用前先審 scripts/ 與 engine/（146 個 ES 模組）再採用。

## Procedure

- 先定交付物種類（still/loop/film/game/character/ui）與尺寸、預算時間；只讀該種類需要的 reference 段落。
- 把輸入（文字/照片/草圖/截圖）轉成計畫：一列一個可見物，標平面、形狀、形體、材質、光、運動，尺寸用畫面比例。
- 第一頁就是計畫的第一個上光幀；之後逐項建表面、逐個加光運算子、加運動。
- Look rounds：round 工具出畫面＋近拍裁切、量測、列未完成項與下一步；regions 檢查每個區域的材質組成不只看色調。
- 預算節奏：約 80% 預算時強制擷取、跑檢查、交接（交接行先寫用掉分鐘數與未完成項）；無預算時靜圖/UI 約 45 分、循環/影片/小遊戲約 90 分並先告知。
- 擷取與匯出：shot 出定版 PNG 與每種光運算子的除錯視圖；record 逐幀錄 MP4/GIF（含腳本輸入與聲音、接縫裁決）；build-single 打包單一 HTML。
- 升級注意：專案持有自己的 engine 副本，升級要換專案的 engine/ 資料夾並看 CHANGELOG 的檢查項。

## Pitfalls

- 這是場景光影引擎，不是圖示產生器；小圖示用 PixelForge/手繪更合適，硬用 pixelcore 產 16px 圖示是殺雞用牛刀且難控。
- repo 很新（2 commits），引擎採用前先跑 selftest 並審模組；星數高不代表成熟。
- 光不手畫是原則：把陰影畫進素材會跟引擎光打架；素材給平面材質，光交給運算子。

## Verification

- selftest 通過；shot 除錯視圖逐光運算子檢查；record 接縫裁決通過（循環無跳幀）；單一 HTML 在 WebGL2 瀏覽器實際開啟播放。
