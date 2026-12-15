---
name: pptx
description: Use whenever a .pptx or .potx file is involved in any way — as input, output, or both. This covers creating slide decks, pitch decks, or presentations; reading, parsing, or extracting text from a .pptx or .potx file (even if the extracted content will be used elsewhere, such as in an email or summary); editing, modifying, or updating existing presentations; combining or splitting slide files; and working with templates (.potx), layouts, speaker notes, or comments. Trigger whenever the user mentions "deck", "slides", "presentation", or references a .pptx or .potx filename, regardless of what they plan to do with the content afterwards.
license: Apache License 2.0 (see LICENSE.txt in the source repository)
source: https://github.com/anthropics/skills/tree/main/skills/pptx
---

# PPTX — 建立、編輯與分析簡報

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`b328a566`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


## 是什麼

`.pptx`（與範本 `.potx`）本質上是裝著 XML 檔案的 ZIP 壓縮包。這個技能說明如何用三種路線處理它：從零新建、用範本或既有檔案編輯、以及讀取內容做分析。適用情境包括新建投影片、改既有簡報、合併或拆分檔案、套用範本與版面、處理講者備註與註解。

## 按任務選方法

| 任務 | 做法 |
| --- | --- |
| 新建簡報 | 用 pptxgenjs 寫腳本產生；除非使用者只要快速草稿，否則建成結構化簡報（見下） |
| 編輯既有簡報或從範本建立 | 解壓縮 → 改 `ppt/slides/slideN.xml` → 重新壓縮 |
| 讀取內容 | 原技能附的 `scripts/slide_text.py`（每張投影片一段，附標題、文字、表格、圖表資料、圖片替代文字與講者備註）；看版面可用 `scripts/thumbnail.py` 產生標示過的縮圖網格 |

## 原技能附的輔助腳本（本摘要版未複製，需回來源取用）

- `scripts/slide_text.py deck.pptx`：把每張投影片的標題、文字、表格、圖表資料（散佈圖與泡泡圖僅系列名稱）、圖片替代文字與講者備註輸出為 Markdown；也可讀 `.potx`。
- `scripts/thumbnail.py deck.pptx [prefix]`：產生每張投影片的標示縮圖網格，僅支援 `.pptx`。務必傳第二個參數（以簡報命名），否則預設值會覆蓋同一目錄下其他簡報的縮圖。
- `scripts/add_slide.py unpacked/ slide2.xml [--after slideN.xml]`：複製一張投影片（或版面配置檔）並處理全部套件登記；也可直接對 `.pptx` 用 `-o out.pptx`。
- `scripts/clean.py unpacked/`：刪除不再被參照的投影片、媒體與關聯檔；在 `<p:sldIdLst>` 定稿後執行。
- `scripts/apply_theme.js`：Node 模組或命令列工具，把主題的顏色與名稱寫入簡報主題，適用於結構化簡報。
- `scripts/office/validate.py deck.pptx [--original src.pptx]`：檢查綱要、關聯、內容類型、圖表與投影片，每個失敗都附修復建議；由範本衍生的簡報要傳 `--original`，以範本為基準比對，免得把範本本身的錯誤算在自己頭上。
- `scripts/office/soffice.py --headless --convert-to pdf deck.pptx`：LibreOffice 轉檔包裝（在沙箱中直接叫 `soffice` 會卡住）。

## 用 pptxgenjs 新建：常見陷阱

- pptxgenjs 已預裝，直接 `require('pptxgenjs')` 即可；只有在 require 失敗時才 `npm install pptxgenjs`。
- 先設 `pres.layout` 再加投影片。預設 `LAYOUT_16x9` 是 10" × 5.625"，不是 13.3" 寬；超出邊緣的座標會被寫入但不顯示。`LAYOUT_WIDE` 才是 13.3" × 7.5"。
- 顏色用不帶 `#` 的六位十六進位，如 `"FF0000"`；帶 `#` 或八位（含透明度）會損毀檔案。半透明改用 fills/images 的 `transparency: 0-100`，陰影用 `opacity: 0.0-1.0`，兩者不可互換。
- pptxgenjs 會就地修改傳入的選項物件（首次使用時把值轉成 EMU），不要在兩次 `add*` 呼叫間共用同一個 shadow/選項物件，每次建新的。
- 陰影 `offset` 必須 ≥ 0；想往上投陰影用 `angle: 270` 配正 offset。
- `letterSpacing` 會被靜默忽略，真正有效的是 `charSpacing`。
- 清單：每個項目設 `bullet: true`，不要手打 `•`（會出現雙重項目符號）；除最後一項外每項設 `breakLine: true`；用 `paraSpaceAfter` 控制項目間距，不要用 `lineSpacing`。
- 每個輸出檔用一個新的 `pptxgen()` 實例，不要重用。
- `rectRadius` 只對 `ROUNDED_RECTANGLE` 有效，對 `RECTANGLE` 無效。
- 不支援漸層填滿，改用漸層圖片當背景。
- 沒有 `placeholder` 的 `addText` 都要加 `isTextBox: true`，否則形狀缺少 `txBox="1"`，螢幕閱讀器會把它當圖形而非文字框（外觀不變）。
- 文字框有內建內距；文字要與形狀、線條或圖示對齊時設 `margin: 0`。
- 講者備註用 `slide.addNotes("...")`（純文字，每張投影片一次），不要放在投影片上的文字框裡。
- 圖表盡量用原生圖表：用 `addChart()`，組合圖傳 `{type, data, options}` 陣列。PowerPoint 沒有原生形式的圖表類型（如 Sankey、網路圖、和弦圖）才用圖片。PowerPoint 有但程式庫沒暴露的功能（如趨勢線、誤差線），自己算出額外系列或事後處理 OOXML，不要退回成渲染圖片。
- 預設圖表很陽春：要設標題（`showTitle` + `title`）、資料標籤（`showValue: true` + `dataLabelPosition`）、用調色盤的 `chartColors`，並收斂座標軸與格線樣式；單一數列通常隱藏圖例。
- 堆疊長條/直條圖的 `dataLabelPosition` 只能用 `ctr`、`inEnd` 或 `inBase`，`outEnd` 會損毀檔案。
- 使用 `secondaryValAxis`/`secondaryCatAxis` 的組合圖，圖表選項必須同時有 `valAxes` 與 `catAxes`，各兩筆；缺了會讓 PowerPoint 丟棄該圖表並回報檔案損毀。
- 寫檔後執行 `validate.py` 檢查；它會指出 PowerPoint 拒絕或修復的圖表與投影片 XML 問題並給修復方向，修正應改在產生器裡，不要手改壓縮後的 XML。
- 不要重新排序 `<p:presentation>` 的子元素，否則簡報可能無法開啟。
- 圖示：把 react-icons 渲染成 SVG，再用 sharp 以 ≥256px 點陣化，經 `addImage({ data: "image/png;base64," + ... })` 插入，前綴不可少。
- `defineSlideMaster()` 建立的是投影片「版面配置」，不是母片；每個呼叫產生一個 `slideLayoutN.xml`，共用一個無法更改的母片。對使用者溝通時稱之為版面配置。
- `pres.company` 與 `defineSlideMaster()` 的 `title` 寫入 XML 時不做跳脫，內容有 `&`（如公司名）時要寫成 `&amp;`，否則檔案無法解析、驗證失敗；標題、主旨、作者、章節標題等其他欄位會自動跳脫。

## 結構化簡報（建議預設做法）

以主題、版面配置、佔位符與章節建立的簡報，可在單一位置統一樣式，且能在 PowerPoint 裡直接編輯。除非使用者只要快速草稿，一律這樣建：

1. **先定主題**：`THEME = { name, headFontFace, bodyFontFace, colors: { dk1, lt1, dk2, lt2, accent1…accent6, hlink, folHlink } }`，顏色用十六進位。`pres.theme` 只接受兩種字體，之後不要再逐處指定字體（標題用標題字體，其餘用內文字體）；圖表文字預設是 Arial，改用 `"+mn-lt"`（主題內文字體）或 `"+mj-lt"`（主題標題字體）。
2. **顏色一律用 `pres.SchemeColor`**（如 `C.text1`/`C.text2` 對應 `dk1`/`dk2`，`C.background1`/`C.background2` 對應 `lt1`/`lt2`）。但有幾個只接受十六進位的選項（格線顏色、陰影顏色、單一系列長條圖的 `invertedColors` 或多於一個的 `chartColors`）要直接用 `THEME` 的十六進位值，否則會被寫成不跟隨主題的色值。
3. **章節**：在該章節第一張投影片前呼叫 `pres.addSection({ title })`，並在每張投影片設 `sectionTitle`；沒設的投影片會落入多餘的 "Default-N" 章節。
4. **每個投影片框架一種版面配置**（`defineSlideMaster()`）：標題頁、章節分隔頁、僅標題、圖表加評論、表格等；設計有深淺變化時做深淺兩版。文字區用具名佔位符承載位置、大小、粗細與顏色；圖表、圖片與表格佔位符也要設顏色，否則提示文字與陣列內容會變成硬編碼黑色。頁尾文字、標誌與頁碼放在版面配置上，不要放在投影片上。
5. **按名稱填入**：`addSlide({ masterName, sectionTitle })` 後用 `addText("…", { placeholder: "title" })`，不需再給位置、大小或顏色；佔位符未設定的屬性（斜體、對齊、字體）仍可另外指定。拼錯 `placeholder` 或 `masterName` 會靜默失敗（文字框跑到 0,0 或變成空白版面）。只有 `title`、`body` 與 `chart` 佔位符能單靠名稱填入；`addImage({ placeholder })` 只取佔位符的 x、y，不取大小，要另外傳 `w`/`h`；`addTable({ placeholder })` 只取 x、y，務必傳 `w`，自動分頁時還要傳 `x`、`y` 與 `autoPageSlideStartY`，並在版面配置留出避開頁尾的下邊距，續頁標題用 `slide.newAutoPagedSlides` 填。
6. **版面配置是框架，不是內容**：卡片、圖示、數據強調與圖片仍逐張投影片組合，使用主題顏色並給每個物件 `objectName`；多數內容頁用「僅標題」版面配置即可。
7. **寫檔後再套主題**：`await pres.writeFile({ fileName: "deck.pptx" })` 之後執行 `await applyTheme("deck.pptx", THEME)`。pptxgenjs 本身寫不出主題顏色，未執行前主題色會解析成 Office 預設調色盤。若它因某個只接受十六進位的選項用了主題色而報錯，修正該處後重建。

## 編輯既有簡報與範本

先挑版面：用 `thumbnail.py` 對範本產生標示縮圖網格（務必傳第二個參數、以簡報命名；只接受 `.pptx`，`.potx` 先複製改名成 `.pptx`），搭配 `slide_text.py` 把每個內容段落對應到範本投影片，並變換版面，不要每節都用同一種標題加項目符號。

基本流程（解壓、改檔、重壓、驗證）：

```
python3 -c "import sys,zipfile; zipfile.ZipFile(sys.argv[1]).extractall('unpacked')" deck.pptx
python scripts/add_slide.py unpacked/ slide2.xml --after slide2.xml   # 複製投影片或版面配置
# 重新排序 / 刪除投影片：改 ppt/presentation.xml 裡的 <p:sldIdLst>
python scripts/clean.py unpacked/                                     # 刪除後清理孤兒檔案
# 在 ppt/slides/slideN.xml 編輯投影片內容
(cd unpacked && rm -f ../out.pptx && zip -XrDy ../out.pptx .)         # 從目錄內壓縮；先刪舊檔
python scripts/office/validate.py out.pptx --original deck.pptx
```

注意事項：

- 先做結構工作（新增、刪除、重新排序），再改投影片內容。`add_slide.py` 會原樣複製投影片，事後複製會連已改的內容一起複製；`clean.py` 會刪除 `<p:sldIdLst>` 裡沒有的投影片，包括剛寫好的那張。
- 不要手動複製投影片檔案，`add_slide.py` 會完成所有登記並回報產生的檔案；直接對檔案操作時務必傳 `-o`，否則會就地改寫輸入檔。複製的投影片仍參照來源的圖表、SmartArt 與內嵌物件，不是複製一份，改一張的圖表會影響另一張。
- 若用 python-pptx：它無法複製投影片（只能用 `add_slide(layout)` 新增）；`text_frame.text = "..."` 會把段落壓成單一無樣式 run，應改 `run.text`；它讀不到範本美術常用的 SVG/EMF，`add_picture` 會報錯。
- 舊版 `.ppt` 要先轉成 `.pptx`（可用 `soffice.py --headless --convert-to pptx`）。`.potx` 解壓與打包方式相同，輸出要保留 `.potx` 副檔名。
- 重用範本圖示或圖片時，複製已包含它的投影片或版面配置。
- 填範本時：若用腳本改 XML，用 `defusedxml.minidom` 解析，不要用 `xml.etree.ElementTree`（它會重寫命名空間前綴、損毀檔案）。範本欄位數與來源項目數不同時，刪除整個多餘群組（圖片加文字框），不只刪文字，之後再檢查有無孤兒視覺元素。每個清單項目一個 `<a:p>`，不要把多項併成一段；複製相鄰的 `<a:pPr>` 保留間距；標題、章節標題與行內標籤（如 `Status:`、`Owner:`）在 `<a:rPr>` 加 `b="1"`。項目符號繼承版面配置，只在要覆寫時加 `<a:buChar>`、`<a:buAutoNum>`（編號）或 `<a:buNone>`，不要手打 `•`。首尾有空格的文字要在 `<a:t>` 加 `xml:space="preserve"`。

## 內容與流程

- 每張投影片一個訊息；簡報按主題、一個訊息接一個訊息推進。
- 常見結構是金字塔式：先講主要訊息，接著是預告各章節的摘要，然後是各章節，最後是結論，通常附上依 findings 行動的下一步。
- 結構配合篇幅：短簡報可能不需要引言與結論；長簡報可能需要在主題間加分隔頁。
- 按簡報目的組織：做決定、達成共識、慶祝、解決分歧，或開啟討論。
- 按使用方式設計：現場簡報靠口述、可能有討論；預讀文件要自己承載完整敘事。現場面對高層要少字、多視覺；給專家或離線閱讀的簡報，字多、細節多有時是對的；分析報告仰賴圖表與表格。
- 現場簡報篇幅：每張投影片約 1.5 至 2 分鐘，若有問答要預留時間。

## 設計建議

- 不要做無聊的投影片：白底加純項目符號不會讓人印象深刻，每張投影片都要有視覺元素（圖片、圖表、圖示或形狀）。
- 開始前：選大膽且與內容相關的調色盤（換到完全不同的簡報還成立，就不夠具體）；一個主色佔 60–70% 視覺比重，1–2 個輔助色加一個鮮明強調色，不要各色平分；標題與結論用深色背景、內容用淺色（「三明治」結構），或全程深色營造高級感；選一個視覺母題並貫穿全場（例如圓角圖片框、彩色圓圈裡的圖示），不要用色條或強調線當母題。
- 參考調色盤（原文附十組主題色，見來源 SKILL.md 的 Color Palettes 表；依主題挑，不要預設用通用藍色）。
- 每張投影片的版面選項：雙欄（左文右圖）、圖示加文字列（圖示在彩色圓圈中、粗體標題加下方說明）、2×2 或 2×3 網格、半幅出血圖片加內容覆蓋。數據呈現：大字數據強調（60–72pt 數字加下方小標籤）、對照欄（前後、優缺點、並排選項）、時間軸或流程（編號步驟加箭頭）。視覺修飾：章節標題旁的小彩色圓圈圖示、關鍵數據或標語用斜體強調。
- 字體：寫入 `.pptx` 的字體名稱由使用者的 PowerPoint 渲染，不是這個環境；視覺 QA 用 LibreOffice 渲染，缺字體會用替代字體，有些替代字體寬度不同，QA 看到的溢出（或剛好裝下）未必是真實情況。安全字體（QA 與 Office 都能真實呈現寬度）：Arial、Calibri、Cambria、Times New Roman、Courier New、Bookman Old Style、Century Schoolbook，內文與任何在意版面是否裝得下的地方用這些。想有個性又零 QA 風險：標題用安全清單裡的襯線字體（Cambria、Bookman Old Style、Century Schoolbook），內文用 Calibri 或 Arial。若使用者指定清單外的字體（如 Georgia、Trebuchet MS），照用，但容器多留約 10% 寬裕，且不要相信 QA 對那些元素的文字適配判斷。QA 不可信的字體（替代字體寬度不同）：Georgia、Trebuchet MS、Impact、Arial Black、Garamond、Consolas、Palatino Linotype；Calibri Light 依環境而異，也視為不可信。不要預設用 Aptos（Office 2023 後的預設字體，在此環境沒有等寬替代字體，舊版 Office 也可能沒有）。
- 字級參考：投影片標題 36–44pt 粗體；章節標題 20–24pt 粗體；內文 14–16pt；說明文字 10–12pt 柔和色。
- 間距：邊距至少 0.5"；內容區塊間 0.3–0.5"；留白，不要塞滿每一寸。
- 常見錯誤：不要重複同一種版面；標題不要以句號結尾；同類投影片的標題位置、字體、大小與對齊要一致；各圖表的標籤外觀要一致；內文左對齊、只置中標題；標題與內文要有明顯大小對比（標題 36pt 以上對 14–16pt 內文）；不要預設藍色；間距選 0.3" 或 0.5" 後全場一致；不要只美化一張、其餘留白；不要做純文字投影片；文字框與線條或形狀對齊時設 `margin: 0` 或預留內距；圖示與文字都要與背景有足夠對比；絕對不要在標題下加強調線；絕對不要加裝飾性色條或強調條紋（包括橫跨投影片寬度的頁首/頁尾色條、側邊直條、卡片邊緣的細條、矩形的單邊框線），想區隔卡片改用淡色背景、陰影或圖示；沒有指定背景時用白色（`FFFFFF`）或使用者品牌色，不要預設米色/奶油色；文字溢出形狀時縮小字級、拆成多張或放大容器，不要讓內容被切掉；新建簡報不要把字縮到小於字級表的下限（內文 14pt、說明 10pt），到下限就刪字、放大容器或拆投影片，編輯既有簡報或範本時則配合原有字級。

## QA（必要）

第一次渲染通常有幾個真實問題（重疊、溢出、未對齊），找出並修復，只重新渲染改過的投影片，然後停手。

1. **內容 QA**：用 `slide_text.py` 檢查有無缺漏、錯字、順序錯誤。用範本時，再用關鍵字搜尋殘留的佔位文字（如連續 x、lorem ipsum、TODO、`[insert` 等）；有命中就先修好。
2. **檔案 QA**：`validate.py output.pptx`（從零建立）或 `validate.py output.pptx --original src.pptx`（由範本建立）。由範本建立的一律傳 `--original`，否則範本自帶的綱要錯誤會被誤算，真正的問題也可能藏在其中；但結構檢查（關聯、內容類型、圖表）不受 `--original` 影響，要另外判讀。注意：通過驗證不等於檔案一定有效（例如重複超過上限的圖表元素也能通過）；從範本投影片刪除有動畫的形狀時，也要刪除該投影片的 `<p:timing>` 元素，否則 PowerPoint 會要求修復檔案。
3. **視覺 QA**：把投影片轉成圖片後逐張檢查。轉檔方式：`soffice.py --headless --convert-to pdf` 再用 `pdftoppm -jpeg -r 150` 轉成 JPG；修復後要重新跑整組指令，PDF 才會反映最新內容。檢查重點：文字溢出或被切（最常見，先看）、元素重疊、來源註解或頁尾與上方內容碰撞、間距小於 0.3" 或區塊幾乎相貼、間距不均、邊距小於 0.5"、同類元素未對齊、低對比文字、範本裝飾在換字後錯位、低對比圖示、文字框太窄造成過度換行、同類投影片標題高度不一或圖表標籤風格不一、單字或數字與單位被拆到兩行、殘留佔位內容。

## 依賴

- `pptxgenjs`（npm，預裝；只有 require 失敗才安裝）
- `python-pptx`、`Pillow`、`defusedxml`、`lxml`（pip；供 slide_text、thumbnail、clean、validate 使用）
- LibreOffice（`soffice`，經 `scripts/office/soffice.py` 包裝以適應沙箱環境）
- `pdftoppm`（Poppler，供轉圖片做視覺 QA）

## 來源與限制

- 來源：https://github.com/anthropics/skills/tree/main/skills/pptx ；授權：Apache License 2.0（以來源 `LICENSE.txt` 為準）。
- 本檔為自行整理的簡潔摘要版，非逐字抄錄；原 SKILL.md 的調色盤完整表格與個別腳本的細節請回來源查閱。
- 本次只讀取公開頁面文字，未複製 `scripts/` 等輔助檔案、未安裝或執行任何腳本、未實際跑過建立或驗證流程；要使用腳本功能時需另行從來源取得。
- 不需要密碼、API key 或 token；無對外傳輸資料的要求。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
