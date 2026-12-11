# 图片检测接口参考

## Endpoint

`POST {base}/v1/image/check`

## 请求

| 字段 | 必填 | 说明 |
|---|---|---|
| apikey | 是 | 平台密钥 |
| url | 是 | 图片地址，多个用 `\|` 分隔 |
| request_id | 否 | 幂等编号 |
| SensitiveWord / CommonProhibitedWord / CosmeticsProhibitedWord / NewsWord | 否 | `1` 开启 |

## 响应

外层 `status` / `error_msg` / `task_no`；`data` 为图片结果列表或上游原始结构。逐张关注命中字段与 `error_msg`。
