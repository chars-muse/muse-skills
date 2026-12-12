---
name: sprite-stacking
description: 四視圖像素圖雕刻成可旋轉偽3D sprite（sprite stacking），適用地城遊戲道具/角色/場景。來源 danielwh2/sprite-stacking，MIT，2272 stars，2026-12-11 更新，2026-12-12 使用者 提供學習。
---
# Sprite Stacking（摘要整理版）
流程：top/side/front/back 四張正交像素視圖排一列 → voxel 只保留四視圖都覆蓋處（carve）→ 切成水平 slices strip（ground first）→ render 每層旋轉、pitch 壓縮、逐層抬 1px，得到可 360 度旋轉的偽 3D。
工具：skills/sprite-stacking/scripts/views_to_slices.py（Python3+Pillow+NumPy），--slices 15-20 粗獷/32-48 細緻，--round 圓塔/氣球，--colours 共享色盤，--normals/--emissive 輸出法線與自發光條，--html 產生 viewer（turntable/scene/play/16方向 sprite sheet 匯出）。
沒有生圖時 agent 自己用 Python 畫四視圖。完整 SKILL.md 與 scripts 使用時從 GitHub 原 repo 抓，不執行 npx 安裝。
用途：地城遊戲道具圖升級成可旋轉展示、Lovely/角色偽3D、像素場景。
