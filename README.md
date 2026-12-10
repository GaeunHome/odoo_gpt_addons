# 在 Odoo 平台使用 OpenAI API 並將回應輸出

[![Python](https://img.shields.io/badge/Python-3-3776AB)](https://www.python.org/)
[![Odoo](https://img.shields.io/badge/Odoo-Platform-714B67)](https://www.odoo.com/)
[![OpenAI](https://img.shields.io/badge/OpenAI-text--davinci--003-412991)](https://openai.com/)

112學年度第1學期 [MI652L]「資訊管理專題」 - 在odoo平台使用OpenAI之API並將回應輸出

## 專案描述

在 Odoo 平台上開發一個自訂模組，讓使用者透過網址帶入問題，由 Odoo 後端呼叫 OpenAI Completions API，並把模型的回應直接輸出在網頁上。藉此練習 Odoo 模組的結構、HTTP Controller 路由，以及串接外部 AI 服務。

> OpenAI 已於 2024-01-04 停用本專案使用的 `text-davinci-003` 模型，目前已無法呼叫，本專案保留作為當時的實作紀錄。

## 系統設計

```
瀏覽器 ──GET /extraaddons/?prompt=問題──▶ Odoo（odoo_gpt 模組 Controller）
                                              │
                                              ▼
                                   OpenAI Completions API（text-davinci-003）
                                              │
瀏覽器 ◀──────────── 回應文字 ──────────────────┘
```

- **模組骨架**：以 Odoo scaffold 建立 `odoo_gpt` 模組，核心邏輯集中在 `controllers/controllers.py`，其餘為模組的標準骨架檔案。
- **路由**：`@http.route('/extraaddons/', type='http', auth='public', website=True)`，從網址參數 `prompt` 取得問題。
- **呼叫模型**：以 `requests` 送出 Completions API 請求（`max_tokens=100`、`temperature=0`），成功時回傳 `choices[0].text`，失敗時回傳 API 的錯誤訊息。

## 設置與執行

1. **設定 API Key**
   在 `src/odoo_gpt/controllers/controllers.py` 中將 `Your API Key` 換成自己的 API Key（請勿提交到 Git）。

2. **安裝模組**
   將本專案的 `src/` 加入 Odoo 設定檔的 `addons_path`（或把 `src/odoo_gpt/` 複製到現有的 addons 目錄），重新啟動 Odoo，在「應用程式」更新應用程式清單後安裝 `odoo_gpt` 模組。

3. **送出問題**
   在瀏覽器開啟以下網址（Odoo 預設埠為 8069），網頁會輸出模型的回應：
   ```
   http://localhost:8069/extraaddons/?prompt=你的問題
   ```
   路徑 `/extraaddons/` 可在 `controllers.py` 的 `@http.route` 修改。

## 技術資訊

| 項目 | 說明 |
|------|------|
| **語言** | Python |
| **平台** | Odoo |
| **AI 模型** | OpenAI text-davinci-003 |
| **課程** | 資訊管理專題 (MI652L) |
| **學期** | 112學年度第1學期 |

## 專案結構

```
odoo_gpt_addons/
├── src/                        # Odoo addons 目錄（加入 addons_path）
│   └── odoo_gpt/               # Odoo 模組（技術名稱 odoo_gpt）
│       ├── __init__.py
│       ├── __manifest__.py     # 模組描述檔
│       ├── controllers/
│       │   ├── __init__.py
│       │   └── controllers.py  # 路由與 OpenAI API 呼叫（核心邏輯）
│       ├── models/
│       │   ├── __init__.py
│       │   └── models.py       # 骨架檔，內容為註解
│       ├── views/
│       │   ├── views.xml       # 骨架檔，內容為註解
│       │   └── templates.xml   # 骨架檔，內容為註解
│       ├── demo/
│       │   └── demo.xml        # 骨架檔，內容為註解
│       └── security/
│           └── ir.model.access.csv  # 骨架檔，目前沒有載入（__manifest__ 中已註解）
├── LICENSE                     # GPL-3.0
├── .gitignore
└── README.md
```
