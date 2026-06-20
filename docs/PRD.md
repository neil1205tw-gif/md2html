# MD2HTML — Markdown 轉 HTML 工具

## 專案概述

一個輕量級 Python CLI 工具，將 Markdown 檔案轉換為美觀的 HTML 頁面。

## 目標用戶

- 需要快速將 .md 文件轉為可分享 HTML 的開發者/作者
- 不想依賴大型框架，只需一個簡單指令完成轉換

## 核心功能

### 功能 1：基本轉換
- 輸入：一個 .md 檔案
- 輸出：一個獨立的 .html 檔案 (內嵌 CSS，無外部依賴)
- 支援標準 Markdown 語法：標題、段落、列表、連結、圖片、程式碼區塊、表格

### 功能 2：自訂主題
- 內建 3 個主題：`default` (簡潔白底)、`dark` (暗色主題)、`github` (模仿 GitHub 樣式)
- 使用方式：`python md2html.py input.md --theme dark`

### 功能 3：自訂輸出
- 指定輸出檔名：`python md2html.py input.md -o output.html`
- 預設輸出檔名與輸入相同副檔名改為 .html

## 技術規格

- 語言：Python 3.8+
- 依賴：僅使用標準庫 + `markdown` 套件 (pip install markdown)
- 架構：單一檔案 `md2html.py`，約 150-250 行
- 不需要網路連線

## 使用範例

```bash
# 基本轉換
python md2html.py README.md

# 選擇主題
python md2html.py README.md --theme github

# 指定輸出路徑
python md2html.py README.md -o docs/index.html
```

## 驗收標準

1. `python md2html.py test.md` 產生 test.html，可直接在瀏覽器開啟
2. HTML 內嵌 CSS，不依賴外部資源
3. 三個主題切換正常
4. 程式碼區塊有語法高亮 (基本)
5. 中文內容正確顯示 (UTF-8)

## 非目標 (不做)

- 不做即時預覽 (這是 CLI 工具，不是編輯器)
- 不做多檔案批次處理 (保持簡單)
- 不做自訂 CSS 上傳 (只用內建主題)
