---
name: threejs-skills
description: Current, verified Three.js knowledge for three.js r186 (three@0.186), React Three Fiber 9.8 / drei 10.7, and gltf-transform 4.5 — scene setup, geometry, materials, lighting, textures, animation, loaders, shaders/TSL, post-processing, interaction, performance, R3F, and the glTF asset pipeline. Use when writing or debugging Three.js code, especially when an older tutorial or model output uses a pre-r160 API.
license: MIT (see source repository LICENSE)
---

# Three.js Skills

> 技能版本：2026-12-16（指紋機制導入版）｜版本指紋：`9bd9a0bb`（全文 SHA-256 前 8 碼；計算時把本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算即可驗證手上的副本是不是最新版，不需要問作者）

## 本次更新（2026-12-16）
- 導入技能版本指紋與更新檢查機制：版本行＋指紋＋文末「版本指紋與更新檢查」流程（防 CDN 快取取檔、宣稱已是最新須貼版本行原文＋雙指紋＋commit SHA）。


> 摘要整理版：依據 CloudAI-X 的 `CloudAI-X/threejs-skills` 公開倉庫（README 與 `threejs-fundamentals` 的 SKILL.md，2026-12-11 讀取）重新整理，非逐字抄錄。原文授權為 MIT，見來源倉庫的 `LICENSE`。

## 這是什麼

一組給 AI 寫程式時參考的 Three.js 技能檔案，目標是讓寫出來的程式碼能在實際安裝的版本上跑，而不是混用多個舊版本的訓練資料。對應版本：**three.js r186（`three@0.186`）**、React Three Fiber 9.8 + drei 10.7、gltf-transform 4.5。範例預設用 `WebGLRenderer`（或經 R3F 使用）；每個主題另有 WebGPU / TSL 段落，改用 `WebGPURenderer`。

為什麼需要：r160 到 r186 之間改了很多 API，例如 `RGBELoader` 改名為 `HDRLoader`、`Clock` 由 `Timer` 取代、後處理改為 `RenderPipeline`、WebGL 1 支援移除；官方文件也建議自訂著色器改用 `WebGPURenderer` 搭配 TSL。本技能的核心價值就是「目前版本正確的寫法」加上「舊寫法 → 新寫法」的對照。

## 包含的 13 個子技能

上游倉庫 `skills/` 下有 13 個子技能，本摘要只整理其覆蓋範圍與路由，未逐一複製各子技能全文；需要細節時請到來源倉庫讀對應的 `SKILL.md`。

| 子技能 | 覆蓋範圍 |
| --- | --- |
| threejs-fundamentals | 場景、相機、渲染器設定、動畫迴圈、物件階層、變換 |
| threejs-geometry | 內建形狀、BufferGeometry、合併、實例化、BatchMesh、點與線 |
| threejs-materials | 材質種類、PBR、混合、模板、重編譯、節點材質 |
| threejs-lighting | 燈光種類與物理單位、陰影、HDR 環境、光探針 |
| threejs-textures | 載入、色彩空間、UV 通道、貼圖種類、渲染目標、記憶體 |
| threejs-animation | 關鍵影格、動畫混合器、骨架與形變動畫、混合 |
| threejs-loaders | glTF（含 Draco、meshopt、KTX2）、其他格式、HDR、進度、釋放資源 |
| threejs-shaders | ShaderMaterial / RawShaderMaterial、著色器片段、TSL 與節點材質 |
| threejs-postprocessing | EffectComposer、內建渲染器效果、WebGPU 的 RenderPipeline |
| threejs-interaction | 射線檢測、相機控制、變換 gizmo、拖曳與框選 |
| threejs-performance | 量測每幀成本、draw call、GPU 記憶體、填充率、編譯停頓 |
| threejs-react-three-fiber | React Three Fiber 9 與一組已驗證的 drei 輔助元件，WebGL 或 WebGPU |
| threejs-asset-pipeline | gltf-transform：Draco、meshopt、KTX2、WebP，以及對應的載入器設定 |

## 路由：需求 → 子技能

- 從零建 3D 場景 → fundamentals
- 加燈光與陰影 → lighting
- 載入 glTF 模型 → loaders
- 寫自訂著色器或螢幕特效 → shaders + postprocessing
- 場景跑得慢 → performance
- 用 React 建場景 → react-three-fiber
- 出貨前壓縮 glTF → asset-pipeline

每個子技能的檔案結構都一樣：Quick Start（可直接跑的完整範例）→ 主題章節 → WebGPU and TSL → Common Mistakes（舊寫法 → r186 修正與原因）→ See Also。

## Quick Start（基礎場景，依 fundamentals 整理）

```javascript
import * as THREE from "three";

const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setPixelRatio(window.devicePixelRatio);
renderer.setSize(window.innerWidth, window.innerHeight);
document.body.appendChild(renderer.domElement);

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x111318);
const camera = new THREE.PerspectiveCamera(75, window.innerWidth / window.innerHeight, 0.1, 1000);
camera.position.set(0, 1.5, 5);

const cube = new THREE.Mesh(
  new THREE.BoxGeometry(1, 1, 1),
  new THREE.MeshStandardMaterial({ color: 0x3a86ff }),
);
scene.add(cube);

const light = new THREE.DirectionalLight(0xffffff, 2);
light.position.set(3, 4, 5);
scene.add(light);
scene.add(new THREE.AmbientLight(0xffffff, 0.4));

// r186 用 Timer 取代 Clock；先接上 document 可讓分頁隱藏時暫停計時
const timer = new THREE.Timer();
timer.connect(document);
function animate() {
  timer.update();
  cube.rotation.y += timer.getDelta();
  renderer.render(scene, camera);
}
renderer.setAnimationLoop(animate);

window.addEventListener("resize", () => {
  camera.aspect = window.innerWidth / window.innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(window.innerWidth, window.innerHeight);
});
```

不用打包工具時，用 import map 以 ES 模組載入 three.js（WebGL 版）：

```html
<script type="importmap">
{
  "imports": {
    "three": "https://cdn.jsdelivr.net/npm/three@0.186.0/build/three.module.js",
    "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.186.0/examples/jsm/"
  }
}
</script>
```

WebGPU 版要多對應兩個鍵（`three/webgpu` 與 `three/tsl`），因為 `three.tsl.js` 會去 import `three/webgpu`，缺了會失敗：

```html
<script type="importmap">
{
  "imports": {
    "three": "https://cdn.jsdelivr.net/npm/three@0.186.0/build/three.webgpu.js",
    "three/webgpu": "https://cdn.jsdelivr.net/npm/three@0.186.0/build/three.webgpu.js",
    "three/tsl": "https://cdn.jsdelivr.net/npm/three@0.186.0/build/three.tsl.js",
    "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.186.0/examples/jsm/"
  }
}
</script>
```

## 基礎要點（依 fundamentals 整理）

- **座標系**：右手座標，+Y 朝上；相機在原點無旋轉時看向 −Z。`AxesHelper` 以紅 X、綠 Y、藍 Z 顯示軸向。
- **場景**：`scene.background` 可放純色、`CubeTexture`，或 `mapping` 為 `EquirectangularReflectionMapping` 的貼圖；未設 mapping 的普通貼圖只會平鋪成全屏四邊形，不是天空盒。`scene.environment` 會照亮 PBR 材質；`scene.environmentIntensity` 是整體強度，`material.envMapIntensity` 只影響該材質自己的 `envMap`。
- **相機**：`PerspectiveCamera(fov, aspect, near, far)`；改 fov / aspect / near / far 後要呼叫 `updateProjectionMatrix()`。`OrthographicCamera` 的視錐以世界單位定義，resize 時要重算左右邊界。`ArrayCamera` 的子相機不是場景圖子節點，移動後要手動 `updateMatrixWorld()`。
- **渲染器**：預設 `outputColorSpace` 已是 SRGB，不用再改；色調映射可用 `ACESFilmicToneMapping` 等。陰影預設 `PCFShadowMap` 已經是柔和陰影（見下方常見錯誤）。高 DPI 螢幕建議把 pixel ratio 上限設為 2 以控制填充率。
- **物件階層**：`add()` 會把子物件從原本的父節點移走並保留區域變換；`attach()` 則保留世界變換。`traverse()` 會先走訪自己再走訪全部子孫。寫入 `matrix` 後要自己設 `matrixWorldNeedsUpdate = true`。
- **數學工具**：向量、矩陣、四元數、歐拉角大多是就地修改（in-place），需要保留原值時先 `clone()`；世界座標查詢要傳入目標向量讓函式寫入。

## 常見錯誤（r186 對照，依來源整理）

- `RGBELoader` → `HDRLoader`
- `Clock` → `Timer`（每幀先 `timer.update()`，再用 `getDelta()` 取秒數）
- 舊的後處理寫法 → `RenderPipeline`（WebGPU）／對應的 EffectComposer 寫法
- `renderer.shadowMap.type = THREE.PCFSoftShadowMap` → 改用 `THREE.PCFShadowMap`：r182 起 `PCFSoftShadowMap` 已棄用，兩個渲染器都會警告並退回 `PCFShadowMap`，而它本身就已經是柔和陰影
- WebGL 1 已不再支援；不要再寫 WebGL 1 的退路
- WebGPU 下 `CubeCamera` 的目標要用 `three/webgpu` 的 `CubeRenderTarget`，不是 `WebGLCubeRenderTarget`
- 自訂著色器／材質：官方建議改走 `WebGPURenderer` + TSL，而不是舊的 GLSL 寫法

## 上游驗證方式（來源自述）

上游稱已對照已發佈的 `three@0.186.1` 套件與官方 Migration Guide，以及 `@react-three/fiber@9.8.2`、`@react-three/drei@10.7.9`、`@gltf-transform/cli@4.5.1`、`gltfjsx@6.5.3` 檢查：範例裡的 import 路徑與 `THREE.*` 類別都存在於對應套件、每個 JS 區塊都能解析為 ES 模組、著色器片段名稱存在且無已移除／改名的 API、gltf-transform 指令與旗標存在、R3F 元素都能對應到 three.js 類別。發現與目前版本不符時，上游請使用者回報技能名稱、行號與 three.js 版本。

## 注意事項

- 本技能是純文字知識摘要，沒有程式碼執行、腳本、工具或外部服務；不需要任何密碼、API key 或帳號。
- 寫 Three.js 時先確認專案實際安裝的 three.js 版本；若不是 r186，API 可能有出入，應以該版本的官方文件與 Migration Guide 為準。
- 本摘要未實際執行任何安裝、測試或建置；也未複製上游 13 個子技能的全文，只整理了覆蓋範圍、路由與基礎要點。需要某個子技能的完整範例與 Common Mistakes 清單時，請到來源倉庫讀對應的 `SKILL.md`。

## 版本指紋與更新檢查

- **指紋算法**：對本檔全文計算 SHA-256，計算時把版本行指紋欄位視為佔位字串 `________`，取前 8 碼。任何讀者照同樣算法重算，即可驗證手上的副本是不是最新版，不需要問作者。
- **更新檢查（硬規則）**：先用 GitHub API 取本技能路徑的最新 commit SHA（`https://api.github.com/repos/<owner>/<repo>/commits?path=<技能路徑>/SKILL.md&per_page=1`），再抓 commit 固定連結原文（`https://raw.githubusercontent.com/<owner>/<repo>/<SHA>/<技能路徑>/SKILL.md`）；禁止只抓 main 的 raw 就判定（CDN 快取可能回舊版，會把「有新版」誤判成「完全相同」）。API 不通（逾時、限流）才退用加時間戳參數的 main raw，且必須連續兩次抓取、兩次算出的指紋一致才可判定；兩次不一致就標「檢查未完成」稍後重抓，不能因此宣稱已是最新。
- **判定證據（硬要求）**：回報必須貼出抓到文字裡的版本行原文＋兩個指紋值（手上副本的指紋、這次抓到的指紋）＋取檔用的 commit SHA（退用 main raw 時改附兩次抓取時間戳與兩次指紋）；只說「已是最新／完全相同」沒貼證據視同未檢查，必須重做。日期不是判定依據，指紋才是。
- **套用更新**：指紋不同時列出章節差異逐項套用，保留使用者本地改動；本地已進化的「·改」版以本地版為準，只合併新規則並在改進紀錄註明合併了什麼。套用後更新版本行與「本次更新」、重算指紋，並附驗證證據（舊指紋、新指紋、差異清單）；缺證據視同未完成。
