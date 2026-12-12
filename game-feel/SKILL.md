# Game Feel（打擊感 / Juice 調校）

來源：github.com/gamedev-skills/awesome-gamedev-agent-skills 的 skills/disciplines/game-feel/SKILL.md（14,813 stars，Apache-2.0，2026-12-12 更新與查證）。引擎中立的打擊感方法：trauma 震屏、hit-stop 凍幀、緩動、擠壓拉伸、擊退與多層回饋分級。只加回饋層、不改遊戲模擬本身（震屏移畫面不移實體、hit-stop 縮時間不卡邏輯）。

## When to Use

- 命中、跳躍、拾取、升級、按鈕等動作「功能對但沒感覺」時。
- 技能庫 MMORPG 怪獸戰鬥（撲擊、受擊、打退爆炸）、技能熟練升級華麗動畫、EXP 領取等回饋要打磨時。
- 決定回饋強度分級與無障礙開關（減震、減閃）時。

## Prerequisites

- 機制本身先能運作；juice 是加在事件上（hit、landed、picked_up、died），機制若不發事件，先補事件掛鉤，不要用輪詢猜。
- 知道目標平台的 tween/粒子/相機 API（網頁可用 CSS transform + requestAnimationFrame + canvas 粒子）。

## Procedure

- 核心原則：一次有感的命中 = 5–8 個小回饋在約 100ms 內一起觸發（音效、粒子、hit-stop、閃光、擊退、小震屏、數字跳出）。兩條鐵律：誇張但短暫、結束回靜止；強度依事件重要性分級（腳步 ≠ Boss 死亡）。
- 先給事件分級再配回饋包，用單一 feedback(tier, pos) 呼叫保證全遊戲比例一致：
  - small：trauma 0.10–0.20、無 hit-stop、粒子 0–4、tick 音效（腳步、金幣、UI hover）
  - medium：trauma 0.30–0.50、hit-stop 0.04–0.06s、粒子 6–12、閃光（一般命中、落地、拾取）
  - large：trauma 0.70–1.00、hit-stop 0.10–0.15s、粒子 20–40、閃光＋縮放＋數字（暴擊、Boss 命中、死亡、爆炸）
- 每個事件先上 2–3 個回饋通道，實測後逐一加到「讀得懂」就停；hit-stop 與震屏最強也最容易濫用，只留給衝擊事件。
- 震屏用 trauma 衰減模型：trauma 0..1 累加不重置、每秒衰減約 1.2–1.5、位移 = trauma²（小震幾乎不動、大震有力）；用多個不相關頻率的正弦疊加求平滑，不要逐幀隨機抖；只寫畫面 offset 不寫實體位置；衰減用真實時間（hit-stop 期間震屏照常消退）。
- Hit-stop：時間縮放降到約 0.05、持續 40–80ms（輕擊 40ms、重擊 100–150ms，超過像當機）；恢復計時必須走真實時鐘（被凍結的是虛擬時間）；重疊觸發時只有最新一次負責恢復（序號守門）。
- 所有移動都緩動不線性：pop 用 back overshoot、落定用 ease-out、預備動作才用 ease-in；擠壓拉伸 10–25%（超過 30% 變卡通）；UI pop 150–250ms；擊退 150–400 單位/秒且快速衰減；受擊閃光 60–120ms。
- 無障礙：出貨必附震屏強度 0–100%、減閃光、減鏡頭運動開關（對應 prefers-reduced-motion）。

## Pitfalls

- Hit-stop 與震屏用在例行小事上會變噪音與暈眩感；分級表就是防線。
- 震屏寫到實體座標會改判定；永遠只動視覺層。
- Hit-stop 恢復計時若用被縮放的時間會永遠凍住。
- 回饋結束必須回到精確靜止值（scale 回 1.0、offset 回 0），殘留偏移會累積成「畫面歪了」。
- 只加單一效果（只有震屏）讀起來粗糙；有感來自多通道同時觸發。

## Verification

- 無頭檢查：30ms 內連觸發兩次事件，斷言時間縮放在較長的 hit-stop 後回到 1.0、trauma 在 1/decay 秒內歸 0、每個 scale tween 結尾精確等於靜止值。
- 再實機看：命中是否讀得懂、會不會暈、凍幀期間輸入是否還註冊。
- 網頁版：用 requestAnimationFrame 時間戳驗證 hit-stop 恢復、震屏衰減曲線與粒子數量對照分級表。
