---
name: juzovo-setup
description: >-
  配置句舟（Juzovo）API Key、做连接自检与首次检测指引。
  Use when the user mentions 句舟接入、句舟配置、juzovo接入、juzovo配置、juzovo自检、接入、API Key、密钥、安装 Skill、连接失败，或第一次配置违禁词检测。
license: MIT
compatibility: Requires Python 3.7+ and network access to Juzovo API (JUZOVO_API_BASE).
metadata:
  author: juzovo
  version: "0.1.0"
  api: juzhou-server
---

# 句舟接入与自检

## 前置

1. 用户已在句舟网站注册登录。
2. 在「接入管理」创建 API Key（`jz_` 开头）；明文仅创建时可见。
3. 将密钥写入环境变量 `JUZOVO_API_KEY`（优先），或由用户在本会话中提供（勿写入仓库、勿写进日志）。

可选：`JUZOVO_API_BASE`（默认 `http://api.juzovo.com`）。

## 自检步骤

1. 确认本机有 **Python 3.7+**（`python3 --version` 或 Windows 上 `python --version`）。脚本仅用标准库，不依赖 curl / pip。
2. 执行：

```bash
python3 <skill-root>/juzovo-detect-text/scripts/self_check.py
# Windows：
python <skill-root>/juzovo-detect-text/scripts/self_check.py
```

若 skill 根路径未知，用仓库内相对路径：`juzovo-detect-text/scripts/self_check.py`。

3. 期望：
   - `/health` 返回 `code=0`
   - 用极短文本调用 `/v1/text/check` 返回 `status=0` 或明确业务错误（非网络错误）
4. 失败时按错误区分：
   - 网络/DNS：检查 hosts 或域名解析、本机能否访问 API
   - 凭证无效：重新签发 Key，确认未吊销
   - 余额不足：提示去会员中心充值/领取积分
   - 账户停用：提示联系运营

## 首次检测指引

1. 完成自检。
2. 引导用户提供待检测文案，或使用示例短句。
3. 调用 `juzovo-detect-text` Skill 流程提交检测。
4. 向用户展示：`task_no`、是否命中、命中词摘要；说明结果与扣费可在网页「使用记录 / 积分流水」核对。

## 安全

- 不要把 API Key 写入代码仓库、截图或公开回复。
- 技术输出中可对 Key 打码（仅保留前缀 `jz_` + 后 4 位）。
