# 공통 요금 안내 블록.
# build.py 의 글자수 측정에서 제외되도록 <section class="pricing"> 로 감싼다.
from .site import PHONE, PHONE_DISPLAY

PRICING = f"""
<section class="pricing">
<h2>코스·요금 안내</h2>
<p class="pricing-lead">아래 금액은 표준 안내가이며, 코스 시간과 인원, 방문 지역에 따라 달라질 수 있습니다. 정확한 금액은 예약 시 위치와 시간을 확인한 뒤 안내해 드립니다.</p>
<div class="price-grid">
  <div class="price-card">
    <p class="price-name">기본 관리</p>
    <p class="price-value">90,000<span>원~</span></p>
    <p class="price-time">60분</p>
    <p class="price-desc">처음 이용하시는 분께 권하는 전신 기본 구성입니다.</p>
    <a class="price-btn" href="tel:{PHONE}">전화 예약</a>
  </div>
  <div class="price-card featured">
    <p class="price-badge">추천</p>
    <p class="price-name">집중 관리</p>
    <p class="price-value">130,000<span>원~</span></p>
    <p class="price-time">90분</p>
    <p class="price-desc">누적된 피로와 특정 부위 집중 관리에 적합한 구성입니다.</p>
    <a class="price-btn primary" href="tel:{PHONE}">전화 예약</a>
  </div>
  <div class="price-card">
    <p class="price-name">프리미엄 관리</p>
    <p class="price-value">180,000<span>원~</span></p>
    <p class="price-time">120분</p>
    <p class="price-desc">충분한 시간으로 천천히 받는 프리미엄 구성입니다.</p>
    <a class="price-btn" href="tel:{PHONE}">전화 예약</a>
  </div>
</div>
<p class="price-note">자세한 코스 상담은 <a href="tel:{PHONE}">{PHONE_DISPLAY}</a> 로 문의해 주세요. 추가 이동비 발생 여부는 지역에 따라 다릅니다.</p>
</section>
"""
