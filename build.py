#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Expectant — static site generator."""

import os, re, json, shutil, datetime, hashlib

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE_URL = "https://expectant.ephseed.com"
TODAY = datetime.date.today().isoformat()

# ---------------------------------------------------------------- icons
I = {
"baby":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M9 12h.01M15 12h.01M10 16c.5.6 1.2.9 2 .9s1.5-.3 2-.9"/><circle cx="12" cy="12" r="9"/><path d="M12 3c1.5 1 2 2 2 3"/></svg>',
"test":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="7" width="16" height="10" rx="3"/><path d="M9 10v4M12.5 10v4"/></svg>',
"calendar":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M8 3v4M16 3v4M3 10h18"/></svg>',
"heart":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20.8 6.6a5.1 5.1 0 0 0-7.2 0L12 8.2l-1.6-1.6a5.1 5.1 0 1 0-7.2 7.2L12 22l8.8-8.2a5.1 5.1 0 0 0 0-7.2z"/></svg>',
"leaf":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10z"/><path d="M2 21c0-3 1.85-5.36 5.08-6"/></svg>',
"calc":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="2" width="16" height="20" rx="3"/><path d="M8 6h8M8 11h.01M12 11h.01M16 11h.01M8 15h.01M12 15h.01M16 15v4M8 19h4"/></svg>',
"stetho":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 3v6a5 5 0 0 0 10 0V3"/><path d="M4 3h2M12 3h2"/><path d="M9 14v2a5 5 0 0 0 10 0v-1"/><circle cx="19" cy="12" r="2.4"/></svg>',
"scan":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7V5a2 2 0 0 1 2-2h2M17 3h2a2 2 0 0 1 2 2v2M21 17v2a2 2 0 0 1-2 2h-2M7 21H5a2 2 0 0 1-2-2v-2"/><circle cx="12" cy="12" r="3.2"/></svg>',
"search":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
"menu":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
"close":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg>',
"chev":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg>',
"arrow":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
"caret":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="m9 6 6 6-6 6"/></svg>',
"plus":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>',
"spark":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M18.4 5.6l-2.1 2.1M7.7 16.3l-2.1 2.1"/><circle cx="12" cy="12" r="3"/></svg>',
"bulb":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.6 10.8c.5.4.9 1 1 1.7l.1.5h5l.1-.5c.1-.7.5-1.3 1-1.7A6 6 0 0 0 12 3z"/></svg>',
"warn":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 9v4M12 17h.01"/><path d="M10.3 3.9 2.4 17.5A2 2 0 0 0 4.1 20.5h15.8a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/></svg>',
"info":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 16v-5M12 8h.01"/></svg>',
"check":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m5 13 4 4L19 7"/></svg>',
"clock":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
"refresh":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a9 9 0 1 1-2.6-6.4"/><path d="M21 4v5h-5"/></svg>',
"book":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M4 20.5A2.5 2.5 0 0 1 6.5 18H20v3H6.5"/></svg>',
"bag":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 8h16l-1.2 12.2a2 2 0 0 1-2 1.8H7.2a2 2 0 0 1-2-1.8z"/><path d="M9 11V6a3 3 0 0 1 6 0v5"/></svg>',
"moon":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 13.2A9 9 0 1 1 10.8 3a7 7 0 0 0 10.2 10.2z"/></svg>',
}

# ---------------------------------------------------------------- nav
NAV = [
    ("임신 확인", "pregnancy-test/index.html", [
        ("LABEL", "임신 테스트기"),
        ("임테기 사용시기", "pregnancy-test/when-to-test.html"),
        ("얼리 임테기", "pregnancy-test/early-test.html"),
        ("임테기 사용법", "pregnancy-test/how-to-use.html"),
        ("임테기 두 줄 판독", "pregnancy-test/two-lines.html"),
        ("임테기 오류·증발선", "pregnancy-test/errors.html"),
        ("임테기 역전", "pregnancy-test/reversal.html"),
        ("SEP", ""),
        ("LABEL", "병원 검사"),
        ("피검사 (hCG 수치)", "pregnancy-test/blood-test.html"),
        ("초음파 검사", "pregnancy-test/ultrasound.html"),
    ]),
    ("주차별 증상", "symptoms/index.html", [
        ("LABEL", "시기별 가이드"),
        ("임신 극초기 증상", "symptoms/very-early.html"),
        ("임신 초기 증상 (1~13주)", "symptoms/first-trimester.html"),
        ("임신 중기 증상 (14~27주)", "symptoms/second-trimester.html"),
        ("임신 막달 증상 (28~40주)", "symptoms/third-trimester.html"),
        ("SEP", ""),
        ("주차별 전체 타임라인", "symptoms/index.html#timeline"),
    ]),
    ("계산기", "tools/index.html", [
        ("출산 예정일 계산기", "tools/due-date.html"),
        ("임신 주수 계산기", "tools/pregnancy-week.html"),
        ("임테기 검사시기 계산기", "tools/test-timing.html"),
    ]),
    ("더보기", "guide/index.html", [
        ("임신 준비", "guide/preparation/index.html"),
        ("임신 중 건강", "guide/health/index.html"),
        ("출산 준비", "guide/birth/index.html"),
        ("산후 회복", "guide/postpartum/index.html"),
    ]),
]

CATEGORY_LABEL = {
    "pregnancy-test": "임신 확인",
    "symptoms": "주차별 증상",
    "tools": "계산기",
    "guide": "가이드",
    "": "홈",
}

# ---------------------------------------------------------------- helpers
def rel(path):
    """asset prefix — root-absolute so Cloudflare Pages' clean URLs never break it"""
    return "/"

def url_of(path):
    """disk path -> clean public URL (Cloudflare Pages strips the .html extension)"""
    if path == "index.html":
        return "/"
    if path.endswith("/index.html"):
        return "/" + path[:-len("index.html")]
    return "/" + path[:-len(".html")]

def link(path, page_path=None):
    if path.startswith(("http", "#", "mailto:", "data:")):
        return path
    frag = ""
    if "#" in path:
        path, frag = path.split("#", 1)
        frag = "#" + frag
    return url_of(path) + frag

def nav_html(page_path):
    out = []
    for title, hub, items in NAV:
        drop = []
        for a, b in items:
            if a == "LABEL":
                drop.append('<div class="dropdown__label">%s</div>' % b)
            elif a == "SEP":
                drop.append('<div class="dropdown__sep"></div>')
            else:
                drop.append('<a href="%s">%s</a>' % (link(b, page_path), a))
        cur = ' aria-current="page"' if page_path.startswith(hub.split("/")[0] + "/") and "/" in hub else ""
        out.append(
            '<div class="nav__item"><a class="nav__link" href="%s"%s>%s<span class="nav__chev">%s</span></a>'
            '<div class="dropdown">%s</div></div>'
            % (link(hub, page_path), cur, title, I["chev"], "".join(drop))
        )
    return "".join(out)

def drawer_html(page_path):
    out = []
    for i, (title, hub, items) in enumerate(NAV):
        links = "".join(
            '<a href="%s">%s</a>' % (link(b, page_path), a)
            for a, b in items if a not in ("LABEL", "SEP")
        )
        out.append(
            '<div class="drawer__group">'
            '<button class="drawer__toggle" aria-expanded="false">%s%s</button>'
            '<div class="drawer__panel-list"><div><a href="%s"><b>%s 전체보기</b></a>%s</div></div></div>'
            % (title, I["chev"], link(hub, page_path), title, links)
        )
    return "".join(out)

def footer_html(page_path):
    cols = []
    for title, hub, items in NAV[:3]:
        lis = "".join(
            '<li><a href="%s">%s</a></li>' % (link(b, page_path), a)
            for a, b in items if a not in ("LABEL", "SEP")
        )
        cols.append("<div><h4>%s</h4><ul>%s</ul></div>" % (title, lis))
    return """
<footer class="footer">
  <div class="wrap">
    <div class="footer__grid">
      <div class="footer__about">
        <a class="logo" href="%(home)s"><span class="logo__mark">%(mark)s</span>
        <span class="logo__text">expect<em>ant</em></span></a>
        <p>임신을 준비하고, 확인하고, 함께 기다리는 모든 순간을 위한 정보 가이드입니다.</p>
      </div>
      %(cols)s
    </div>

    <section class="biz" aria-labelledby="biz-title">
      <h4 id="biz-title">사업자 정보</h4>
      <dl class="biz__list">
        <div><dt>상호</dt><dd>에브라임 시드 (Ephraim Seed)</dd></div>
        <div><dt>대표자</dt><dd>김남호</dd></div>
        <div><dt>사업자등록번호</dt><dd>359-05-03748</dd></div>
        <div><dt>주소</dt><dd>인천광역시 연수구 아카데미로 446</dd></div>
        <div><dt>이메일</dt><dd><a href="mailto:ephraimseed88@gmail.com">ephraimseed88@gmail.com</a></dd></div>
        <div><dt>전화</dt><dd><a href="tel:01059440714">010-5944-0714</a></dd></div>
      </dl>
    </section>

    <nav class="footer__legal" aria-label="정책 및 안내">
      <a href="%(about)s">소개</a>
      <a href="%(contact)s">문의</a>
      <a href="%(privacy)s">개인정보처리방침</a>
      <a href="%(terms)s">이용약관</a>
    </nav>

    <div class="footer__bottom">
      <span>&copy; <span data-year>2026</span> Ephseed AI. All rights reserved. 의료 조언을 대체하지 않습니다.</span>
      <span>최종 업데이트 %(today)s</span>
    </div>
  </div>
</footer>
""" % dict(home=link("index.html", page_path), mark=I["heart"], cols="".join(cols), today=TODAY,
           about=link("about.html", page_path), contact=link("contact.html", page_path),
           privacy=link("privacy.html", page_path), terms=link("terms.html", page_path))

# ---------------------------------------------------------------- ads (Kakao AdFit)
AD_TOP = """
<div class="ad ad--top" aria-label="광고">
  <div class="ad__pc">
    <ins class="kakao_ad_area" style="display:none;"
         data-ad-unit="DAN-vNyfoETdyeT8B3rI"
         data-ad-width="728"
         data-ad-height="90"></ins>
  </div>
  <div class="ad__mo">
    <ins class="kakao_ad_area" style="display:none;"
         data-ad-unit="DAN-3e6XiUNV1J8PGksN"
         data-ad-width="300"
         data-ad-height="250"></ins>
  </div>
</div>
"""

AD_SIDE_TOP = """
<aside class="ad ad--side" aria-label="광고 및 추천 상품">
  <ins class="kakao_ad_area" style="display:none;"
       data-ad-unit="DAN-s1aNFXqr5pTlzwGv"
       data-ad-width="160"
       data-ad-height="600"></ins>
"""
AD_SIDE_BOTTOM = "</aside>\n"

AD_SCRIPT = '<script type="text/javascript" src="//t1.kakaocdn.net/kas/static/ba.min.js" async></script>'

# ---------------------------------------------------------------- 쿠팡 파트너스
# 페이지 주제에 맞는 상품이 자동으로 노출되도록 매칭한다.
COUPANG_DISCLOSURE = ("이 포스팅은 쿠팡 파트너스 활동의 일환으로, "
                      "이에 따른 일정액의 수수료를 제공받습니다.")

COUPANG_PRODUCTS = {
    "folate":   {"name": "솔가 엽산",                "iframe": "https://coupa.ng/cojGon",
                 "link": "https://link.coupang.com/a/fGao4FozkW",
                 "why":  "임신 초기 신경관 형성기에 챙기는 엽산"},
    "lacto":    {"name": "락토핏 생유산균",           "iframe": "https://coupa.ng/cojGqp",
                 "link": "https://link.coupang.com/a/fGau9QShQy",
                 "why":  "장 운동이 느려지는 시기의 유산균"},
    "book":     {"name": "임신출산육아대백과",        "iframe": "https://coupa.ng/cojGrq",
                 "link": "https://link.coupang.com/a/fGaxBQzBMO",
                 "why":  "임신 전 과정을 한 권에 담은 기본서"},
    "daily":    {"name": "임신출산 데일리북",         "iframe": "https://coupa.ng/cojGsm",
                 "link": "https://link.coupang.com/a/fGaA0UKOo8",
                 "why":  "주차별 기록을 남기는 다이어리"},
    "cream":    {"name": "부담제로 임산부 크림",      "iframe": "https://coupa.ng/cojGtm",
                 "link": "https://link.coupang.com/a/fGaEvXD8TI",
                 "why":  "배가 빠르게 커지는 시기의 보습 관리"},
    "vitamin":  {"name": "마더스케어 올인원 플러스",  "iframe": "https://coupa.ng/cojGwg",
                 "link": "https://link.coupang.com/a/fGaO4mmak0",
                 "why":  "임산부용 종합 영양제"},
    "letter":   {"name": "임밍아웃 편지지",           "iframe": "https://coupa.ng/cojGwZ",
                 "link": "https://link.coupang.com/a/fGaQ5xAnKu",
                 "why":  "두 줄을 확인했다면, 소식을 전할 준비"},
    "tooth":    {"name": "임산부 치약",               "iframe": "https://coupa.ng/cojGyh",
                 "link": "https://link.coupang.com/a/fGaUJZ4ZFI",
                 "why":  "잇몸이 예민해지는 시기의 저자극 치약"},
    "coffee":   {"name": "제로칼로리 커피",           "iframe": "https://coupa.ng/cojGzi",
                 "link": "https://link.coupang.com/a/fGaXPJrgHI",
                 "why":  "카페인을 줄여야 할 때의 대안"},
    "warmer":   {"name": "임산부 배 워머",            "iframe": "https://coupa.ng/cojGz9",
                 "link": "https://link.coupang.com/a/fGa0Q64NB6",
                 "why":  "배가 무거워지는 시기의 보온"},
    "tea":      {"name": "톡투허 퉁퉁이별티",         "iframe": "https://coupa.ng/cojGAL",
                 "link": "https://link.coupang.com/a/fGa3jZuk0q",
                 "why":  "손발이 붓는 시기에 마시는 차"},
    "calendar": {"name": "우가차차 임신 캘린더",      "iframe": "https://coupa.ng/cojGBH",
                 "link": "https://link.coupang.com/a/fGa7tfYgSG",
                 "why":  "열 달을 과일 크기로 따라가는 캘린더"},
    "fiber":    {"name": "맘스앱솔루트 식이섬유주스", "iframe": "https://coupa.ng/cojGCP",
                 "link": "https://link.coupang.com/a/fGbbQBzsv6",
                 "why":  "변비가 잦아지는 시기의 식이섬유 보충"},
    "pillow":   {"name": "해피테일즈 임산부 바디필로우", "iframe": "https://coupa.ng/cojGD8",
                 "link": "https://link.coupang.com/a/fGbgJ3o4oC",
                 "why":  "옆으로 누워 자야 하는 시기의 바디필로우"},

    # ---- 2026-11-30 추가: 출산 준비·산후 회복·보온 9종 ----
    # 쿠팡 파트너스 Open API(products/search)로 조회한 실제 상품명·가격·이미지·파트너스 링크.
    # API 키는 이 파일에 넣지 않는다. 로컬(ephraim/)에서만 조회하고 결과값만 옮겨 적는다.
    "pad":      {"name": "디펜드 여성용 맘스 안심패드 산모전용 성인기저귀", "price": 6600,
                 "rocket": True,
                 "img":  "https://ads-partners.coupang.com/image1/CfgZD_hiKiJj4aVhCbo_omXCVgSYRtNDwTZzYD0dT3Az8lV0G_x3rzSxQLfVSE1Y6r0ifC3f4nwkSB31KqHsI32ADJqDDiYzfMatpGjvB8QJPC5CcDYgjrsb8IwYBaKaXCrHq8jpIZXzQuLs1rE89d4L3qW1-D8ZUaLQYjeXyKDW1PVbdhtQ387yqhYe408-089Z5F73L-Vjq9vQVAK44VbsWOvlvY7eaK5BBJA1Cm2Vguc8fRhH3OCvWWtKtWQ9apLemj-pQ2UMQblXexJ4i-gxDAMdGdys7nPlqgpyxXIbQqhsUiiUW7rL3VTcVbRw93c41j1XeW2YWMXpC3y29uWmJGtjMr8yHEJBVdpTXtPXl16F4dEIuRLrnjSzeqcqE8wl-vSeRI5yoJ748tnxrQ4bIVj4V3LqsWFoiIBWQpwgZ5DQyeu8HD4edZ1kjmKpAXj41z_1hVvy9sjGqDcW3zCF13ft4LhvJ_vwADqjwfQ2os9DDT0UtPIek-yMpP4JNj2V6gE8a_W_PcGgW-yvLIr3QA==",
                 "link": "https://link.coupang.com/re/AFFSDP?lptag=AF4166987&pageKey=7470701677&itemId=20559239316&vendorItemId=86602846631&traceid=V0-153-d920d6cc8b93015c&requestid=20261130232755699002558150&token=31850C%7CMIXED&pt=0&slot=2",
                 "why":  "출산 직후 오로가 많을 때 쓰는 산모용 패드"},
    "gauze":    {"name": "오즈맘 유아동용 캐릭터 가제 손수건 10p 세트", "price": 18900,
                 "rocket": True,
                 "img":  "https://ads-partners.coupang.com/image1/x3EB1yvydJdFeQP0xwwdpybfHh5jBWlHXqAo1r4K-M4P3TW0UIydkB8UEWTGYgmbghD82cjsr4pjyjtQHeQbAT1ZtJU5m0M0y2rGXBbEMFq3g5aTIDBwQuP-Ffwnz_WtzNxN31ROuqiMmTkkkPa37KIQqb_mm465ZGJOMT8p6wy_Nx2UvM4KS7aWjnE_lZonFuxuKse5WsR4fX4XSwVNHtd_Ug9N6cNuafVMLPuaKZMrn-1VQ9f6I7WwUGBBeU04FEPCvHdq9tpBbPZCoSOb0VWEZervkCGf9ZNH01evsagNzMyhOI_EnJ7qVb474FrkcXPQhuaFMJDYa6BCRgrctJC06stlGmx3rSyaKaundnn5WXluJaSHchTcMQIgbUVaMI66lxvstNTBBsz1cVHAe1Bnielr-6s2GwAlPro8dA4w3xqirRuC9Vm_TtsUCXoyCxvsHZHqxfbGoTqbFB0M8SRH2STpbCDnKOlh9fmAX-wJ6J-t7jY3Tu3tLhlaaaR3-0tAOg_FoP3J0MJ_v8wiw36S7MLrLleE69q_ahUollCXF8g9DqQTmg3mdroCfuV28Wf_RX7B0MZXfp8pxpa65SSCmQ==",
                 "link": "https://link.coupang.com/re/AFFSDP?lptag=AF4166987&pageKey=117235005&itemId=21721679983&vendorItemId=95612160065&traceid=V0-153-05f42b25740d56b7&clickBeacon=5f5c00d0-ecca-11f1-9e84-40ecad7eda8d%7E3&requestid=20261130232855153149219858&token=31850C%7CMIXED&pt=1&slot=1",
                 "why":  "신생아 목욕·수유 뒤에 닦아 쓰는 가제 손수건 10장"},
    "swaddle":  {"name": "오가닉붐 유기농 직사각형 조리원 사계절 속싸보", "price": 12400,
                 "rocket": True,
                 "img":  "https://ads-partners.coupang.com/image1/66NLmXoA2647TwM4673uf0Nu7UKBnaUovOtiAJdcUf-HcDSIBMF1fz_MXgHcFrd_N-qvLZQlqsazNOHxN4LK9RfX_V1FEoxhXKNZTEj_yi6hY3AeqSssDK6hVjv7X_VvBGZCVn9-FuJrP1Sb9WvGAXln4MwvOpE_kWFbiVcxs-EdeafeGPm3Lr4TOyLw6ejjWLznh2ijjELf5g-nv63G-o7rK2PHNKpHpjsugNa1-Fe_Ba6FQ47UJYhvSG0xe2x2Jhdt1EuEc3y6ltr6JVyZ6-iFFrzUJ9Cc_Re41sXP5Ysbxm8kJ6QIez9jMdWCy7w_P7T-Kh-8rGBCWcdJ4q8kYPr84imGKUjWkXeeyHR5vtfNxgGlwiqQVzfexud4JMR53OUnhSJAEeSvTPlK_bs7h94CQ6OnOkdn3yQuckbso43KqIEyHuZVIQHnOMYCM2NWtcWc859S7OE6bei2MiIjjYmRgFA5feCSwxnmt84GiSwOULN5nV_pnuGWBVNsRxv5RieX61nkQMJVwWS0-tG4OvW84rhFxSoK4bDH6VoRmQ==",
                 "link": "https://link.coupang.com/re/AFFSDP?lptag=AF4166987&pageKey=330539939&itemId=1056373749&vendorItemId=5529358003&traceid=V0-153-85d09c949ee34a5d&requestid=20261130232856996149210101&token=31850C%7CMIXED&pt=0&slot=6",
                 "why":  "신생아를 감싸 안정시키는 사계절 속싸개"},
    "bottle":   {"name": "살림백서 베이비 앤 키즈 포밍 아기 젖병세정제 무향, 2개, 500ml", "price": 9900,
                 "rocket": True,
                 "img":  "https://ads-partners.coupang.com/image1/JkiAOVFZSfQiNhtbJks6REEYfcTI7riURHID3ntfsPff8GJXf2ef75iJGy15v93DMFLxsJngQEVD0y3K0xXCOBq63RfGEAaYcpsdE-zV8yPzd7L_SEesqOHTKKqMgW-gUlQwjvRuGrdMdq7Qh4IUTTQYfV3yC1OPDVfwZMYC-GzVjsSRM0WpY60yJPe81Wdc4bwJ1u8I_fgIzAEJvmSi3ctTBUliITZd_IdRqfhYHnEvgQLUBcZ6k2_LgOuZac-IBMNysudej-Xw0fb6Yxb1_Ai8qI9QAzIjoPb0zNSR7XO99ebBUYgbEqceeVcyqt1QM_13XoK3F-vgUC5ayWOe38_AW1yU5K4-Vv_OROrsJVrsSMyRHggr7dsAft7rp_zZ7e5H6Um5QD5lpCZIGFlTLpHWwERgZElTLqZpwkxcFmcbdv-NUvPPpnrXzS4q-vglaJkzKlWankhcn7YtLtyp1ogomzOnxQEFaaYJ0zBGqCQvaHOpv3sK7jCO6RKjY-_ag4ItkL_kWzTE",
                 "link": "https://link.coupang.com/re/AFFSDP?lptag=AF4166987&pageKey=6930219491&itemId=16767323070&vendorItemId=83948593969&traceid=V0-153-c685ae75c5d1f458&clickBeacon=613eca90-ecca-11f1-a0ac-8e628ad3cea3%7E3&requestid=20261130232858364188176858&token=31850C%7CMIXED&pt=1&slot=1",
                 "why":  "젖병·유축기 부품을 씻는 무향 젖병세정제 2입"},
    "sitz":     {"name": "비타그램 코드제로 무선 좌욕기 + AA건전지 2개 + 온도 스티커 + 쑥팩 30포", "price": 19900,
                 "rocket": True,
                 "img":  "https://ads-partners.coupang.com/image1/5YcRFARckNbbZYoP5QxpCrOP9QDH56hNkOO_m36edHHGyMY10poYiUmVMZ4znV9ql1tHOrBwNnYalZXhWDD6SN3jIjhuAxYQVtDQs-Oq8Tr0phAaciBbT-iPPbmvdSckLOgcpEetuX3my_Rqj9tkYFgWMoLfRD2eCKvVP8gojP9_dk-YXVojD1zgKHfrgebj_fxhP_GsvJKldW9m4kY0tttotES3VL_h-ZwE0_hHUDV77W19pobewkdRYCfexPHvarCgxDBGdzX18JAEG2wjaw2WPR3Jwrcz4417xVXG5bjctf3wzV1cbeREAG0RskUR4jP9FxmcZYwKWM9rsXnwjd7WZbMGF83k6zVERKLEekqDAmGM-C4B5xG0uSeWjwI1Vtms9YEsljFa3-zkDi5g4RU77DnT4cDOo0zDFW_NxWEMr9qiKiHyAp7gNeW9oMaGVjBIglS0iE8RZErpqhwA6nyrcg89089vZ63-xoY3so28G0u4jVaXHwHP4rufTh1CmL6QMbgvaANifDpnrPJOYip_heqjhny0vgcVGQmaI85n9iug",
                 "link": "https://link.coupang.com/re/AFFSDP?lptag=AF4166987&pageKey=8520308630&itemId=7882715358&vendorItemId=75172226086&traceid=V0-153-3b0d15456bbc00d0&requestid=20261130232859760155651250&token=31850C%7CMIXED&pt=0&slot=2",
                 "why":  "회음부 상처 회복에 쓰는 무선 좌욕기와 쑥팩"},
    "donut":    {"name": "마더스베이비 O! 산모쿠션", "price": 16900,
                 "rocket": True,
                 "img":  "https://ads-partners.coupang.com/image1/2anZSwJRauTtCoCk2aNamqzA5B9zmHZc2rrJOeYNALfDX21wOzUkFvaEcymzAJkamyMnbWN44-FuVKZoPwpboI8rrVYeQX8UcsgqBpbngNhZA2nlF8ytyrUJeXB7BquHxTzElFxnWSQFt3e0fhAb0B6x-4sfEl_HsVqAc-BTW-ggyem-IdbBICjkZll6nuHcDFGgzHfJeOH1a9y8NeUJ1tqJcVEHZNDP_L8d_Qx7JyC-ssgUX0Gzd6zzOnUf0Hm7FlpYOWWsCxtXzuJeV6EgYLDU06IPdWHXf4is2K3IgrTgzdp-nNMZ5uRgxGlIxM-FiORNRwXsxCufnbFuDjVCU2MLe1CnEIdiV68Bys5Lp2rxlUEsGVFfhhEHdaoIsNsWlyRM-UdcLH8CUNcn5tsUKm7oPg3UjTltO8NZn6DPars-5ZWl2H_klDK1ASEeLHJ1mGR1_XeeWTxLBc-b3yqDCcv5vNVLWVNCE6i4vMNUywCMKnqGi_iTE9K-9W2Knfx38oIEGrXLiL5ooix3",
                 "link": "https://link.coupang.com/re/AFFSDP?lptag=AF4166987&pageKey=24703850&itemId=24915159068&vendorItemId=91921542722&traceid=V0-153-54514edf08c6f068&requestid=20261130232901133188177197&token=31850C%7CGM&pt=0&slot=1",
                 "why":  "앉을 때 회음부 압박을 덜어주는 도넛형 산모방석"},
    "wrist":    {"name": "아나파 2중 압박 손목보호대 1개", "price": 15900,
                 "rocket": True,
                 "img":  "https://ads-partners.coupang.com/image1/OFVUOuRARRYP6VLFOPxY9hyvhk-cyWaM9v3s73gNFO9cI903jTw3vJA1f6J2cZhu2FiG5v0sSMEHnBE1Cp36LBojT-a83C5LKGPJkVwdgUkFw7fs5Jb3nqvIBQ7Lf6VRkI2BZ23sSsAyapaJoBN2RG-KulKaN80uxnIwsXxxSnpvmYkPcg7wVxL8QSK7pknfiufMeqyVTKa44LrWFIS9R0vvmYh62rEFon0q07KmfUg3aWK1by7eEmKfssKfVnx4YXUHCx6YpUC9gn4gyxxUwD_rG_H4avOmddueDBo7f98ezF8KM7kVW6wXaNaI2PGBi7CX96P3JSIRKE6Aw3EQVlj_0HN_kGsrnFiPzIZdg-q-WD2Z97VH_Kt6dVJDibAy4arJq6K73_EjU9LWhmcPjPAzBK-I-51EQVhZsxgGAQ9AkYoHTjMAm1ii_UWstQ60rAQQWA5Iy4ICWnOLxXXJ4luiFNZEC44X_1ApBMPeaEO39xlWKmT0LTlMtn_Ds81MDMMmBD9pR7WUlnMgGcysOWIHsRtlyq0=",
                 "link": "https://link.coupang.com/re/AFFSDP?lptag=AF4166987&pageKey=7353116442&itemId=18926698813&vendorItemId=89059893444&traceid=V0-153-5cc5dcb1dfd7638f&clickBeacon=63bcc2e0-ecca-11f1-bf8a-4bd562ccaf93%7E3&requestid=20261130232902513278848263&token=31850C%7CMIXED&pt=1&slot=1",
                 "why":  "수유와 육아로 반복되는 손목 통증을 잡아주는 보호대"},
    "nippad":   {"name": "네이쳐러브메레 오리지널 수유패드", "price": 7900,
                 "rocket": True,
                 "img":  "https://ads-partners.coupang.com/image1/9pVga8upeWH2QGeq9iTExX2_7TT2JGMaNDUJEiv8xbxhMdtn_TuqmDJBwdcW08m5F1UYOKqLldZA76Is32vUZqA51qRmvGzwj-1CtdMXCS0ke9njkGSCoyRg0dFYWPfp1VAWunqWwIryepiGRp08_ON6v-DbUgNOIROHX6jgwobNTOlT6RijjZ9oyMgANhmWzKYiYGqZky0xncitmlHRirWn9PAENskhFnTAkkwbasieKV8FdnKp4whGVbovKA5my-HktuLXHKaErRavHBXtj3FonHFOP88bndfcg4K-S0D7OL8q_tL_r7hXZKxe6RktTqkAywGYutfE3BUbGu85yBl05Hq3g7qo-2v57zkFxy2QG9zpsbBKonUG352n3-29gndb0edMU-wBcFxg4lpiaMO-nH6UM0r5rQw-lAU041C9ItmjIk2trBQhX7i32FHBg5JToY4YFb6L5nZgAmQJwj-p6-pNpob-uXFf0txj-57Pz9mNo0wi4MvnF4cJWNERrhIXLnDhlVVRC3VaVwxD",
                 "link": "https://link.coupang.com/re/AFFSDP?lptag=AF4166987&pageKey=52916351&itemId=28750117931&vendorItemId=95689068030&traceid=V0-153-96446c3fe215ca71&requestid=20261130232904005192891727&token=31850C%7CMIXED&pt=0&slot=3",
                 "why":  "수유 중 젖은 옷을 막아주는 일회용 수유패드"},
    "tights":   {"name": "마더라이크 임산부 기모타이즈 임부레깅스", "price": 5900,
                 "rocket": True,
                 "img":  "https://ads-partners.coupang.com/image1/7Vhp7g2utgtYgJK07awiIy6Ec1bBdqQ2_7mFLuLMbwiP32bTIU7eVKbjtbbG8duDuGTyGUE1QT0GgxXWoFPabtEDPa7RBgUrbuMd4-t28M0dr8QVGBLPhIYy8ddunfcYKDpWGqHFHuSJNggXsx2Xv2NzE1t6NBIBr_jfvbUvNTa3PUV2qFlmf4QmIEoPVGSyExrMYCPi82qTUNNLewjVaBlaFjC27Pqc7Cj36-JeKbZjRNShOx0oZjPnvjMYDyKSUpYSn_3jECTDa9pC2vlpNvnW-0c5XFCmck5o5ZHqqZgQA6nmJS3LdW3mRjFQkT6VnMsAM4OCXrbqXyKiFiNqSMWQosliM8i7PKBFriKKb1gb3tpYRaaowFDOwjbPcb88ywQCteoaVo9r7g8NAbj-dsOVao4WAK0IywDsAJUORomZrttfwT9atIZUOSjnVBqcAnh8gN3u35iM9qI6AEQS4esLyTRwny89CCj7y-G-UJuUylwWCTp2z88OpKNUbgt4H15hGrPzRZ4pMZgA4-NYsXrSJfqN-FhzdYs5MeJ-8cXtRq4-",
                 "link": "https://link.coupang.com/re/AFFSDP?lptag=AF4166987&pageKey=9788619587&itemId=29307387059&vendorItemId=96222675564&traceid=V0-153-e0c423a6b608204d&requestid=20261130232905493051773288&token=31850C%7CMIXED&pt=0&slot=2",
                 "why":  "배가 불러도 편하게 입는 임산부 기모 타이즈"},
}

# 페이지별 상품 매칭 (정확히 일치하는 경로를 먼저 본다)
COUPANG_EXACT = {
    "index.html":                          "book",
    "pregnancy-test/index.html":           "letter",
    "pregnancy-test/two-lines.html":       "letter",
    "pregnancy-test/reversal.html":        "letter",
    "pregnancy-test/ultrasound.html":      "letter",
    "pregnancy-test/blood-test.html":      "vitamin",
    "symptoms/index.html":                 "calendar",
    "symptoms/very-early.html":            "folate",
    "symptoms/first-trimester.html":       "coffee",
    "symptoms/second-trimester.html":      "pillow",
    "symptoms/third-trimester.html":       "tea",
    "guide/index.html":                    "book",
    "guide/health/index.html":             "vitamin",
    "guide/birth/index.html":              "warmer",
    "guide/postpartum/index.html":         "lacto",
    "tools/index.html":                    "calendar",
    "404.html":                            "book",
    # 2026-11-30: 중기·막달 보온이 필요한 페이지에는 임부 기모 타이즈
    "symptoms/second-trimester.html":      "tights",
    "symptoms/third-trimester.html":       "tights",
}

COUPANG_MATCH = [
    ("guide/health/",      "fiber"),
    ("guide/preparation/", "folate"),
    ("guide/birth/",       "warmer"),
    ("guide/postpartum/",  "lacto"),
    ("pregnancy-test/",    "folate"),
    ("symptoms/",          "cream"),
    ("guide/postpartum/",  "lacto"),
    ("tools/test-timing",  "folate"),
    ("tools/",             "daily"),
    ("guide/",             "book"),
]



# 페이지 주제별 후보군 — 접속할 때마다 이 안에서 무작위로 하나를 고른다
COUPANG_POOL = [
    ("pregnancy-test/two-lines",   ["letter", "folate", "calendar", "book"]),
    ("pregnancy-test/reversal",    ["letter", "folate", "vitamin", "book"]),
    ("pregnancy-test/ultrasound",  ["letter", "calendar", "book", "daily"]),
    ("pregnancy-test/blood-test",  ["vitamin", "folate", "book", "calendar"]),
    ("pregnancy-test/",            ["folate", "letter", "vitamin", "calendar", "book"]),
    ("symptoms/very-early",        ["folate", "vitamin", "calendar", "book"]),
    ("symptoms/first-trimester",   ["coffee", "folate", "fiber", "vitamin", "tooth"]),
    ("symptoms/second-trimester",  ["tights", "pillow", "cream", "tooth", "warmer", "fiber"]),
    ("symptoms/third-trimester",   ["tights", "tea", "warmer", "pillow", "daily", "calendar"]),
    ("symptoms/",                  ["tights", "calendar", "book", "pillow", "cream", "daily"]),
    ("tools/test-timing",          ["folate", "letter", "calendar", "book"]),
    ("tools/",                     ["calendar", "daily", "book", "folate"]),
    ("guide/preparation/",         ["folate", "vitamin", "calendar", "book"]),
    ("guide/health/",              ["vitamin", "fiber", "tooth", "coffee", "lacto"]),
    ("guide/birth/",               ["pad", "gauze", "swaddle", "bottle", "warmer", "daily", "pillow", "book"]),
    ("guide/postpartum/",          ["sitz", "donut", "wrist", "nippad", "lacto", "fiber", "daily", "book"]),
]
ALL_KEYS = ["book", "calendar", "folate", "letter", "vitamin", "daily", "pillow",
            "cream", "tooth", "fiber", "coffee", "warmer", "tea", "lacto",
            "pad", "gauze", "swaddle", "bottle", "sitz", "donut", "wrist",
            "nippad", "tights"]


def coupang_pool_for(page_path):
    for prefix, keys in COUPANG_POOL:
        if page_path.startswith(prefix):
            return keys
    return ALL_KEYS


def coupang_pool_json(page_path):
    keys = coupang_pool_for(page_path)
    data = [dict(COUPANG_PRODUCTS[k], key=k) for k in keys]
    return ('<script>window.COUPANG_POOL=%s;</script>'
            % json.dumps(data, ensure_ascii=False))

def coupang_for(page_path):
    if page_path in COUPANG_EXACT:
        return COUPANG_PRODUCTS[COUPANG_EXACT[page_path]]
    for prefix, key in COUPANG_MATCH:
        if page_path.startswith(prefix):
            return COUPANG_PRODUCTS[key]
    return COUPANG_PRODUCTS["book"]


# 레일에는 본문과 다른 상품을 띄워 노출 슬롯을 두 배로 쓴다
RAIL_ORDER = ["cream", "tooth", "fiber", "pillow", "tea", "warmer", "calendar",
              "lacto", "vitamin", "coffee", "daily", "book", "folate", "letter",
              "pad", "gauze", "swaddle", "bottle", "sitz", "donut", "wrist",
              "nippad", "tights"]


def won(n):
    """6600 -> '6,600원'"""
    try:
        return format(int(n), ",") + "원"
    except (TypeError, ValueError):
        return ""


def coupang_media(p, w=120, h=240):
    """상품 미디어 — 이미지가 있는 상품(API 조회분)은 이미지 카드로, 나머지는 coupa.ng 배너 iframe 으로."""
    if p.get("img"):
        return ('<a class="reco__img" href="%s" target="_blank" rel="nofollow sponsored noopener">'
                '<img src="%s" alt="%s" loading="lazy" width="160" height="160"></a>'
                % (p["link"], p["img"], esc_attr(p["name"])))
    return ('<iframe src="%s" width="%d" height="%d" frameborder="0" scrolling="no" '
            'referrerpolicy="unsafe-url" browsingtopics title="%s"></iframe>'
            % (p["iframe"], w, h, esc_attr(p["name"])))


def coupang_rail_for(page_path):
    primary = coupang_for(page_path)
    idx = sum(ord(c) for c in page_path) % len(RAIL_ORDER)
    for i in range(len(RAIL_ORDER)):
        cand = COUPANG_PRODUCTS[RAIL_ORDER[(idx + i) % len(RAIL_ORDER)]]
        if cand.get("link") != primary.get("link"):
            return cand
    return primary


def coupang_rail(page_path):
    p = coupang_rail_for(page_path)
    return """
  <div class="rail__coupang" data-coupang-slot="rail">
    <span class="rail__label">추천 상품</span>
    <div class="rail__media" data-coupang-media>{media}</div>
    <b class="rail__name" data-coupang-name>{name}</b>
    <span class="rail__price" data-coupang-price{price_hidden}>{price}</span>
    <p class="rail__disc">{disc}</p>
  </div>
""".format(media=coupang_media(p), name=esc_attr(p["name"]),
           price=won(p.get("price")), price_hidden="" if p.get("price") else " hidden",
           disc=COUPANG_DISCLOSURE)


def coupang_inline(page_path):
    """본문 안에 들어가는 추천 상품 박스 — 모바일 포함 모든 화면에서 보인다."""
    p = coupang_for(page_path)
    if not p.get("img"):
        # 기존 배너(coupa.ng) 상품 — 마크업을 그대로 두어 본문 날짜 해시가 흔들리지 않게 한다.
        return """
<aside class="reco" aria-label="추천 상품" data-coupang-slot="inline">
  <div class="reco__frame">
    <iframe src="{iframe}" width="120" height="240" frameborder="0" scrolling="no"
            referrerpolicy="unsafe-url" browsingtopics title="{name}"></iframe>
  </div>
  <div class="reco__body">
    <span class="reco__label">추천 상품</span>
    <b data-coupang-name>{name}</b>
    <p data-coupang-why>{why}</p>
    <a class="btn btn--ghost btn--sm" data-coupang-link href="{link}" target="_blank" rel="nofollow sponsored noopener">
      쿠팡에서 보기</a>
    <p class="reco__disc">{disc}</p>
  </div>
</aside>
""".format(iframe=p["iframe"], name=esc_attr(p["name"]), why=esc_attr(p["why"]),
           link=p["link"], disc=COUPANG_DISCLOSURE)
    # API 조회 상품 — 이미지·가격을 함께 보여주는 카드형
    return """
<aside class="reco reco--card" aria-label="추천 상품" data-coupang-slot="inline">
  <div class="reco__frame" data-coupang-media>{media}</div>
  <div class="reco__body">
    <span class="reco__label">추천 상품</span>
    <b data-coupang-name>{name}</b>
    <span class="reco__price" data-coupang-price>{price}</span>
    <p data-coupang-why>{why}</p>
    <a class="btn btn--ghost btn--sm" data-coupang-link href="{link}" target="_blank" rel="nofollow sponsored noopener">
      쿠팡에서 보기</a>
    <p class="reco__disc">{disc}</p>
  </div>
</aside>
""".format(media=coupang_media(p), name=esc_attr(p["name"]), why=esc_attr(p["why"]),
           link=p["link"], disc=COUPANG_DISCLOSURE, price=won(p.get("price")))


# ---------------------------------------------------------------- 상품 카드 그리드
def product_cards(keys, title, lead=""):
    """지정한 상품들을 이미지·가격·파트너스 링크가 달린 카드 그리드로 렌더한다."""
    cards = []
    for k in keys:
        p = COUPANG_PRODUCTS[k]
        badge = '<span class="pcard__badge">로켓배송</span>' if p.get("rocket") else ""
        price = '<span class="pcard__price">%s</span>' % won(p.get("price")) if p.get("price") else ""
        cards.append(
            '<a class="pcard" href="%s" target="_blank" rel="nofollow sponsored noopener">'
            '<span class="pcard__img"><img src="%s" alt="%s" loading="lazy" width="240" height="240"></span>'
            '<span class="pcard__body">%s<b class="pcard__name">%s</b>%s'
            '<span class="pcard__why">%s</span>'
            '<span class="pcard__cta">쿠팡에서 보기%s</span></span></a>'
            % (p["link"], p["img"], esc_attr(p["name"]), badge,
               esc_attr(p["name"]), price, p["why"], I["arrow"]))
    return """
<section class="section" id="products">
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow">%s 준비물</span>
      <h2>%s</h2>
      %s
    </div>
    <div class="pgrid">%s</div>
    <p class="pdisc">%s</p>
  </div>
</section>
""" % (I["bag"], title, ("<p>%s</p>" % lead) if lead else "", "".join(cards), COUPANG_DISCLOSURE)


# 카테고리 허브에 붙일 상품 묶음 (2026-11-30 승인분 9종 중 8종 — 허브 상단은 이 그리드로 전부 노출)
PRODUCT_HUBS = [
    ("guide/birth/index.html", ["pad", "gauze", "swaddle", "bottle"], "출산 가방에 챙기는 준비물",
     "출산 직전에 미리 사두면 좋은 네 가지입니다. 모두 로켓배송 상품이고, 가격은 조회 시점 기준입니다."),
    ("guide/postpartum/index.html", ["sitz", "donut", "wrist", "nippad"], "산후 회복에 쓰는 용품",
     "회음부 관리와 수유 첫 주에 바로 쓰게 되는 네 가지입니다. 모두 로켓배송 상품이고, 가격은 조회 시점 기준입니다."),
]


def apply_product_hubs(pages):
    """허브 페이지 본문 끝에 상품 카드 그리드를 붙인다."""
    for path, keys, title, lead in PRODUCT_HUBS:
        if path in pages and "</main>" in pages[path]:
            pages[path] = pages[path].replace(
                "</main>", product_cards(keys, title, lead) + "</main>", 1)



def esc_attr(s):
    return s.replace('"', "&quot;")

DISCLAIMER = """
<div class="disclaimer">
  <b>의학 정보 안내</b> — 이 페이지의 내용은 일반적인 건강 정보를 제공할 목적으로 작성되었으며,
  의사의 진단이나 치료를 대신할 수 없습니다. 증상이 걱정되거나 개인적인 상황에 대한 판단이 필요하다면
  반드시 산부인과 전문의와 상담해 주세요. 응급 증상(심한 출혈, 극심한 복통, 실신 등)이 있다면 즉시 의료기관을 방문하세요.
</div>
"""

# ---------------------------------------------------------------- SEO 설정
# 각 검색엔진 웹마스터도구에서 발급받은 소유확인 코드를 넣으면 메타태그가 자동 삽입된다.
# 값이 빈 문자열이면 해당 태그는 출력되지 않는다.
VERIFY = {
    # Google Search Console — "URL 접두어" 속성의 HTML 태그 방식 content 값
    "google":   "prwsKG6JlRxVMzUakGjBY0Nqhqv1Lqbi3nJBZ9NPS8o",
    # 네이버 서치어드바이저 — 웹마스터 도구 HTML 태그 방식 content 값
    "naver":    "c263c4e3eac81eacf5513faee88091648d122793",
    "bing":     "",   # Bing Webmaster        <meta name="msvalidate.01">
}

# ---------------------------------------------------------------- 구글 애드센스
# 게시자 ID. 값이 있으면 전 페이지 <head>에 소유확인 메타 + 광고 라이브러리가 삽입되고
# 루트에 ads.txt 가 자동 생성된다. 값을 ""로 비우면 전부 출력되지 않는다.
# 실제 광고 노출(자동광고)은 애드센스 대시보드에서 켠다. 이 코드만으로는 광고가 뜨지 않는다.
ADSENSE_CLIENT = "ca-pub-9118774019383180"

# ads.txt 항목 — "도메인, 게시자ID, 관계, 인증기관ID"
# 서브도메인 사이트라도 구글은 루트 도메인(ephseed.com)의 ads.txt 도 함께 확인하므로
# 루트를 쓰는 사이트가 있다면 그쪽에도 같은 줄을 넣어야 한다.
ADS_TXT = [
    "google.com, pub-9118774019383180, DIRECT, f08c47fec0942fa0",
]

ADSENSE_TAG = ("""
<!-- Google AdSense -->
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=%s"
     crossorigin="anonymous"></script>""" % ADSENSE_CLIENT) if ADSENSE_CLIENT else ""

ORG = {
    "name": "에브라임 시드",
    "alt": "Ephraim Seed",
    "email": "namho8816@naver.com",
    "phone": "+82-10-5944-0714",
    "street": "아카데미로 446",
    "locality": "연수구",
    "region": "인천광역시",
    "country": "KR",
}

# 구조화 데이터 수집 버퍼 — 본문을 만들 때 채워지고 layout()에서 비워진다
_FAQ_BUF = []
_CRUMB_BUF = []


def og_image_for(page_path):
    """페이지 경로 → OG 이미지. 카테고리 전용 이미지가 있으면 그것을, 없으면 기본 이미지."""
    top = page_path.split("/")[0]
    cand = "assets/og/%s.png" % top
    if top and os.path.exists(os.path.join(ROOT, cand)):
        return SITE_URL + "/" + cand
    return SITE_URL + "/assets/og/default.png"


def _schema_graph(page_path, title, desc, article, crumbs, faqs):
    canonical = SITE_URL + url_of(page_path)
    org_id, site_id = SITE_URL + "/#organization", SITE_URL + "/#website"

    org = {
        "@type": "Organization",
        "@id": org_id,
        "name": ORG["name"],
        "alternateName": ORG["alt"],
        "url": SITE_URL + "/",
        "email": ORG["email"],
        "telephone": ORG["phone"],
        "address": {
            "@type": "PostalAddress",
            "streetAddress": ORG["street"],
            "addressLocality": ORG["locality"],
            "addressRegion": ORG["region"],
            "addressCountry": ORG["country"],
        },
    }
    website = {
        "@type": "WebSite",
        "@id": site_id,
        "url": SITE_URL + "/",
        "name": "Expectant",
        "description": "임신 확인부터 주차별 증상, 출산 준비까지 안내하는 임신·출산 정보 가이드",
        "inLanguage": "ko-KR",
        "publisher": {"@id": org_id},
        "potentialAction": {
            "@type": "SearchAction",
            "target": {"@type": "EntryPoint", "urlTemplate": SITE_URL + "/?s={search_term_string}"},
            "query-input": "required name=search_term_string",
        },
    }
    graph = [org, website]

    page = {
        "@type": "Article" if article else "WebPage",
        "@id": canonical + "#page",
        "url": canonical,
        "name": title,
        "description": desc,
        "inLanguage": "ko-KR",
        "isPartOf": {"@id": site_id},
        "primaryImageOfPage": og_image_for(page_path),
    }
    if article:
        page.update({
            "headline": title.split(" | ")[0],
            "image": og_image_for(page_path),
            "datePublished": TODAY,
            "dateModified": TODAY,
            "author": {"@id": org_id},
            "publisher": {"@id": org_id},
        })
    graph.append(page)

    if crumbs:
        items = [{"@type": "ListItem", "position": 1, "name": "홈", "item": SITE_URL + "/"}]
        for i, (label, p) in enumerate(crumbs, start=2):
            it = {"@type": "ListItem", "position": i, "name": label}
            if p:
                it["item"] = SITE_URL + url_of(p)
            items.append(it)
        graph.append({"@type": "BreadcrumbList", "@id": canonical + "#breadcrumb", "itemListElement": items})

    if faqs:
        graph.append({
            "@type": "FAQPage",
            "@id": canonical + "#faq",
            "mainEntity": [
                {"@type": "Question", "name": strip_tags(q),
                 "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
                for q, a in faqs
            ],
        })

    return {"@context": "https://schema.org", "@graph": graph}


def strip_tags(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s)).strip()


# /assets/* 는 Cloudflare Pages 에서 1년 immutable 캐시(\_headers)다.
# 파일 주소에 내용 해시를 붙여야 CSS·JS 를 바꿔도 기존 방문자에게 새 파일이 전달된다.
def asset_url(path):
    try:
        with open(os.path.join(ROOT, path), "rb") as f:
            v = hashlib.md5(f.read()).hexdigest()[:8]
    except OSError:
        v = TODAY.replace("-", "")
    return "/%s?v=%s" % (path, v)


# ---------------------------------------------------------------- layout
def layout(page_path, title, desc, body, keywords="", article=False, og_type="website"):
    r = rel(page_path)
    canonical = SITE_URL + url_of(page_path)

    faqs = list(_FAQ_BUF); _FAQ_BUF.clear()
    crumbs = list(_CRUMB_BUF[-1]) if _CRUMB_BUF else []
    _CRUMB_BUF.clear()
    schema = _schema_graph(page_path, title, desc, article, crumbs, faqs)

    verify_tags = "".join(
        '\n<meta name="%s" content="%s">' % (n, v) for n, v in (
            ("google-site-verification", VERIFY["google"]),
            ("naver-site-verification", VERIFY["naver"]),
            ("msvalidate.01", VERIFY["bing"]),
            ("google-adsense-account", ADSENSE_CLIENT),
        ) if v
    )
    og_img = og_image_for(page_path)
    og_extra = (
        '<meta property="og:image" content="{img}">\n'
        '<meta property="og:image:width" content="1200">\n'
        '<meta property="og:image:height" content="630">\n'
        '<meta property="og:image:alt" content="{alt}">\n'
        '<meta name="twitter:image" content="{img}">'
    ).format(img=og_img, alt=title.split(" | ")[0].replace('"', "&quot;"))
    if article:
        og_extra += ('\n<meta property="article:published_time" content="%sT00:00:00+09:00">'
                     '\n<meta property="article:modified_time" content="%sT00:00:00+09:00">' % (TODAY, TODAY))

    return """<!DOCTYPE html>
<html lang="ko" data-base="">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
{kw}
<link rel="canonical" href="{canonical}">{verify}
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Expectant">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="ko_KR">
{og_extra}
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#FFFCFA">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<!-- 파비콘. data: URI 는 브라우저에만 보이고 구글 검색결과에는 뜨지 않는다.
     구글 파비콘 크롤러는 크롤 가능한 URL 을 요구한다. (2026-09-12) -->
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon-48.png" type="image/png" sizes="48x48">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://cdn.jsdelivr.net">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gowun+Batang:wght@400;700&display=swap">
<link rel="stylesheet" href="{css}">
<script type="application/ld+json">{schema}</script>
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-VVCGWT08P0"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-VVCGWT08P0');
</script>{adsense}
</head>
<body>
<a class="sr-only" href="#main">본문 바로가기</a>
{progress}
<header class="header">
  <div class="wrap header__inner">
    <a class="logo" href="{home}">
      <span class="logo__mark">{mark}</span>
      <span class="logo__text">expect<em>ant</em></span>
    </a>
    <nav class="nav" aria-label="주 메뉴">{nav}</nav>
    <div class="header__actions">
      <button class="icon-btn" data-search-open aria-label="검색 열기">{search}</button>
      <button class="icon-btn burger" data-drawer-open aria-label="메뉴 열기">{menu}</button>
    </div>
  </div>
</header>

<div class="drawer" role="dialog" aria-modal="true" aria-label="모바일 메뉴">
  <div class="drawer__scrim"></div>
  <div class="drawer__panel">
    <div class="drawer__head">
      <a class="logo" href="{home}"><span class="logo__mark">{mark}</span><span class="logo__text">expect<em>ant</em></span></a>
      <button class="icon-btn" data-drawer-close aria-label="메뉴 닫기">{close}</button>
    </div>
    {drawer}
  </div>
</div>

<div class="search" role="dialog" aria-modal="true" aria-label="사이트 검색">
  <div class="search__scrim"></div>
  <div class="search__box">
    <div class="search__field">
      {search}
      <input type="search" placeholder="임테기, 초기 증상, 예정일…" aria-label="검색어" autocomplete="off">
      <span class="search__kbd">ESC</span>
    </div>
    <div class="search__results"></div>
  </div>
</div>

{ad_top}
{ad_side}

<main id="main">
{body}
</main>

{footer}
<script src="{search_index}" defer></script>
<script src="{site_js}" defer></script>
{coupang_pool}
{ad_script}
</body>
</html>
""".format(
        ad_top=AD_TOP, ad_side=AD_SIDE_TOP + coupang_rail(page_path) + AD_SIDE_BOTTOM,
        ad_script=AD_SCRIPT, coupang_pool=coupang_pool_json(page_path),
        css=asset_url("assets/css/style.css"),
        search_index="/assets/js/search-index.js?v=@IDX@",
        site_js=asset_url("assets/js/site.js"),
        r=r, title=title, desc=desc, verify=verify_tags, og_extra=og_extra,
        adsense=ADSENSE_TAG,
        kw=('<meta name="keywords" content="%s">' % keywords) if keywords else "",
        canonical=canonical, og_type=og_type,
        schema=json.dumps(schema, ensure_ascii=False),
        progress='<div class="progress" aria-hidden="true"></div>' if article else "",
        home="/", mark=I["heart"], nav=nav_html(page_path),
        search=I["search"], menu=I["menu"], close=I["close"],
        drawer=drawer_html(page_path), body=body, footer=footer_html(page_path),
    )

# ---------------------------------------------------------------- components
def breadcrumb(page_path, trail):
    """trail: list of (label, path|None)"""
    _CRUMB_BUF.append(list(trail))
    parts = ['<a href="%s">홈</a>' % link("index.html", page_path)]
    for label, p in trail:
        parts.append(I["caret"])
        parts.append('<a href="%s">%s</a>' % (link(p, page_path), label) if p else "<span>%s</span>" % label)
    return '<nav class="breadcrumb" aria-label="현재 위치">%s</nav>' % "".join(parts)

def callout(kind, title, text):
    icon = {"tip": I["bulb"], "warn": I["warn"], "info": I["info"], "alert": I["heart"]}[kind]
    return ('<div class="callout callout--%s"><span class="callout__icon">%s</span>'
            '<div><b>%s</b><p>%s</p></div></div>' % (kind, icon, title, text))

def keypoints(items):
    lis = "".join("<li>%s</li>" % x for x in items)
    return ('<div class="keypoints"><b>%s 핵심 요약</b><ul>%s</ul></div>'
            % (I["spark"], lis))

def faq(items):
    _FAQ_BUF.extend(items)
    out = []
    for q, a in items:
        out.append(
            '<div class="faq__item"><button class="faq__q" aria-expanded="false">'
            '<span>%s</span>%s</button><div class="faq__a"><div><p>%s</p></div></div></div>'
            % (q, I["plus"], a)
        )
    return '<div class="faq">%s</div>' % "".join(out)

def table(headers, rows):
    th = "".join("<th>%s</th>" % h for h in headers)
    tr = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows)
    return ('<div class="table-wrap"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'
            % (th, tr))

def steps(items):
    out = "".join('<div class="step"><div><b>%s</b><p>%s</p></div></div>' % (t, d) for t, d in items)
    return '<div class="steps">%s</div>' % out

def related(page_path, items):
    out = "".join('<a class="related__item" href="%s"><b>%s</b><span>%s</span></a>'
                  % (link(p, page_path), t, d) for t, d, p in items)
    return ('<div class="related"><h3>이어서 읽어보세요</h3><div class="related__grid">%s</div></div>' % out)

def pager(page_path, prev, nxt):
    out = []
    if prev:
        out.append('<a href="%s"><span>이전 글</span><b>%s</b></a>' % (link(prev[1], page_path), prev[0]))
    else:
        out.append("<span></span>")
    if nxt:
        out.append('<a class="next" href="%s"><span>다음 글</span><b>%s</b></a>' % (link(nxt[1], page_path), nxt[0]))
    return '<div class="pager">%s</div>' % "".join(out)

def article_page(path, title, h1, desc, keywords, trail, body, rel_items, prev=None, nxt=None, reading="6"):
    inner = """
<div class="wrap article-layout">
  <article>
    {crumb}
    <header class="article__head">
      <span class="eyebrow">{cat}</span>
      <h1>{h1}</h1>
      <p class="article__desc">{desc}</p>
      <div class="article__meta">
        <span>{ic}약 {reading}분 읽기</span>
        <span>{icc}{today} 업데이트</span>
      </div>
    </header>
    <div class="prose">
      {body}
    </div>
    {reco}
    {disc}
    {rel}
    {pg}
  </article>
  <aside class="toc">
    <div class="toc__title">목차</div>
    <nav class="toc__list"></nav>
    <div class="toc__cta">
      <b>계산기로 확인하기</b>
      <p>예정일·임신 주수·검사 시기를 바로 계산해 보세요.</p>
      <a class="btn btn--primary btn--sm" href="{tools}">계산기 열기</a>
    </div>
  </aside>
</div>
""".format(
        crumb=breadcrumb(path, trail),
        cat=CATEGORY_LABEL.get(path.split("/")[0], "가이드"),
        h1=h1, desc=desc, ic=I["clock"], icc=I["calendar"], reading=reading, today=TODAY,
        body=body, reco=coupang_inline(path), disc=DISCLAIMER,
        rel=related(path, rel_items), pg=pager(path, prev, nxt),
        tools=link("tools/index.html", path),
    )
    html = layout(path, title, desc, inner, keywords, article=True, og_type="article")
    add(path, html, entry(path, h1, desc[:60], CATEGORY_LABEL.get(path.split("/")[0], "가이드"), keywords))
    return html

# ---------------------------------------------------------------- write
PAGES = {}          # path -> html
INDEX_ENTRIES = []  # for search

def add(path, html, idx=None):
    PAGES[path] = html
    if idx:
        INDEX_ENTRIES.append(idx)

def entry(path, title, desc, cat, kw=""):
    return {"u": url_of(path), "t": title, "d": desc, "c": cat, "k": kw}

if __name__ == "__main__":
    import content_pages
    content_pages.build(globals())

    # 카테고리 허브(출산 준비·산후 회복)에 상품 카드 그리드를 붙인다.
    # 날짜 해시 계산 전에 넣어야 본문 변경이 제대로 반영된다.
    apply_product_hubs(PAGES)

    # search index
    js = "window.SITE_INDEX = %s;" % json.dumps(INDEX_ENTRIES, ensure_ascii=False)
    idx_path = os.path.join(ROOT, "assets/js/search-index.js")
    with open(idx_path, "w", encoding="utf-8") as f:
        f.write(js)
    # 색인 파일은 페이지를 다 그린 뒤에 써지므로, 해시를 이 시점에 계산해 토큰을 바꿔 넣는다.
    idx_v = hashlib.md5(js.encode("utf-8")).hexdigest()[:8]
    for _p, _h in list(PAGES.items()):
        if "@IDX@" in _h:
            PAGES[_p] = _h.replace("@IDX@", idx_v)

    # ---------------------------------------------------------------- 날짜 확정
    # 문제: TODAY 를 그대로 쓰면 sitemap lastmod / datePublished / dateModified 가
    #       매 빌드마다 "오늘"로 바뀌어, 내용이 그대로인 67개 페이지가 매일
    #       "오늘 발행·수정됨"으로 신고된다. 구글에는 대량 재생성 신호로 읽힌다.
    # 해결: 페이지 내용 해시를 _pagedates.json 에 기록해 두고,
    #       내용이 바뀐 페이지만 modified 를 갱신한다. published 는 최초 1회 고정.
    import hashlib, subprocess

    DATES_PATH = os.path.join(ROOT, "_pagedates.json")
    try:
        with open(DATES_PATH, encoding="utf-8") as f:
            PAGE_DATES = json.load(f)
    except Exception:
        PAGE_DATES = {}

    QUEUE_DATE = {}
    try:
        with open(os.path.join(ROOT, "_content-queue.json"), encoding="utf-8") as f:
            for it in json.load(f).get("items", []):
                if it.get("published_at") and it.get("category") and it.get("slug"):
                    QUEUE_DATE["guide/%s/%s.html" % (it["category"], it["slug"])] = it["published_at"]
    except Exception:
        pass

    def _git_date(path, first):
        # 최초 등록(--diff-filter=A) 또는 최종 수정 커밋 날짜. 실패하면 None.
        args = ["git", "log", "-1", "--format=%as"]
        if first:
            args = ["git", "log", "--diff-filter=A", "--format=%as"]
        try:
            out = subprocess.run(args + ["--", path], cwd=ROOT,
                                 capture_output=True, text=True, timeout=20).stdout.strip()
        except Exception:
            return None
        out = out.splitlines()
        return out[-1].strip() if first and out else (out[0].strip() if out else None)

    def _content_sig(html):
        # 본문(<main>)만 해시한다. 헤더·푸터·광고처럼 전 페이지 공통 부분이 바뀌었을 때
        # 67개 페이지가 한꺼번에 "오늘 수정됨"으로 신고되는 것을 막기 위함.
        core = html
        if "<main" in html and "</main>" in html:
            core = html.split("<main", 1)[1].split("</main>", 1)[0]
        return hashlib.sha256(core.replace(TODAY, "@@D@@").encode("utf-8")).hexdigest()

    for p, html in PAGES.items():
        sig = _content_sig(html)
        rec = PAGE_DATES.get(p)
        if rec is None:
            # 최초 시딩: modified 를 git 최종커밋일로 잡으면 안 된다.
            # 빌드가 매번 전 페이지를 다시 써서 커밋일이 전부 오늘이 되기 때문이다.
            # 확인 가능한 사실은 "언제 처음 올라갔는가" 뿐이므로 published 를 그대로 쓴다.
            # 이후 실제 내용이 바뀐 페이지만 hash 비교로 modified 가 갱신된다.
            pub = QUEUE_DATE.get(p) or _git_date(p, True) or TODAY
            PAGE_DATES[p] = {"published": pub, "modified": pub, "hash": sig, "v": 2}
        elif rec.get("v") != 2:
            # 해시 방식 전환(전체 HTML → <main> 본문) 1회 마이그레이션: 날짜는 건드리지 않는다
            rec["hash"] = sig
            rec["v"] = 2
        elif rec.get("hash") != sig:
            rec["hash"] = sig
            rec["modified"] = TODAY
            rec.setdefault("published", TODAY)

    for p in [k for k in PAGE_DATES if k not in PAGES]:
        del PAGE_DATES[p]

    with open(DATES_PATH, "w", encoding="utf-8") as f:
        json.dump(PAGE_DATES, f, ensure_ascii=False, indent=1, sort_keys=True)

    # 렌더된 HTML 안의 TODAY 자리를 실제 날짜로 교체
    for p in list(PAGES):
        d = PAGE_DATES[p]
        h = PAGES[p]
        h = h.replace('"datePublished": "%s"' % TODAY, '"datePublished": "%s"' % d["published"])
        h = h.replace('"dateModified": "%s"' % TODAY, '"dateModified": "%s"' % d["modified"])
        h = h.replace('article:published_time" content="%sT00:00:00+09:00"' % TODAY,
                      'article:published_time" content="%sT00:00:00+09:00"' % d["published"])
        h = h.replace('article:modified_time" content="%sT00:00:00+09:00"' % TODAY,
                      'article:modified_time" content="%sT00:00:00+09:00"' % d["modified"])
        h = h.replace("\ucd5c\uc885 \uc5c5\ub370\uc774\ud2b8 %s" % TODAY,
                      "\ucd5c\uc885 \uc5c5\ub370\uc774\ud2b8 %s" % d["modified"])
        # \uae00 \uba38\ub9ac\uc758 "YYYY-MM-DD \uc5c5\ub370\uc774\ud2b8" \ud45c\uc2dc\ub3c4 \uc2e4\uc81c \ubcf8\ubb38 \uc218\uc815\uc77c\ub85c \ub9de\ucd98\ub2e4.
        # (\uc774\uc804\uc5d4 \uc774 \uc790\ub9ac\ub9cc \ube60\uc838 \uc788\uc5b4\uc11c, \ubcf8\ubb38\uc774 \uadf8\ub300\ub85c\uc5ec\ub3c4 \ub9e4\uc77c \ube4c\ub4dc \ub0a0\uc9dc\ub85c \ubc14\ub00c\uc5c8\uace0
        #  dateModified(JSON-LD)\uc640\ub3c4 \uc5b4\uae0b\ub0ac\ub2e4.)
        h = h.replace("</svg>%s \uc5c5\ub370\uc774\ud2b8</span>" % TODAY,
                      "</svg>%s \uc5c5\ub370\uc774\ud2b8</span>" % d["modified"])
        PAGES[p] = h

    # sitemap + robots
    urls = "".join(
        "<url><loc>%s%s</loc><lastmod>%s</lastmod><changefreq>weekly</changefreq>"
        "<priority>%s</priority></url>"
        % (SITE_URL, url_of(p), PAGE_DATES[p]["modified"],
           "1.0" if p == "index.html" else "0.8")
        for p in sorted(PAGES) if p != "404.html"
    )
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">%s</urlset>' % urls)
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(
            "User-agent: *\n"
            "Allow: /\n\n"
            "# 네이버\n"
            "User-agent: Yeti\n"
            "Allow: /\n\n"
            "# 다음(카카오)\n"
            "User-agent: Daum\n"
            "Allow: /\n\n"
            "User-agent: Daumoa\n"
            "Allow: /\n\n"
            "# 구글\n"
            "User-agent: Googlebot\n"
            "Allow: /\n\n"
            "User-agent: Googlebot-Image\n"
            "Allow: /\n\n"
            "# 빙\n"
            "User-agent: Bingbot\n"
            "Allow: /\n\n"
            "Sitemap: %s/sitemap.xml\n" % SITE_URL
        )

    # ads.txt — 애드센스 인벤토리 정품 인증 (없으면 수익이 크게 깎인다)
    ads_path = os.path.join(ROOT, "ads.txt")
    if ADS_TXT:
        with open(ads_path, "w", encoding="utf-8") as f:
            f.write("\n".join(ADS_TXT) + "\n")
    elif os.path.exists(ads_path):
        os.remove(ads_path)

    for path, html in PAGES.items():
        full = os.path.join(ROOT, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(html)
    print("✓ %d pages, %d index entries" % (len(PAGES), len(INDEX_ENTRIES)))
