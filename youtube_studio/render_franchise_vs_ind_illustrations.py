# -*- coding: utf-8 -*-
"""
Renders 7 Fountain-Pen + Pastel Watercolor Illustrations via Playwright Chromium SVG
for Unified Topic (`2026-12-10`, #1 Voted Topic: Franchise vs Independent 3-Year Net Cash Reversal):
  〈3년 동안 매출을 1억 3천만 원 더 팔았는데 통장 잔고는 왜 졌을까요? — 유명 저가커피 가맹점(월 2,400만) vs 개인카페(월 2,040만), 본사 물류 ‘차액가맹금 8,288만 원’의 역전 실화〉
  - Long09 (16:9 Dual-Zone 1408x768): S01..S04
  - EP12 (9:16 Shorts Square 1024x1024): S1..S3
  - 100% synced with `E.franchiseVsInd({ biz: 'coffee', frSales: 2400, indRatio: 85 })` & `franchise-vs-independent-3year-profit.js`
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
    <feTurbulence type="fractalNoise" baseFrequency="0.032" numOctaves="2" seed="89" result="noise"/>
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


LONG09_SVGS = {
    "long09_s01_sales_win_bank_lose.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 창업 박람회 상담표의 착시 (월매출 2,400만 vs 2,040만) -->
        <ellipse cx="345" cy="658" rx="255" ry="22" class="wc-amber"/>
        <rect x="78" y="88" width="534" height="82" rx="18" class="wc-amber ink"/>
        <text x="345" y="139" text-anchor="middle" font-size="24.5" class="lbl">겉보기 매출 · 가맹점이 매달 360만 원 압승!</text>

        <rect x="94" y="198" width="502" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="94" y="198" width="502" height="54" rx="18" class="wc-slate ink-thin"/>
        <text x="345" y="233" text-anchor="middle" font-size="21" class="lbl-sub">전용 12평 커피 매장 (동일 임대료 · 인건비)</text>

        <text x="120" y="294" font-size="19.5" class="lbl-blue">• 유명 저가커피 가맹점</text>
        <text x="570" y="294" text-anchor="end" font-size="22" class="lbl-blue">월 2,400만 원</text>

        <text x="120" y="344" font-size="19.5" class="lbl-sub">• 내 브랜드 개인카페 (85%)</text>
        <text x="570" y="344" text-anchor="end" font-size="21.5" class="lbl">월 2,040만 원</text>

        <text x="120" y="394" font-size="19.5" class="lbl-sub">• 3년(36개월) 누적 매출 격차</text>
        <text x="570" y="394" text-anchor="end" font-size="22.5" class="lbl-blue">가맹 +1억 2,960만!</text>

        <line x1="120" y1="424" x2="570" y2="424" class="ink-thin"/>
        <text x="120" y="464" font-size="19.5" class="lbl">보증금 뺀 초기 매몰 창업비</text>
        <text x="570" y="464" text-anchor="end" font-size="22" class="lbl-red">8,600만 vs 5,232만</text>

        <rect x="118" y="494" width="454" height="98" rx="16" class="wc-amber ink-thin"/>
        <text x="345" y="534" text-anchor="middle" font-size="19.5" class="lbl">“매출을 1억 3천만 원이나 더 팔았으니</text>
        <text x="345" y="572" text-anchor="middle" font-size="22.5" class="lbl-blue">당연히 가맹점주 통장에 돈이 더 남았겠죠?”</text>

        <!-- RIGHT ZONE: 3년 뒤 실제 통장 잔고 충격 반전! -->
        <ellipse cx="1065" cy="658" rx="255" ry="22" class="wc-coral"/>
        <rect x="782" y="88" width="566" height="82" rx="18" class="wc-coral ink"/>
        <text x="1065" y="139" text-anchor="middle" font-size="24.5" class="lbl-red">3년 뒤 실제 통장 · 매출 적은 개인카페 역전!</text>

        <rect x="808" y="198" width="514" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="808" y="198" width="514" height="54" rx="18" class="wc-mint ink-thin"/>
        <text x="1065" y="233" text-anchor="middle" font-size="21" class="lbl-grn">창업 원금 모두 회수 후 36개월 순현금 잔고</text>

        <text x="834" y="294" font-size="19.5" class="lbl-sub">• 가맹점 3년 회수후 순현금</text>
        <text x="1296" y="294" text-anchor="end" font-size="21.5" class="lbl">1억 2,215만 원</text>

        <text x="834" y="344" font-size="19.5" class="lbl-grn">• 개인카페 3년 회수후 순현금</text>
        <text x="1296" y="344" text-anchor="end" font-size="23" class="lbl-grn">1억 3,377만 원!</text>

        <text x="834" y="394" font-size="19.5" class="lbl-red">• 3년차 간판·리뉴얼(1,500만) 시</text>
        <text x="1296" y="394" text-anchor="end" font-size="22" class="lbl-red">가맹 1억 715만 추락</text>

        <line x1="834" y1="424" x2="1296" y2="424" class="ink-thin"/>
        <text x="834" y="464" font-size="19.5" class="lbl">개인카페 통장 잔고 우위</text>
        <text x="1296" y="464" text-anchor="end" font-size="23" class="lbl-grn">+1,162만 ~ +2,662만!</text>

        <rect x="834" y="494" width="462" height="98" rx="16" class="wc-coral ink-thin"/>
        <text x="1065" y="534" text-anchor="middle" font-size="19.5" class="lbl">1억 3천만 원 더 팔아 번 이익은 대체 어디로?</text>
        <text x="1065" y="572" text-anchor="middle" font-size="22.5" class="lbl-red">초기 시공비 + 본사 물류마진 8,288만 원 증발!</text>
        """,
    ),
    "long09_s02_hidden_8288m_drain.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: “로열티 월 25만 원뿐” 뒤에 숨은 차액가맹금 -->
        <ellipse cx="345" cy="658" rx="255" ry="22" class="wc-coral"/>
        <rect x="78" y="88" width="534" height="82" rx="18" class="wc-coral ink"/>
        <text x="345" y="139" text-anchor="middle" font-size="24" class="lbl-red">함정 ① “로열티 25만 원뿐” 뒤의 차액가맹금!</text>

        <rect x="94" y="198" width="502" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="94" y="198" width="502" height="54" rx="18" class="wc-coral ink-thin"/>
        <text x="345" y="233" text-anchor="middle" font-size="21" class="lbl-red">원두 · 시럽 · 컵홀더 필수물류에 붙는 숨은 마진</text>

        <text x="120" y="294" font-size="19.5" class="lbl-sub">• 눈에 보이는 월 로열티·광고비</text>
        <text x="570" y="294" text-anchor="end" font-size="21" class="lbl">월 40만 원</text>

        <text x="120" y="344" font-size="19.5" class="lbl-red">• 가맹 본사 필수물류 원가율</text>
        <text x="570" y="344" text-anchor="end" font-size="21.5" class="lbl-red">38% (월 912만)</text>

        <text x="120" y="394" font-size="19.5" class="lbl-grn">• 개인 로스터리 직거래 원가율</text>
        <text x="570" y="394" text-anchor="end" font-size="21.5" class="lbl-grn">31% (7%p 절감!)</text>

        <line x1="120" y1="424" x2="570" y2="424" class="ink-thin"/>
        <text x="120" y="464" font-size="19.5" class="lbl">매달 더 내는 숨은 물류비</text>
        <text x="570" y="464" text-anchor="end" font-size="24" class="lbl-red">월 168만 원 유출!</text>

        <rect x="118" y="494" width="454" height="98" rx="16" class="wc-amber ink-thin"/>
        <text x="345" y="534" text-anchor="middle" font-size="19.5" class="lbl">로열티 25만 원만 보고 계약하지만</text>
        <text x="345" y="572" text-anchor="middle" font-size="22" class="lbl-red">발주서마다 매달 168만 원씩 본사로 이전!</text>

        <!-- RIGHT ZONE: 출발선부터 3,368만 원 벌어지는 초기 매몰 창업비 -->
        <ellipse cx="1065" cy="658" rx="255" ry="22" class="wc-blue"/>
        <rect x="782" y="88" width="566" height="82" rx="18" class="wc-blue ink"/>
        <text x="1065" y="139" text-anchor="middle" font-size="24" class="lbl-blue">함정 ② 출발선에서 3,368만 원 차이 나는 원금!</text>

        <rect x="808" y="198" width="514" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="808" y="198" width="514" height="54" rx="18" class="wc-blue ink-thin"/>
        <text x="1065" y="233" text-anchor="middle" font-size="21" class="lbl-blue">보증금 제외 ‘영업으로 건져야 할 매몰 창업비’</text>

        <text x="834" y="294" font-size="19.5" class="lbl-red">• 가맹 소멸성 가맹비 + 교육비</text>
        <text x="1296" y="294" text-anchor="end" font-size="21" class="lbl-red">800만 원</text>

        <text x="834" y="344" font-size="19.5" class="lbl-sub">• 가맹 지정 인테리어·설비</text>
        <text x="1296" y="344" text-anchor="end" font-size="21.5" class="lbl-red">7,800만 (합 8,600만)</text>

        <text x="834" y="394" font-size="19.5" class="lbl-grn">• 개인 분리시공 − 키오스크 국비</text>
        <text x="1296" y="394" text-anchor="end" font-size="22" class="lbl-grn">5,232만 원!</text>

        <line x1="834" y1="424" x2="1296" y2="424" class="ink-thin"/>
        <text x="834" y="464" font-size="19.5" class="lbl">3년 본사 귀속 누적 총비용</text>
        <text x="1296" y="464" text-anchor="end" font-size="24" class="lbl-red">총 8,288만 원!</text>

        <rect x="834" y="494" width="462" height="98" rx="16" class="wc-mint ink-thin"/>
        <text x="1065" y="534" text-anchor="middle" font-size="19.5" class="lbl">개인매장은 아낀 3,368만 원 중 450만 원만</text>
        <text x="1065" y="572" text-anchor="middle" font-size="22.5" class="lbl-grn">초기 플레이스·단골 마케팅에 써도 본전 단축!</text>
        """,
    ),
    "long09_s03_36month_reversal_table.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 원금회수 개월 수 비교 (14.9개월 vs 10.1개월) & 손익분기 매출 법칙 -->
        <ellipse cx="345" cy="658" rx="255" ry="22" class="wc-mint"/>
        <rect x="78" y="88" width="534" height="82" rx="18" class="wc-mint ink"/>
        <text x="345" y="139" text-anchor="middle" font-size="24" class="lbl-grn">원금회수 속도 · 개인매장이 4.8개월 먼저 탈출!</text>

        <rect x="94" y="198" width="502" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="94" y="198" width="502" height="54" rx="18" class="wc-mint ink-thin"/>
        <text x="345" y="233" text-anchor="middle" font-size="21" class="lbl-grn">일반과세 부가세까지 다 뺀 진짜 회수 성적표</text>

        <text x="120" y="294" font-size="19.5" class="lbl-sub">• 가맹점 월 순수익 / 회수기간</text>
        <text x="570" y="294" text-anchor="end" font-size="20.5" class="lbl">578만 / 14.9개월</text>

        <text x="120" y="344" font-size="19.5" class="lbl-grn">• 개인카페 월 순수익 / 회수기간</text>
        <text x="570" y="344" text-anchor="end" font-size="21.5" class="lbl-grn">517만 / 10.1개월!</text>

        <text x="120" y="394" font-size="19.5" class="lbl-blue">• 개인 역전 시작 매출 분기점</text>
        <text x="570" y="394" text-anchor="end" font-size="21.5" class="lbl-blue">가맹의 83.2% 이상!</text>

        <line x1="120" y1="424" x2="570" y2="424" class="ink-thin"/>
        <text x="120" y="464" font-size="19.5" class="lbl">가맹 본전 뽑는 매출 법칙</text>
        <text x="570" y="464" text-anchor="end" font-size="23.5" class="lbl-red">개인 대비 1.2배↑ 필수!</text>

        <rect x="118" y="494" width="454" height="98" rx="16" class="wc-emerald ink-thin"/>
        <text x="345" y="534" text-anchor="middle" font-size="19.5" class="lbl">같은 골목에 저가 브랜드가 4~5개 겹쳐서</text>
        <text x="345" y="572" text-anchor="middle" font-size="22" class="lbl-blue">1.2배 매출 격차가 안 나오면 개인창업이 유리!</text>

        <!-- RIGHT ZONE: 치킨·배달 업종은 더 극적! (80%만 팔아도 +2,296만 원 역전) -->
        <ellipse cx="1065" cy="658" rx="255" ry="22" class="wc-amber"/>
        <rect x="782" y="88" width="566" height="82" rx="18" class="wc-amber ink"/>
        <text x="1065" y="139" text-anchor="middle" font-size="24" class="lbl">치킨·배달 15평 · 매출 80%만 팔아도 개인 완승!</text>

        <rect x="808" y="198" width="514" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="808" y="198" width="514" height="54" rx="18" class="wc-amber ink-thin"/>
        <text x="1065" y="233" text-anchor="middle" font-size="21" class="lbl">물류원가(46%) + 배달앱 수수료(14%) 이중 공제</text>

        <text x="834" y="294" font-size="19.5" class="lbl-sub">• 가맹 치킨 (월 3,200만)</text>
        <text x="1296" y="294" text-anchor="end" font-size="21" class="lbl">3년 잔고 1.25억</text>

        <text x="834" y="344" font-size="19.5" class="lbl-grn">• 개인 치킨 (월 2,560만)</text>
        <text x="1296" y="344" text-anchor="end" font-size="22" class="lbl-grn">3년 잔고 1.48억!</text>

        <text x="834" y="394" font-size="19.5" class="lbl-red">• 3년 본사 물류·로열티</text>
        <text x="1296" y="394" text-anchor="end" font-size="22" class="lbl-red">총 1억 3,900만 원!</text>

        <line x1="834" y1="424" x2="1296" y2="424" class="ink-thin"/>
        <text x="834" y="464" font-size="19.5" class="lbl">2.3억 덜 판 개인치킨 잔고</text>
        <text x="1296" y="464" text-anchor="end" font-size="24" class="lbl-grn">+2,296만 원 역전승!</text>

        <rect x="834" y="494" width="462" height="98" rx="16" class="wc-coral ink-thin"/>
        <text x="1065" y="534" text-anchor="middle" font-size="19.5" class="lbl">본사 물류마진과 배달 수수료가 겹치는 업종일수록</text>
        <text x="1065" y="572" text-anchor="middle" font-size="22.5" class="lbl-red">외형 매출 착시에 절대 속으면 안 됩니다!</text>
        """,
    ),
    "long09_s04_disclosure_3checks.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 계약 도장 찍기 14일 전 공정위 정보공개서 필수 3대 체크 -->
        <ellipse cx="345" cy="658" rx="255" ry="22" class="wc-blue"/>
        <rect x="78" y="88" width="534" height="82" rx="18" class="wc-blue ink"/>
        <text x="345" y="139" text-anchor="middle" font-size="24" class="lbl-blue">도장 찍기 전 ‘정보공개서’ 필수 확인 숫자 3개</text>

        <rect x="94" y="198" width="502" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="94" y="198" width="502" height="54" rx="18" class="wc-blue ink-thin"/>
        <text x="345" y="233" text-anchor="middle" font-size="21" class="lbl-blue">영업사원 브로셔 말고 공정위 공식 등록 수치!</text>

        <rect x="118" y="272" width="454" height="96" rx="14" class="wc-mint ink-thin"/>
        <text x="138" y="308" font-size="20" class="lbl-grn">① 내 창업 시·도 지역 ‘평당 평균 매출액’</text>
        <text x="138" y="344" font-size="18" class="lbl-sub">전국 상위 매장 평균 왜곡을 반드시 걷어내고 대입</text>

        <rect x="118" y="382" width="454" height="96" rx="14" class="wc-amber ink-thin"/>
        <text x="138" y="418" font-size="20" class="lbl">② 가맹점당 ‘평균 차액가맹금 비율(%)’</text>
        <text x="138" y="454" font-size="18" class="lbl-sub">로열티 0원이어도 매출의 6~10% 물류마진 숨어 있는지 확인</text>

        <rect x="118" y="492" width="454" height="98" rx="14" class="wc-slate ink-thin"/>
        <text x="138" y="528" font-size="20" class="lbl-blue">③ 평당 인테리어 단가 &amp; 자체 시공 감리비</text>
        <text x="138" y="564" font-size="18" class="lbl-sub">일반 시공 대비 평당 100만↑ 과다 여부 및 리뉴얼 주기 체크</text>

        <!-- RIGHT ZONE: 부자생각 프랜차이즈 vs 개인 3년 비교 시뮬레이터 -->
        <ellipse cx="1065" cy="658" rx="255" ry="22" class="wc-mint"/>
        <rect x="782" y="88" width="566" height="82" rx="18" class="wc-mint ink"/>
        <text x="1065" y="139" text-anchor="middle" font-size="24" class="lbl-grn">내 업종 3년 통장 잔고 · 5초 만에 정면 비교!</text>

        <rect x="808" y="198" width="514" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="808" y="198" width="514" height="54" rx="18" class="wc-emerald ink-thin"/>
        <text x="1065" y="233" text-anchor="middle" font-size="19.5" class="lbl">boozathink.com · 프랜차이즈 vs 개인 3년 비교기</text>

        <rect x="834" y="274" width="462" height="66" rx="14" class="wc-slate ink-thin"/>
        <text x="854" y="315" font-size="19.5" class="lbl">커피 · 치킨 · 한식 · 무인 업종 표준값 원클릭 세팅</text>

        <rect x="834" y="354" width="462" height="66" rx="14" class="wc-blue ink-thin"/>
        <text x="854" y="395" font-size="19.5" class="lbl-blue">차액가맹금 · 로열티 · 부가세 뺀 36개월 잔고 그래프</text>

        <rect x="834" y="434" width="462" height="66" rx="14" class="wc-mint ink-thin"/>
        <text x="854" y="475" font-size="19.5" class="lbl-grn">간판값 본전 뽑는 ‘최소 역전 월매출’ 자동 역산</text>

        <rect x="834" y="514" width="462" height="80" rx="14" fill="#1d4ed8" class="ink-thin"/>
        <text x="1065" y="548" text-anchor="middle" font-size="20.5" font-weight="900" fill="#ffffff">검색창에 ‘부자생각’ · boozathink.com</text>
        <text x="1065" y="578" text-anchor="middle" font-size="18.5" font-weight="800" fill="#fde047">가맹 계약서 서명 전 A안 vs B안 3년 잔고부터 확인!</text>
        """,
    ),
}

EP12_SVGS = {
    "ep12_s1_130m_more_sales_lost.jpg": (
        1024,
        1024,
        """
        <ellipse cx="512" cy="924" rx="390" ry="26" class="wc-coral"/>
        <rect x="72" y="68" width="880" height="106" rx="24" class="wc-coral ink"/>
        <text x="512" y="133" text-anchor="middle" font-size="33" class="lbl-red">매출 1.3억 더 팔았는데 통장은 졌다?!</text>

        <!-- Franchise Card -->
        <rect x="72" y="208" width="420" height="492" rx="24" fill="#ffffff" class="ink"/>
        <rect x="72" y="208" width="420" height="72" rx="22" class="wc-blue ink-thin"/>
        <text x="282" y="254" text-anchor="middle" font-size="25" class="lbl-blue">유명 저가커피 가맹점</text>

        <text x="104" y="334" font-size="21.5" class="lbl-sub">• 월 평균 매출: 2,400만 원</text>
        <text x="104" y="390" font-size="21.5" class="lbl-red">• 초기 매몰비: 8,600만 원</text>
        <text x="104" y="446" font-size="21.5" class="lbl-red">• 본사 물류원가: 38%</text>

        <rect x="100" y="510" width="364" height="154" rx="20" class="wc-slate ink-thin"/>
        <text x="282" y="560" text-anchor="middle" font-size="21" class="lbl-sub">원금회수 14.9개월 · 3년 잔고</text>
        <text x="282" y="612" text-anchor="middle" font-size="30" class="lbl">1억 2,215만 원</text>
        <text x="282" y="646" text-anchor="middle" font-size="18.5" class="lbl-red">(리뉴얼 1,500만 시 1억 715만)</text>

        <!-- Independent Card -->
        <rect x="532" y="208" width="420" height="492" rx="24" fill="#ffffff" class="ink"/>
        <rect x="532" y="208" width="420" height="72" rx="22" class="wc-mint ink-thin"/>
        <text x="742" y="254" text-anchor="middle" font-size="25" class="lbl-grn">내 브랜드 개인카페 (85%)</text>

        <text x="564" y="334" font-size="21.5" class="lbl-sub">• 월 평균 매출: 2,040만 원</text>
        <text x="564" y="390" font-size="21.5" class="lbl-grn">• 초기 매몰비: 5,232만 원</text>
        <text x="564" y="446" font-size="21.5" class="lbl-grn">• 직거래 원가율: 31%</text>

        <rect x="560" y="510" width="364" height="154" rx="20" class="wc-mint ink-thin"/>
        <text x="742" y="560" text-anchor="middle" font-size="21" class="lbl-grn">원금회수 10.1개월 · 3년 잔고</text>
        <text x="742" y="612" text-anchor="middle" font-size="31" class="lbl-grn">1억 3,377만 원!</text>
        <text x="742" y="646" text-anchor="middle" font-size="19" class="lbl-blue">최대 +2,662만 원 역전승!</text>

        <rect x="72" y="738" width="880" height="142" rx="24" class="wc-amber ink"/>
        <text x="512" y="794" text-anchor="middle" font-size="25.5" class="lbl">3년간 매출을 1억 2,960만 원 덜 팔았는데도</text>
        <text x="512" y="846" text-anchor="middle" font-size="30" class="lbl-blue">통장에 실제로 남은 돈은 개인카페가 이겼습니다!</text>
        """,
    ),
    "ep12_s2_logistics_margin_secret.jpg": (
        1024,
        1024,
        """
        <ellipse cx="512" cy="924" rx="390" ry="26" class="wc-blue"/>
        <rect x="72" y="64" width="880" height="102" rx="24" class="wc-blue ink"/>
        <text x="512" y="127" text-anchor="middle" font-size="32" class="lbl-blue">8,288만 원이 증발한 3가지 진짜 이유</text>

        <!-- Reason 1 -->
        <rect x="72" y="196" width="880" height="214" rx="22" fill="#ffffff" class="ink"/>
        <rect x="98" y="218" width="228" height="48" rx="16" class="wc-coral ink-thin"/>
        <text x="212" y="250" text-anchor="middle" font-size="22" class="lbl-red">원인 1 · 초기 매몰비</text>
        <text x="346" y="251" font-size="24.5" class="lbl">출발선에서 3,368만 원 더 쓰고 시작!</text>
        <text x="104" y="308" font-size="21.5" class="lbl-sub">• 가맹·교육비 800만 + 지정 인테리어 7,800만 = 8,600만</text>
        <text x="104" y="362" font-size="23" class="lbl-grn">→ 개인 분리시공 + 키오스크 국비보조 시 5,232만 원!</text>

        <!-- Reason 2 -->
        <rect x="72" y="432" width="880" height="214" rx="22" fill="#ffffff" class="ink"/>
        <rect x="98" y="454" width="228" height="48" rx="16" class="wc-amber ink-thin"/>
        <text x="212" y="486" text-anchor="middle" font-size="22" class="lbl">원인 2 · 차액가맹금</text>
        <text x="346" y="487" font-size="24.5" class="lbl">“로열티 25만 원” 뒤에 숨은 월 168만 원!</text>
        <text x="104" y="544" font-size="21.5" class="lbl-sub">• 원두·시럽·컵 본사 필수물류 원가율 38% vs 직거래 31%</text>
        <text x="104" y="598" font-size="23" class="lbl-red">→ 발주할 때마다 3년간 본사로 총 8,288만 원 이전!</text>

        <!-- Reason 3 -->
        <rect x="72" y="668" width="880" height="214" rx="22" fill="#ffffff" class="ink"/>
        <rect x="98" y="690" width="228" height="48" rx="16" class="wc-mint ink-thin"/>
        <text x="212" y="722" text-anchor="middle" font-size="22" class="lbl-grn">원인 3 · 치킨은 더 심함</text>
        <text x="346" y="723" font-size="24.5" class="lbl">치킨 배달은 매출 80%만 팔아도 개인 역전!</text>
        <text x="104" y="780" font-size="21.5" class="lbl-sub">• 물류원가 46% + 배달수수료 14% 이중 공제 구조</text>
        <text x="104" y="834" font-size="23" class="lbl-grn">→ 3년간 2.3억 덜 판 개인치킨이 +2,296만 원 승리!</text>
        """,
    ),
    "ep12_s3_5sec_brand_vs_solo.jpg": (
        1024,
        1024,
        """
        <ellipse cx="512" cy="918" rx="370" ry="24" class="wc-mint"/>
        <rect x="72" y="74" width="880" height="108" rx="24" class="wc-mint ink"/>
        <text x="512" y="140" text-anchor="middle" font-size="32" class="lbl-grn">가맹 도장 찍기 전 5초 만에 3년 잔고 판독!</text>

        <rect x="92" y="218" width="840" height="516" rx="26" fill="#ffffff" class="ink"/>
        <rect x="92" y="218" width="840" height="74" rx="24" class="wc-blue ink-thin"/>
        <text x="512" y="265" text-anchor="middle" font-size="25.5" class="lbl-blue">부자생각 프랜차이즈 vs 개인 독립매장 3년 비교기</text>

        <rect x="132" y="322" width="760" height="90" rx="18" class="wc-slate ink-thin"/>
        <text x="164" y="377" font-size="25" class="lbl">✔ 커피 · 치킨 · 한식 · 무인 업종 표준값 즉시 비교</text>

        <rect x="132" y="432" width="760" height="90" rx="18" class="wc-amber ink-thin"/>
        <text x="164" y="487" font-size="25" class="lbl">✔ 차액가맹금 · 로열티 · 부가세 뺀 36개월 실수령</text>

        <rect x="132" y="542" width="760" height="90" rx="18" class="wc-mint ink-thin"/>
        <text x="164" y="597" font-size="25" class="lbl-grn">✔ 간판값 본전 뽑는 ‘최소 역전 월매출’ 자동 역산</text>

        <text x="512" y="694" text-anchor="middle" font-size="22.5" class="lbl-sub">회원가입 없이 슬라이더로 내 지역 정보공개서 숫자 대입</text>

        <rect x="92" y="766" width="840" height="122" rx="24" fill="#1d4ed8" class="ink"/>
        <text x="512" y="818" text-anchor="middle" font-size="29" font-weight="900" fill="#ffffff">검색창에 ‘부자생각’ · boozathink.com</text>
        <text x="512" y="862" text-anchor="middle" font-size="23.5" font-weight="800" fill="#fde047">계약서 도장 찍기 전 3년 뒤 통장 잔고부터 비교하세요!</text>
        """,
    ),
}


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    ART_DIR.mkdir(parents=True, exist_ok=True)
    all_jobs = list(LONG09_SVGS.items()) + list(EP12_SVGS.items())
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for fname, (w, h, svg_inner) in all_jobs:
            page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
            page.set_content(wrap_svg(w, h, svg_inner), wait_until="networkidle")
            out_path = ASSETS_DIR / fname
            page.screenshot(path=str(out_path), type="jpeg", quality=94)
            page.close()
            shutil.copy2(out_path, ART_DIR / fname)
            print(f"  [OK] {fname} ({w}x{h}, {out_path.stat().st_size:,} bytes)")
        browser.close()


if __name__ == "__main__":
    main()
