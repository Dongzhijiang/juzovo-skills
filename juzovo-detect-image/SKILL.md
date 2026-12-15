---
name: juzovo-detect-image
description: >-
  句舟/Juzovo 图片 OCR 违禁词检测。短唤醒词：句舟图片、juzovo图片、juzovo图检。
  Use when the user says 句舟图片、juzovo图片、juzovo图检，或要求检测图片文案、OCR 违禁词、图片合规、海报/详情图敏感词，或提供图片 URL 做句舟检测。
license: MIT
compatibility: Requires Python 3.7+ and network access to Juzovo API (JUZOVO_API_BASE).
metadata:
  author: juzovo
  version: "0.1.0"
  api: juzhou-server
---

# 句舟图片检测

## 前置

- `JUZOVO_API_KEY`（或用户提供 Key）
- `JUZOVO_API_BASE`（默认 `http://api.juzovo.com`）
- 图片须为可公网访问的 URL；多个 URL 用 `|` 分隔

## 调用

`POST {base}/v1/image/check`  
`application/x-www-form-urlencoded`

必填：`apikey`、`url`  
可选：`request_id`、四个词库开关（电商默认通用+美妆）

推荐用跨平台脚本：

```bash
python3 scripts/check.py "https://example.com/a.jpg"
# Windows：
python scripts/check.py "https://example.com/a.jpg" --request-id img-001
```

更多字段见 [reference.md](reference.md)。

## 结果说明

- 成功：汇总各图命中词；给出 `task_no`
- 零命中：明确说明
- 区分上游命中与 AI 修改建议
- 失败：按凭证/余额/上游/待确认提示，不编造结果
