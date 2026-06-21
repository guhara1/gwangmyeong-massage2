# 메인 페이지 — 광명시 허브. 키워드를 한곳에 몰지 않고 상세 페이지로 연결한다.
from .site import BASE_URL, BRAND, PHONE, PHONE_DISPLAY, HOME
from .pricing import PRICING

_CANON = BASE_URL.rstrip("/") + HOME
_IMG = BASE_URL.rstrip("/") + "/assets/og-image.png"

# 네이버 서치어드바이저 사이트 소유확인 (메인 페이지에만 출력)
_NAVER = '<meta name="naver-site-verification" content="c6ee1e32045ab90e4e73ea91eb61156668c2caa1" />\n'

_JSONLD = f"""<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "WebPage",
  "name": "광명시 출장마사지·홈타이 지역별 예약 안내",
  "url": "{_CANON}",
  "description": "광명시 출장마사지·홈타이 예약 전 광명사거리, 철산역, 하안동, 소하동, 광명역 생활권 안내",
  "inLanguage": "ko",
  "primaryImageOfPage": {{
    "@type": "ImageObject",
    "url": "{_IMG}",
    "width": 1200,
    "height": 630
  }}
}}
</script>
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "{BRAND}",
  "telephone": "{PHONE}",
  "url": "{_CANON}",
  "image": "{_IMG}",
  "logo": "{_IMG}",
  "description": "경기도 광명시 전지역 방문 출장마사지·홈타이 예약 안내",
  "areaServed": {{
    "@type": "AdministrativeArea",
    "name": "경기도 광명시"
  }}
}}
</script>
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {{ "@type": "ListItem", "position": 1, "name": "홈", "item": "{_CANON}" }},
    {{ "@type": "ListItem", "position": 2, "name": "광명시 출장마사지", "item": "{_CANON}" }}
  ]
}}
</script>
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {{
      "@type": "Question",
      "name": "광명시 전지역 방문이 가능한가요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "예약 시간, 정확한 위치, 배정 상황에 따라 가능 여부가 달라집니다. 광명동, 철산동, 하안동, 소하동, 일직동, 학온동 대표동 페이지에서 생활권별로 확인할 수 있습니다."
      }}
    }},
    {{
      "@type": "Question",
      "name": "광명사거리역이나 광명역 근처도 가능한가요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "광명사거리역, 철산역, 광명역은 역세권 안내 페이지에서 주변 생활권과 함께 안내합니다. 정확한 가능 여부는 예약 시 위치를 기준으로 확인합니다."
      }}
    }},
    {{
      "@type": "Question",
      "name": "광명1동, 철산2동처럼 번호 동은 왜 따로 없나요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "번호로 나뉜 행정동은 광명동·철산동·하안동·소하동 대표동 페이지에서 통합 안내하여 중복 페이지 위험을 줄입니다."
      }}
    }},
    {{
      "@type": "Question",
      "name": "추가 이동비가 발생하나요?",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "학온동, 가학동 인접권 등 일부 외곽 지역은 시간대와 거리에 따라 추가 이동비가 있을 수 있습니다. 예약 시 위치를 기준으로 미리 안내해 드립니다."
      }}
    }}
  ]
}}
</script>
"""

_HERO = f"""<section class="hero">
  <div class="hero-inner">
    <p class="hero-badge">Premium Visiting Spa · 경기도 광명시 전지역</p>
    <h1>광명시 출장마사지 ·<br>광명시 홈타이 지역별 예약 안내</h1>
    <p class="hero-lead">샵까지 갈 필요 없이, 계신 곳에서 받는 프리미엄 방문 관리.<br>자택·오피스텔·숙소 어디든 전화 한 통이면 예약이 끝납니다.</p>
    <div class="hero-actions">
      <a class="hero-btn primary" href="tel:{PHONE}">📞 {PHONE_DISPLAY}</a>
      <a class="hero-btn" href="/reservation/">예약 안내 보기</a>
    </div>
    <ul class="hero-stats">
      <li><strong>6개</strong><span>대표 지역</span></li>
      <li><strong>3개</strong><span>핵심 역세권</span></li>
      <li><strong>10개</strong><span>생활권 안내</span></li>
      <li><strong>24시간</strong><span>예약 상담</span></li>
    </ul>
  </div>
</section>
"""

_BODY = f"""
<p class="lead">광명시 출장마사지를 찾는 분들이 현재 위치에서 가까운 방문 가능 지역을 빠르게 확인할 수 있도록, 대표동·역세권·생활권을 나누어 안내합니다. 이 페이지는 광명시 전체 구조를 설명하는 허브이며, 상세 내용은 각 지역 페이지에서 확인하실 수 있습니다.</p>

<section id="standard">
<h2>광명시에서 출장마사지를 찾을 때 먼저 확인할 기준</h2>
<p>광명시 출장마사지와 광명 홈타이를 예약하기 전에는 방문 가능 지역, 예약 가능 시간, 추가 이동비, 결제 방식, 취소 기준, 개인정보 처리 기준을 먼저 확인하는 것이 좋습니다. 광명시는 서울 서남권과 맞닿아 있으면서도 광명사거리, 철산, 하안, 소하, 일직, 학온의 성격이 서로 다르기 때문에, 단순히 "광명 전지역 가능"이라고만 보기보다 본인 위치가 속한 생활권을 먼저 확인하는 편이 정확합니다. 예약은 위치 확인, 시간 확인, 코스·인원 확인, 방문 가능 여부 안내, 예약 확정 순서로 진행되며, 저녁 시간대와 주말에는 문의가 몰릴 수 있어 한두 시간 여유를 두고 연락 주시기를 권장합니다. 자세한 절차는 <a href="/reservation/">광명시 출장마사지 예약 안내</a>에서, 방문 전 준비사항은 <a href="/checklist/">이용 전 확인사항</a>에서 확인하실 수 있습니다.</p>
</section>

<section id="regions">
<h2>광명동·철산동·하안동·소하동·일직동 생활권 차이</h2>
<p>광명동은 광명사거리역과 광명전통시장 중심의 생활권이고, 철산동은 철산역과 광명시청 주변 생활권, 하안동은 하안사거리와 대단지 아파트 중심 생활권입니다. 소하동은 구름산과 소하사거리, 일직동은 광명역과 광명역세권 중심 생활권으로 나누어 볼 수 있고, 학온동은 광명동굴과 가학동 인접권을 포함한 외곽 생활권입니다. 같은 광명시라도 동마다 주거 형태와 이동 기준이 달라서, 번호로 나뉜 행정동을 무리하게 쪼개지 않고 대표동으로 통합해 안내합니다. 광명1동부터 광명7동, 철산1동부터 철산4동, 하안1동부터 하안4동, 소하1동과 소하2동은 각각 대표동 페이지 안에서 세부 생활권으로 설명합니다.</p>
<ul class="card-grid">
<li><a href="/gwangmyeong-dong/">광명동</a></li>
<li><a href="/cheolsan-dong/">철산동</a></li>
<li><a href="/haan-dong/">하안동</a></li>
<li><a href="/soha-dong/">소하동</a></li>
<li><a href="/iljik-dong/">일직동</a></li>
<li><a href="/hagon-dong/">학온동</a></li>
</ul>
<p>광명시 전체 지역 구조가 궁금하시면 <a href="/regions/">광명시 지역별 안내</a>에서 한눈에 확인하실 수 있습니다.</p>
</section>

<section id="areas">
<h2>대표동별 방문 가능 지역 안내</h2>
<p>대표동 페이지는 각 생활권의 특징, 가까운 역세권, 방문 전 확인사항, 예약 가능 시간을 동마다 고유하게 설명합니다. <a href="/gwangmyeong-dong/">광명동 출장마사지 예약 전 광명사거리역·전통시장 생활권</a>, <a href="/cheolsan-dong/">철산동 출장마사지 철산역·광명시청 생활권</a>, <a href="/haan-dong/">하안동 출장마사지 하안사거리·시민체육관 생활권</a>처럼 거주하시거나 머무시는 동을 선택해 확인해 주세요. 차량 이동 기준이 중요한 <a href="/hagon-dong/">학온동 출장마사지 광명동굴·가학동 인접 생활권</a>은 방문 가능 주소 확인과 추가 이동비 안내를 더 자세히 다룹니다. 행정동 경계가 아니라 실제 주소와 예약 시간으로 가능 여부를 판단하므로, 어느 동 페이지를 보셔도 예약 기준은 같습니다.</p>
</section>

<section id="stations">
<h2>광명사거리역·철산역·광명역 역세권 안내</h2>
<p>역을 기준으로 위치를 설명하는 것이 편하시면 <a href="/station/">광명시 역세권 안내</a>를 참고하세요. <a href="/station/gwangmyeongsageori-station/">광명사거리역 출장마사지 광명동·전통시장 생활권</a>, <a href="/station/cheolsan-station/">철산역 출장마사지 철산동·광명시청 생활권</a>, <a href="/station/gwangmyeong-station/">광명역 출장마사지 일직동·KTX광명역세권</a>은 역명 기준으로 한 페이지씩만 운영하며, 출구별 페이지나 역과 테마를 조합한 페이지는 만들지 않습니다. 독산역·가산디지털단지역·개봉역·구일역·석수역은 서울·안양 성격이 강한 인접 역이므로, 광명 사이트에서는 핵심 역세권이 아니라 인접 생활권 이동 기준으로만 안내합니다.</p>
<ul class="card-grid">
<li><a href="/station/gwangmyeongsageori-station/">광명사거리역</a></li>
<li><a href="/station/cheolsan-station/">철산역</a></li>
<li><a href="/station/gwangmyeong-station/">광명역</a></li>
</ul>
</section>

<section id="zones">
<h2>광명시 생활권 안내</h2>
<p>대표동과 역세권만으로 위치를 찾기 어려울 때는 거점 중심의 <a href="/area/">광명시 생활권 안내</a>가 도움이 됩니다. <a href="/area/gwangmyeongsageori-market/">광명사거리·전통시장 생활권</a>, <a href="/area/cheolsan-cityhall/">철산역·광명시청 생활권</a>, <a href="/area/soha-gureumsan/">소하사거리·구름산 생활권</a>, <a href="/area/gwangmyeong-station-iljik/">광명역·일직동 생활권</a>처럼 익숙한 거점으로 본인 위치를 더 쉽게 확인할 수 있습니다. 생활권 페이지는 대표동·역세권 페이지를 보조하는 안내이며, 같은 본문을 반복하지 않도록 거점별로 다르게 작성했습니다.</p>
</section>

<section id="hometai">
<h2>광명시 홈타이 예약 전 확인사항</h2>
<p>광명시 홈타이는 자택, 숙소, 사무실 인근에서 예약 가능 여부를 확인한 뒤 이용하는 방문형 관리 서비스입니다. 홈타이가 처음이라면 <a href="/hometai-guide/">홈타이 이용 가이드</a>에서 출장마사지와 홈타이의 차이, 광명시 이용 기준, 처음 이용 안내를 먼저 확인해 보세요. 광명사거리역과 철산역처럼 접근성이 좋은 지역도 있지만, 학온동·가학동 인접권이나 소하동 일부 지역은 시간대에 따라 차량 이동 기준이 달라질 수 있어 지역별 이동 기준을 함께 확인하는 것이 좋습니다. 모든 관리는 위생·안전 기준과 안내된 관리 범위 안에서만 진행되며, 불법적이거나 무리한 요청은 어떤 경우에도 응하지 않습니다.</p>
</section>

<section id="dedup">
<h2>광명시 페이지 중복 방지 운영 기준</h2>
<p>이 사이트는 검색 이용자에게 정확한 정보를 전달하기 위해 중복·도어웨이 페이지를 만들지 않는 원칙을 따릅니다. 번호 행정동을 각각 만들지 않고 대표동으로 통합하며, 광명사거리역·철산역·광명역은 역명 기준 1개 URL만 운영합니다. 광명동 페이지와 광명사거리역 페이지, 일직동 페이지와 광명역 페이지는 지역 기준과 역세권 기준으로 역할을 분리해 같은 본문을 반복하지 않습니다. 메뉴명과 URL에는 키워드를 반복하지 않고, 검색 키워드는 제목·H1·첫 문단에서만 자연스럽게 사용합니다. 옥길동은 <a href="/area/okgil-mokgamcheon/">옥길·목감천 인접 생활권</a>에서, 노온사동·가학동은 <a href="/area/gwangmyeong-cave-hagon/">광명동굴·학온 생활권</a>에서 보조 설명합니다.</p>
</section>

<section id="how">
<h2>광명시 출장마사지 사이트 이용 방법</h2>
<p>메인페이지는 광명시 전체 안내를 담당하고, 대표동 페이지는 광명동·철산동·하안동·소하동·일직동·학온동 검색을, 역세권 페이지는 광명사거리역·철산역·광명역 검색을 담당합니다. 생활권 페이지는 사용자가 위치를 더 쉽게 찾도록 보조합니다. 본인에게 익숙한 기준으로 페이지를 고른 뒤 예약 전화에서 정확한 주소와 희망 시간을 알려주시면 가능 여부를 바로 확인해 드립니다. 궁금한 점은 <a href="/support/">고객센터</a>에서 확인하실 수 있습니다.</p>
</section>

<section id="faq">
<h2>자주 묻는 질문</h2>
<div class="faq-item">
<h3>광명시 전지역 방문이 가능한가요?</h3>
<p>예약 시간, 정확한 위치, 배정 상황에 따라 가능 여부가 달라집니다. 광명동, 철산동, 하안동, 소하동, 일직동, 학온동 대표동 페이지에서 생활권별로 확인할 수 있습니다.</p>
</div>
<div class="faq-item">
<h3>광명사거리역이나 광명역 근처도 가능한가요?</h3>
<p>주요 역세권은 역 상세 페이지에서 주변 생활권과 함께 안내합니다. 정확한 가능 여부는 예약 시 위치를 기준으로 확인합니다.</p>
</div>
<div class="faq-item">
<h3>광명1동, 철산2동처럼 번호 동은 왜 따로 없나요?</h3>
<p>번호로 나뉜 행정동은 대표동 페이지에서 통합 안내하여 중복 페이지 위험을 줄입니다. 예약 시 도로명 주소만 알려주시면 동일한 기준으로 안내합니다.</p>
</div>
<div class="faq-item">
<h3>추가 이동비가 발생하나요?</h3>
<p>학온동, 가학동 인접권 등 일부 외곽 지역은 시간대와 거리에 따라 추가 이동비가 있을 수 있습니다. 예약 시 위치를 기준으로 미리 안내해 드립니다.</p>
</div>
</section>

{PRICING}
<section id="contact" class="cta">
<h2>예약문의</h2>
<p>광명시 방문 관리 예약과 상담은 전화로 가장 빠르게 진행됩니다. 위치와 희망 시간을 알려주시면 가능 여부를 바로 확인해 드립니다.</p>
<a class="cta-phone" href="tel:{PHONE}">{PHONE_DISPLAY}</a>
</section>
"""

PAGE = {
    "path": "",
    "title": "광명시 출장마사지｜광명사거리·철산·하안·소하 홈타이 지역 안내",
    "desc": "광명시 출장마사지·홈타이 예약 전 광명사거리, 철산역, 하안동, 소하동, 광명역 생활권을 확인하세요.",
    "h1": "광명시 출장마사지 · 광명시 홈타이 지역별 예약 안내",
    "body": _BODY,
    "head_top": _NAVER,
    "extra_head": _JSONLD,
    "breadcrumb": [],
    "hero": _HERO,
}
