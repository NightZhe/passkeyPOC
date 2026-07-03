# Passkey (WebAuthn) Login POC

這是一個簡單的 HTML5 單頁應用程式 (Single Page Application)，演示如何使用 WebAuthn API 實作 Passkey (無密碼) 登入與註冊功能。

本專案包含了一個開發用的 Python HTTPS Server，方便在本地環境模擬真實的網域與子網域 (Subdomain) 共用 Passkey 的情境。

## 功能特點

*   **環境檢測**: 自動偵測瀏覽器與裝置是否支援 WebAuthn (Touch ID, Face ID, Windows Hello 等)。
*   **註冊 (Register)**: 建立新的 Passkey 憑證。
*   **登入 (Login)**: 使用已註冊的 Passkey 進行驗證。
*   **子網域共用**: 演示如何在 `login.example.com` 與 `app.example.com` 之間共用 Passkey。
*   **本地 HTTPS**: 使用 Python 與 `mkcert` 建立受信任的本地開發環境，解決 WebAuthn 對 HTTPS 的強制要求。

## 檔案結構

*   `h5passkey.html`: 前端核心程式碼，包含 UI 與 WebAuthn 邏輯。
*   `server.py`: 用於啟動本地 HTTPS Server 的 Python 腳本。

## 快速開始 (Quick Start)

由於 WebAuthn API 基於安全性考量，**必須** 在 HTTPS 環境下或 `localhost` 才能運作。為了測試子網域功能，我們建議配置本地 HTTPS。

### 1. 安裝 mkcert

使用 `mkcert` 來生成瀏覽器信任的本地 SSL 憑證。

**macOS (Homebrew):**
```bash
brew install mkcert
mkcert -install
```

### 2. 生成憑證

在專案根目錄下執行：

```bash
mkcert "*.example.com"
```
這會生成 `_wildcard.example.com.pem` (憑證) 和 `_wildcard.example.com-key.pem` (私鑰)。

### 3. 設定 Hosts 文件

為了讓電腦識別測試用的網域，請修改 `/etc/hosts`：

```bash
sudo nano /etc/hosts
```

在文件末尾加入：
```text
127.0.0.1   login.example.com   app.example.com
```

### 4. 啟動伺服器

使用 `sudo` 權限執行 Python Server (因為需要綁定 Port 443)：

```bash
sudo python3 server.py
```

### 5. 測試

打開瀏覽器 (Chrome, Safari, Edge 均可) 訪問：

*   **註冊頁面**: `https://login.example.com/h5passkey.html`
*   **登入頁面**: `https://app.example.com/h5passkey.html`

1.  在 `login.example.com` 點擊 **Register New Passkey** 進行註冊。
2.  前往 `app.example.com` 點擊 **Login with Passkey**。
3.  驗證成功即代表 Passkey 在不同子網域間共用設定正確。

## 注意事項

*   **RP ID 設定**: 在 `h5passkey.html` 中，`RP_ID` 被設定為 `example.com`。這允許所有 `*.example.com` 的子網域共用憑證。如果您修改了網域，請記得同步更新此變數。
*   **安全性**: 本範例將 Challenge 生成與驗證邏輯放在前端僅為了演示 WebAuthn API 的呼叫流程。**在正式生產環境中，Challenge 必須由後端生成，簽章驗證也必須在後端伺服器完成，切勿照搬此前端邏輯。**

## 授權

MIT License


## 備註
1. server.py  
   1. server_address = ('0.0.0.0', 443). 這個在實物上需要devops 跟開發配和在更換域名指向ip要跟著做動態替換，需要看公司專案狀況，請RD跟devOps 評估討論實作方式
2. h5passkey.html  
   1. const RP_ID = "example.com"; // 強制設定為父網域. 這個需要更換時也需寫在config 做成一個變數，同時做更新。需要看公司專案狀況，請RD跟devOps 評估討論實作方式
3. 補充一下 ROR的技術可能也要請各位RD評估一下在我們現有的架構下，是否可行，或是有變形的做法Related Origin Requests  2026/04/02更新
