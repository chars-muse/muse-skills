# SpriteCook Skills（SpriteCook 精靈生成工作流）

來源：github.com/SpriteCook/skills（69 stars，MIT，2026-12-12 查證）。這是 SpriteCook（spritecook.ai）AI 素材生成服務的 agent 技能包：生成精靈、拋光去背、做 UI 套件、動畫化、匯出 Godot。

## When to Use

- 已連接 SpriteCook MCP 時：生成像素精靈、用 reference_asset_id 維持風格一致、用 reskin_character/reskin_animation 給既有角色/動畫換裝換色（不重做動畫）。
- 借用其工作流概念到其他生成管線：先查額度、非同步輪詢、asset_id 清單管理、去背 alpha 門檻拋光。

## Prerequisites

- **需要外部服務**：必須連接 SpriteCook MCP 伺服器並消耗其點數（credits）；技能本身只教用法，不提供生成能力。未連接前只能學方法，不能實際生成。
- 連接外部 MCP 前需使用者同意（查詢與圖片會送到該服務）。

## Procedure

- 生成前先查 credits 餘額，大批量前估算消耗。
- 非同步生成遵守輪詢契約：拿到 asset_id 後輪詢完成，不要重複送出。
- 用 canonical sprite_url（與選用 spritesheet_url）輸出；把可重用的 asset_id 存進本機清單（manifest），之後用 reference_asset_id 鎖風格、edit_asset_id 只改既有素材。
- 模型選擇：新像素精靈/角色用 Nano Banana 2.1；精確尺寸（16–128px）單精靈用 Pixel Engine Image（純文字、已去背）。
- reskin：reskin_character 給動畫角色換色/材質/服裝（同身體不重動畫）；reskin_animation 把成品動畫換外觀存新資產。技能庫 MMORPG 可用來給 助理角色 像素小人換階段服裝（新手→大師）。
- 拋光：去背後輪廓破損先看已存的 alpha cutoff 設定，用本機 Pillow 小工具比較門檻，選好後經 MCP 存回（不重跑生成、不花點數）；精靈表先拋光再切片，動畫逐幀檢查邊緣閃爍。
- UI 套件：先定概念圖，再生成透明元件表、抽出命名控制項與狀態、定 9-slice 中繼資料。
- 動畫：上傳本機圖拿 asset_id 後動畫化；去背用 remove_background；edge_margin=6 防出框；簡單動作可用 auto_enhance_prompt。

## Pitfalls

- 沒連 MCP 就宣稱能生成是騙人；先確認連接與點數。
- 重跑生成修去背問題是浪費點數：先調 alpha cutoff。
- asset_id 不存清單，之後就無法鎖風格或 reskin。

## Verification

- 生成前 credits 足夠、生成後 asset_id 已入清單；去背邊緣逐幀檢查無閃爍；reskin 後身體/動畫不變、只換外觀。
