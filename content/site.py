# 사이트 공통 설정
# 배포 도메인 확정 후 BASE_URL 을 실제 도메인으로 변경하세요.
BASE_URL = "https://gwangmyeong-massage2.pages.dev"

BRAND = "바로GO"
BRAND_MARK = "바로"
PHONE = "0508-202-4719"
PHONE_DISPLAY = "0508-202-4719"

# 제작·제휴 문의 텔레그램
TELEGRAM_BUILD = "https://t.me/googleseolab"   # 웹사이트 제작문의
TELEGRAM_PARTNER = "https://t.me/googleseolab"  # 제휴문의

# IndexNow 키 — 빙·네이버·얀덱스 즉시 색인 통보용.
# 루트에 {INDEXNOW_KEY}.txt 파일이 생성되며 keyLocation 으로 사용된다.
INDEXNOW_KEY = "71caa955997e4a6b63ead4c054a49676"

# 광명시 사이트는 도메인 루트에 배포된다. 경로 접두사는 비워 둔다.
P = ""
HOME = "/"

# 상단 메뉴 — 메뉴명·URL 에는 "출장마사지"를 반복하지 않고 지역명·역명·생활권명만 표시한다.
NAV = [
    ("광명 홈", HOME, [
        ("광명시 메인", HOME),
        ("홈타이 이용 기준", f"{P}/hometai-guide/#standard"),
        ("대표동 선택 안내", f"{HOME}#regions"),
        ("예약 전 확인사항", f"{P}/checklist/"),
    ]),
    ("지역별 안내", f"{P}/regions/", [
        ("지역 전체", f"{P}/regions/"),
        ("광명동", f"{P}/gwangmyeong-dong/"),
        ("철산동", f"{P}/cheolsan-dong/"),
        ("하안동", f"{P}/haan-dong/"),
        ("소하동", f"{P}/soha-dong/"),
        ("일직동", f"{P}/iljik-dong/"),
        ("학온동", f"{P}/hagon-dong/"),
    ]),
    ("역세권 안내", f"{P}/station/", [
        ("역세권 전체", f"{P}/station/"),
        ("광명사거리역", f"{P}/station/gwangmyeongsageori-station/"),
        ("철산역", f"{P}/station/cheolsan-station/"),
        ("광명역", f"{P}/station/gwangmyeong-station/"),
        ("독산역 인접", f"{P}/station/doksan-nearby-area/"),
        ("가산디지털단지역 인접", f"{P}/station/gasan-digital-complex-nearby-area/"),
        ("개봉역 인접", f"{P}/station/gaebong-nearby-area/"),
        ("구일역 인접", f"{P}/station/guil-nearby-area/"),
        ("석수역 인접", f"{P}/station/seoksu-nearby-area/"),
    ]),
    ("생활권 안내", f"{P}/area/", [
        ("생활권 전체", f"{P}/area/"),
        ("광명사거리·전통시장", f"{P}/area/gwangmyeongsageori-market/"),
        ("철산역·광명시청", f"{P}/area/cheolsan-cityhall/"),
        ("하안사거리·시민체육관", f"{P}/area/haan-civic-gym/"),
        ("소하사거리·구름산", f"{P}/area/soha-gureumsan/"),
        ("광명역·일직동", f"{P}/area/gwangmyeong-station-iljik/"),
        ("KTX광명·대형상권", f"{P}/area/ktx-gwangmyeong-commerce/"),
        ("광명동굴·학온", f"{P}/area/gwangmyeong-cave-hagon/"),
        ("옥길·목감천 인접", f"{P}/area/okgil-mokgamcheon/"),
        ("가산·철산 인접 업무권", f"{P}/area/gasan-cheolsan-business/"),
        ("석수·소하 인접", f"{P}/area/seoksu-soha-nearby/"),
    ]),
    ("예약 안내", f"{P}/reservation/", [
        ("예약 가능 지역", f"{P}/reservation/#place"),
        ("예약 가능 시간", f"{P}/reservation/#hours"),
        ("추가 이동비 안내", f"{P}/reservation/#fee"),
        ("결제 방식 안내", f"{P}/reservation/#payment"),
        ("예약 변경·취소", f"{P}/reservation/#change"),
    ]),
    ("이용 전 확인사항", f"{P}/checklist/", [
        ("방문 가능 주소 확인", f"{P}/checklist/#address"),
        ("자택 이용 전 확인", f"{P}/checklist/#home"),
        ("숙소 이용 전 확인", f"{P}/checklist/#stay"),
        ("사무실 인근 이용", f"{P}/checklist/#office"),
        ("개인정보 처리 기준", f"{P}/checklist/#privacy"),
        ("불법·선정 서비스 불가", f"{P}/checklist/#prohibited"),
    ]),
    ("홈타이 이용 가이드", f"{P}/hometai-guide/", [
        ("홈타이란?", f"{P}/hometai-guide/#what"),
        ("출장마사지와 차이", f"{P}/hometai-guide/#diff"),
        ("광명시 이용 기준", f"{P}/hometai-guide/#standard"),
        ("지역별 이동 기준", f"{P}/hometai-guide/#move"),
        ("처음 이용하는 분", f"{P}/hometai-guide/#first"),
    ]),
    ("고객센터", f"{P}/support/", [
        ("문의하기", f"{P}/support/#contact"),
        ("자주 묻는 질문", f"{P}/support/#faq"),
        ("운영 기준", f"{P}/support/#policy"),
        ("사이트 소개", f"{P}/about/"),
        ("개인정보 처리방침", f"{P}/support/privacy/"),
        ("이용약관", f"{P}/support/terms/"),
    ]),
]
