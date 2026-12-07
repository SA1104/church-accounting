# -*- coding: utf-8 -*-
"""
Renders 7 Fountain-Pen + Pastel Watercolor Illustrations via Playwright Chromium SVG
for Unified Topic (`2026-12-07`, Viral News Hook '16.7개월 폐업 지연' × Closure Order Reversal):
  〈적자 가게 접는데 당장 5,880만 원을 내놓으라고요? — 폐업 전 ‘순서’ 딱 하나 바꿨더니 철거비 600만 원 지원받고 보증대출 5천만 원을 15년 천천히 갚게 된 실제 절차〉
  - Long08 (16:9 Dual-Zone 1408x768): S01..S04
  - EP11 (9:16 Shorts Square 1024x1024): S1..S3
  - 100% synced with `hope-return-package-closure.js` & `policy-changes.js` (`koreg-switch-15yr-extension`)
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
    <feTurbulence type="fractalNoise" baseFrequency="0.032" numOctaves="2" seed="73" result="noise"/>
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
LONG08_SVGS = {
    "long08_s01_zombie_closure_trap.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 16.7개월 ‘폐업 지연’의 비극 (못 닫아서 쌓이는 4,175만 적자) -->
        <ellipse cx="345" cy="658" rx="255" ry="22" class="wc-amber"/>
        <rect x="78" y="88" width="534" height="82" rx="18" class="wc-amber ink"/>
        <text x="345" y="139" text-anchor="middle" font-size="24.5" class="lbl">폐업 결심 후 실제 문 닫기까지 ‘평균 16.7개월’</text>

        <rect x="94" y="198" width="502" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="94" y="198" width="502" height="54" rx="18" class="wc-slate ink-thin"/>
        <text x="345" y="233" text-anchor="middle" font-size="21" class="lbl-sub">왜 적자 가게 문을 당장 못 닫고 버틸까?</text>

        <text x="120" y="292" font-size="19.5" class="lbl-sub">• 24평 식당 원상복구 철거비</text>
        <text x="570" y="292" text-anchor="end" font-size="21" class="lbl-red">880만 원 (VAT포함)</text>

        <text x="120" y="342" font-size="19.5" class="lbl-sub">• 지역신보 보증부 대출 잔액</text>
        <text x="570" y="342" text-anchor="end" font-size="21" class="lbl-red">5,000만 원</text>

        <text x="120" y="392" font-size="19.5" class="lbl-red">• 폐업 즉시 요구받을까 두려운 돈</text>
        <text x="570" y="392" text-anchor="end" font-size="22.5" class="lbl-red">합계 5,880만 원!</text>

        <line x1="120" y1="422" x2="570" y2="422" class="ink-thin"/>
        <text x="120" y="462" font-size="19.5" class="lbl">16.7개월 버틸 시 누적 적자</text>
        <text x="570" y="462" text-anchor="end" font-size="23.5" class="lbl-red">-4,175만 추가손실!</text>

        <rect x="118" y="492" width="454" height="100" rx="16" class="wc-coral ink-thin"/>
        <text x="345" y="532" text-anchor="middle" font-size="19.5" class="lbl">목돈 무서워 결정을 미루는 사이</text>
        <text x="345" y="570" text-anchor="middle" font-size="22.5" class="lbl-red">보증금과 퇴직 종잣돈까지 전부 녹아내림!</text>

        <!-- RIGHT ZONE: 90%가 당하는 최악의 폐업 순서 (선철거 · 연체 후 방문) -->
        <ellipse cx="1065" cy="658" rx="255" ry="22" class="wc-coral"/>
        <rect x="782" y="88" width="566" height="82" rx="18" class="wc-coral ink"/>
        <text x="1065" y="139" text-anchor="middle" font-size="24.5" class="lbl-red">최악의 실수 · 이 순서로 접으면 지원금 0원!</text>

        <rect x="808" y="198" width="514" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="808" y="198" width="514" height="54" rx="18" class="wc-coral ink-thin"/>
        <text x="1065" y="233" text-anchor="middle" font-size="21.5" class="lbl-red">절대 따라 하면 안 되는 ‘거꾸로 폐업’ 3단계</text>

        <rect x="834" y="272" width="462" height="72" rx="14" class="wc-slate ink-thin"/>
        <text x="854" y="316" font-size="19.5" class="lbl-red">❌ 1. 건물주 재촉에 철거업자부터 불러 공사 완료</text>

        <rect x="834" y="358" width="462" height="72" rx="14" class="wc-slate ink-thin"/>
        <text x="854" y="402" font-size="19.5" class="lbl-red">❌ 2. 홈택스 폐업신고 먼저 누른 뒤 지원금 검색</text>

        <rect x="834" y="444" width="462" height="72" rx="14" class="wc-slate ink-thin"/>
        <text x="854" y="488" font-size="19.5" class="lbl-red">❌ 3. 이자 출금일 넘겨 ‘연체 찍힌 뒤’ 재단 방문</text>

        <rect x="834" y="530" width="462" height="68" rx="14" class="wc-coral ink-thin"/>
        <text x="1065" y="572" text-anchor="middle" font-size="21.5" class="lbl-red">결과: 철거비 600만 탈락 + 15년 분할 불가!</text>
        """,
    ),
    "long08_s02_demolition_600_first.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 정석 1단계 — 철거 착공 전 희망리턴패키지 사전 승인! -->
        <ellipse cx="345" cy="658" rx="255" ry="22" class="wc-blue"/>
        <rect x="78" y="88" width="534" height="82" rx="18" class="wc-blue ink"/>
        <text x="345" y="139" text-anchor="middle" font-size="24.5" class="lbl-blue">정석 순서 ① 망치 대기 전 ‘희망리턴’ 사전 승인!</text>

        <rect x="94" y="198" width="502" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="94" y="198" width="502" height="54" rx="18" class="wc-blue ink-thin"/>
        <text x="345" y="233" text-anchor="middle" font-size="21" class="lbl-blue">점포철거비 최대 600만 원 받는 필수 순서</text>

        <text x="120" y="292" font-size="19.5" class="lbl-sub">• 요건: 60일 이상 운영 · 유상 임차</text>
        <text x="570" y="292" text-anchor="end" font-size="20" class="lbl-blue">자가점포 제외</text>

        <text x="120" y="342" font-size="19.5" class="lbl-grn">① 철거 비교견적서만 먼저 발급</text>
        <text x="570" y="342" text-anchor="end" font-size="20" class="lbl-grn">착공 절대 금지!</text>

        <text x="120" y="392" font-size="19.5" class="lbl-blue">② 소상공인24 접수 · 현장 확인</text>
        <text x="570" y="392" text-anchor="end" font-size="20" class="lbl-blue">사전 승인 완료</text>

        <text x="120" y="442" font-size="19.5" class="lbl-sub">③ 승인 후 철거 · 전후 사진 정산</text>
        <text x="570" y="442" text-anchor="end" font-size="20.5" class="lbl-grn">최대 600만 지급</text>

        <rect x="118" y="486" width="454" height="104" rx="16" class="wc-amber ink-thin"/>
        <text x="345" y="528" text-anchor="middle" font-size="19.5" class="lbl">건물주가 “빨리 비워달라” 재촉하더라도</text>
        <text x="345" y="568" text-anchor="middle" font-size="22.5" class="lbl-red">반드시 현장 실사 승인 떨어진 뒤 철거 시작!</text>

        <!-- RIGHT ZONE: 24평 식당 철거비 880만 → 실자부담 280만 (1.1개월 회수!) -->
        <ellipse cx="1065" cy="658" rx="255" ry="22" class="wc-mint"/>
        <rect x="782" y="88" width="566" height="82" rx="18" class="wc-mint ink"/>
        <text x="1065" y="139" text-anchor="middle" font-size="24.5" class="lbl-grn">원 단위 계산 · 880만 원 철거비가 280만 원으로!</text>

        <rect x="808" y="198" width="514" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="808" y="198" width="514" height="54" rx="18" class="wc-mint ink-thin"/>
        <text x="1065" y="233" text-anchor="middle" font-size="21" class="lbl-grn">전용 24평 식당 (견적 공급가 800만 가정)</text>

        <text x="834" y="294" font-size="19.5" class="lbl-sub">• 철거 견적 총액 (VAT 80만 포함)</text>
        <text x="1296" y="294" text-anchor="end" font-size="21" class="lbl">880만 원</text>

        <text x="834" y="344" font-size="19.5" class="lbl-grn">• 희망리턴 국비 지원 (한도 최대)</text>
        <text x="1296" y="344" text-anchor="end" font-size="22" class="lbl-grn">-600만 원 지원!</text>

        <text x="834" y="394" font-size="19.5" class="lbl-blue">• 사장님 실제 자부담 (잔액+VAT)</text>
        <text x="1296" y="394" text-anchor="end" font-size="22.5" class="lbl-blue">단 280만 원</text>

        <line x1="834" y1="424" x2="1296" y2="424" class="ink-thin"/>
        <text x="834" y="464" font-size="20.5" class="lbl">월 250만 적자 멈추는 손익분기</text>
        <text x="1296" y="464" text-anchor="end" font-size="24.5" class="lbl-grn">단 1.1개월 회수!</text>

        <rect x="834" y="494" width="462" height="98" rx="16" class="wc-emerald ink-thin"/>
        <text x="1065" y="534" text-anchor="middle" font-size="19.5" class="lbl">원상복구를 국비로 깔끔히 끝내므로</text>
        <text x="1065" y="572" text-anchor="middle" font-size="23" class="lbl-blue">남은 상가 임차보증금도 깎이지 않고 보호!</text>
        """,
    ),
    "long08_s03_15yr_guarantee_relief.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 과거 기준 (폐업 일시상환 공포 & 종전 7년 분할 부담) -->
        <ellipse cx="345" cy="658" rx="255" ry="22" class="wc-slate"/>
        <rect x="78" y="88" width="534" height="82" rx="18" class="wc-slate ink"/>
        <text x="345" y="139" text-anchor="middle" font-size="24.5" class="lbl-sub">과거 기준 · 월 69만 원 상환 + 보증료 본인 부담</text>

        <rect x="94" y="198" width="502" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="94" y="198" width="502" height="54" rx="18" class="wc-amber ink-thin"/>
        <text x="345" y="233" text-anchor="middle" font-size="21" class="lbl">보증재단 5,000만 원 종전 폐업 브릿지 기준</text>

        <text x="120" y="294" font-size="19.5" class="lbl-red">• 특례 미신청 · 연체 후 폐업 시</text>
        <text x="570" y="294" text-anchor="end" font-size="20.5" class="lbl-red">5,000만 일시상환!</text>

        <text x="120" y="344" font-size="19.5" class="lbl-sub">• 종전 브릿지 최대 분할 기간</text>
        <text x="570" y="344" text-anchor="end" font-size="21" class="lbl">최대 7년</text>
        <line x1="472" y1="337" x2="572" y2="337" class="red-pen"/>

        <text x="120" y="394" font-size="19.5" class="lbl-sub">• 폐업 직후 매달 갚을 원리금</text>
        <text x="570" y="394" text-anchor="end" font-size="21.5" class="lbl-red">월 약 68.8만 원</text>

        <line x1="120" y1="424" x2="570" y2="424" class="ink-thin"/>
        <text x="120" y="464" font-size="19.5" class="lbl-sub">매년 보증료 (연 0.9% 가정)</text>
        <text x="570" y="464" text-anchor="end" font-size="22" class="lbl-red">연 45만 본인부담</text>

        <rect x="118" y="494" width="454" height="98" rx="16" class="wc-coral ink-thin"/>
        <text x="345" y="534" text-anchor="middle" font-size="19.5" class="lbl">가게 닫고 소득이 끊긴 첫 1~2년 동안</text>
        <text x="345" y="572" text-anchor="middle" font-size="22.5" class="lbl-red">매달 70만 원씩 내기가 버거워 재기 포기!</text>

        <!-- RIGHT ZONE: 현재 개편 기준 — 정석 2단계 연체 전 15년 특례보증! -->
        <ellipse cx="1065" cy="658" rx="255" ry="22" class="wc-mint"/>
        <rect x="782" y="88" width="566" height="82" rx="18" class="wc-mint ink"/>
        <text x="1065" y="139" text-anchor="middle" font-size="24" class="lbl-grn">정석 순서 ② 연체 전 신청 시 ‘15년 분할+보증료 0원’!</text>

        <rect x="808" y="198" width="514" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="808" y="198" width="514" height="54" rx="18" class="wc-mint ink-thin"/>
        <text x="1065" y="233" text-anchor="middle" font-size="21" class="lbl-grn">전국 17개 지역신보 개편 폐업자 특례보증</text>

        <text x="834" y="294" font-size="19.5" class="lbl-grn">• 상환 기간 대폭 연장 (7년 →)</text>
        <text x="1296" y="294" text-anchor="end" font-size="22" class="lbl-grn">최대 15년 (2배↑!)</text>

        <text x="834" y="344" font-size="19.5" class="lbl-blue">• 앞 2년 거치기간 월 납입액</text>
        <text x="1296" y="344" text-anchor="end" font-size="22" class="lbl-blue">월 약 14.6만 (이자만)</text>

        <text x="834" y="394" font-size="19.5" class="lbl-sub">• 이후 13년 분할상환 월 원리금</text>
        <text x="1296" y="394" text-anchor="end" font-size="21.5" class="lbl-grn">월 약 39.9만 원</text>

        <line x1="834" y1="424" x2="1296" y2="424" class="ink-thin"/>
        <text x="834" y="464" font-size="20.5" class="lbl">고객 부담 보증료</text>
        <text x="1296" y="464" text-anchor="end" font-size="24.5" class="lbl-grn">0원 (정부 전액지원!)</text>

        <rect x="834" y="494" width="462" height="98" rx="16" class="wc-emerald ink-thin"/>
        <text x="1065" y="534" text-anchor="middle" font-size="19.5" class="lbl">절대 조건: 단 하루라도 연체·체납 찍히기 전에</text>
        <text x="1065" y="572" text-anchor="middle" font-size="23" class="lbl-blue">만기 30일 전 · 폐업 전 보증드림 먼저 접수!</text>
        """,
    ),
    "long08_s04_comeback_shield_check.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 정석 3단계 — 노란우산 압류방지 수령 & 폐업 다음달 25일 세무 마감 -->
        <ellipse cx="345" cy="658" rx="255" ry="22" class="wc-blue"/>
        <rect x="78" y="88" width="534" height="82" rx="18" class="wc-blue ink"/>
        <text x="345" y="139" text-anchor="middle" font-size="24.5" class="lbl-blue">정석 순서 ③ 재기 종잣돈 지키는 마지막 3가지</text>

        <rect x="94" y="198" width="502" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="94" y="198" width="502" height="54" rx="18" class="wc-blue ink-thin"/>
        <text x="345" y="233" text-anchor="middle" font-size="21" class="lbl-blue">폐업신고 직후 반드시 챙길 돈과 기한</text>

        <rect x="120" y="272" width="450" height="96" rx="15" class="wc-mint ink-thin"/>
        <text x="142" y="310" font-size="19.5" class="lbl-grn">① 노란우산 ‘폐업 사유’ 공제금 청구</text>
        <text x="142" y="348" font-size="18.5" class="lbl-sub">압류방지 희망통장 + 저율 퇴직소득세</text>

        <rect x="120" y="384" width="450" height="96" rx="15" class="wc-amber ink-thin"/>
        <text x="142" y="422" font-size="19.5" class="lbl">② 폐업 다음 달 25일 부가세 확정신고</text>
        <text x="142" y="460" font-size="18.5" class="lbl-sub">사업정리 컨설팅 연계해 가산세 차단</text>

        <rect x="120" y="496" width="450" height="96" rx="15" class="wc-blue ink-thin"/>
        <text x="142" y="534" font-size="19.5" class="lbl-blue">③ 취업·재창업 교육 &amp; 전직장려수당</text>
        <text x="142" y="572" font-size="18.5" class="lbl-sub">재기 준비 기간 생활 안전망 확보</text>

        <!-- RIGHT ZONE: 더 버틸까 vs 지금 정리할까? 부자생각 5초 진단 -->
        <ellipse cx="1065" cy="658" rx="255" ry="22" class="wc-mint"/>
        <rect x="782" y="88" width="566" height="82" rx="18" class="wc-mint ink"/>
        <text x="1065" y="139" text-anchor="middle" font-size="24.5" class="lbl-grn">버틸까 접을까? 감정이 아닌 숫자로 5초 판독!</text>

        <rect x="808" y="198" width="514" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="808" y="198" width="514" height="54" rx="18" class="wc-emerald ink-thin"/>
        <text x="1065" y="233" text-anchor="middle" font-size="21.5" class="lbl">boozathink.com/policy-radar</text>

        <rect x="838" y="274" width="454" height="62" rx="14" class="wc-slate ink-thin"/>
        <text x="860" y="313" font-size="19.5" class="lbl-sub">영업 유지 시: 4.5% 대환 · 전환보증 이자절감</text>

        <rect x="838" y="352" width="454" height="62" rx="14" class="wc-blue ink-thin"/>
        <text x="860" y="391" font-size="19.5" class="lbl-blue">폐업 결정 시: 7년 vs 15년 월 상환액 비교</text>

        <rect x="838" y="430" width="454" height="62" rx="14" class="wc-mint ink-thin"/>
        <text x="860" y="469" font-size="19.5" class="lbl-grn">희망리턴 600만 · 재기 지원 원클릭 매칭</text>

        <rect x="838" y="510" width="454" height="84" rx="18" fill="#1d4ed8" class="ink-thin"/>
        <text x="1065" y="546" text-anchor="middle" font-size="21" font-weight="900" fill="#ffffff">검색창에 ‘부자생각’ · boozathink.com</text>
        <text x="1065" y="579" text-anchor="middle" font-size="21.5" font-weight="900" fill="#fde047">연체 찍히기 전에 내 매장 안전 순서부터 확인!</text>
        """,
    ),
}

# ---------------------------------------------------------------------------
# 3 Shorts Square Illustrations (1024 x 1024) for EP11
# ---------------------------------------------------------------------------
EP11_SVGS = {
    "ep11_s1_closure_delay_shock.jpg": (
        1024,
        1024,
        """
        <ellipse cx="512" cy="918" rx="360" ry="28" class="wc-coral"/>
        <rect x="72" y="74" width="880" height="106" rx="24" class="wc-coral ink"/>
        <text x="512" y="140" text-anchor="middle" font-size="34.5" class="lbl-red">적자 가게 접는데 당장 5,880만 원 내놓으라고?!</text>

        <!-- Wrong Order Box -->
        <rect x="76" y="216" width="412" height="500" rx="26" fill="#ffffff" class="ink"/>
        <rect x="76" y="216" width="412" height="72" rx="22" class="wc-coral ink-thin"/>
        <text x="282" y="262" text-anchor="middle" font-size="27.5" class="lbl-red">❌ 거꾸로 밟은 사장님</text>

        <text x="106" y="344" font-size="24.5" class="lbl-sub">1. 철거업자부터 불러 공사</text>
        <text x="106" y="404" font-size="24.5" class="lbl-sub">2. 폐업신고 먼저 완료</text>
        <text x="106" y="464" font-size="24.5" class="lbl-sub">3. 연체 찍힌 뒤 재단 방문</text>

        <rect x="104" y="528" width="356" height="152" rx="20" class="wc-coral ink-thin"/>
        <text x="282" y="582" text-anchor="middle" font-size="24" class="lbl-red">철거비 지원 0원 탈락!</text>
        <text x="282" y="640" text-anchor="middle" font-size="34" class="lbl-red">5천만 일시상환 독촉</text>

        <!-- Right Order Box -->
        <rect x="536" y="216" width="412" height="500" rx="26" fill="#ffffff" class="ink"/>
        <rect x="536" y="216" width="412" height="72" rx="22" class="wc-mint ink-thin"/>
        <text x="742" y="262" text-anchor="middle" font-size="27.5" class="lbl-grn">✔ 정석 순서 밟은 사장님</text>

        <text x="566" y="344" font-size="24.5" class="lbl">1. 철거 전 희망리턴 승인</text>
        <text x="566" y="404" font-size="24.5" class="lbl">2. 연체 전 지역신보 특례</text>
        <text x="566" y="464" font-size="24.5" class="lbl">3. 노란우산 희망통장 수령</text>

        <rect x="564" y="528" width="356" height="152" rx="20" class="wc-mint ink-thin"/>
        <text x="742" y="582" text-anchor="middle" font-size="24" class="lbl-grn">철거비 최대 600만 지원!</text>
        <text x="742" y="640" text-anchor="middle" font-size="34" class="lbl-grn">15년 분납 + 보증료 0원</text>

        <rect x="76" y="750" width="872" height="130" rx="24" class="wc-amber ink"/>
        <text x="512" y="804" text-anchor="middle" font-size="27" class="lbl">폐업 결심 후 문 못 닫고 버티는 시간 평균 16.7개월!</text>
        <text x="512" y="852" text-anchor="middle" font-size="35" class="lbl-blue">순서 딱 하나만 지키면 출혈을 멈출 수 있습니다!</text>
        """,
    ),
    "ep11_s2_golden_3step_order.jpg": (
        1024,
        1024,
        """
        <ellipse cx="512" cy="920" rx="360" ry="26" class="wc-blue"/>
        <rect x="72" y="70" width="880" height="98" rx="22" class="wc-blue ink"/>
        <text x="512" y="132" text-anchor="middle" font-size="34" class="lbl-blue">적자 가게 안전하게 정리하는 황금 순서 3단계</text>

        <!-- Step 1 -->
        <rect x="76" y="198" width="872" height="210" rx="24" fill="#ffffff" class="ink"/>
        <rect x="98" y="220" width="220" height="48" rx="24" class="wc-blue ink-thin"/>
        <text x="208" y="253" text-anchor="middle" font-size="23" class="lbl-blue">1단계 · 철거 전</text>
        <text x="338" y="254" font-size="26" class="lbl">희망리턴패키지 사전 승인 (최대 600만!)</text>
        <text x="104" y="318" font-size="24.5" class="lbl-sub">• 철거 시작하면 0원! 견적서만 받아 소상공인24 먼저 접수</text>
        <text x="104" y="368" font-size="26" class="lbl-grn">→ 880만 원 철거비가 사장님 자부담 280만 원으로 축소!</text>

        <!-- Step 2 -->
        <rect x="76" y="434" width="872" height="210" rx="24" fill="#ffffff" class="ink"/>
        <rect x="98" y="456" width="220" height="48" rx="24" class="wc-mint ink-thin"/>
        <text x="208" y="489" text-anchor="middle" font-size="23" class="lbl-grn">2단계 · 연체 전</text>
        <text x="338" y="490" font-size="26" class="lbl">지역신보 폐업 특례 (7년 → 최대 15년!)</text>
        <text x="104" y="554" font-size="24.5" class="lbl-sub">• 앞 2년 거치는 원금 유예로 월 이자 약 15만 원만 납부!</text>
        <text x="104" y="604" font-size="26" class="lbl-blue">→ 이후 13년 천천히 분납 + 고객 보증료 전액 정부 지원!</text>

        <!-- Step 3 -->
        <rect x="76" y="670" width="872" height="210" rx="24" fill="#ffffff" class="ink"/>
        <rect x="98" y="692" width="220" height="48" rx="24" class="wc-amber ink-thin"/>
        <text x="208" y="725" text-anchor="middle" font-size="23" class="lbl">3단계 · 폐업 직후</text>
        <text x="338" y="726" font-size="26" class="lbl">노란우산 희망통장 + 다음달 25일 부가세</text>
        <text x="104" y="790" font-size="24.5" class="lbl-sub">• 폐업 사유 청구 시 기타소득세(16.5%) 아닌 저율 퇴직소득세</text>
        <text x="104" y="840" font-size="26" class="lbl-grn">→ 압류방지 전용 계좌로 재기 종잣돈 100% 안전 보호!</text>
        """,
    ),
    "ep11_s3_radar_policy_check.jpg": (
        1024,
        1024,
        """
        <ellipse cx="512" cy="918" rx="355" ry="26" class="wc-mint"/>
        <rect x="76" y="76" width="872" height="104" rx="24" class="wc-mint ink"/>
        <text x="512" y="140" text-anchor="middle" font-size="34" class="lbl-grn">더 버틸까 정리할까? 연체 전 5초 만에 진단!</text>

        <rect x="96" y="214" width="832" height="516" rx="30" fill="#ffffff" class="ink"/>
        <rect x="96" y="214" width="832" height="74" rx="26" class="wc-blue ink-thin"/>
        <text x="512" y="262" text-anchor="middle" font-size="28" class="lbl-blue">부자생각 정책·금리 레이더 &amp; 정책자금 매칭기</text>

        <rect x="136" y="320" width="752" height="92" rx="18" class="wc-slate ink-thin"/>
        <text x="168" y="376" font-size="25.5" class="lbl">✔ 보증서 잔액 입력 → 7년 vs 15년 월 상환액 비교</text>

        <rect x="136" y="434" width="752" height="92" rx="18" class="wc-amber ink-thin"/>
        <text x="168" y="490" font-size="25.5" class="lbl">✔ 영업 계속할 매장 → 4.5% 고정대환 · 전환보증 매칭</text>

        <rect x="136" y="548" width="752" height="92" rx="18" class="wc-mint ink-thin"/>
        <text x="168" y="604" font-size="25.5" class="lbl-grn">✔ 정리 결정 매장 → 희망리턴 600만 필수 서류 안내</text>

        <text x="512" y="694" text-anchor="middle" font-size="24" class="lbl-sub">회원가입 없이 슬라이더로 즉시 원 단위 확인</text>

        <rect x="96" y="762" width="832" height="122" rx="28" fill="#1d4ed8" class="ink"/>
        <text x="512" y="815" text-anchor="middle" font-size="30" font-weight="900" fill="#ffffff">검색창에 ‘부자생각’ · boozathink.com</text>
        <text x="512" y="862" text-anchor="middle" font-size="27.5" font-weight="900" fill="#fde047">단 하루라도 연체 찍히기 전에 안전 순서부터 확인하세요!</text>
        """,
    ),
}


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    ART_DIR.mkdir(parents=True, exist_ok=True)
    all_specs = {**LONG08_SVGS, **EP11_SVGS}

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
