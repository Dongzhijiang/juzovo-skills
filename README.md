# 句舟（Juzovo）Skills

面向 [Agent Skills](https://agentskills.io) 开放格式的句舟违禁词检测 Skill 包。通过平台签发的 API Key 调用 `juzhou-server` 开放接口，与网页端共享账户、积分与任务记录。

兼容支持 Agent Skills 的常见 Agent：Cursor、Claude Code、GitHub Copilot、Codex 等。用户只需配置自己的 `JUZOVO_API_KEY`。

> MCP Server（路线 B）后续提供；当前以 Skill + HTTP/脚本方式接入。

## 快速开始

### 1. 获取 API Key

在句舟会员站登录 →「接入管理」创建密钥（`jz_` 开头；明文仅展示一次）。

### 2. 安装本仓库

```bash
git clone https://github.com/Dongzhijiang/juzovo-skills.git ~/skills/juzovo-skills
# 或下载 ZIP 后解压到任意目录
```

### 3. 挂到你的 Agent（任选其一）

把仓库里的三个 skill 目录装到对应位置（**复制或符号链接均可**）：

| Agent | 个人（本机全局） | 项目（跟仓库走） |
|---|---|---|
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| GitHub Copilot | `~/.copilot/skills/` 或 `~/.agents/skills/` | `.github/skills/` / `.agents/skills/` / `.claude/skills/` |
| Codex 等 | `~/.agents/skills/` | `.agents/skills/` |

示例（macOS / Linux，以 Cursor 个人技能为例）：

```bash
mkdir -p ~/.cursor/skills
ln -sfn ~/skills/juzovo-skills/juzovo-setup ~/.cursor/skills/juzovo-setup
ln -sfn ~/skills/juzovo-skills/juzovo-detect-text ~/.cursor/skills/juzovo-detect-text
ln -sfn ~/skills/juzovo-skills/juzovo-detect-image ~/.cursor/skills/juzovo-detect-image
```

若已安装 [GitHub CLI](https://cli.github.com/) ≥ 2.90 且仓库已公开到 GitHub，也可用：

```bash
gh skill install Dongzhijiang/juzovo-skills --scope user --agent cursor
# 其他 Agent 把 --agent 换成 claude-code / github-copilot 等
```

### 4. 配置环境变量

本机需有 **Python 3.7+**（脚本仅用标准库，无需 pip）。

```bash
# macOS / Linux
export JUZOVO_API_KEY='jz_xxxx'
export JUZOVO_API_BASE='http://api.juzovo.com'   # 可选；未备案前可用业务机公网 IP

# Windows PowerShell
$env:JUZOVO_API_KEY='jz_xxxx'
$env:JUZOVO_API_BASE='http://api.juzovo.com'
```

也可在对话里临时提供 Key（Agent 不应写入仓库或日志）。

### 5. 自检

```bash
python3 juzovo-detect-text/scripts/self_check.py
# Windows：
python juzovo-detect-text/scripts/self_check.py
```

## 包含的 Skill

| 目录 | 用途 |
|---|---|
| [juzovo-setup](juzovo-setup/SKILL.md) | 配置 API Key、连通性自检、首次检测指引 |
| [juzovo-detect-text](juzovo-detect-text/SKILL.md) | 文案违禁词检测 |
| [juzovo-detect-image](juzovo-detect-image/SKILL.md) | 图片 OCR 违禁词检测 |

## 与平台约定

- 鉴权：表单字段 `apikey` 或头 `X-API-Key`
- 电商默认词库：通用违禁词 + 美妆违禁词（`CommonProhibitedWord=1`、`CosmeticsProhibitedWord=1`）
- 幂等：可选 `request_id`；相同用户+编号重试返回原任务
- 计费：平台侧预扣/结算；Skill 不本地扣分

## 安全

- 不要把 API Key 提交进 Git、截图或公开回复
- 技术输出可对 Key 打码（保留 `jz_` + 后 4 位即可）

## 版本

- Skill 包：`0.1.0`
- 格式：[Agent Skills](https://agentskills.io/specification)
- 适配服务：`juzhou-server` 开放接口 `/v1/text/check`、`/v1/image/check`
- License：MIT
