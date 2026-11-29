# -*- coding: utf-8 -*-
"""
Renders 7 Red-Pen Fact-Check Fountain-Pen + Pastel Watercolor Illustrations
via Playwright Chromium SVG (`feTurbulence` + `feDisplacementMap` organic nib wobble on `#FFFFFF`)
for Unified Topic (`2026-11-29`, Format: Expert Red-Pen Brochure & Disclosure Audit):
  〈“사장님, 2년이면 원금 다 뽑습니다!” — 프랜차이즈 예상수익표 빨간펜 팩트체크 (27개월 → 50개월 → 123개월의 진실)〉
  - Long05 (16:9 Dual-Zone 1408x768): S01..S04
  - EP08 (9:16 Shorts Square 1024x1024): S1..S3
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
    <feTurbulence type="fractalNoise" baseFrequency="0.032" numOctaves="2" seed="31" result="noise"/>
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
# 4 Dual-Zone 16:9 Red-Pen Fact-Check Illustrations (1408 x 768 — Split at x=704)
# ---------------------------------------------------------------------------
LONG05_SVGS = {
    "long05_s01_brochure_vs_total_cost.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 가맹 상담 테이블 위 달콤한 홍보 브로셔 -->
        <ellipse cx="345" cy="655" rx="255" ry="24" class="wc-amber"/>
        <rect x="80" y="92" width="530" height="82" rx="18" class="wc-amber ink"/>
        <text x="345" y="143" text-anchor="middle" font-size="25.5" class="lbl">본사 홍보 브로셔: “9천만 원대 창업 · 2년 회수!”</text>

        <rect x="95" y="204" width="500" height="414" rx="20" fill="#ffffff" class="ink"/>
        <rect x="95" y="204" width="500" height="54" rx="18" class="wc-blue ink-thin"/>
        <text x="345" y="239" text-anchor="middle" font-size="21.5" class="lbl-blue">18평 치킨·외식 가맹 상담 안내표 (본사 납부금만 표기)</text>

        <text x="124" y="295" font-size="20" class="lbl-sub">• 가맹비 · 교육비 · 이행보증금</text>
        <text x="566" y="295" text-anchor="end" font-size="20.5" class="lbl">1,930만 원</text>

        <text x="124" y="340" font-size="20" class="lbl-sub">• 인테리어 (18평 × 평당 200만)</text>
        <text x="566" y="340" text-anchor="end" font-size="20.5" class="lbl">3,600만 원</text>

        <text x="124" y="385" font-size="20" class="lbl-sub">• 주방설비 · 간판 · 초도물품</text>
        <text x="566" y="385" text-anchor="end" font-size="20.5" class="lbl">3,900만 원</text>

        <line x1="120" y1="412" x2="570" y2="412" class="ink-thin"/>
        <text x="124" y="454" font-size="22.5" class="lbl-blue">안내서 합계 (점포 비용 제외!)</text>
        <text x="566" y="454" text-anchor="end" font-size="26" class="lbl-blue">9,430만 원</text>

        <rect x="120" y="486" width="450" height="104" rx="16" class="wc-mint ink-thin"/>
        <text x="345" y="528" text-anchor="middle" font-size="20" class="lbl-grn">“월 매출 4,500만 원 찍으면 월 550만 원 남아서”</text>
        <text x="345" y="568" text-anchor="middle" font-size="24" class="lbl">“2년(27개월)이면 원금 다 뽑습니다!”</text>
        <!-- Red pen strike on brochure claim -->
        <line x1="150" y1="560" x2="540" y2="554" class="red-pen"/>

        <!-- RIGHT ZONE: 빨간펜 팩트체크 ① 실제 통장에서 빠져나가는 총 투자금 -->
        <ellipse cx="1065" cy="655" rx="255" ry="24" class="wc-coral"/>
        <rect x="782" y="92" width="566" height="82" rx="18" class="wc-coral ink"/>
        <text x="1065" y="143" text-anchor="middle" font-size="25" class="lbl-red">빨간펜 검증 ① 통장 실제 유출액은 1억 4,930만!</text>

        <rect x="810" y="204" width="510" height="414" rx="20" fill="#ffffff" class="ink"/>
        <rect x="810" y="204" width="510" height="54" rx="18" class="wc-coral ink-thin"/>
        <text x="1065" y="239" text-anchor="middle" font-size="21.5" class="lbl-red">브로셔에서 쏙 빠진 ‘점포 취득 비용’ 합산</text>

        <text x="838" y="295" font-size="20" class="lbl-sub">• 본사 안내 창업비 합계</text>
        <text x="1292" y="295" text-anchor="end" font-size="20.5" class="lbl">9,430만 원</text>

        <text x="838" y="340" font-size="20.5" class="lbl-red">+ 상가 임차보증금 (반환성)</text>
        <text x="1292" y="340" text-anchor="end" font-size="21" class="lbl-red">+3,000만 원</text>

        <text x="838" y="385" font-size="20.5" class="lbl-red">+ 바닥·영업 권리금 + 오픈 예비비</text>
        <text x="1292" y="385" text-anchor="end" font-size="21" class="lbl-red">+2,500만 원</text>

        <line x1="835" y1="412" x2="1295" y2="412" class="ink-thin"/>
        <text x="838" y="454" font-size="23" class="lbl">총 소요 창업자금</text>
        <text x="1292" y="454" text-anchor="end" font-size="28" class="lbl-red">1억 4,930만 원!</text>

        <rect x="836" y="486" width="458" height="104" rx="16" class="wc-coral ink-thin"/>
        <text x="1065" y="528" text-anchor="middle" font-size="19.5" class="lbl">보증금(3,500만) 빼도 영업을 통해 메워야 할</text>
        <text x="1065" y="568" text-anchor="middle" font-size="23.5" class="lbl-red">소멸성 매몰비용만 무려 1억 1,430만 원!</text>
        """,
    ),
    "long05_s02_owner_labor_trap.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 월 매출 4,500만 원 가맹점의 원 단위 지출 해부 -->
        <ellipse cx="345" cy="655" rx="255" ry="24" class="wc-blue"/>
        <rect x="80" y="92" width="530" height="82" rx="18" class="wc-blue ink"/>
        <text x="345" y="143" text-anchor="middle" font-size="26" class="lbl-blue">월 매출 4,500만 원 매장의 실제 지출 명세</text>

        <rect x="95" y="204" width="500" height="414" rx="20" fill="#ffffff" class="ink"/>
        <text x="122" y="256" font-size="20.5" class="lbl-red">① 본사 필수물품 식자재 (42%)</text>
        <text x="568" y="256" text-anchor="end" font-size="20.5" class="lbl-red">-1,890만 원</text>

        <text x="122" y="300" font-size="20.5" class="lbl-sub">② 배달앱 중개수수료 · 배달비 (15%)</text>
        <text x="568" y="300" text-anchor="end" font-size="20.5" class="lbl">-675만 원</text>

        <text x="122" y="344" font-size="20.5" class="lbl-sub">③ 파트타임 인건비 (4대보험 포함)</text>
        <text x="568" y="344" text-anchor="end" font-size="20.5" class="lbl">-600만 원</text>

        <text x="122" y="388" font-size="20.5" class="lbl-sub">④ 임대료·관리비(330) + 로열티(90)</text>
        <text x="568" y="388" text-anchor="end" font-size="20.5" class="lbl">-420만 원</text>

        <text x="122" y="432" font-size="20.5" class="lbl-sub">⑤ 공과금·카드·세금적립·대출이자</text>
        <text x="568" y="432" text-anchor="end" font-size="20.5" class="lbl">-365만 원</text>

        <line x1="120" y1="458" x2="570" y2="458" class="ink-thin"/>
        <text x="122" y="502" font-size="22.5" class="lbl">통장에 남는 돈 (사장 급여 포함)</text>
        <text x="568" y="502" text-anchor="end" font-size="26" class="lbl-blue">월 550만 원</text>

        <rect x="118" y="528" width="454" height="68" rx="14" class="wc-amber ink-thin"/>
        <text x="345" y="570" text-anchor="middle" font-size="19.5" class="lbl-red">잠깐! 주 6일 하루 12시간 일한 사장님 급여는?!</text>

        <!-- RIGHT ZONE: 빨간펜 팩트체크 ② 사장님 인건비 0원 착시 -> 27.1개월 vs 49.8개월 -->
        <ellipse cx="1065" cy="655" rx="255" ry="24" class="wc-coral"/>
        <rect x="782" y="92" width="566" height="82" rx="18" class="wc-coral ink"/>
        <text x="1065" y="143" text-anchor="middle" font-size="25" class="lbl-red">빨간펜 검증 ② 사장님 몸값 빼면 27개월 → 50개월!</text>

        <rect x="810" y="206" width="510" height="236" rx="20" fill="#ffffff" class="ink"/>
        <!-- Brochure Box -->
        <rect x="834" y="236" width="212" height="176" rx="16" class="wc-slate ink-thin"/>
        <text x="940" y="278" text-anchor="middle" font-size="19.5" class="lbl-sub">본사 단순 계산</text>
        <text x="940" y="328" text-anchor="middle" font-size="31" class="lbl-blue">27.1개월</text>
        <text x="940" y="368" text-anchor="middle" font-size="17.5" class="lbl-sub">(사장님 시급 0원 가정!)</text>
        <line x1="862" y1="334" x2="1018" y2="310" class="red-pen"/>

        <path d="M1056 324 L1086 324" class="ink" style="stroke-width:4.5"/>
        <polygon points="1082,311 1104,324 1082,337" fill="#be123c"/>

        <!-- Real Payback Box -->
        <rect x="1110" y="236" width="186" height="176" rx="16" class="wc-coral ink"/>
        <text x="1203" y="278" text-anchor="middle" font-size="19.5" class="lbl-red">진짜 회수기간</text>
        <text x="1203" y="328" text-anchor="middle" font-size="31" class="lbl-red">49.8개월!</text>
        <text x="1203" y="368" text-anchor="middle" font-size="17.5" class="lbl">(월 투자수익 300만)</text>

        <rect x="810" y="468" width="510" height="150" rx="20" class="wc-coral ink"/>
        <text x="1065" y="518" text-anchor="middle" font-size="21" class="lbl">사장 대체 인건비(월 250만) 차감 시 4년 2개월 소요!</text>
        <text x="1065" y="564" text-anchor="middle" font-size="22.5" class="lbl-red">3년 가맹계약 끝나도 원금 회수 못 한 채 리뉴얼 압박!</text>
        <text x="1065" y="598" text-anchor="middle" font-size="17.5" class="lbl-sub">(반환 보증금 3,500만 제외 기준도 38.1개월 소요)</text>
        """,
    ),
    "long05_s03_sales_drop_asymmetry.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 빨간펜 팩트체크 ③ 매출이 딱 10%만 빠져도 회수기간 10년 폭발! -->
        <ellipse cx="345" cy="655" rx="255" ry="24" class="wc-coral"/>
        <rect x="80" y="92" width="530" height="82" rx="18" class="wc-coral ink"/>
        <text x="345" y="143" text-anchor="middle" font-size="25.5" class="lbl-red">빨간펜 검증 ③ 매출 -10% 흔들리면 회수 10년!</text>

        <rect x="95" y="205" width="500" height="412" rx="20" fill="#ffffff" class="ink"/>
        <rect x="118" y="232" width="454" height="104" rx="16" class="wc-emerald ink-thin"/>
        <text x="142" y="274" font-size="21" class="lbl-grn">• 매출 +10% 상승 시 (월 4,950만)</text>
        <text x="142" y="314" font-size="18.5" class="lbl">월 투자수익 479만 원 → 회수 31.2개월</text>

        <rect x="118" y="354" width="454" height="104" rx="16" class="wc-blue ink-thin"/>
        <text x="142" y="396" font-size="21" class="lbl-blue">• 본사 기준 매출 (월 4,500만)</text>
        <text x="142" y="436" font-size="18.5" class="lbl">월 투자수익 300만 원 → 회수 49.8개월 (4.1년)</text>

        <rect x="118" y="476" width="454" height="116" rx="16" class="wc-coral ink"/>
        <text x="142" y="518" font-size="21.5" class="lbl-red">• 매출 -10% 하락 시 (월 4,050만)</text>
        <text x="142" y="562" font-size="20.5" class="lbl-red">월 투자수익 121만 원 → 123.4개월 (10년 3개월!)</text>

        <!-- RIGHT ZONE: 공정위 정보공개서 & 계약서 필수 방어선 4가지 -->
        <ellipse cx="1065" cy="655" rx="255" ry="24" class="wc-mint"/>
        <rect x="782" y="92" width="566" height="82" rx="18" class="wc-mint ink"/>
        <text x="1065" y="143" text-anchor="middle" font-size="25.5" class="lbl-grn">도장 찍기 전 필수! ‘정보공개서’ 4대 방어선</text>

        <rect x="810" y="205" width="510" height="412" rx="20" fill="#ffffff" class="ink"/>
        <rect x="834" y="230" width="462" height="82" rx="14" class="wc-blue ink-thin"/>
        <text x="856" y="266" font-size="20" class="lbl-blue">① 상위 매장 말고 ‘지역 하위 구간 매출’로 계산</text>
        <text x="856" y="296" font-size="16.5" class="lbl-sub">하위 매출에서도 내 인건비 빼고 36개월 내 회수되는지 확인</text>

        <rect x="834" y="324" width="462" height="82" rx="14" class="wc-amber ink-thin"/>
        <text x="856" y="360" font-size="20" class="lbl">② 차액가맹금(물류 마진) · 필수물품 비중 체크</text>
        <text x="856" y="390" font-size="16.5" class="lbl-sub">가맹비 면제 조건보다 평당 인테리어·물류 원가율이 핵심!</text>

        <rect x="834" y="418" width="462" height="82" rx="14" class="wc-coral ink-thin"/>
        <text x="856" y="454" font-size="20" class="lbl-red">③ 영업지역 보호 반경 &amp; 최근 3년 해지 건수</text>
        <text x="856" y="484" font-size="16.5" class="lbl-sub">반경 내 동일 브랜드 입점 시 매출 -10%는 순식간에 발생</text>

        <rect x="834" y="512" width="462" height="82" rx="14" class="wc-mint ink-thin"/>
        <text x="856" y="548" font-size="20" class="lbl-grn">④ 가맹금 예치제도 &amp; 리뉴얼 분담 조항 확인</text>
        <text x="856" y="578" font-size="16.5" class="lbl-sub">계약 직후 본사 계좌 직접 입금 요구 시 반드시 예치기관 확인!</text>
        """,
    ),
    "long05_s04_startup_master_check.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 성공 가맹점 vs 실패 가맹점 극명한 기준 차이 -->
        <ellipse cx="345" cy="655" rx="250" ry="24" class="wc-blue"/>
        <rect x="82" y="92" width="526" height="82" rx="18" class="wc-blue ink"/>
        <text x="345" y="143" text-anchor="middle" font-size="26" class="lbl-blue">원금 지키는 사장님의 ‘36개월 골든룰’</text>

        <rect x="95" y="208" width="500" height="408" rx="22" fill="#ffffff" class="ink"/>
        <rect x="118" y="238" width="454" height="156" rx="18" class="wc-coral ink-thin"/>
        <text x="345" y="282" text-anchor="middle" font-size="22" class="lbl-red">❌ 위험한 계약 (도장 보류!)</text>
        <text x="345" y="324" text-anchor="middle" font-size="18.5" class="lbl">본사 상위 매출만 믿고 풀대출 진입</text>
        <text x="345" y="362" text-anchor="middle" font-size="20" class="lbl-red">사장 인건비 반영 회수기간 48개월 초과!</text>

        <rect x="118" y="420" width="454" height="166" rx="18" class="wc-emerald ink"/>
        <text x="345" y="464" text-anchor="middle" font-size="22" class="lbl-grn">⭕ 안전한 계약 (검증 통과!)</text>
        <text x="345" y="506" text-anchor="middle" font-size="18.5" class="lbl">하위 구간 매출 + 겨울 비수기 반영 시에도</text>
        <text x="345" y="548" text-anchor="middle" font-size="21.5" class="lbl-grn">사장 인건비 빼고 24~36개월 이내 회수!</text>

        <!-- RIGHT ZONE: 부자생각 창업 풀코스 A-to-Z & 원금회수 시뮬레이터 -->
        <ellipse cx="1065" cy="655" rx="250" ry="24" class="wc-mint"/>
        <rect x="785" y="92" width="560" height="82" rx="18" class="wc-mint ink"/>
        <text x="1065" y="143" text-anchor="middle" font-size="26" class="lbl-grn">도장 찍기 전 ‘부자생각’에서 3초 영수증 검산!</text>

        <rect x="820" y="205" width="490" height="395" rx="26" class="wc-cobalt ink"/>
        <rect x="844" y="232" width="442" height="340" rx="18" fill="#ffffff" class="ink-thin"/>
        <text x="1065" y="280" text-anchor="middle" font-size="23.5" class="lbl-blue">부자생각 창업 풀코스 · 회수기간 판독기</text>
        <line x1="870" y1="300" x2="1260" y2="300" class="ink-thin"/>
        <text x="874" y="344" font-size="21" class="lbl">✔ 30대 업종 보증금·인테리어·권리금 합산</text>
        <text x="874" y="390" font-size="21" class="lbl">✔ 성수기·비수기 12개월 현금흐름 검증</text>
        <text x="874" y="436" font-size="21" class="lbl">✔ 사장님 대체 인건비 · 대출원리금 반영</text>
        <text x="874" y="482" font-size="21" class="lbl-grn">✔ 가맹 A안 vs 개인독립 B안 나란히 비교!</text>
        <rect x="905" y="505" width="320" height="48" rx="24" class="wc-emerald ink-thin"/>
        <text x="1065" y="537" text-anchor="middle" font-size="23" class="lbl">boozathink.com</text>
        <text x="1065" y="636" text-anchor="middle" font-size="24.5" class="lbl-blue">검색창에 ‘부자생각’ · 계약서 도장 찍기 전 필수 점검</text>
        """,
    ),
}

# ---------------------------------------------------------------------------
# 3 Square 1:1 Illustrations for EP08 Shorts (1024 x 1024)
# ---------------------------------------------------------------------------
EP08_SVGS = {
    "ep08_s1_payback_illusion.jpg": (
        1024,
        1024,
        """
        <ellipse cx="512" cy="895" rx="355" ry="30" class="wc-coral"/>
        <rect x="95" y="115" width="834" height="92" rx="24" class="wc-amber ink"/>
        <text x="512" y="173" text-anchor="middle" font-size="31" class="lbl">“2년이면 원금 다 뽑습니다!” 상담표 빨간펜 검증</text>

        <!-- Left Card: Brochure -->
        <rect x="115" y="255" width="370" height="485" rx="24" class="wc-mint ink"/>
        <rect x="145" y="285" width="310" height="68" rx="16" fill="#ffffff" class="ink-thin"/>
        <text x="300" y="329" text-anchor="middle" font-size="26" class="lbl-grn">본사 예상 수익표</text>
        <text x="300" y="398" text-anchor="middle" font-size="22.5" class="lbl-sub">월 매출 4,500만 원 기준</text>
        <text x="300" y="465" text-anchor="middle" font-size="24" class="lbl">월 통장 잔액 550만</text>
        <text x="300" y="525" text-anchor="middle" font-size="42" class="lbl-blue">27.1개월</text>
        <line x1="185" y1="532" x2="415" y2="504" class="red-pen"/>
        <line x1="155" y1="565" x2="445" y2="565" class="ink-thin"/>
        <text x="300" y="615" text-anchor="middle" font-size="22.5" class="lbl-red">숨은 함정: 보증금·권리금 누락</text>
        <text x="300" y="665" text-anchor="middle" font-size="25" class="lbl-red">&amp; 사장님 시급 0원 처리!</text>

        <line x1="512" y1="240" x2="512" y2="755" stroke="#be123c" stroke-width="6" stroke-dasharray="12 9"/>

        <!-- Right Card: Red Pen Audit -->
        <rect x="539" y="255" width="370" height="485" rx="24" class="wc-coral ink"/>
        <rect x="569" y="285" width="310" height="68" rx="16" fill="#ffffff" class="ink-thin"/>
        <text x="724" y="329" text-anchor="middle" font-size="26" class="lbl-red">실제 원금 회수기간</text>
        <text x="724" y="398" text-anchor="middle" font-size="22.5" class="lbl">총 투자금 1억 4,930만</text>
        <text x="724" y="465" text-anchor="middle" font-size="23.5" class="lbl-sub">사장 인건비 250만 차감 시</text>
        <text x="724" y="525" text-anchor="middle" font-size="42" class="lbl-red">49.8개월!</text>
        <line x1="579" y1="565" x2="869" y2="565" class="ink-thin"/>
        <text x="724" y="615" text-anchor="middle" font-size="23" class="lbl">매출 -10%만 흔들려도</text>
        <text x="724" y="672" text-anchor="middle" font-size="38" class="lbl-red">123개월(10년)!</text>

        <rect x="115" y="782" width="794" height="86" rx="22" class="wc-blue ink"/>
        <text x="512" y="837" text-anchor="middle" font-size="30" class="lbl-blue">3년 계약 끝나도 원금 못 건지는 이유, 숫자로 확인!</text>
        """,
    ),
    "ep08_s2_three_redpen_checks.jpg": (
        1024,
        1024,
        """
        <ellipse cx="512" cy="895" rx="355" ry="30" class="wc-amber"/>
        <rect x="100" y="115" width="824" height="90" rx="24" class="wc-coral ink"/>
        <text x="512" y="172" text-anchor="middle" font-size="31" class="lbl-red">프랜차이즈 도장 찍기 전 ‘빨간펜 3대 검증’</text>

        <rect x="115" y="242" width="794" height="498" rx="26" fill="#ffffff" class="ink"/>
        <rect x="148" y="275" width="728" height="128" rx="18" class="wc-coral ink-thin"/>
        <text x="176" y="325" font-size="25.5" class="lbl-red">① 총 창업비 = 본사 비용 + 보증금·권리금·예비비!</text>
        <text x="176" y="368" font-size="20.5" class="lbl-sub">9,430만 원 안내서 → 실제 통장 유출 1억 4,930만 원 (매몰 1.14억)</text>

        <rect x="148" y="425" width="728" height="128" rx="18" class="wc-blue ink-thin"/>
        <text x="176" y="475" font-size="25.5" class="lbl-blue">② 통장 잔액에서 ‘사장님 대체 인건비’부터 차감!</text>
        <text x="176" y="518" font-size="20.5" class="lbl-sub">월 550만 중 내 몸값 250만 빼면 투자수익은 300만 → 49.8개월 소요</text>

        <rect x="148" y="575" width="728" height="128" rx="18" class="wc-emerald ink-thin"/>
        <text x="176" y="625" font-size="25.5" class="lbl-grn">③ 정보공개서 ‘하위 구간 매출’ &amp; 물류 마진 확인!</text>
        <text x="176" y="668" font-size="20" class="lbl-sub">매출 -10%에도 36개월 이내 회수되는 브랜드만 계약해야 안전!</text>

        <rect x="115" y="780" width="794" height="86" rx="22" class="wc-mint ink"/>
        <text x="512" y="835" text-anchor="middle" font-size="30.5" class="lbl-grn">가맹비 면제 조건보다 ‘차액가맹금·원가율’이 핵심!</text>
        """,
    ),
    "ep08_s3_before_signing_check.jpg": (
        1024,
        1024,
        """
        <ellipse cx="512" cy="895" rx="355" ry="30" class="wc-mint"/>
        <rect x="100" y="115" width="824" height="90" rx="24" class="wc-mint ink"/>
        <text x="512" y="172" text-anchor="middle" font-size="31.5" class="lbl-grn">계약서 도장 찍기 직전 ‘36개월 골든룰’ 판독!</text>

        <rect x="115" y="245" width="378" height="485" rx="24" class="wc-blue ink"/>
        <text x="304" y="308" text-anchor="middle" font-size="26.5" class="lbl-blue">본사 말 vs 현실 검증</text>
        <rect x="145" y="335" width="318" height="150" rx="18" fill="#ffffff" class="ink-thin"/>
        <text x="304" y="392" text-anchor="middle" font-size="22.5" class="lbl-red">홍보 브리핑: 27.1개월</text>
        <text x="304" y="446" text-anchor="middle" font-size="28" class="lbl-blue">실제 현실: 49.8개월!</text>
        <text x="304" y="548" text-anchor="middle" font-size="22" class="lbl-sub">가맹 A안 vs 개인창업 B안</text>
        <text x="304" y="588" text-anchor="middle" font-size="23.5" class="lbl">12개월 비수기까지 비교!</text>
        <rect x="155" y="630" width="298" height="64" rx="16" class="wc-emerald ink-thin"/>
        <text x="304" y="671" text-anchor="middle" font-size="22.5" class="lbl">36개월 이내 회수 확인!</text>

        <rect x="531" y="245" width="378" height="485" rx="24" class="wc-amber ink"/>
        <text x="720" y="308" text-anchor="middle" font-size="26.5" class="lbl">부자생각 창업 시뮬레이터</text>
        <rect x="561" y="335" width="318" height="150" rx="18" fill="#ffffff" class="ink-thin"/>
        <text x="720" y="392" text-anchor="middle" font-size="22" class="lbl-blue">보증금 · 권리금 · 인테리어</text>
        <text x="720" y="446" text-anchor="middle" font-size="26" class="lbl-grn">&amp; 사장 인건비 반영 회수율</text>
        <text x="720" y="548" text-anchor="middle" font-size="22" class="lbl-sub">30대 업종 표준 원가율</text>
        <text x="720" y="588" text-anchor="middle" font-size="23" class="lbl-grn">대출 원리금·세금 통합 계산</text>
        <rect x="571" y="630" width="298" height="64" rx="16" class="wc-mint ink-thin"/>
        <text x="720" y="671" text-anchor="middle" font-size="23" class="lbl-grn">3초 만에 계약 함정 방어</text>

        <rect x="115" y="778" width="794" height="90" rx="24" class="wc-cobalt ink"/>
        <text x="512" y="835" text-anchor="middle" font-size="32" class="lbl">검색창에 ‘부자생각’ · 도장 찍기 전 내 원금 검산!</text>
        """,
    ),
}


def render_all() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        for fname, (w, h, svg_body) in {**LONG05_SVGS, **EP08_SVGS}.items():
            pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
            pg.set_content(wrap_svg(w, h, svg_body), wait_until="networkidle")
            out_path = ASSETS_DIR / fname
            pg.screenshot(path=str(out_path), type="jpeg", quality=95)
            shutil.copy2(out_path, ART_DIR / fname)
            pg.close()
            print(f"[OK Rendered] {fname} ({w}x{h}, {out_path.stat().st_size:,} bytes)")
        b.close()


if __name__ == "__main__":
    render_all()
