#!/usr/bin/env python3
"""句舟连接自检：health + 最短文案检测。跨平台（Windows / macOS / Linux）。"""

from __future__ import annotations

import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

DEFAULT_BASE = "http://api.juzovo.com"


def _get_env(name, default=""):
    return os.environ.get(name, default).strip()


def _request(url, data=None, timeout=30.0):
    body = None
    headers = {"Accept": "application/json"}
    if data is not None:
        body = urllib.parse.urlencode(data).encode("utf-8")
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    req = urllib.request.Request(url, data=body, headers=headers, method="POST" if data else "GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.getcode(), resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", errors="replace")
        return e.code, raw
    except urllib.error.URLError as e:
        raise SystemExit(f"网络错误: {e.reason}") from e


def main() -> int:
    base = _get_env("JUZOVO_API_BASE", DEFAULT_BASE).rstrip("/")
    key = _get_env("JUZOVO_API_KEY")

    health_url = f"{base}/health"
    print(f"==> health: {health_url}")
    code, text = _request(health_url)
    print(text)
    if code >= 400:
        print(f"health 失败 HTTP {code}", file=sys.stderr)
        return 1

    if not key:
        print("==> 跳过检测调用：未设置 JUZOVO_API_KEY（health 已通过）")
        return 0

    print("==> text check (ecommerce defaults)")
    check_url = f"{base}/v1/text/check"
    payload = {
        "apikey": key,
        "text": "连接自检",
        "request_id": f"selfcheck-{int(time.time())}",
        "CommonProhibitedWord": "1",
        "CosmeticsProhibitedWord": "1",
    }
    code, text = _request(check_url, data=payload)
    print(text)
    if code >= 400:
        print(f"检测调用失败 HTTP {code}", file=sys.stderr)
        return 1

    try:
        data = json.loads(text)
        status = data.get("status", data.get("code"))
        print(f"==> parsed status={status}")
    except json.JSONDecodeError:
        pass

    print("==> self_check done")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
