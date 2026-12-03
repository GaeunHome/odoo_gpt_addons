# 在 Odoo 平台使用 OpenAI API 並將回應輸出

[![Python](https://img.shields.io/badge/Python-3-3776AB)](https://www.python.org/)
[![Odoo](https://img.shields.io/badge/Odoo-Platform-714B67)](https://www.odoo.com/)
[![OpenAI](https://img.shields.io/badge/OpenAI-text--davinci--003-412991)](https://openai.com/)

112學年度第1學期 [MI652L]「資訊管理專題」 - 在odoo平台使用OpenAI之API並將回應輸出

## 專案描述

使用 `text-davinci-003` 模型，而非 `gpt-3.5-turbo`。程式碼只需參照 `controllers.py`，其餘檔案尚未使用。

> **注意：** OpenAI 已於 2024-01-04 停用 `text-davinci-003`，目前呼叫會回傳錯誤。若要再執行，可將 `controllers.py` 中的模型改為同樣使用 Completions API 的 `gpt-3.5-turbo-instruct`。

## 設置指南

1. **API Key 設定**
   在 `src/odoo_gpt/controllers/controllers.py` 中將 `Your API Key` 換成您的 API Key（請勿提交到 Git）。

2. **安裝模組**
   將本專案的 `src/` 加入 Odoo 設定檔的 `addons_path`（或把 `src/odoo_gpt/` 複製到現有的 addons 目錄），重新啟動 Odoo，在「應用程式」更新應用程式清單後安裝 `odoo_gpt` 模組。

3. **查看模型回應**
   只需透過網址即可查看模型的回應。

## 操作步驟

1. **激活**
   安裝模組後，輸入以下網址格式（Odoo 預設埠為 8069）：
   ```
   http://<您的域名或IP地址>/<指定的路徑>/?prompt=你的問題
   ```
   這將在網頁上輸出模型的回應。

2. **備註**
   有關於 `<指定的路徑>` 可在 `controllers.py` 的第 7 行進行設定（預設為 `extraaddons`）。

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
│   └── odoo_gpt/               # Odoo Addon 模組（技術名稱 odoo_gpt）
│       ├── __init__.py
│       ├── __manifest__.py     # 模組描述檔
│       ├── controllers/
│       │   ├── __init__.py
│       │   └── controllers.py  # API 路由與 OpenAI 呼叫
│       ├── models/
│       │   ├── __init__.py
│       │   └── models.py
│       ├── views/
│       │   ├── views.xml
│       │   └── templates.xml
│       ├── demo/
│       │   └── demo.xml
│       └── security/
│           └── ir.model.access.csv
├── LICENSE                     # GPL-3.0
├── .gitignore
└── README.md
```
