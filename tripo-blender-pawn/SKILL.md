---
name: tripo-blender-pawn
description: 把 2D 角色圖做成可動畫的 3D 棋子/角色：Tripo 單圖轉 3D → Blender 腳本綁骨 → GLB 匯出。當使用者想把角色圖變成 3D 模型、做遊戲棋子、3D 角色動畫、或問 Tripo/Blender 綁骨流程時使用。
---

# Tripo + Blender 3D 棋子管線

## When to Use
- 把一張角色參考圖做成 3D 模型並綁骨動畫（遊戲棋子、桌遊角色、網頁 3D 展示）。
- 使用者提到 Tripo、圖轉 3D、Blender 綁骨、GLB 匯出。

## Prerequisites
- Tripo Studio 帳號（studio.tripo3d.ai）。免費方案：每月 200 點，匯出僅限 H2.5 模型（15 點/次匯出額度），單圖轉 3D H2.5+2K 貼圖 25 點；多視圖（四視圖）限付費。免費產出為公開授權、不可撤銷、非商用；商用或專屬權利必須先升級 Pro（$20/月）再生成。
- Blender（本機 ~/workspace/tools/blender/blender，4.2.9 LTS）。無 GPU 環境渲染用 Cycles CPU（Eevee 需 libEGL，headless 會失敗）。
- 角色 2D 參考圖：正面對稱、四肢與身體微分離、全身可見、乾淨背景最佳。Tripo 單圖模式無提示詞欄位，可先用站內 Edit Image 把參考圖改成站立姿勢（10 點）。

## Procedure
1. Tripo：上傳參考圖 → H2.5 + 貼圖 2K 生成（25 點）→ 預覽檢查外觀（圓頭身、心形臉等角色標準）→ 匯出 FBX（2K 貼圖）。
2. Blender 腳本（範例 ~/workspace/tripo-pawn/rig.py）：
   - 匯入 FBX，Decimate 到約 12k 面（50 萬面原模 → 12k，ratio=目標/原面數）。
   - 建骨架：root/body/head/ear.L/ear.R/arm.L/arm.R/foot.L/foot.R（依角色調整）。
   - 權重用區域規則分配（高度帶 + x 符號分左右肢），每頂點正規化。
   - 動畫：idle（呼吸浮動+耳朵微動）、hop（壓縮→跳起→落地）、happy（彈跳+舉手）。
   - 每支動畫逐幀檢查 min_z ≥ 0.002（不穿地），不合格抬高 root。
   - 匯出 GLB（export_apply=True, export_animations=True）。
3. 渲染預覽驗證：Cycles CPU 16 samples，正面相機，idle/hop/happy 各一幀拼圖檢查。

## Pitfalls
- **PoseBone rotation_mode 預設 QUATERNION**：用 rotation_euler 下 key 前必須先 `bone.rotation_mode="XYZ"`，否則旋轉完全不生效（實測踩過：動畫看似有 key 但角色不動）。
- **Action 必須 use_fake_user=True**：否則存檔只保留作用中那支，其餘動畫被清掉，GLB 也會缺動畫。
- 骨骼 location 是骨骼本地軸（Y 沿骨骼方向），上下跳用 root 的 location.z 前先驗證方向。
- 手臂舉起的旋轉軸依骨骼 roll 而定；用頂點質心 z 量測驗證，不要只看渲染猜。
- Tripo GLB 帶 EXT_meshopt_compression，Godot 讀不了、Three.js 需 MeshoptDecoder；走 FBX→Blender→標準 GLB 繞開。
- Tripo auto-rig 對非人形（鳥、四足）很弱，圓形角色用腳本綁骨較可靠。
- 免費版匯出按鈕帶會員皇冠的模型（非 H2.5）無法匯出；生成前確認模型版本。

## Verification
- Decimate 後面數輸出（目標 ±10%）。
- 三支動畫 GROUND min_z ≥ 0（不穿地）。
- 渲染拼圖：idle 正常站立、hop 離地、happy 舉手，三者外觀可辨。
- GLB 檔案存在且含三支動畫（Blender 匯入回讀 actions 列表）。
- 實測紀錄（2026-12-19）：Davely 棋子，Tripo 耗 35 點（編輯 10 + 生成 25），FBX 14.2MB → 12k 面 GLB 1.3MB，idle/hop/happy 通過，min_z=0.0001。
