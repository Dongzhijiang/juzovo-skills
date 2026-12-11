#!/usr/bin/env python3
"""
文案检测。跨平台（Windows / macOS / Linux），仅用标准库。

用法：
  set JUZOVO_API_KEY=jz_xxx          # Windows cmd
  $env:JUZOVO_API_KEY="jz_xxx"       # PowerShell
  export JUZOVO_API_KEY=jz_xxx       # bash / zsh

  python check.py "待检文案"
  python check.py "待检文案" --request-id my-req-001
  echo 待检文案 | python check.py -
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

DEFAULT_BASE = "http://api.juzovo.com"


def _request(url, data, timeout=60.0):
    # type: (str, dict, float) -> tuple
    body = urllib.parse.urlencode(data).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        headers={
            "Content-Type": "application/x-www-form-urlencoded",
            "Accept": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.getcode(), resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", errors="replace")
    except urllib.error.URLError as e:
        raise SystemExit(f"网络错误: {e.reason}") from e


def main() -> int:
    parser = argparse.ArgumentParser(description="句舟文案违禁词检测")
    parser.add_argument("text", help="待检文案；传 - 表示从 stdin 读取")
    parser.add_argument("--request-id", default="", help="幂等请求编号")
    parser.add_argument("--sensitive", action="store_true", help="开启敏感词库")
    parser.add_argument("--news", action="store_true", help="开启新闻词库")
    parser.add_argument("--pretty", action="store_true", help="格式化 JSON 输出")
    args = parser.parse_args()

    key = os.environ.get("JUZOVO_API_KEY", "").strip()
    if not key:
        print("缺少环境变量 JUZOVO_API_KEY", file=sys.stderr)
        return 1

    text = sys.stdin.read() if args.text == "-" else args.text
    text = text.strip()
    if not text:
        print("缺少待检文案", file=sys.stderr)
        return 1

    base = os.environ.get("JUZOVO_API_BASE", DEFAULT_BASE).strip().rstrip("/")
    payload = {
        "apikey": key,
        "text": text,
        "CommonProhibitedWord": "1",
        "CosmeticsProhibitedWord": "1",
    }
    if args.request_id:
        payload["request_id"] = args.request_id
    if args.sensitive:
        payload["SensitiveWord"] = "1"
    if args.news:
        payload["NewsWord"] = "1"

    code, raw = _request(f"{base}/v1/text/check", data=payload)
    if args.pretty:
        try:
            print(json.dumps(json.loads(raw), ensure_ascii=False, indent=2))
        except json.JSONDecodeError:
            print(raw)
    else:
        print(raw)

    return 0 if code < 400 else 1


if __name__ == "__main__":
    raise SystemExit(main())
