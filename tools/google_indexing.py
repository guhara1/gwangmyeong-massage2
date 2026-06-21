#!/usr/bin/env python3
"""(선택) 구글 Indexing API 통보 — 구글은 IndexNow 미참여이므로 별도 경로.

준비물:
  1) Google Cloud 프로젝트에서 Indexing API 활성화
  2) 서비스 계정 생성 → JSON 키 발급
  3) Google Search Console 에서 해당 서비스 계정 이메일을
     사이트 '소유자(Owner)' 로 추가
  4) pip install google-auth requests

사용법:
  export GOOGLE_APPLICATION_CREDENTIALS=/path/service-account.json
  python tools/google_indexing.py                 # sitemap.xml 전체
  python tools/google_indexing.py /regions/ ...    # 특정 URL

주의: 구글 Indexing API 는 공식적으로 JobPosting·BroadcastEvent 용도로
안내됩니다. 일반 페이지의 가장 확실한 색인 경로는 Search Console 사이트맵
제출 + 내부링크이며, 본 스크립트는 보조 수단으로 사용하세요.
"""
import os
import sys
from xml.etree import ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from content.site import BASE_URL  # noqa: E402

SITE = BASE_URL.rstrip("/")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENDPOINT = "https://indexing.googleapis.com/v3/urlNotifications:publish"
SCOPES = ["https://www.googleapis.com/auth/indexing"]


def urls_from_sitemap() -> list[str]:
    path = os.path.join(ROOT, "sitemap.xml")
    if not os.path.exists(path):
        sys.exit("sitemap.xml 이 없습니다. 먼저 `python build.py` 를 실행하세요.")
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    return [loc.text.strip() for loc in ET.parse(path).findall(".//s:loc", ns) if loc.text]


def normalize(arg: str) -> str:
    if arg.startswith(("http://", "https://")):
        return arg
    return SITE + "/" + arg.lstrip("/")


def main() -> None:
    try:
        from google.oauth2 import service_account
        from google.auth.transport.requests import AuthorizedSession
    except ImportError:
        sys.exit("pip install google-auth requests 후 다시 실행하세요.")

    cred_path = os.environ.get("GOOGLE_APPLICATION_CREDENTIALS")
    if not cred_path or not os.path.exists(cred_path):
        sys.exit("환경변수 GOOGLE_APPLICATION_CREDENTIALS 에 서비스 계정 JSON 경로를 지정하세요.")

    creds = service_account.Credentials.from_service_account_file(cred_path, scopes=SCOPES)
    session = AuthorizedSession(creds)

    args = sys.argv[1:]
    urls = [normalize(a) for a in args] if args else urls_from_sitemap()
    print(f"구글 Indexing API 통보 {len(urls)}개 URL\n")
    for url in urls:
        r = session.post(ENDPOINT, json={"url": url, "type": "URL_UPDATED"}, timeout=20)
        print(f"  [{r.status_code}] {url}")
    print("\n완료.")


if __name__ == "__main__":
    main()
