---
name: muse-video-prompt
description: AI 影片提示詞工作流：六段式分鏡模板、分段接續拼長片、抽幀自查。做 AI 影片（Muse 內建/Flow）時用。
---

# Muse Video Prompt（摘要整理版）

來源：https://github.com/masonmosen/muse-video-prompt-skill （MIT，757 stars，2026-12-02 更新），2026-12-11 由 使用者 分享 humanquantrade.ch Threads 貼文後學習。附小腳本 bin/extract_frames.py 只呼叫本機 ffmpeg/ffprobe 抽幀、無網路；未執行上游腳本，摘要版可用純文字流程。實際使用先讀上游 SKILL.md/references。

## 方法
1. 六段式提示詞：時長與畫幅／角色／場景／分時節拍 beats／鏡頭語言／音訊與對白／限制條件。另有 POV 生活、口播、多段變體。
2. 突破單段約 10 秒：依節拍拆段，用 snapshot ID 接續保持連貫，ffmpeg 無損拼接成 30 秒以上。
3. 每段生成後抽幀驗證：逐項寫下符合提示詞之處與漂移之處，不憑感覺。
4. 誠實限制：內建影片臉部鎖定弱、參考肖像不保證像，事先講明不 oversell。
5. 案例庫：每次實驗存案例卡（提示詞要點／結果／漂移／教訓）。

## 對 使用者 的用途
- Google Flow 深空影片、未來 AI 長影片分段製作與自查。
