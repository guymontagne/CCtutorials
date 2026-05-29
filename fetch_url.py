#!/usr/bin/env python3
"""Fetch a URL and print the response."""

import argparse
import ssl
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

import certifi


def fetch(url: str, timeout: float = 30.0) -> tuple[int, dict[str, str], bytes]:
    ssl_context = ssl.create_default_context(cafile=certifi.where())
    request = Request(url, headers={"User-Agent": "fetch_url.py/1.0"})
    with urlopen(request, timeout=timeout, context=ssl_context) as response:
        status = response.status
        headers = dict(response.headers.items())
        body = response.read()
    return status, headers, body


def main() -> int:
    parser = argparse.ArgumentParser(description="Fetch a URL and print the response.")
    parser.add_argument("url", help="URL to fetch")
    parser.add_argument(
        "--headers",
        action="store_true",
        help="Print response headers before the body",
    )
    args = parser.parse_args()

    try:
        status, headers, body = fetch(args.url)
    except HTTPError as exc:
        print(f"HTTP error: {exc.code} {exc.reason}", file=sys.stderr)
        body = exc.read()
        if body:
            print(body.decode("utf-8", errors="replace"))
        return 1
    except URLError as exc:
        print(f"Request failed: {exc.reason}", file=sys.stderr)
        return 1

    if args.headers:
        print(f"Status: {status}")
        for key, value in headers.items():
            print(f"{key}: {value}")
        print()

    print(body.decode("utf-8", errors="replace"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
