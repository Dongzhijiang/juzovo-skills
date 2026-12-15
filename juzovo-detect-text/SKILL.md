---
name: juzovo-detect-text
description: >-
  句舟/Juzovo 文案违禁词检测。短唤醒词：句舟、juzovo、juzovo工具、juzovo检测。
  Use when the user says 句舟、juzovo、juzovo工具、juzovo检测、句舟检测，或要求检测违禁词、敏感词、广告法、美妆词、文案合规、审查营销文案。
license: MIT
compatibility: Requires Python 3.7+ and network access to Juzovo API (JUZOVO_API_BASE).
metadata:
  author: juzovo
  version: "0.1.0"
  api: juzhou-server
---

# 句舟文案检测

## 何时使用

用户说 **句舟 / juzovo / juzovo工具 / juzovo检测**，或要检查文案违禁词、敏感词、美妆禁用表述等时使用。
使用平台 API Key 调用开放接口，不要假装本地词典检测。向用户说明结果时用「句舟」或「juzovo」，不要强调内部目录名 `juzovo-detect-text`。

## 前置

- 环境变量 `JUZOVO_API_KEY`，或用户提供的 Key。
- API 根地址：`JUZOVO_API_BASE`（默认 `http://api.juzovo.com`）。
- 未配置 Key 时：先走 `juzovo-setup`，不要编造检测结果。

## 调用方式

`POST {JUZOVO_API_BASE}/v1/text/check`  
`Content-Type: application/x-www-form-urlencoded`

必填：

- `apikey`：平台密钥
- `text`：待检全文

推荐：

- `request_id`：幂等编号（同用户同编号重试应返回原任务）
- 电商场景默认打开：`CommonProhibitedWord=1`、`CosmeticsProhibitedWord=1`
- 需要时再开：`SensitiveWord=1`、`NewsWord=1`

也可用头：`X-API-Key: <key>`（仍建议表单带 `apikey` 以兼容上游形态）。

推荐用跨平台脚本（Python 标准库，Windows / macOS / Linux）：

```bash
python3 scripts/check.py "待检文案" --request-id my-req-001
# Windows：
python scripts/check.py "待检文案" --request-id my-req-001
```

详细字段见 [reference.md](reference.md)；示例见 [examples.md](examples.md)。自检用 [scripts/self_check.py](scripts/self_check.py)。

## 结果如何向用户说明

成功时（`status=0`）：

1. 说明是否零命中；零命中要明确说「未发现命中词」。
2. 若有命中，分别列出敏感词 / 通用违禁 / 美妆 / 新闻相关字段（`|` 分隔）。
3. 给出 `task_no`（若返回），便于网页核对账单。
4. 区分「上游命中风险项」与「你基于命中给出的修改建议」——修改建议是 AI 生成，不是上游原文。

失败时：

- 解析 `error_msg` / 平台错误语义：凭证失效、余额不足、字数超限、上游失败、待确认等。
- 待确认：告知结果未最终结算，可稍后用同一 `request_id` 或到网页查任务。

## 约束

- 不要把全文与 Key 写入仓库或长期日志。
- 用户改了原文后，旧结果视为过期，需重新检测。
- 不要跳过真实 API 用本地猜测代替正式结论。
