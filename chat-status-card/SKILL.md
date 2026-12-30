---
name: chat-status-card
description: "Use when 使用者說「聊天室狀態」、問上文用量/還剩多少/要不要壓縮，或助理覺得自己開始忘記事情、重複問、只回話不動手時：當場查這個聊天室的真實上文用量，用定版範本貼出聊天室狀態卡（環形進度、已用/還剩/距自動壓縮詞元、壓縮次數），卡下加 /compact 與 /clear 按鈕。"
---

# Chat Status Card（聊天室狀態卡）

用定版範本 `assets/chat-status-card.html` 貼一張聊天室狀態卡：極光背景、星點粒子、粉色霓虹管加青色流光、環形進度。版式不要自己重畫，照範本填數字，貼出來才會跟定版一模一樣。

## When to Use

- 使用者說「聊天室狀態」，或問上文用了多少、還剩多少、要不要壓縮。
- 助理覺得自己開始忘記事情（重複問剛交代的事、只回話不動手）：不要硬撐著聊，直接丟這張卡，建議使用者打 /compact 或 /clear。

## Prerequisites

- 先查這個聊天室當下的真實上文用量：已用詞元、上限、自動壓縮觸發點。查不到就明說查不到，不要用猜的數字填卡。
- 壓縮次數以最近一次 /clear 之後重算。系統表只有累計總數，clear 後次數靠基準相減：丟卡時先查該聊天 agent 的壓縮總數（muse.db：`agent.agent_compactions` join `agent.agents`，`root_session_id` 等於該聊天 chat_id，count 總數），再用 `scripts/compactions.py count` 對基準檔算 clear 後次數。查不到基準就顯示累計並標明「累計 N」，不要填 0、不要編 clear 後次數。

## Procedure

1. 查用量：已用詞元 `used`、上限 `limit`、自動壓縮觸發 `trigger`；壓縮總數用 muse.db 查 `agent.agent_compactions` join `agent.agents`（`root_session_id` = 該聊天 chat_id）count。
2. 跑填卡腳本產出卡片 HTML（等級、顏色、建議文字、圓環進度都由腳本算，不要手改）。帶 `--compactions-total` 與 `--chat-id`，腳本自己對基準檔（預設 `~/workspace/card-shots/compaction-baselines.json`）相減；沒基準顯示「累計 N」且不以累計數拉高等級：

   ```bash
   python3 scripts/fill_card.py --used <used> --limit <limit> --trigger <trigger> --compactions-total <total> --chat-id <chat_id> --out /tmp/status-card.html
   ```

3. 用聊天卡片貼出產出的 HTML，卡片下方外面加兩個虛線選項按鈕，選項文字就是 `/compact` 與 `/clear` 本身，使用者點了直接送出指令。
4. 卡外文字一句話講結論，例如「現在 36%，正常。」不要把卡面數字在文字裡重抄一遍。

分級（腳本已內建）：<50% 正常（綠）、50-64% 注意（黃）、65-77% 該壓縮了（橘，建議 /compact）、>=78% 接近自動壓縮（紅，建議 /clear）。壓縮次數警告另計：0-2 正常、3-4 注意、5-7 該 clear、>=8 接近上限，卡片等級取百分比與次數較嚴重者。分級規則不要寫在卡面上，卡面只留等級標籤、百分比、已用、還剩、距自動壓縮、壓縮次數、建議。

## 記錄 clear 基準

使用者按 /clear 後（或發現聊天已 clear 的第一則訊息），立刻查該聊天 agent 的壓縮總數，記錄基準，之後的卡才算得出 clear 後次數：

```bash
python3 scripts/compactions.py record-clear --chat-id <chat_id> --total <total_at_clear>
```

基準檔每聊天一筆：chat_id、當時總數、clear 時間。沒記基準的聊天，卡上只能顯示累計，這是之前填 0/未知的原因，不要重蹈。

## Pitfalls

- 外層容器背景透明加 `clip-path:inset(0 round 27px)` 圓角裁切，四角不得有深色銳角；外層不可加 `overflow:hidden`，會讓卡片高度量測變短、底部被切斷。
- 圓環底軌 `rgba(255,255,255,.30)` 要看得到整圈；12 點鐘白刻度是 0% 起點，橘刻度是 78% 自動壓縮線，兩個刻度不要拿掉。
- 「已用詞元」標籤跟等級色同步（正常時高亮綠 `#4ade80`），「距自動壓縮」標籤固定橘色 `#ff8c42` 跟圓環橘刻度同色，大數字維持白色。
- 數字格防切字：360px 寬下數字不得被裁切；範本已用 clamp 縮字，改版式時要重新截圖驗證。
- 修好就停：卡片貼出後不要自己再改一版再丟，使用者沒說改就不動。

## Verification

- 填卡腳本輸出 `percent=` 與 `level=`，且產出 HTML 沒有殘留 `{{...}}`（腳本會擋下並報錯）。
- 360px 寬截圖檢查：四角透明圓角、底部完整不被切、數字不切字、白起點刻度與橘壓縮刻度都在、霓虹管繞卡。
- 卡面數字跟查到的用量一致：百分比＝已用/上限、還剩＝上限-已用、距自動壓縮＝觸發點-已用。
- 壓縮次數：有基準時卡上＝總數減基準；沒基準顯示「累計 N」。用 `scripts/compactions.py count --chat-id <id> --total <total>` 驗算，display 與卡面一致。
