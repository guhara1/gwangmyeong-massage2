#!/usr/bin/env python3
"""IndexNow 즉시 색인 통보 — 빙·네이버·얀덱스(+IndexNow 참여 엔진 전체).

사용법:
  python tools/indexnow.py                # sitemap.xml 의 모든 URL 통보 (최초 일괄)
  python tools/indexnow.py /regions/ /soha-dong/   # 특정 경로/URL 만 통보 (글 올릴 때마다)

구글은 IndexNow 미참여입니다. 구글은 tools/google_indexing.py 또는
Search Console 사이트맵 제출을 사용하세요.

표준 라이브러리만 사용하므로 추가 설치가 필요 없습니다.
"""
import json
import os
import sys
import urllib.error
import urllib.request
from xml.etree import ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from content.site import BASE_URL, INDEXNOW_KEY  # noqa: E402

SITE = BASE_URL.rstrip("/")
HOST = SITE.split("://", 1)[-1]
KEY_LOCATION = f"{SITE}/{INDEXNOW_KEY}.txt"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# IndexNow 참여 엔드포인트. 하나(generic)만 보내도 참여 엔진에 공유되지만,
# 확실하게 하기 위해 주요 엔진을 직접 통보한다.
ENDPOINTS = [
    "https://api.indexnow.org/indexnow",
    "https://www.bing.com/indexnow",
    "https://searchadvisor.naver.com/indexnow",  # 네이버
    "https://yandex.com/indexnow",
]


def urls_from_sitemap() -> list[str]:
    path = os.path.join(ROOT, "sitemap.xml")
    if not os.path.exists(path):
        sys.exit("sitemap.xml 이 없습니다. 먼저 `python build.py` 를 실행하세요.")
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    tree = ET.parse(path)
    return [loc.text.strip() for loc in tree.findall(".//s:loc", ns) if loc.text]


def normalize(arg: str) -> str:
    if arg.startswith("http://") or arg.startswith("https://"):
        return arg
    return SITE + "/" + arg.lstrip("/")


def submit(url_list: list[str]) -> None:
    payload = json.dumps({
        "host": HOST,
        "key": INDEXNOW_KEY,
        "keyLocation": KEY_LOCATION,
        "urlList": url_list,
    }).encode("utf-8")

    print(f"통보 대상 {len(url_list)}개 URL · 키 {INDEXNOW_KEY}\n")
    for ep in ENDPOINTS:
        req = urllib.request.Request(
            ep, data=payload,
            headers={"Content-Type": "application/json; charset=utf-8"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                print(f"  [{resp.status}] {ep}")
        except urllib.error.HTTPError as e:
            # 200/202 외 코드도 정상 접수인 경우가 있어 본문을 함께 표시
            print(f"  [{e.code}] {ep}  {e.reason}")
        except Exception as e:  # noqa: BLE001
            print(f"  [ERR] {ep}  {e}")


def main() -> None:
    args = sys.argv[1:]
    urls = [normalize(a) for a in args] if args else urls_from_sitemap()
    if not urls:
        sys.exit("통보할 URL 이 없습니다.")
    submit(urls)
    print("\n완료. (HTTP 200/202 = 정상 접수)")


if __name__ == "__main__":
    main()
