# -*- coding: utf-8 -*-
"""
Renders 7 Before-vs-After Policy & Rate Radar Fountain-Pen + Pastel Watercolor Illustrations
via Playwright Chromium SVG (`feTurbulence` + `feDisplacementMap` organic nib wobble on `#FFFFFF`)
for Unified Topic (`2026-12-03`, Format: Year-End Before-vs-After Intuitive Split Comparison):
  〈12월 31일 지나면 못 바꿉니다 — 예전 기준인 줄 알고 가만히 뒀다가 연 283만 원 놓치는 바뀐 사업자 제도 3가지〉
  - Long06 (16:9 Dual-Zone 1408x768): S01..S04
  - EP09 (9:16 Shorts Square 1024x1024): S1..S3
  - Strictly ZERO promotional spam words ('무료', '이벤트', '할인', '특가' = 0)!
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

STUDIO_DIR = Path(__file__).resolve().parent
ASSETS_DIR = STUDIO_DIR / "assets"
ART_DIR = Path(r"C:\Users\new-s\.gemini\antigravity\brain\b2b2a393-7c08-4108-b056-d470e6bacf61")

BASE_CSS = """
@import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css');
* { box-sizing: border-box; margin: 0; padding: 0; }
body { background: #ffffff; font-family: 'Pretendard', 'Malgun Gothic', sans-serif; overflow: hidden; }
svg { display: block; width: 100%; height: 100%; }
.ink { stroke: #18223c; stroke-width: 4.2; stroke-linecap: round; stroke-linejoin: round; }
.ink-thin { stroke: #18223c; stroke-width: 2.8; stroke-linecap: round; stroke-linejoin: round; }
.red-pen { stroke: #e11d48; stroke-width: 5.2; stroke-linecap: round; stroke-linejoin: round; fill: none; }
.grn-pen { stroke: #059669; stroke-width: 5.2; stroke-linecap: round; stroke-linejoin: round; fill: none; }
.wc-blue { fill: #dbeafe; }
.wc-cobalt { fill: #93c5fd; }
.wc-mint { fill: #d1fae5; }
.wc-emerald { fill: #6ee7b7; }
.wc-coral { fill: #ffe4e6; }
.wc-rose { fill: #fda4af; }
.wc-amber { fill: #fef3c7; }
.wc-gold { fill: #fde68a; }
.wc-slate { fill: #f1f5f9; }
.lbl { font-family: 'Pretendard', 'Malgun Gothic', sans-serif; font-weight: 900; fill: #18223c; }
.lbl-sub { font-family: 'Pretendard', 'Malgun Gothic', sans-serif; font-weight: 800; fill: #334155; }
.lbl-blue { font-family: 'Pretendard', 'Malgun Gothic', sans-serif; font-weight: 900; fill: #1d4ed8; }
.lbl-red { font-family: 'Pretendard', 'Malgun Gothic', sans-serif; font-weight: 900; fill: #be123c; }
.lbl-grn { font-family: 'Pretendard', 'Malgun Gothic', sans-serif; font-weight: 900; fill: #047857; }
"""

SVG_DEFS = """
<defs>
  <filter id="sketch" x="-5%" y="-5%" width="110%" height="110%">
    <feTurbulence type="fractalNoise" baseFrequency="0.032" numOctaves="2" seed="42" result="noise"/>
    <feDisplacementMap in="SourceGraphic" in2="noise" scale="2.0" xChannelSelector="R" yChannelSelector="G"/>
  </filter>
</defs>
"""


def wrap_svg(w: int, h: int, inner: str) -> str:
    return f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><style>{BASE_CSS}</style></head>
    <body style="width:{w}px;height:{h}px">
      <svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">
        {SVG_DEFS}
        <rect width="{w}" height="{h}" fill="#ffffff"/>
        <g filter="url(#sketch)">{inner}</g>
      </svg>
    </body></html>"""


# ---------------------------------------------------------------------------
# 4 Dual-Zone 16:9 Before-vs-After Illustrations (1408 x 768 — Split at x=704)
# ---------------------------------------------------------------------------
LONG06_SVGS = {
    "long06_s01_umbrella_before_after.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 과거 기준 (예전 한도인 줄 알고 자동이체 방치) -->
        <ellipse cx="345" cy="658" rx="255" ry="22" class="wc-slate"/>
        <rect x="78" y="88" width="534" height="82" rx="18" class="wc-slate ink"/>
        <text x="345" y="139" text-anchor="middle" font-size="25" class="lbl-sub">과거 기준 · 예전 자동이체 금액 그대로 방치</text>

        <rect x="94" y="198" width="502" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="94" y="198" width="502" height="54" rx="18" class="wc-amber ink-thin"/>
        <text x="345" y="233" text-anchor="middle" font-size="21.5" class="lbl">노란우산 종전 소득공제 한도표</text>

        <text x="120" y="292" font-size="19.5" class="lbl-sub">• 소득 4,000만 이하</text>
        <text x="570" y="292" text-anchor="end" font-size="21" class="lbl">연 500만 원</text>

        <text x="120" y="340" font-size="19.5" class="lbl-red">• 소득 4,000 ~ 6,000만</text>
        <text x="570" y="340" text-anchor="end" font-size="21.5" class="lbl-red">연 300만 원</text>
        <line x1="444" y1="333" x2="572" y2="333" class="red-pen"/>

        <text x="120" y="388" font-size="19.5" class="lbl-sub">• 법인 대표 총급여 기준</text>
        <text x="570" y="388" text-anchor="end" font-size="20.5" class="lbl">7,000만 이하</text>

        <line x1="120" y1="418" x2="570" y2="418" class="ink-thin"/>
        <text x="120" y="458" font-size="20.5" class="lbl-sub">순익 5,500만 (세율 26.4%)</text>
        <text x="570" y="458" text-anchor="end" font-size="24" class="lbl">절세 79.2만 원</text>

        <rect x="118" y="490" width="454" height="102" rx="16" class="wc-coral ink-thin"/>
        <text x="345" y="530" text-anchor="middle" font-size="19.5" class="lbl">“매달 25만 원씩 자동이체 해놨으니 끝났겠지?”</text>
        <text x="345" y="570" text-anchor="middle" font-size="22.5" class="lbl-red">12월 31일 넘기면 추가 공제 기회 소멸!</text>

        <!-- RIGHT ZONE: 현재 개편 기준 (한도 500만·600만 상향!) -->
        <ellipse cx="1065" cy="658" rx="255" ry="22" class="wc-mint"/>
        <rect x="782" y="88" width="566" height="82" rx="18" class="wc-mint ink"/>
        <text x="1065" y="139" text-anchor="middle" font-size="24.5" class="lbl-grn">현재 개편 기준 · 공제한도 최대 +200만 상향!</text>

        <rect x="808" y="198" width="514" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="808" y="198" width="514" height="54" rx="18" class="wc-mint ink-thin"/>
        <text x="1065" y="233" text-anchor="middle" font-size="21.5" class="lbl-grn">12월 연말 추가납입 시 바뀐 공제 한도</text>

        <text x="834" y="292" font-size="19.5" class="lbl-sub">• 소득 4,000만 이하</text>
        <text x="1296" y="292" text-anchor="end" font-size="21" class="lbl-grn">연 600만 (+100만↑)</text>

        <text x="834" y="340" font-size="19.5" class="lbl-blue">• 소득 4,000 ~ 6,000만</text>
        <text x="1296" y="340" text-anchor="end" font-size="21.5" class="lbl-blue">연 500만 (+200만↑)</text>

        <text x="834" y="388" font-size="19.5" class="lbl-sub">• 법인 대표 총급여 완화</text>
        <text x="1296" y="388" text-anchor="end" font-size="20.5" class="lbl-grn">8,000만 이하 확대</text>

        <line x1="834" y1="418" x2="1296" y2="418" class="ink-thin"/>
        <text x="834" y="458" font-size="20.5" class="lbl">순익 5,500만 (500만 납입)</text>
        <text x="1296" y="458" text-anchor="end" font-size="25" class="lbl-grn">절세 132만 원!</text>

        <rect x="834" y="490" width="462" height="102" rx="16" class="wc-emerald ink-thin"/>
        <text x="1065" y="530" text-anchor="middle" font-size="20" class="lbl">종전(79.2만) 대비 앉은 자리에서</text>
        <text x="1065" y="570" text-anchor="middle" font-size="24" class="lbl-blue">내년 5월 세금 +52만 8,000원 더 절감!</text>
        """,
    ),
    "long06_s02_rate_inversion_defense.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 기준금리 3.25% & 일반 정책자금 4.72% 상승 압박 -->
        <ellipse cx="345" cy="658" rx="255" ry="22" class="wc-coral"/>
        <rect x="78" y="88" width="534" height="82" rx="18" class="wc-coral ink"/>
        <text x="345" y="139" text-anchor="middle" font-size="25" class="lbl-red">현재 금리 현실 · 변동금리 이자 줄줄 새는 중</text>

        <rect x="94" y="198" width="502" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="94" y="198" width="502" height="54" rx="18" class="wc-coral ink-thin"/>
        <text x="345" y="233" text-anchor="middle" font-size="21.5" class="lbl-red">기준금리 2.75% → 3.25% 인상의 파장</text>

        <text x="120" y="292" font-size="19.5" class="lbl-sub">• 한국은행 기준금리 인상</text>
        <text x="570" y="292" text-anchor="end" font-size="21.5" class="lbl-red">연 3.25%</text>

        <text x="120" y="340" font-size="19.5" class="lbl-sub">• 소진공 4분기 일반안정</text>
        <text x="570" y="340" text-anchor="end" font-size="21" class="lbl">연 4.72% (변동)</text>

        <text x="120" y="388" font-size="19.5" class="lbl-red">• 고금리 변동대출 5천만</text>
        <text x="570" y="388" text-anchor="end" font-size="21.5" class="lbl-red">연 8.50% 방치</text>

        <line x1="120" y1="418" x2="570" y2="418" class="ink-thin"/>
        <text x="120" y="458" font-size="21" class="lbl">그대로 둘 때 1년 이자</text>
        <text x="570" y="458" text-anchor="end" font-size="25.5" class="lbl-red">연 425만 원!</text>

        <rect x="118" y="490" width="454" height="102" rx="16" class="wc-amber ink-thin"/>
        <text x="345" y="530" text-anchor="middle" font-size="19.5" class="lbl">“언젠가 금리 내려가겠지” 하고 기다리는 사이</text>
        <text x="345" y="570" text-anchor="middle" font-size="23" class="lbl-red">매달 35만 4천 원씩 순익에서 증발!</text>

        <!-- RIGHT ZONE: 연 4.50% 고정 대환 역전 + 지역신보 전환/15년 특례 -->
        <ellipse cx="1065" cy="658" rx="255" ry="22" class="wc-blue"/>
        <rect x="782" y="88" width="566" height="82" rx="18" class="wc-blue ink"/>
        <text x="1065" y="139" text-anchor="middle" font-size="24.5" class="lbl-blue">금리 역전 해법 · 일반자금(4.72%)보다 싼 4.5% 고정!</text>

        <rect x="808" y="198" width="514" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="808" y="198" width="514" height="54" rx="18" class="wc-blue ink-thin"/>
        <text x="1065" y="233" text-anchor="middle" font-size="21.5" class="lbl-blue">연 7%↑ 대출 보유 시 바뀐 3대 방어막</text>

        <text x="834" y="292" font-size="19.5" class="lbl-grn">① 소상공인 저금리 대환</text>
        <text x="1296" y="292" text-anchor="end" font-size="22" class="lbl-grn">연 4.50% 고정!</text>

        <text x="834" y="340" font-size="19.5" class="lbl-blue">② 정상영업 ‘전환보증’</text>
        <text x="1296" y="340" text-anchor="end" font-size="20.5" class="lbl-blue">중도수수료 0원</text>

        <text x="834" y="388" font-size="19.5" class="lbl-sub">③ 폐업 성실상환 특례</text>
        <text x="1296" y="388" text-anchor="end" font-size="20.5" class="lbl-grn">15년+보증료 0원</text>

        <line x1="834" y1="418" x2="1296" y2="418" class="ink-thin"/>
        <text x="834" y="458" font-size="21" class="lbl">5천만 원 대환 후 연 이자</text>
        <text x="1296" y="458" text-anchor="end" font-size="25.5" class="lbl-grn">연 225만 원!</text>

        <rect x="834" y="490" width="462" height="102" rx="16" class="wc-mint ink-thin"/>
        <text x="1065" y="530" text-anchor="middle" font-size="20" class="lbl">시중 금리가 올라도 10년 동안 4.5% 고정으로 묶어</text>
        <text x="1065" y="570" text-anchor="middle" font-size="24" class="lbl-grn">첫해에만 이자 200만 원 즉시 절감!</text>
        """,
    ),
    "long06_s03_delivery_parcel_300k.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 과거 기준 & 온라인 셀러들의 흔한 착각 -->
        <ellipse cx="345" cy="658" rx="255" ry="22" class="wc-amber"/>
        <rect x="78" y="88" width="534" height="82" rx="18" class="wc-amber ink"/>
        <text x="345" y="139" text-anchor="middle" font-size="25" class="lbl">과거 기준 · “식당 배달비만 주는 거 아니야?”</text>

        <rect x="94" y="198" width="502" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="94" y="198" width="502" height="54" rx="18" class="wc-slate ink-thin"/>
        <text x="345" y="233" text-anchor="middle" font-size="21.5" class="lbl-sub">종전 배달·택배 물류비 부담 구조</text>

        <text x="120" y="295" font-size="19.5" class="lbl-sub">• 음식점 라이더 배달비</text>
        <text x="570" y="295" text-anchor="end" font-size="20.5" class="lbl-red">건당 1,900~3,400원</text>

        <text x="120" y="344" font-size="19.5" class="lbl-sub">• 쇼핑몰 셀러 택배비</text>
        <text x="570" y="344" text-anchor="end" font-size="20.5" class="lbl-red">건당 약 3,000원</text>

        <text x="120" y="393" font-size="19.5" class="lbl-sub">• 정부 직접 현금 보조</text>
        <text x="570" y="393" text-anchor="end" font-size="21.5" class="lbl">종전 0원</text>

        <line x1="120" y1="422" x2="570" y2="422" class="ink-thin"/>
        <text x="120" y="462" font-size="20.5" class="lbl-red">신규 첫 6개월 카드수수료</text>
        <text x="570" y="462" text-anchor="end" font-size="21.5" class="lbl-red">2.1% 선차감</text>

        <rect x="118" y="492" width="454" height="100" rx="16" class="wc-coral ink-thin"/>
        <text x="345" y="532" text-anchor="middle" font-size="19.5" class="lbl">온라인 셀러 절반 이상이 대상인 줄 몰라 미신청!</text>
        <text x="345" y="570" text-anchor="middle" font-size="22" class="lbl-red">정산 통장 바꾸면 카드 환급금까지 유보 위험!</text>

        <!-- RIGHT ZONE: 현재 신규 기준 (배달·택배 30만원 + 카드 0.4% 소급환급) -->
        <ellipse cx="1065" cy="658" rx="255" ry="22" class="wc-mint"/>
        <rect x="782" y="88" width="566" height="82" rx="18" class="wc-mint ink"/>
        <text x="1065" y="139" text-anchor="middle" font-size="24.5" class="lbl-grn">현재 신규 지원 · 식당도 셀러도 현금성 30만 원!</text>

        <rect x="808" y="198" width="514" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="808" y="198" width="514" height="54" rx="18" class="wc-mint ink-thin"/>
        <text x="1065" y="233" text-anchor="middle" font-size="21" class="lbl-grn">연매출 1억 400만 미만 영세 배달·택배 지원</text>

        <text x="834" y="295" font-size="19.5" class="lbl-blue">① 배달앱 이용 음식점</text>
        <text x="1296" y="295" text-anchor="end" font-size="21" class="lbl-blue">무증빙 ‘신속지급’ 30만</text>

        <text x="834" y="344" font-size="19.5" class="lbl-grn">② 일반 택배 쇼핑몰 셀러</text>
        <text x="1296" y="344" text-anchor="end" font-size="21" class="lbl-grn">운송장 ‘확인지급’ 30만</text>

        <text x="834" y="393" font-size="19.5" class="lbl-sub">③ 카드 우대(0.4%) 환급</text>
        <text x="1296" y="393" text-anchor="end" font-size="20.5" class="lbl-blue">첫 반기 차액 계좌환급</text>

        <line x1="834" y1="422" x2="1296" y2="422" class="ink-thin"/>
        <text x="834" y="462" font-size="20.5" class="lbl">순마진 10% 기준 효과</text>
        <text x="1296" y="462" text-anchor="end" font-size="24" class="lbl-grn">매출 300만 원 효과!</text>

        <rect x="834" y="492" width="462" height="100" rx="16" class="wc-emerald ink-thin"/>
        <text x="1065" y="532" text-anchor="middle" font-size="19.5" class="lbl">예산 소진 전 사업자번호로 지원 대상 여부 확인 +</text>
        <text x="1065" y="570" text-anchor="middle" font-size="23" class="lbl-blue">여신금융협회 잠자는 카드 환급금 동시 조회!</text>
        """,
    ),
    "long06_s04_total_radar_check.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 예전 기준대로 방치 vs 바뀐 제도 3종 합산 성적표 -->
        <ellipse cx="345" cy="658" rx="255" ry="22" class="wc-blue"/>
        <rect x="78" y="88" width="534" height="82" rx="18" class="wc-blue ink"/>
        <text x="345" y="139" text-anchor="middle" font-size="25" class="lbl-blue">예전 기준 방치 vs 바뀐 제도 반영 1년 합산</text>

        <rect x="94" y="198" width="502" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="94" y="198" width="502" height="54" rx="18" class="wc-blue ink-thin"/>
        <text x="345" y="233" text-anchor="middle" font-size="21.5" class="lbl-blue">매출 1원 안 늘리고 지키는 순현금 비교</text>

        <text x="122" y="294" font-size="20.5" class="lbl-sub">① 노란우산 상향 한도 추가 절세</text>
        <text x="568" y="294" text-anchor="end" font-size="22" class="lbl-grn">+52.8만 원</text>

        <text x="122" y="344" font-size="20.5" class="lbl-sub">② 8.5% → 4.5% 고정대환 이자절감</text>
        <text x="568" y="344" text-anchor="end" font-size="22" class="lbl-grn">+200.0만 원</text>

        <text x="122" y="394" font-size="20.5" class="lbl-sub">③ 영세 배달·택배비 현금성 보전</text>
        <text x="568" y="394" text-anchor="end" font-size="22" class="lbl-grn">+30.0만 원</text>

        <line x1="120" y1="424" x2="570" y2="424" class="ink-thin"/>
        <text x="122" y="466" font-size="23" class="lbl">3가지 합산 연간 현금 차이</text>
        <text x="568" y="466" text-anchor="end" font-size="27.5" class="lbl-blue">+282.8만 원!</text>

        <rect x="118" y="494" width="454" height="98" rx="16" class="wc-amber ink-thin"/>
        <text x="345" y="533" text-anchor="middle" font-size="19.5" class="lbl">여기에 2027.1.1 최저시급(10,700원)·연금(10%) 대비</text>
        <text x="345" y="571" text-anchor="middle" font-size="22.5" class="lbl-red">12월 근무표 재설계까지 더하면 연 350만 원 방어!</text>

        <!-- RIGHT ZONE: 부자생각 /policy-radar 5초 과거vs현재 체감기 -->
        <ellipse cx="1065" cy="658" rx="255" ry="22" class="wc-mint"/>
        <rect x="782" y="88" width="566" height="82" rx="18" class="wc-mint ink"/>
        <text x="1065" y="139" text-anchor="middle" font-size="24.5" class="lbl-grn">부자생각 ‘정책·금리 변화 레이더’ 5초 대입!</text>

        <rect x="808" y="198" width="514" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="808" y="198" width="514" height="54" rx="18" class="wc-emerald ink-thin"/>
        <text x="1065" y="233" text-anchor="middle" font-size="21.5" class="lbl">boozathink.com/policy-radar</text>

        <rect x="838" y="274" width="454" height="62" rx="14" class="wc-slate ink-thin"/>
        <text x="860" y="313" font-size="20" class="lbl-sub">내 대출 · 알바 인원 · 연매출 슬라이더 조절</text>

        <rect x="838" y="352" width="454" height="62" rx="14" class="wc-blue ink-thin"/>
        <text x="860" y="391" font-size="20" class="lbl-blue">과거 기준 vs 현재 기준 원 단위 자동 대조</text>

        <rect x="838" y="430" width="454" height="62" rx="14" class="wc-mint ink-thin"/>
        <text x="860" y="469" font-size="20" class="lbl-grn">8대 변화별 정밀 시뮬레이터 원클릭 연결</text>

        <rect x="838" y="510" width="454" height="84" rx="18" fill="#1d4ed8" class="ink-thin"/>
        <text x="1065" y="546" text-anchor="middle" font-size="21" font-weight="900" fill="#ffffff">검색창에 ‘부자생각’ 검색 →</text>
        <text x="1065" y="579" text-anchor="middle" font-size="22" font-weight="900" fill="#fde047">12월 마감 전 내 매장 방어액 5초 확인!</text>
        """,
    ),
}

# ---------------------------------------------------------------------------
# 3 Shorts Square Illustrations (1024 x 1024) for EP09
# ---------------------------------------------------------------------------
EP09_SVGS = {
    "ep09_s1_yearend_gap_shock.jpg": (
        1024,
        1024,
        """
        <ellipse cx="512" cy="918" rx="360" ry="28" class="wc-coral"/>
        <rect x="76" y="76" width="872" height="106" rx="24" class="wc-coral ink"/>
        <text x="512" y="142" text-anchor="middle" font-size="36" class="lbl-red">예전 기준인 줄 알고 가만히 두면 -283만 원!</text>

        <!-- Left Past Box -->
        <rect x="76" y="218" width="412" height="500" rx="26" fill="#ffffff" class="ink"/>
        <rect x="76" y="218" width="412" height="72" rx="22" class="wc-slate ink-thin"/>
        <text x="282" y="264" text-anchor="middle" font-size="28" class="lbl-sub">과거 기준 그대로 방치</text>

        <text x="108" y="346" font-size="25" class="lbl-sub">• 노란우산 300만만 납입</text>
        <text x="108" y="388" font-size="24" class="lbl-red">→ 추가 공제 200만 원 놓침</text>

        <text x="108" y="458" font-size="25" class="lbl-sub">• 변동대출 8.5% 그대로</text>
        <text x="108" y="500" font-size="24" class="lbl-red">→ 연 이자 425만 원 지출</text>

        <text x="108" y="570" font-size="25" class="lbl-sub">• 배달·택배 지원 미신청</text>
        <text x="108" y="612" font-size="24" class="lbl-red">→ 보전금 0원</text>

        <line x1="112" y1="665" x2="450" y2="665" class="red-pen"/>

        <!-- Right Present Box -->
        <rect x="536" y="218" width="412" height="500" rx="26" fill="#ffffff" class="ink"/>
        <rect x="536" y="218" width="412" height="72" rx="22" class="wc-mint ink-thin"/>
        <text x="742" y="264" text-anchor="middle" font-size="28" class="lbl-grn">바뀐 기준 챙긴 사장님</text>

        <text x="566" y="346" font-size="25" class="lbl">• 한도 500만·600만 상향!</text>
        <text x="566" y="388" font-size="25" class="lbl-grn">→ 세금 +52.8만 더 환급</text>

        <text x="566" y="458" font-size="25" class="lbl">• 연 4.50% 고정 대환!</text>
        <text x="566" y="500" font-size="25" class="lbl-grn">→ 이자 +200만 즉시 절감</text>

        <text x="566" y="570" font-size="25" class="lbl">• 식당·택배셀러 신규지원!</text>
        <text x="566" y="612" font-size="25" class="lbl-grn">→ 현금성 +30만 수령</text>

        <rect x="76" y="752" width="872" height="128" rx="24" class="wc-blue ink"/>
        <text x="512" y="806" text-anchor="middle" font-size="28" class="lbl">매출은 똑같은데 12월 말 통장에 남는 현금 차이</text>
        <text x="512" y="854" text-anchor="middle" font-size="38" class="lbl-blue">연간 +2,828,000원 격차 발생!</text>
        """,
    ),
    "ep09_s2_three_policy_shifts.jpg": (
        1024,
        1024,
        """
        <ellipse cx="512" cy="920" rx="360" ry="26" class="wc-blue"/>
        <rect x="72" y="70" width="880" height="98" rx="22" class="wc-blue ink"/>
        <text x="512" y="132" text-anchor="middle" font-size="34" class="lbl-blue">바뀐 사업자 3대 기준 (과거 → 현재 핵심 요약)</text>

        <!-- Card 1 -->
        <rect x="76" y="198" width="872" height="210" rx="24" fill="#ffffff" class="ink"/>
        <rect x="98" y="220" width="210" height="48" rx="24" class="wc-mint ink-thin"/>
        <text x="203" y="253" text-anchor="middle" font-size="23" class="lbl-grn">① 노란우산 상향</text>
        <text x="330" y="254" font-size="26" class="lbl">4천~6천만 구간: 300만 → 500만 원 (+200만↑)</text>
        <text x="104" y="318" font-size="24.5" class="lbl-sub">• 4천만 이하도 500만 → 600만 원 상향 (12월 31일 납입 마감)</text>
        <text x="104" y="368" font-size="26" class="lbl-blue">→ 순이익 5,500만 기준 종소세 79만 → 132만 원 절감!</text>

        <!-- Card 2 -->
        <rect x="76" y="434" width="872" height="210" rx="24" fill="#ffffff" class="ink"/>
        <rect x="98" y="456" width="210" height="48" rx="24" class="wc-coral ink-thin"/>
        <text x="203" y="489" text-anchor="middle" font-size="23" class="lbl-red">② 금리 역전 대환</text>
        <text x="330" y="490" font-size="26" class="lbl">기준금리 3.25% · 일반정책자금 4.72% 시대!</text>
        <text x="104" y="554" font-size="24.5" class="lbl-sub">• 연 7%↑ 대출은 일반 정책자금보다 싼 ‘연 4.50% 고정’ 가능</text>
        <text x="104" y="604" font-size="26" class="lbl-grn">→ 5,000만 원(8.5%) 갈아타면 연 이자 200만 원 절감!</text>

        <!-- Card 3 -->
        <rect x="76" y="670" width="872" height="210" rx="24" fill="#ffffff" class="ink"/>
        <rect x="98" y="692" width="210" height="48" rx="24" class="wc-amber ink-thin"/>
        <text x="203" y="725" text-anchor="middle" font-size="23" class="lbl">③ 배달·택배 30만</text>
        <text x="330" y="726" font-size="26" class="lbl">연매출 1억 400만 미만 식당 + 쇼핑몰 셀러!</text>
        <text x="104" y="790" font-size="24.5" class="lbl-sub">• 배달앱은 무증빙 신속지급 / 일반 택배 셀러는 운송장 확인지급</text>
        <text x="104" y="840" font-size="26" class="lbl-blue">→ 업체당 최대 30만 원 (순마진 10% 시 매출 300만 원 효과!)</text>
        """,
    ),
    "ep09_s3_radar_5sec_action.jpg": (
        1024,
        1024,
        """
        <ellipse cx="512" cy="918" rx="355" ry="26" class="wc-mint"/>
        <rect x="76" y="76" width="872" height="104" rx="24" class="wc-mint ink"/>
        <text x="512" y="140" text-anchor="middle" font-size="35" class="lbl-grn">내 가게 조건 넣으면 과거 vs 현재 5초 비교!</text>

        <rect x="96" y="214" width="832" height="516" rx="30" fill="#ffffff" class="ink"/>
        <rect x="96" y="214" width="832" height="74" rx="26" class="wc-blue ink-thin"/>
        <text x="512" y="262" text-anchor="middle" font-size="29" class="lbl-blue">부자생각 정책·금리 변화 레이더 (/policy-radar)</text>

        <rect x="136" y="320" width="752" height="92" rx="18" class="wc-slate ink-thin"/>
        <text x="168" y="376" font-size="26" class="lbl">✔ 내 변동대출 · 보증서 잔액 대환/15년 연장 방어액</text>

        <rect x="136" y="434" width="752" height="92" rx="18" class="wc-amber ink-thin"/>
        <text x="168" y="490" font-size="26" class="lbl">✔ 2026 vs 2027 최저시급(10,700원)·연금 상승분</text>

        <rect x="136" y="548" width="752" height="92" rx="18" class="wc-mint ink-thin"/>
        <text x="168" y="604" font-size="26" class="lbl-grn">✔ 내 순이익 구간 노란우산 추가 환급 + 택배비 적격</text>

        <text x="512" y="694" text-anchor="middle" font-size="24" class="lbl-sub">회원가입 없이 슬라이더로 즉시 원 단위 비교</text>

        <rect x="96" y="762" width="832" height="122" rx="28" fill="#1d4ed8" class="ink"/>
        <text x="512" y="815" text-anchor="middle" font-size="30" font-weight="900" fill="#ffffff">검색창에 ‘부자생각’ · boozathink.com</text>
        <text x="512" y="862" text-anchor="middle" font-size="28" font-weight="900" fill="#fde047">12월 31일 지나기 전에 내 매장 방어액부터 확인하세요!</text>
        """,
    ),
}


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    ART_DIR.mkdir(parents=True, exist_ok=True)
    all_specs = {**LONG06_SVGS, **EP09_SVGS}

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for fname, (w, h, svg_inner) in all_specs.items():
            page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
            page.set_content(wrap_svg(w, h, svg_inner), wait_until="networkidle")
            out_asset = ASSETS_DIR / fname
            page.screenshot(path=str(out_asset), type="jpeg", quality=95)
            shutil.copy2(out_asset, ART_DIR / fname)
            page.close()
            print(f"  [OK] {fname} ({w}x{h}, {out_asset.stat().st_size:,} bytes)")
        browser.close()


if __name__ == "__main__":
    main()
