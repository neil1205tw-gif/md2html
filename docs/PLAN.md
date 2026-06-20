# MD2HTML 實作計畫

> **目標：** 實作一個 Python CLI 工具，將 Markdown 轉為美觀的 HTML 頁面
> **技術棧：** Python 3.8+ / markdown 套件 / 單檔架構
> **參考規格：** docs/PRD.md

---

## 檔案結構

| 檔案 | 動作 | 職責 |
|------|------|------|
| `md2html.py` | 新建 | 主程式：CLI 解析 + MD 轉 HTML + 主題系統 |
| `requirements.txt` | 新建 | 套件依賴清單 |
| `tests/test_sample.md` | 新建 | 測試用 Markdown 範例 (含各類語法) |
| `docs/PRD.md` | 已存在 | 產品規格文件 |
| `.gitignore` | 新建 | 忽略 __pycache__ 等 |

---

## 任務清單

### 任務 1：建立專案基礎結構
- [ ] 建立 `requirements.txt`，包含 `markdown` 套件
- [ ] 建立 `.gitignore` (Python 專案標準)
- [ ] 建立 `tests/` 目錄

### 任務 2：實作核心轉換邏輯
- [ ] 在 `md2html.py` 中實作 Markdown → HTML 轉換 (使用 markdown 套件)
- [ ] 設定擴展：fenced_code (程式碼區塊)、tables (表格)、toc (目錄)

### 任務 3：實作主題系統
- [ ] 定義 3 個 CSS 主題：default (白底簡潔)、dark (暗色)、github (GitHub 風格)
- [ ] 每個主題 CSS 作為 Python 字串內嵌在程式中
- [ ] 主題 CSS 需涵蓋：排版、標題、程式碼區塊、表格、連結、圖片

### 任務 4：實作 CLI 介面
- [ ] 使用 argparse 實作命令列參數
- [ ] 參數：輸入檔 (必填)、--theme (預設 default)、-o (輸出路徑)
- [ ] 輸出路徑預設為輸入檔名改副檔名 .html

### 任務 5：建立測試用 Markdown 範例
- [ ] 建立 `tests/test_sample.md`，包含：
  - 標題 (h1-h6)
  - 段落與粗體/斜體
  - 無序列表與有序列表
  - 連結與圖片
  - 程式碼區塊 (含語法標註)
  - 表格
  - 中文內容

### 任務 6：整合測試
- [ ] 執行 `python md2html.py tests/test_sample.md` 產生 HTML
- [ ] 確認 HTML 可在瀏覽器開啟且正確渲染
- [ ] 測試三個主題切換
- [ ] 測試 -o 參數指定輸出路徑

### 任務 7：Git 整理與提交
- [ ] 所有檔案加入 git
- [ ] 建立有意義的 commit message
- [ ] 推送到 GitHub

---

## 完成標準

- [ ] `python md2html.py tests/test_sample.md` 成功產生 HTML
- [ ] HTML 內嵌 CSS，不依賴外部資源
- [ ] 三個主題皆可正常切換
- [ ] 中文內容正確顯示
- [ ] 已推送到 GitHub
