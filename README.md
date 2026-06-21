# 바로GO — 광명시 출장마사지·홈타이 안내 사이트

경기도 광명시 전지역 방문 관리(출장마사지·홈타이) 안내용 정적 사이트입니다.
상호: **바로GO** · 전화예약: **0508-202-4719**

## 구조

- 정적 HTML 사이트 — 어느 호스팅(GitHub Pages, Netlify, 일반 웹서버)에서든 그대로 서빙 가능
- `build.py` + `content/` 패키지에서 페이지를 생성하는 빌드 방식
- 생성물(각 디렉터리의 `index.html`, `sitemap.xml`, `robots.txt`)도 저장소에 포함
- 모든 페이지는 `/gyeonggi/gwangmyeong/` 아래에 위치하며, 루트(`/`)는 메인으로 리다이렉트

```
build.py            # 빌드 스크립트 (레이아웃·글자수 검사·sitemap·루트 리다이렉트)
content/
  site.py           # 상호·전화·BASE_URL·텔레그램·메뉴 구조
  pricing.py        # 공통 요금 블록 (글자수 측정 제외)
  main.py           # 메인 페이지 (WebPage/Organization/BreadcrumbList/ImageObject/FAQ JSON-LD)
  areas.py          # 지역별: 허브 + 대표동 6개 (광명·철산·하안·소하·일직·학온)
  stations.py       # 역세권: 허브 + 역 3개 + 인접 생활권 5개
  zones.py          # 생활권: 허브 + 생활권 10개
  info.py           # 예약·확인사항·홈타이가이드·고객센터·개인정보·약관·소개
assets/             # CSS(프리미엄 팔레트 토큰 + 컴포넌트 오버레이), 모바일 내비 JS
```

## 빌드

```bash
python3 build.py
```

빌드 시 페이지별 본문 글자수 리포트가 출력됩니다.

## SEO 운영 원칙 (빌드에 강제됨)

- 본문 **2,000자 미만 페이지는 자동 `noindex`** 처리되고 sitemap에서 제외
- 대표동 6개만 (광명·철산·하안·소하·일직·학온) — 번호 행정동 페이지 없음
- 역명 기준 1 URL — 광명사거리역·철산역·광명역, 출구별·역+테마 조합 페이지 없음
- 인접역(독산·가산·개봉·구일·석수)은 인접 생활권 안내로만 (도어웨이 방지)
- 메뉴명·URL에 "출장마사지" 미반복 — 키워드는 Title·H1·첫 문단에서만 자연스럽게
- 메타 디스크립션 80자 이내, 모든 페이지 본문 고유 작성

## 배포 전 해야 할 일

1. `content/site.py`의 `BASE_URL`을 실제 도메인으로 변경
2. `content/site.py`의 `TELEGRAM_BUILD`·`TELEGRAM_PARTNER`(제작·제휴 문의) 확인
3. `python3 build.py` 재실행 (canonical·sitemap·robots.txt에 반영됨)
4. Google Search Console에 `sitemap.xml` 제출
