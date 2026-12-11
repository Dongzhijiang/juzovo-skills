# 文案检测接口参考

## Endpoint

`POST {base}/v1/text/check`

`base` 默认 `http://api.juzovo.com`

## 请求字段

| 字段 | 必填 | 说明 |
|---|---|---|
| apikey | 是 | 平台签发密钥 |
| text | 是 | 文章内容 |
| request_id | 否 | 幂等编号 |
| SensitiveWord | 否 | `1` 检测敏感词 |
| CommonProhibitedWord | 否 | `1` 通用违禁词 |
| CosmeticsProhibitedWord | 否 | `1` 美妆违禁词 |
| NewsWord | 否 | `1` 新闻违禁词 |

电商默认只开 `CommonProhibitedWord` 与 `CosmeticsProhibitedWord`。四个开关都未传时，服务端也会按该默认处理。

## 响应（开放接口风格）

```json
{
  "status": 0,
  "data": {
    "text": "...",
    "TextNum": 12,
    "SensitiveWord": "",
    "ProhibitedWord": "词1|词2",
    "BeautyMakeup": "",
    "NewsWord": "",
    "ProhibitedInstruction": [],
    "LimitedInstruction": []
  },
  "error_msg": "",
  "task_no": "T...."
}
```

- `status=0` 成功；`1` 失败
- `ProhibitedWord` 对应通用违禁；`BeautyMakeup` 对应美妆
- `ProhibitedInstruction` / `LimitedInstruction` 为说明数组（若有）

## 常见失败

| 情况 | 处理建议 |
|---|---|
| 凭证无效 | 重新创建/检查 Key、是否吊销、账户是否停用 |
| 余额不足 | 提示充值或领取积分后再检 |
| 字数超限 | 缩短文案或拆分检测 |
| 上游失败 | 可换 `request_id` 重试或稍后重试 |
| 待确认 | 告知超时待确认，网页可查任务 |
