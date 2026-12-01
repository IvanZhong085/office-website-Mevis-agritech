# 羊來了有限公司 Mevis Agritech 官網

純靜態網站（HTML + CSS），用 GitHub Pages 免費託管，目的之一是通過 Meta 商家驗證與網域驗證。

| 檔案 | 內容 |
|---|---|
| `index.html` | 首頁：羊電共生、服務、台西實測數據、三郎牧羊場國產羊肉、關於、聯絡 |
| `privacy.html` | 隱私權政策（含資料刪除方式，Meta 需要） |
| `terms.html` | 服務條款（網路購物） |
| `style.css` | 樣式（品牌藍 #004a8f、品牌黃 #fde050） |
| `assets/` | 標誌、符號、羊電共生分層插圖（取自 2026-07-06 名片輔助圖形提案） |

> 出貨程式是內部工具，不放在這個網站上，也不要從這裡連過去。

## 上線步驟

1. **GitHub Pages**：Settings → Pages → Source 選 `Deploy from a branch`，分支 `main`、資料夾 `/ (root)`。
   免費方案下 repo 必須是 Public 才能開 Pages。
2. **買網域**：建議 `mevis-agritech.com`（或公司登記後可申請的 `mevis-agritech.com.tw`）。
3. **DNS**（在網域商後台設定）：
   - `A` 記錄（`@`）：185.199.108.153、185.199.109.153、185.199.110.153、185.199.111.153
   - `CNAME` 記錄（`www`）：`ivanzhong085.github.io`
4. 回到 Settings → Pages → Custom domain 填 `www.mevis-agritech.com`，等憑證發好後勾 **Enforce HTTPS**。
   （GitHub 會自動在 repo 加一個 `CNAME` 檔。網域還沒買之前不要先填，以免被別人搶先接管。）

## Meta 驗證

1. **網域驗證**：Meta 企業管理平台 → 設定 → 品牌安全 → 網域 → 新增網域。
   建議選 **DNS TXT 記錄**：把 Meta 給的 TXT 值加到網域 DNS，不用改網站。
   若選 **Meta 標籤**：把那一行貼到 `index.html` `<head>` 裡預留的註解位置。
2. **商家驗證**：企業管理平台 → 安全中心 → 開始驗證。
   公司名稱「羊來了有限公司」、統編 60396305、地址「彰化縣溪州鄉俊仁路122號」、電話 04-8894018，
   必須和經濟部商工登記、網站頁尾完全一致。
3. 加分：申請網域信箱（例如 `service@mevis-agritech.com`），Meta 可以寄驗證碼到網域信箱。

## 之後要換的東西

- 照片：目前用的是插圖與標誌，沒有照片。把照片放進 `assets/photos/` 後再加到頁面。
- 台西實測數據更新時，改 `index.html` 裡「台西光電案場實測」段落與下方 `zones` 陣列。
