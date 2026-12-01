# 羊來了有限公司 Mevis Agritech 官網

純靜態網站（HTML + CSS），用 GitHub Pages 免費託管，目的之一是通過 Meta 商家驗證與網域驗證。

| 檔案 | 內容 |
|---|---|
| `index.html` | 首頁：羊電共生、服務、三郎牧羊場國產羊肉、關於、聯絡 |
| `privacy.html` | 隱私權政策（含資料刪除方式，Meta 需要） |
| `terms.html` | 服務條款（網路購物） |
| `style.css` | 樣式，依 2026 品牌規範：群青藍 #00529D、光蔚黃 #FFE55F、羊毛灰 #898989 與其色階、藍白顆粒漸層。首頁用的是 `build.py` 內嵌進 `index.html` 的壓縮版 |
| `build.py` | 改完 `style.css` 或 `assets/brand/` 後執行 `python3 build.py`：把 CSS 內嵌到首頁、把品牌標誌／符號做成內嵌 SVG sprite |
| `assets/brand/` | 品牌標誌（E-1 商標、E-4 全名商標、A-1 標誌徽章）與五個品牌延伸符號，由設計資料夾的去背 PNG 向量化成 SVG |
| `assets/fonts/` | 源樣黑體 Bold（只含標題用字）與 Tilt Warp（英數）的子集 woff2 |
| `tools/subset_fonts.py` | 標題文字有新增中文字時重跑，重新產生字型子集 |
| `assets/img/` | 網站用圖片，全部是 WebP，並有不同尺寸給手機／電腦 |
| `assets/og.jpg` | 社群分享預覽圖（og:image，1200×630） |

> 出貨程式是內部工具，不放在這個網站上，也不要從這裡連過去。

## 上線步驟

1. **GitHub Pages**：Settings → Pages → Source 選 `Deploy from a branch`，分支 `main`、資料夾 `/ (root)`。
   免費方案下 repo 必須是 Public 才能開 Pages。
2. **網域 `tw-sheep.com`（Cloudflare）**：repo 裡的 `CNAME` 檔已設為 `tw-sheep.com`。
   到 Cloudflare → tw-sheep.com → DNS → Records 新增：

   | Type | Name | Content | Proxy status |
   |---|---|---|---|
   | A | `@` | 185.199.108.153 | DNS only（灰雲） |
   | A | `@` | 185.199.109.153 | DNS only |
   | A | `@` | 185.199.110.153 | DNS only |
   | A | `@` | 185.199.111.153 | DNS only |
   | CNAME | `www` | `ivanzhong085.github.io` | DNS only |

   如果 `@` 或 `www` 原本已經有其他記錄（例如別的服務），先確認再刪。
   內部出貨程式若也放在這個網域，請用子網域（例如 `ship.tw-sheep.com`），官網不連過去。
3. GitHub → Settings → Pages → Custom domain 應顯示 `tw-sheep.com`，DNS check 通過、憑證發好後勾 **Enforce HTTPS**。
   HTTPS 生效後，Cloudflare 那幾筆可以改回橘雲（Proxied），SSL/TLS 模式設 **Full**。

## 速度與流量（2026-12-01）

- 品牌字型只用在標題：源樣黑體子集約 21KB、Tilt Warp 子集約 7KB，`font-display:swap` 不擋畫面。內文用系統黑體（源樣黑體是思源黑體的衍生字型，Android／Noto 外觀一致；完整中文字型每個字重約 10MB，不可整包載入）。
- **改標題文字時**：有新的中文字就要跑 `python3 tools/subset_fonts.py "<設計資料夾>/1.0 基本系統/1.06 品牌打字字體"`，否則新字會以系統字顯示。
- 圖片全部轉 WebP，依螢幕寬度給不同尺寸（`srcset`），首屏以外的圖延後載入（`loading="lazy"`）。
- 首頁 CSS 內嵌，首屏只要 4 個請求、約 150KB。
- 加新圖片時：轉成 WebP、寬度不超過實際顯示寬度的 2 倍，放 `assets/img/`，非首屏的加 `loading="lazy"`。

### 要撐百萬瀏覽：開 Cloudflare 代理快取

GitHub Pages 每月流量軟上限約 100GB。一次完整瀏覽約 300KB，100 萬次約 300GB，會超過。
開 Cloudflare 代理（橘雲，免費、流量不限）後，大部分請求由 Cloudflare 全球節點直接回應，不會打到 GitHub。

1. GitHub Pages 的 HTTPS 憑證發好、勾了 Enforce HTTPS 之後，Cloudflare DNS 裡 `@` 四筆 A 和 `www` 改成 **Proxied（橘雲）**。
2. SSL/TLS 模式維持 **Full**（不要用 Flexible，會無限轉址）。
3. Caching → Cache Rules 新增規則：主機名稱等於 `tw-sheep.com`，副檔名為 webp/png/jpg/css/svg/woff2 → Eligible for cache，Edge TTL 1 個月，Browser TTL 1 週。
4. 改版後到 Caching → Configuration → Purge Everything 清快取。
5. 注意：開橘雲後 GitHub 有時無法自動續約憑證。若 GitHub Pages 設定頁出現憑證錯誤，暫時切回灰雲，等憑證更新再切回。Meta 的 DNS TXT 驗證不受影響。

## Meta 驗證

1. **網域驗證**：Meta 企業管理平台 → 設定 → 品牌安全 → 網域 → 新增網域。
   建議選 **DNS TXT 記錄**：把 Meta 給的 TXT 值加到網域 DNS，不用改網站。
   若選 **Meta 標籤**：把那一行貼到 `index.html` `<head>` 裡預留的註解位置。
2. **商家驗證**：企業管理平台 → 安全中心 → 開始驗證。
   公司名稱「羊來了有限公司」、統編 60396305、地址「彰化縣溪州鄉俊仁路122號」、電話 04-8894018，
   必須和經濟部商工登記、網站頁尾完全一致。
3. 加分：申請網域信箱（例如 `service@tw-sheep.com`，可用 Cloudflare Email Routing 免費轉寄到 Gmail），Meta 可以寄驗證碼到網域信箱。

## 之後要換的東西

- 照片：`assets/img/*-under-panels.webp` 目前三張取自〈羊咩咩日誌〉光電案場照片，之後可換成高解析度原檔。
- 實績數據區塊暫時移除；要放回時可從 commit 002d5c2 取回。
