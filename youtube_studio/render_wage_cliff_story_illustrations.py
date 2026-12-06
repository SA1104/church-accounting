# -*- coding: utf-8 -*-
"""
Renders 7 Fountain-Pen + Pastel Watercolor Illustrations via Playwright Chromium SVG
for Unified Topic (`2026-12-06`, Viral Real-Story × Paystub Anatomy):
  〈“알바생이 저보다 한 달에 32만 원 더 가져갑니다” — 2027 최저시급 10,700원의 착시(진짜 시급 14,271원!)와 12월 근무표·무인화 탈출 공식〉
  - Long07 (16:9 Dual-Zone 1408x768): S01..S04
  - EP10 (9:16 Shorts Square 1024x1024): S1..S3
  - 100% synced with `calc-engine.js` (`E.staffMonthly(10700, 14.5/15.0, true, 2027)`)
  - Strictly ZERO promotional spam words!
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
    <feTurbulence type="fractalNoise" baseFrequency="0.032" numOctaves="2" seed="57" result="noise"/>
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
# 4 Dual-Zone 16:9 Illustrations (1408 x 768 — Split at x=704)
# ---------------------------------------------------------------------------
LONG07_SVGS = {
    "long07_s01_cafe_reversal_shock.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 월 매출 3,500만 원 동네 카페 실제 정산서 -->
        <ellipse cx="345" cy="658" rx="255" ry="22" class="wc-slate"/>
        <rect x="78" y="88" width="534" height="82" rx="18" class="wc-blue ink"/>
        <text x="345" y="139" text-anchor="middle" font-size="25" class="lbl-blue">월 매출 3,500만 원 카페의 실제 월말 정산서</text>

        <rect x="94" y="198" width="502" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="94" y="198" width="502" height="54" rx="18" class="wc-slate ink-thin"/>
        <text x="345" y="233" text-anchor="middle" font-size="21" class="lbl-sub">15평 디저트·커피 매장 실제 차감 내역</text>

        <text x="120" y="286" font-size="19.5" class="lbl-sub">① 원두·우유·디저트 원가 (32%)</text>
        <text x="570" y="286" text-anchor="end" font-size="20.5" class="lbl">-1,120만 원</text>

        <text x="120" y="330" font-size="19.5" class="lbl-red">② 직원 1명 + 파트타임 3명</text>
        <text x="570" y="330" text-anchor="end" font-size="21" class="lbl-red">-660만 원</text>

        <text x="120" y="374" font-size="19.5" class="lbl-sub">③ 상가 월세 · 관리비</text>
        <text x="570" y="374" text-anchor="end" font-size="20.5" class="lbl">-350만 원</text>

        <text x="120" y="418" font-size="19.5" class="lbl-sub">④ 배달·카드수수료 + 배달비</text>
        <text x="570" y="418" text-anchor="end" font-size="20.5" class="lbl">-490만 원</text>

        <text x="120" y="462" font-size="19.5" class="lbl-sub">⑤ 공과금·부가세·창업대출원리금</text>
        <text x="570" y="462" text-anchor="end" font-size="20.5" class="lbl">-688만 원</text>

        <line x1="120" y1="488" x2="570" y2="488" class="ink-thin"/>
        <text x="120" y="534" font-size="22" class="lbl">사장님 통장 실수령액</text>
        <text x="570" y="534" text-anchor="end" font-size="27" class="lbl-red">월 192만 원!</text>

        <text x="345" y="586" text-anchor="middle" font-size="19" class="lbl-sub">매출 3,500만 찍고 손에 쥔 돈은 단 5.5%</text>

        <!-- RIGHT ZONE: 풀타임 직원 vs 주 6일 12시간 일한 사장님 비교 -->
        <ellipse cx="1065" cy="658" rx="255" ry="22" class="wc-coral"/>
        <rect x="782" y="88" width="566" height="82" rx="18" class="wc-coral ink"/>
        <text x="1065" y="139" text-anchor="middle" font-size="24.5" class="lbl-red">충격 역전 · 칼퇴 직원이 사장보다 더 번다!</text>

        <rect x="808" y="198" width="514" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="808" y="198" width="514" height="54" rx="18" class="wc-coral ink-thin"/>
        <text x="1065" y="233" text-anchor="middle" font-size="21.5" class="lbl-red">누가 이 가게의 진짜 주인인가?</text>

        <rect x="834" y="272" width="462" height="104" rx="16" class="wc-mint ink-thin"/>
        <text x="856" y="312" font-size="20" class="lbl-grn">주 5일 칼퇴 정직원 (월 209시간)</text>
        <text x="856" y="352" font-size="19" class="lbl-sub">세전 급여 (사업주 부담 267만)</text>
        <text x="1274" y="352" text-anchor="end" font-size="25" class="lbl-grn">월 224만 원</text>

        <rect x="834" y="394" width="462" height="104" rx="16" class="wc-coral ink-thin"/>
        <text x="856" y="434" font-size="20" class="lbl-red">주 6일 12시간 사장님 (월 312시간)</text>
        <text x="856" y="474" font-size="19" class="lbl-sub">내 시급 환산 단 6,154원!</text>
        <text x="1274" y="474" text-anchor="end" font-size="25" class="lbl-red">월 192만 원</text>

        <rect x="834" y="516" width="462" height="82" rx="16" class="wc-amber ink-thin"/>
        <text x="1065" y="566" text-anchor="middle" font-size="22.5" class="lbl-red">직원이 사장보다 매달 +32만 원 더 수령!</text>
        """,
    ),
    "long07_s02_real_hourly_14270.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 2026 현행 vs 2027.1.1 확정 동시 인상 -->
        <ellipse cx="345" cy="658" rx="255" ry="22" class="wc-amber"/>
        <rect x="78" y="88" width="534" height="82" rx="18" class="wc-amber ink"/>
        <text x="345" y="139" text-anchor="middle" font-size="25" class="lbl">2027.1.1 시행 · 시급과 4대보험 동시 점프!</text>

        <rect x="94" y="198" width="502" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="94" y="198" width="502" height="54" rx="18" class="wc-amber ink-thin"/>
        <text x="345" y="233" text-anchor="middle" font-size="21" class="lbl">2026 현행 vs 2027 확정 고시 비교</text>

        <text x="120" y="294" font-size="19.5" class="lbl-sub">• 법정 최저시급 (+3.7%)</text>
        <text x="570" y="294" text-anchor="end" font-size="20.5" class="lbl-red">10,320 → 10,700원</text>

        <text x="120" y="344" font-size="19.5" class="lbl-sub">• 국민연금 총요율 (연금개혁)</text>
        <text x="570" y="344" text-anchor="end" font-size="20.5" class="lbl-red">9.5% → 10.0%</text>

        <text x="120" y="394" font-size="19.5" class="lbl-sub">• 장기요양보험 (건보료 대비)</text>
        <text x="570" y="394" text-anchor="end" font-size="20.5" class="lbl-red">13.14 → 13.90%</text>

        <line x1="120" y1="424" x2="570" y2="424" class="ink-thin"/>
        <text x="120" y="464" font-size="20.5" class="lbl">사업주 4대보험 합계</text>
        <text x="570" y="464" text-anchor="end" font-size="23" class="lbl-red">10.87 → 11.15%</text>

        <rect x="118" y="494" width="454" height="98" rx="16" class="wc-coral ink-thin"/>
        <text x="345" y="534" text-anchor="middle" font-size="19.5" class="lbl">단순히 시급 380원만 오르는 게 아니라</text>
        <text x="345" y="572" text-anchor="middle" font-size="22.5" class="lbl-red">연금·보험료가 겹쳐 체감 인건비 +4.0% 상승!</text>

        <!-- RIGHT ZONE: 10,700원이 통장에서 14,271원(15,341원)이 되는 해부표 -->
        <ellipse cx="1065" cy="658" rx="255" ry="22" class="wc-coral"/>
        <rect x="782" y="88" width="566" height="82" rx="18" class="wc-coral ink"/>
        <text x="1065" y="139" text-anchor="middle" font-size="24.5" class="lbl-red">10,700원의 착시 · 진짜 시급은 14,271원!</text>

        <rect x="808" y="198" width="514" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="808" y="198" width="514" height="54" rx="18" class="wc-coral ink-thin"/>
        <text x="1065" y="233" text-anchor="middle" font-size="21.5" class="lbl-red">주 15시간 넘는 순간 붙는 실제 시간당 비용</text>

        <text x="834" y="294" font-size="19.5" class="lbl-sub">① 2027 명목 최저시급</text>
        <text x="1296" y="294" text-anchor="end" font-size="21.5" class="lbl">10,700원</text>

        <text x="834" y="344" font-size="19.5" class="lbl-blue">② + 주휴수당 (20% 가산)</text>
        <text x="1296" y="344" text-anchor="end" font-size="21.5" class="lbl-blue">12,840원</text>

        <text x="834" y="394" font-size="19.5" class="lbl-red">③ + 사업주 4대보험 (11.15%)</text>
        <text x="1296" y="394" text-anchor="end" font-size="23" class="lbl-red">14,271원!</text>

        <line x1="834" y1="424" x2="1296" y2="424" class="ink-thin"/>
        <text x="834" y="464" font-size="20" class="lbl-red">④ + 1년 근속 퇴직적립 (8.3%)</text>
        <text x="1296" y="464" text-anchor="end" font-size="26" class="lbl-red">15,341원!</text>

        <rect x="834" y="494" width="462" height="98" rx="16" class="wc-amber ink-thin"/>
        <text x="1065" y="534" text-anchor="middle" font-size="19.5" class="lbl">풀타임 1명 채용 시 사장님 통장 실제 유출액</text>
        <text x="1065" y="572" text-anchor="middle" font-size="24" class="lbl-red">월 248.6만 원 (퇴직금 포함 267만 원!)</text>
        """,
    ),
    "long07_s03_30min_cliff_kiosk.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 일주일 단 30분 차이 = 월 25만 원 주휴·4대보험 절벽 -->
        <ellipse cx="345" cy="658" rx="255" ry="22" class="wc-blue"/>
        <rect x="78" y="88" width="534" height="82" rx="18" class="wc-blue ink"/>
        <text x="345" y="139" text-anchor="middle" font-size="24.5" class="lbl-blue">해법 ① 일주일 ‘30분’이 가르는 월 25만 원 절벽</text>

        <rect x="94" y="198" width="502" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="94" y="198" width="502" height="54" rx="18" class="wc-blue ink-thin"/>
        <text x="345" y="233" text-anchor="middle" font-size="21" class="lbl-blue">2027 기준 주 14.5시간 vs 주 15.0시간</text>

        <rect x="120" y="272" width="450" height="96" rx="15" class="wc-mint ink-thin"/>
        <text x="142" y="310" font-size="19.5" class="lbl-grn">피크타임 주 14.5시간 (산재만 적용)</text>
        <text x="142" y="348" font-size="18.5" class="lbl-sub">주휴·연금·건보 미발생 구간</text>
        <text x="548" y="348" text-anchor="end" font-size="24" class="lbl-grn">월 680,194원</text>

        <rect x="120" y="384" width="450" height="96" rx="15" class="wc-coral ink-thin"/>
        <text x="142" y="422" font-size="19.5" class="lbl-red">주 15.0시간 근무 (주휴+4대보험)</text>
        <text x="142" y="460" font-size="18.5" class="lbl-sub">단 30분 늘었을 뿐인데</text>
        <text x="548" y="460" text-anchor="end" font-size="24" class="lbl-red">월 930,111원</text>

        <rect x="120" y="498" width="450" height="94" rx="15" class="wc-amber ink-thin"/>
        <text x="345" y="535" text-anchor="middle" font-size="19.5" class="lbl">1명당 매달 +249,917원 (연 300만 원 차이!)</text>
        <text x="345" y="572" text-anchor="middle" font-size="21.5" class="lbl-blue">주의: 쪼개기 꼼수 금지 · 실제 피크타임 교대 필수</text>

        <!-- RIGHT ZONE: 스마트상점 국비 70% 무인화 원금회수 공식 -->
        <ellipse cx="1065" cy="658" rx="255" ry="22" class="wc-mint"/>
        <rect x="782" y="88" width="566" height="82" rx="18" class="wc-mint ink"/>
        <text x="1065" y="139" text-anchor="middle" font-size="24.5" class="lbl-grn">해법 ② 국비 70% 보조로 주문·결제 동선 무인화</text>

        <rect x="808" y="198" width="514" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="808" y="198" width="514" height="54" rx="18" class="wc-mint ink-thin"/>
        <text x="1065" y="233" text-anchor="middle" font-size="21" class="lbl-grn">스마트상점 기술보급사업 (최대 500만 지원)</text>

        <text x="834" y="294" font-size="19.5" class="lbl-sub">• 키오스크·테이블오더 도입비</text>
        <text x="1296" y="294" text-anchor="end" font-size="21" class="lbl">480만 원</text>

        <text x="834" y="344" font-size="19.5" class="lbl-grn">• 스마트상점 국비 보조 (70%)</text>
        <text x="1296" y="344" text-anchor="end" font-size="21.5" class="lbl-grn">-336만 원 지원</text>

        <text x="834" y="394" font-size="19.5" class="lbl-blue">• 사장님 실제 자부담금</text>
        <text x="1296" y="394" text-anchor="end" font-size="22.5" class="lbl-blue">단 144만 원!</text>

        <line x1="834" y1="424" x2="1296" y2="424" class="ink-thin"/>
        <text x="834" y="464" font-size="20.5" class="lbl">한가한 대기 인력 줄여 아끼는 돈</text>
        <text x="1296" y="464" text-anchor="end" font-size="24" class="lbl-grn">월 -190만 원!</text>

        <rect x="834" y="494" width="462" height="98" rx="16" class="wc-emerald ink-thin"/>
        <text x="1065" y="534" text-anchor="middle" font-size="20" class="lbl">자부담 144만 원 ÷ 월 절감 190만 원 =</text>
        <text x="1065" y="572" text-anchor="middle" font-size="24.5" class="lbl-blue">단 24일(0.8개월) 만에 기계값 본전 회수!</text>
        """,
    ),
    "long07_s04_turnaround_382m.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 개편 전 월 192만 원 -> 개편 후 월 382만 원 회복! -->
        <ellipse cx="345" cy="658" rx="255" ry="22" class="wc-mint"/>
        <rect x="78" y="88" width="534" height="82" rx="18" class="wc-mint ink"/>
        <text x="345" y="139" text-anchor="middle" font-size="25" class="lbl-grn">12월 근무표·무인화 개편 전후 통장 비교</text>

        <rect x="94" y="198" width="502" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="94" y="198" width="502" height="54" rx="18" class="wc-blue ink-thin"/>
        <text x="345" y="233" text-anchor="middle" font-size="21.5" class="lbl-blue">매출 3,500만 원 그대로 · 순수익만 2배 역전!</text>

        <text x="120" y="294" font-size="19.5" class="lbl-sub">• 개편 전 월 총인건비</text>
        <text x="570" y="294" text-anchor="end" font-size="21" class="lbl-red">660만 원</text>

        <text x="120" y="344" font-size="19.5" class="lbl-grn">• 개편 후 월 총인건비 (피크집중)</text>
        <text x="570" y="344" text-anchor="end" font-size="21.5" class="lbl-grn">470만 원</text>

        <text x="120" y="394" font-size="19.5" class="lbl-sub">• 사장님 월 실수령 (개편 전)</text>
        <text x="570" y="394" text-anchor="end" font-size="21" class="lbl">192만 원</text>

        <line x1="120" y1="424" x2="570" y2="424" class="ink-thin"/>
        <text x="120" y="466" font-size="22" class="lbl">개편 후 사장님 월 실수령</text>
        <text x="570" y="466" text-anchor="end" font-size="27.5" class="lbl-grn">월 382만 원!</text>

        <rect x="118" y="494" width="454" height="98" rx="16" class="wc-emerald ink-thin"/>
        <text x="345" y="534" text-anchor="middle" font-size="20" class="lbl">매달 +190만 원 회복 →</text>
        <text x="345" y="572" text-anchor="middle" font-size="24" class="lbl-blue">1년이면 +2,280만 원 내 통장에 남습니다!</text>

        <!-- RIGHT ZONE: 부자생각 인건비·무인화 시뮬레이터 3초 계산 -->
        <ellipse cx="1065" cy="658" rx="255" ry="22" class="wc-blue"/>
        <rect x="782" y="88" width="566" height="82" rx="18" class="wc-blue ink"/>
        <text x="1065" y="139" text-anchor="middle" font-size="24.5" class="lbl-blue">1월 급여 터지기 전! 12월에 미리 찍어보세요</text>

        <rect x="808" y="198" width="514" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="808" y="198" width="514" height="54" rx="18" class="wc-blue ink-thin"/>
        <text x="1065" y="233" text-anchor="middle" font-size="21" class="lbl-blue">부자생각 주휴절벽 · 무인화 회수 계산기</text>

        <rect x="838" y="274" width="454" height="62" rx="14" class="wc-slate ink-thin"/>
        <text x="860" y="313" font-size="20" class="lbl-sub">2026 현행 vs 2027 확정 인건비 자동 비교</text>

        <rect x="838" y="352" width="454" height="62" rx="14" class="wc-amber ink-thin"/>
        <text x="860" y="391" font-size="20" class="lbl">우리 매장 알바 수·근무시간 절벽 정밀 진단</text>

        <rect x="838" y="430" width="454" height="62" rx="14" class="wc-mint ink-thin"/>
        <text x="860" y="469" font-size="20" class="lbl-grn">테이블오더·키오스크 본전 회수 개월 판독</text>

        <rect x="838" y="510" width="454" height="84" rx="18" fill="#1d4ed8" class="ink-thin"/>
        <text x="1065" y="546" text-anchor="middle" font-size="21" font-weight="900" fill="#ffffff">검색창에 ‘부자생각’ · boozathink.com</text>
        <text x="1065" y="579" text-anchor="middle" font-size="21.5" font-weight="900" fill="#fde047">12월 근로계약 갱신 전 3초 만에 확인하세요!</text>
        """,
    ),
}

# ---------------------------------------------------------------------------
# 3 Shorts Square Illustrations (1024 x 1024) for EP10
# ---------------------------------------------------------------------------
EP10_SVGS = {
    "ep10_s1_staff_earns_more.jpg": (
        1024,
        1024,
        """
        <ellipse cx="512" cy="918" rx="360" ry="28" class="wc-coral"/>
        <rect x="72" y="74" width="880" height="106" rx="24" class="wc-coral ink"/>
        <text x="512" y="140" text-anchor="middle" font-size="35" class="lbl-red">월 매출 3,500만 카페 · 누가 제일 많이 벌까?</text>

        <!-- Staff Box -->
        <rect x="76" y="216" width="412" height="498" rx="26" fill="#ffffff" class="ink"/>
        <rect x="76" y="216" width="412" height="72" rx="22" class="wc-mint ink-thin"/>
        <text x="282" y="262" text-anchor="middle" font-size="28" class="lbl-grn">주 5일 칼퇴 직원</text>

        <text x="108" y="346" font-size="25" class="lbl-sub">• 근무: 월 209시간</text>
        <text x="108" y="404" font-size="25" class="lbl-sub">• 주휴 + 4대보험 보장</text>
        <text x="108" y="462" font-size="25" class="lbl-sub">• 사업주 부담 267만 원</text>

        <rect x="104" y="530" width="356" height="148" rx="20" class="wc-mint ink-thin"/>
        <text x="282" y="582" text-anchor="middle" font-size="24" class="lbl-sub">직원 세전 월급</text>
        <text x="282" y="644" text-anchor="middle" font-size="44" class="lbl-grn">224만 원</text>

        <!-- Owner Box -->
        <rect x="536" y="216" width="412" height="498" rx="26" fill="#ffffff" class="ink"/>
        <rect x="536" y="216" width="412" height="72" rx="22" class="wc-coral ink-thin"/>
        <text x="742" y="262" text-anchor="middle" font-size="28" class="lbl-red">주 6일 12시간 사장님</text>

        <text x="566" y="346" font-size="25" class="lbl-sub">• 근무: 월 312시간 갈아넣음</text>
        <text x="566" y="404" font-size="25" class="lbl-sub">• 원가·월세·인건비 다 빼면</text>
        <text x="566" y="462" font-size="25" class="lbl-red">• 내 시급 환산 6,154원!</text>

        <rect x="564" y="530" width="356" height="148" rx="20" class="wc-coral ink-thin"/>
        <text x="742" y="582" text-anchor="middle" font-size="24" class="lbl-sub">사장님 통장 잔액</text>
        <text x="742" y="644" text-anchor="middle" font-size="44" class="lbl-red">192만 원</text>

        <rect x="76" y="750" width="872" height="130" rx="24" class="wc-amber ink"/>
        <text x="512" y="804" text-anchor="middle" font-size="27" class="lbl">“열심히 팔아도 알바생이 저보다 매달 32만 원 더 가져갑니다”</text>
        <text x="512" y="852" text-anchor="middle" font-size="35" class="lbl-red">2027년 1월 1일엔 격차가 더 벌어집니다!</text>
        """,
    ),
    "ep10_s2_real_wage_14270.jpg": (
        1024,
        1024,
        """
        <ellipse cx="512" cy="920" rx="360" ry="26" class="wc-blue"/>
        <rect x="72" y="70" width="880" height="98" rx="22" class="wc-coral ink"/>
        <text x="512" y="132" text-anchor="middle" font-size="34" class="lbl-red">내년 시급 10,700원? 진짜 시급은 14,271원!</text>

        <!-- Breakdown Card -->
        <rect x="76" y="198" width="872" height="390" rx="26" fill="#ffffff" class="ink"/>
        <text x="114" y="264" font-size="27" class="lbl-sub">① 2027 확정 최저시급</text>
        <text x="908" y="264" text-anchor="end" font-size="30" class="lbl">10,700원</text>

        <text x="114" y="336" font-size="27" class="lbl-blue">② + 주휴수당 (주 15시간 이상 20%)</text>
        <text x="908" y="336" text-anchor="end" font-size="30" class="lbl-blue">12,840원</text>

        <text x="114" y="408" font-size="27" class="lbl-red">③ + 국민연금 10% · 4대보험(11.15%)</text>
        <text x="908" y="408" text-anchor="end" font-size="34" class="lbl-red">14,271원!</text>

        <line x1="110" y1="452" x2="914" y2="452" class="ink-thin"/>
        <text x="114" y="524" font-size="27" class="lbl-red">④ + 1년 근속 퇴직금 적립(8.3%) 시</text>
        <text x="908" y="524" text-anchor="end" font-size="38" class="lbl-red">15,341원!</text>

        <!-- 30min cliff box -->
        <rect x="76" y="620" width="872" height="260" rx="26" class="wc-blue ink"/>
        <text x="512" y="678" text-anchor="middle" font-size="29" class="lbl-blue">일주일 ‘딱 30분’ 차이의 인건비 절벽 (1인당)</text>
        <text x="512" y="746" text-anchor="middle" font-size="33" class="lbl">주 14.5시간: 68만 원  vs  주 15시간: 93만 원</text>
        <text x="512" y="822" text-anchor="middle" font-size="38" class="lbl-red">30분 늘었을 뿐인데 매달 +25만 원 점프!</text>
        """,
    ),
    "ep10_s3_cliff_and_turnaround.jpg": (
        1024,
        1024,
        """
        <ellipse cx="512" cy="918" rx="355" ry="26" class="wc-mint"/>
        <rect x="76" y="76" width="872" height="104" rx="24" class="wc-mint ink"/>
        <text x="512" y="140" text-anchor="middle" font-size="34" class="lbl-grn">사장님 월급 192만 → 382만 원 되찾는 공식!</text>

        <rect x="96" y="214" width="832" height="516" rx="30" fill="#ffffff" class="ink"/>
        <rect x="96" y="214" width="832" height="74" rx="26" class="wc-blue ink-thin"/>
        <text x="512" y="262" text-anchor="middle" font-size="28" class="lbl-blue">1월 급여 터지기 전! 12월 생존 재설계 2단계</text>

        <rect x="136" y="318" width="752" height="102" rx="18" class="wc-amber ink-thin"/>
        <text x="166" y="362" font-size="25" class="lbl">① 한가한 상주 인력 → 피크타임 14.5h 교대 재편</text>
        <text x="166" y="398" font-size="22" class="lbl-sub">실제 시간대 분리 운영으로 주휴·보험 절벽 적법 방어</text>

        <rect x="136" y="442" width="752" height="102" rx="18" class="wc-mint ink-thin"/>
        <text x="166" y="486" font-size="25" class="lbl-grn">② 스마트상점 국비 70% 테이블오더 (자부담 144만)</text>
        <text x="166" y="522" font-size="22" class="lbl-sub">월 인건비 190만 원 절감 → 단 24일 만에 기계값 본전 회수!</text>

        <rect x="136" y="568" width="752" height="122" rx="18" class="wc-emerald ink-thin"/>
        <text x="512" y="616" text-anchor="middle" font-size="25" class="lbl">매출 3,500만 그대로 두고도 사장님 통장 실수령</text>
        <text x="512" y="666" text-anchor="middle" font-size="36" class="lbl-blue">월 192만 원 → 월 382만 원 (+연 2,280만!)</text>

        <rect x="96" y="762" width="832" height="122" rx="28" fill="#1d4ed8" class="ink"/>
        <text x="512" y="815" text-anchor="middle" font-size="30" font-weight="900" fill="#ffffff">검색창에 ‘부자생각’ · boozathink.com</text>
        <text x="512" y="862" text-anchor="middle" font-size="27" font-weight="900" fill="#fde047">우리 매장 2027 인건비 상승액 · 무인화 본전 3초 계산!</text>
        """,
    ),
}


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    ART_DIR.mkdir(parents=True, exist_ok=True)
    all_specs = {**LONG07_SVGS, **EP10_SVGS}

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
