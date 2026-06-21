# 색인(인덱싱) 도구

가장 빠른 색인 통보 스택입니다. 모두 `python build.py` 로 생성된
`sitemap.xml` 을 기준으로 동작합니다.

## 1. IndexNow — 빙·네이버·얀덱스 즉시 통보 (추가 설치 불필요)

```bash
python build.py                 # 먼저 sitemap/rss/키파일 생성
python tools/indexnow.py        # 최초 일괄: 모든 URL 즉시 통보
python tools/indexnow.py /soha-dong/ /regions/   # 글 올릴 때마다 변경분만 통보
```

- 키 파일: 루트에 `71caa955997e4a6b63ead4c054a49676.txt` 자동 생성 → 배포 필수
- 키 변경 시 `content/site.py` 의 `INDEXNOW_KEY` 만 바꾸고 재빌드
- 네이버는 IndexNow 참여 + 아래 RSS/사이트맵을 Search Advisor 에 등록하면 가장 빠름

## 2. 구글 — IndexNow 미참여

구글은 IndexNow 에 참여하지 않습니다. 권장 순서:

1. **Search Console 사이트 등록** 후 `sitemap.xml` 제출 (가장 확실)
2. (보조) Indexing API — 서비스 계정 + Search Console 소유자 등록 후:
   ```bash
   pip install google-auth requests
   export GOOGLE_APPLICATION_CREDENTIALS=/path/service-account.json
   python tools/google_indexing.py
   ```

> 참고: 구글·빙의 `ping?sitemap=` 엔드포인트는 2023년에 폐지되었습니다.
> 따라서 "sitemap ping" 대신 IndexNow(빙·네이버) + Search Console(구글)을 사용합니다.

## 3. 검색엔진 등록 체크리스트

- 네이버 서치어드바이저: 사이트 등록 → 메인에 `naver-site-verification` 메타(적용됨)
  → `sitemap.xml` 및 `rss.xml` 제출
- 구글 Search Console: 사이트 등록 → `sitemap.xml` 제출
- 빙 Webmaster Tools: 사이트 등록(구글 SC 가져오기 가능) → IndexNow 자동 연동

## 생성되는 색인 파일 (build.py)

| 파일 | 용도 |
|------|------|
| `sitemap.xml` | 색인 가능한 전 페이지 + `lastmod`/`priority` |
| `rss.xml` | 네이버 RSS 수집 + 신선도 신호 |
| `robots.txt` | Googlebot·Yeti(네이버)·bingbot·Daumoa 허용 + 사이트맵/RSS 안내 |
| `{INDEXNOW_KEY}.txt` | IndexNow 소유확인 키 |
