#!/usr/bin/env python3
"""
MD2HTML — Markdown 轉 HTML 工具

輕量級 CLI 工具，將 Markdown 檔案轉換為美觀的 HTML 頁面。
支援三種內建主題：default（白底簡潔）、dark（暗色）、github（GitHub 風格）。
"""

import argparse
import os
import sys

import markdown


# ── 3 個內建 CSS 主題 ─────────────────────────────────────────────

THEME_DEFAULT = """
:root {
  --bg: #ffffff;
  --fg: #24292e;
  --link: #0366d6;
  --code-bg: #f6f8fa;
  --border: #e1e4e8;
  --table-stripe: #f9f9f9;
}
body {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
  background: var(--bg);
  color: var(--fg);
  max-width: 860px;
  margin: 2rem auto;
  padding: 0 1.5rem;
  line-height: 1.6;
}
h1, h2, h3, h4, h5, h6 { margin-top: 1.5em; margin-bottom: 0.5em; font-weight: 600; }
h1 { font-size: 2em; border-bottom: 1px solid var(--border); padding-bottom: 0.3em; }
h2 { font-size: 1.5em; border-bottom: 1px solid var(--border); padding-bottom: 0.3em; }
a { color: var(--link); text-decoration: none; }
a:hover { text-decoration: underline; }
code {
  background: var(--code-bg);
  padding: 0.2em 0.4em;
  border-radius: 3px;
  font-size: 85%;
}
pre {
  background: var(--code-bg);
  padding: 1em;
  border-radius: 6px;
  overflow-x: auto;
  line-height: 1.45;
}
pre code { background: none; padding: 0; font-size: 100%; }
table {
  border-collapse: collapse;
  width: 100%;
  margin: 1em 0;
}
th, td {
  border: 1px solid var(--border);
  padding: 6px 13px;
}
tr:nth-child(even) { background: var(--table-stripe); }
th { font-weight: 600; }
blockquote {
  border-left: 4px solid var(--border);
  margin: 1em 0;
  padding: 0.5em 1em;
  color: #555;
}
img { max-width: 100%; }
hr { border: none; border-top: 2px solid var(--border); margin: 2em 0; }
ul, ol { padding-left: 2em; }
li + li { margin-top: 0.25em; }
"""

THEME_DARK = """
:root {
  --bg: #0d1117;
  --fg: #c9d1d9;
  --link: #58a6ff;
  --code-bg: #161b22;
  --border: #30363d;
  --table-stripe: #161b22;
}
body {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
  background: var(--bg);
  color: var(--fg);
  max-width: 860px;
  margin: 2rem auto;
  padding: 0 1.5rem;
  line-height: 1.6;
}
h1, h2, h3, h4, h5, h6 { margin-top: 1.5em; margin-bottom: 0.5em; font-weight: 600; color: #f0f6fc; }
h1 { font-size: 2em; border-bottom: 1px solid var(--border); padding-bottom: 0.3em; }
h2 { font-size: 1.5em; border-bottom: 1px solid var(--border); padding-bottom: 0.3em; }
a { color: var(--link); text-decoration: none; }
a:hover { text-decoration: underline; }
code {
  background: var(--code-bg);
  padding: 0.2em 0.4em;
  border-radius: 3px;
  font-size: 85%;
}
pre {
  background: var(--code-bg);
  padding: 1em;
  border-radius: 6px;
  overflow-x: auto;
  line-height: 1.45;
}
pre code { background: none; padding: 0; font-size: 100%; }
table {
  border-collapse: collapse;
  width: 100%;
  margin: 1em 0;
}
th, td {
  border: 1px solid var(--border);
  padding: 6px 13px;
}
tr:nth-child(even) { background: var(--table-stripe); }
th { font-weight: 600; color: #f0f6fc; }
blockquote {
  border-left: 4px solid #3b82f6;
  margin: 1em 0;
  padding: 0.5em 1em;
  color: #8b949e;
}
img { max-width: 100%; }
hr { border: none; border-top: 2px solid var(--border); margin: 2em 0; }
ul, ol { padding-left: 2em; }
li + li { margin-top: 0.25em; }
"""

THEME_GITHUB = """
:root {
  --bg: #ffffff;
  --fg: #24292f;
  --link: #0969da;
  --code-bg: #f6f8fa;
  --border: #d0d7de;
  --table-stripe: #f6f8fa;
}
body {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans", Helvetica, Arial, sans-serif;
  background: var(--bg);
  color: var(--fg);
  max-width: 860px;
  margin: 2rem auto;
  padding: 0 1.5rem;
  line-height: 1.5;
  font-size: 16px;
}
h1, h2, h3, h4, h5, h6 {
  margin-top: 24px;
  margin-bottom: 16px;
  font-weight: 600;
  line-height: 1.25;
}
h1 { font-size: 2em; border-bottom: 1px solid var(--border); padding-bottom: 0.3em; }
h2 { font-size: 1.5em; border-bottom: 1px solid var(--border); padding-bottom: 0.3em; }
h3 { font-size: 1.25em; }
a { color: var(--link); text-decoration: none; }
a:hover { text-decoration: underline; }
code {
  background: rgba(175, 184, 193, 0.2);
  padding: 0.2em 0.4em;
  border-radius: 6px;
  font-size: 85%;
  font-family: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace;
}
pre {
  background: var(--code-bg);
  padding: 16px;
  border-radius: 6px;
  overflow-x: auto;
  line-height: 1.45;
  border: 1px solid var(--border);
}
pre code { background: none; padding: 0; font-size: 100%; }
table {
  border-collapse: collapse;
  width: 100%;
  margin: 1em 0;
  display: block;
  overflow: auto;
}
th, td {
  border: 1px solid var(--border);
  padding: 6px 13px;
}
tr:nth-child(even) { background: var(--table-stripe); }
th { font-weight: 600; }
blockquote {
  border-left: 0.25em solid #d0d7de;
  margin: 0;
  padding: 0 1em;
  color: #57606a;
}
img { max-width: 100%; }
hr { border: none; border-top: 1px solid var(--border); margin: 2em 0; }
ul, ol { padding-left: 2em; }
li + li { margin-top: 0.25em; }
"""

THEMES = {
    "default": THEME_DEFAULT,
    "dark": THEME_DARK,
    "github": THEME_GITHUB,
}


# ── 核心轉換 ────────────────────────────────────────────────────────

def md_to_html(md_text: str, theme: str = "default") -> str:
    """將 Markdown 文字轉換為完整的 HTML 頁面（含內嵌 CSS）。"""
    # 使用 markdown 套件並啟用擴展
    extensions = ["fenced_code", "tables", "toc", "sane_lists"]
    html_body = markdown.markdown(md_text, extensions=extensions)

    # 取得對應主題 CSS
    css = THEMES.get(theme, THEMES["default"])

    html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>MD2HTML Output</title>
<style>
{css.strip()}
</style>
</head>
<body>
{html_body}
</body>
</html>
"""
    return html


# ── CLI 介面 ────────────────────────────────────────────────────────

def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="MD2HTML — Markdown 轉 HTML 工具",
    )
    parser.add_argument(
        "input",
        help="輸入的 Markdown 檔案路徑",
    )
    parser.add_argument(
        "--theme",
        choices=list(THEMES.keys()),
        default="default",
        help="選擇主題 (預設: default)",
    )
    parser.add_argument(
        "-o", "--output",
        default=None,
        help="輸出 HTML 檔案路徑 (預設: 輸入檔名改 .html)",
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)

    # 讀取輸入檔案
    if not os.path.isfile(args.input):
        print(f"錯誤：找不到檔案 '{args.input}'", file=sys.stderr)
        sys.exit(1)

    with open(args.input, "r", encoding="utf-8") as f:
        md_text = f.read()

    # 決定輸出路徑
    if args.output:
        output_path = args.output
    else:
        base, _ = os.path.splitext(args.input)
        output_path = base + ".html"

    # 確保輸出目錄存在
    out_dir = os.path.dirname(output_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    # 轉換
    html = md_to_html(md_text, theme=args.theme)

    # 寫入
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"✅ 已轉換：{args.input} → {output_path}（主題：{args.theme}）")


if __name__ == "__main__":
    main()
