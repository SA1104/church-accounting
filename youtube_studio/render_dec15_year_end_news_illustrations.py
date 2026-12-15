# -*- coding: utf-8 -*-
"""
Renders 7 Fountain-Pen + Pastel Watercolor Illustrations via Playwright Chromium SVG
for Unified Topic (`2026-12-15`, Mid-December Hot News Tie-In: Year-End D-16 Voucher + Dec Parliament Tax Survival + Stalled Delivery Cap):
  〈12월 국회에서 막 뒤집혔습니다! — 12월 31일 놓치면 소멸하는 ‘바우처 25만 원’부터 반토막 위기 넘긴 ‘부가세 1,000만 원 공제’, 무산된 ‘배달 15% 상한제’ 새해 생존 공식까지〉
  - Long10 (16:9 Dual-Zone 1408x768): S01..S04
  - EP13 (9:16 Shorts Square 1024x1024): S1..S3
  - 100% synced with `policy-changes.js` (`2026-12-15`, 11 items), `E.vatIncome`, and `E.delivery`
  - Strictly ZERO promotional spam keywords!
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
    <feTurbulence type="fractalNoise" baseFrequency="0.032" numOctaves="2" seed="97" result="noise"/>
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


LONG10_SVGS = {
    "long10_s01_voucher_250k_dec31.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 당초 12월 18일 마감 · 놓치면 소멸할 뻔한 고정비 -->
        <ellipse cx="345" cy="658" rx="255" ry="22" class="wc-coral"/>
        <rect x="78" y="88" width="534" height="82" rx="18" class="wc-coral ink"/>
        <text x="345" y="139" text-anchor="middle" font-size="24" class="lbl-red">올해로 사업 종료 · 12월 31일 넘기면 0원!</text>

        <rect x="94" y="198" width="502" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="94" y="198" width="502" height="54" rx="18" class="wc-slate ink-thin"/>
        <text x="345" y="233" text-anchor="middle" font-size="20.5" class="lbl-sub">2025 연매출 1억 400만 미만 영업 중 소상공인</text>

        <text x="120" y="294" font-size="19.5" class="lbl-sub">• 당초 바우처 신청 마감일</text>
        <text x="570" y="294" text-anchor="end" font-size="21" class="lbl-red">12월 18일 조기 마감</text>

        <text x="120" y="344" font-size="19.5" class="lbl-sub">• 겨울 전기·가스·수도 공과금</text>
        <text x="570" y="344" text-anchor="end" font-size="21" class="lbl">100% 현금 출금</text>

        <text x="120" y="394" font-size="19.5" class="lbl-sub">• 4대보험료·사업용 차량 주유비</text>
        <text x="570" y="394" text-anchor="end" font-size="21" class="lbl">고정비 보조 없음</text>

        <line x1="120" y1="424" x2="570" y2="424" class="ink-thin"/>
        <text x="120" y="464" font-size="19.5" class="lbl">12월 31일 미신청 시 결과</text>
        <text x="570" y="464" text-anchor="end" font-size="23" class="lbl-red">전액 영구 소멸!</text>

        <rect x="118" y="494" width="454" height="98" rx="16" class="wc-coral ink-thin"/>
        <text x="345" y="534" text-anchor="middle" font-size="19.5" class="lbl">내년 예산 개편으로 단기 고정비 바우처 종료!</text>
        <text x="345" y="572" text-anchor="middle" font-size="22" class="lbl-red">남은 보름 안에 신청 안 하면 다신 못 받습니다</text>

        <!-- RIGHT ZONE: 중기부 수정공고(제2026-673호) 12.31 연장 확정! -->
        <ellipse cx="1065" cy="658" rx="255" ry="22" class="wc-mint"/>
        <rect x="782" y="88" width="566" height="82" rx="18" class="wc-mint ink"/>
        <text x="1065" y="139" text-anchor="middle" font-size="24" class="lbl-grn">중기부 수정공고! 12.31 마감 · 내년 2월 사용!</text>

        <rect x="808" y="198" width="514" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="808" y="198" width="514" height="54" rx="18" class="wc-mint ink-thin"/>
        <text x="1065" y="233" text-anchor="middle" font-size="20.5" class="lbl-grn">공고 제2026-673호 · 소상공인24 무서류 신청</text>

        <text x="834" y="294" font-size="19.5" class="lbl-grn">• 경영안정 바우처 카드포인트</text>
        <text x="1296" y="294" text-anchor="end" font-size="22.5" class="lbl-grn">+25만 원 즉시 지급!</text>

        <text x="834" y="344" font-size="19.5" class="lbl-blue">• 포인트 사용 기한 대폭 연장</text>
        <text x="1296" y="344" text-anchor="end" font-size="21.5" class="lbl-blue">2027.2.26 결제분까지</text>

        <text x="834" y="394" font-size="19.5" class="lbl-sub">• 영세 배달·택배비 미신청분</text>
        <text x="1296" y="394" text-anchor="end" font-size="22" class="lbl-grn">+30만 원 동시 수령!</text>

        <line x1="834" y1="424" x2="1296" y2="424" class="ink-thin"/>
        <text x="834" y="464" font-size="19.5" class="lbl">연말 보름 안에 챙기는 현금</text>
        <text x="1296" y="464" text-anchor="end" font-size="24" class="lbl-grn">합계 최대 55만 원!</text>

        <rect x="834" y="494" width="462" height="98" rx="16" class="wc-amber ink-thin"/>
        <text x="1065" y="534" text-anchor="middle" font-size="19.5" class="lbl">1월 부가세 신고 기다릴 필요 없이 2025 매출 심사</text>
        <text x="1065" y="572" text-anchor="middle" font-size="22" class="lbl-blue">순마진 10% 매장 매출 550만 원 더 판 순익 효과!</text>
        """,
    ),
    "long10_s02_parliament_vat_survival.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 12월 국회 통과 ① 신용카드 매출 세액공제 1.3% · 1,000만 원 사수! -->
        <ellipse cx="345" cy="658" rx="255" ry="22" class="wc-blue"/>
        <rect x="78" y="88" width="534" height="82" rx="18" class="wc-blue ink"/>
        <text x="345" y="139" text-anchor="middle" font-size="23.5" class="lbl-blue">12월 국회 통과 ① 카드공제 1,000만 원 사수!</text>

        <rect x="94" y="198" width="502" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="94" y="198" width="502" height="54" rx="18" class="wc-blue ink-thin"/>
        <text x="345" y="233" text-anchor="middle" font-size="20.5" class="lbl-blue">공급가액 10억 이하 개인사업자 (2027년 연장)</text>

        <text x="120" y="294" font-size="19.5" class="lbl-red">• 당초 정부 세법개정 원안</text>
        <text x="570" y="294" text-anchor="end" font-size="21" class="lbl-red">1.2% · 500만 반토막</text>

        <text x="120" y="344" font-size="19.5" class="lbl-grn">• 12월 국회 본회의 확정안</text>
        <text x="570" y="344" text-anchor="end" font-size="22" class="lbl-grn">1.3% · 1,000만 유지!</text>

        <text x="120" y="394" font-size="19.5" class="lbl-sub">• 연매출 4억 매장(카드 95%)</text>
        <text x="570" y="394" text-anchor="end" font-size="21.5" class="lbl-blue">부가세 494만 차감!</text>

        <line x1="120" y1="424" x2="570" y2="424" class="ink-thin"/>
        <text x="120" y="464" font-size="19.5" class="lbl">연매출 8.5억 매장 세금 방어</text>
        <text x="570" y="464" text-anchor="end" font-size="23.5" class="lbl-grn">매년 +500만 절세!</text>

        <rect x="118" y="494" width="454" height="98" rx="16" class="wc-mint ink-thin"/>
        <text x="345" y="534" text-anchor="middle" font-size="19.5" class="lbl">정부 원안대로 깎였으면 매년 최대 500만 원 손해!</text>
        <text x="345" y="572" text-anchor="middle" font-size="22" class="lbl-grn">다가오는 1월 25일 부가세 신고에도 1.3% 그대로!</text>

        <!-- RIGHT ZONE: 12월 국회 통과 ② 음식점 의제매입 9/109 2년 연장 & 무증빙 경고 -->
        <ellipse cx="1065" cy="658" rx="255" ry="22" class="wc-amber"/>
        <rect x="782" y="88" width="566" height="82" rx="18" class="wc-amber ink"/>
        <text x="1065" y="139" text-anchor="middle" font-size="23.5" class="lbl">12월 국회 통과 ② 식당 식자재 ‘9/109’ 연장!</text>

        <rect x="808" y="198" width="514" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="808" y="198" width="514" height="54" rx="18" class="wc-amber ink-thin"/>
        <text x="1065" y="233" text-anchor="middle" font-size="20.5" class="lbl">면세 농축수산물 의제매입 우대 2028년 말까지</text>

        <text x="834" y="294" font-size="19.5" class="lbl-grn">• 연매출 4억 이하 개인 음식점</text>
        <text x="1296" y="294" text-anchor="end" font-size="22" class="lbl-grn">우대율 9/109 확정!</text>

        <text x="834" y="344" font-size="19.5" class="lbl-blue">• 면세 식자재 연 1.2억(계산서)</text>
        <text x="1296" y="344" text-anchor="end" font-size="22" class="lbl-blue">연 991만 원 공제!</text>

        <text x="834" y="394" font-size="19.5" class="lbl-red">• 무증빙 현금으로 사 온 식자재</text>
        <text x="1296" y="394" text-anchor="end" font-size="22.5" class="lbl-red">공제 0원 (전액 증발!)</text>

        <line x1="834" y1="424" x2="1296" y2="424" class="ink-thin"/>
        <text x="834" y="464" font-size="19.5" class="lbl">1월 부가세 신고 필수 증빙</text>
        <text x="1296" y="464" text-anchor="end" font-size="22.5" class="lbl-red">계산서 · 사업자카드!</text>

        <rect x="834" y="494" width="462" height="98" rx="16" class="wc-coral ink-thin"/>
        <text x="1065" y="534" text-anchor="middle" font-size="19.5" class="lbl">“현금 주면 싸게 줄게” 믿고 계산서 안 받으면</text>
        <text x="1065" y="572" text-anchor="middle" font-size="22" class="lbl-red">아낀 식자재값보다 날아가는 부가세가 훨씬 큽니다!</text>
        """,
    ),
    "long10_s03_delivery_cap_failed_defense.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 12월 정기국회 배달 수수료 15% 상한제 최종 무산! -->
        <ellipse cx="345" cy="658" rx="255" ry="22" class="wc-coral"/>
        <rect x="78" y="88" width="534" height="82" rx="18" class="wc-coral ink"/>
        <text x="345" y="139" text-anchor="middle" font-size="23.5" class="lbl-red">12월 국회 ‘배달 수수료 15% 상한제’ 무산!</text>

        <rect x="94" y="198" width="502" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="94" y="198" width="502" height="54" rx="18" class="wc-coral ink-thin"/>
        <text x="345" y="233" text-anchor="middle" font-size="20.5" class="lbl-red">반기 폐업 62.4만 건 + 내년 실질시급 14,271원</text>

        <text x="120" y="294" font-size="19.5" class="lbl-sub">• 정무위 15% 상한제 법안 3건</text>
        <text x="570" y="294" text-anchor="end" font-size="21.5" class="lbl-red">연내 입법 최종 무산</text>

        <text x="120" y="344" font-size="19.5" class="lbl-red">• 16,000원 주문 앱 공제(1구간)</text>
        <text x="570" y="344" text-anchor="end" font-size="21.5" class="lbl-red">5,128원 (32.1%!)</text>

        <text x="120" y="394" font-size="19.5" class="lbl-sub">• 원가(35%) + 매출 부가세 차감</text>
        <text x="570" y="394" text-anchor="end" font-size="21.5" class="lbl">건당 3,817원 남음</text>

        <line x1="120" y1="424" x2="570" y2="424" class="ink-thin"/>
        <text x="120" y="464" font-size="19.5" class="lbl">광고비·새해 인건비 반영 시</text>
        <text x="570" y="464" text-anchor="end" font-size="23.5" class="lbl-red">팔수록 역마진 위험!</text>

        <rect x="118" y="494" width="454" height="98" rx="16" class="wc-amber ink-thin"/>
        <text x="345" y="534" text-anchor="middle" font-size="19.5" class="lbl">법이 수수료를 막아주지 않는 2027년 새해,</text>
        <text x="345" y="572" text-anchor="middle" font-size="22" class="lbl-red">저단가 메뉴판을 그대로 두면 통장이 마릅니다!</text>

        <!-- RIGHT ZONE: 새해 시급 오르기 전 25,000원 세트 개편 & 출구 전략 -->
        <ellipse cx="1065" cy="658" rx="255" ry="22" class="wc-mint"/>
        <rect x="782" y="88" width="566" height="82" rx="18" class="wc-mint ink"/>
        <text x="1065" y="139" text-anchor="middle" font-size="23.5" class="lbl-grn">새해 전 ‘25,000원 세트’ 전환 시 이익 2배!</text>

        <rect x="808" y="198" width="514" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="808" y="198" width="514" height="54" rx="18" class="wc-mint ink-thin"/>
        <text x="1065" y="233" text-anchor="middle" font-size="20.5" class="lbl-grn">고정 배달비(3,400원) 비중을 반토막 내는 공식</text>

        <text x="834" y="294" font-size="19.5" class="lbl-sub">• 16,000원 단품 배달비 비중</text>
        <text x="1296" y="294" text-anchor="end" font-size="21.5" class="lbl-red">매출의 21.3% 잠식</text>

        <text x="834" y="344" font-size="19.5" class="lbl-grn">• 25,000원 세트 배달비 비중</text>
        <text x="1296" y="344" text-anchor="end" font-size="22" class="lbl-grn">13.6%로 급감!</text>

        <text x="834" y="394" font-size="19.5" class="lbl-blue">• 25,000원 세트 건당 순익</text>
        <text x="1296" y="394" text-anchor="end" font-size="22.5" class="lbl-blue">7,877원 (2배 점프!)</text>

        <line x1="834" y1="424" x2="1296" y2="424" class="ink-thin"/>
        <text x="834" y="464" font-size="19.5" class="lbl">적자 누적 한계 매장의 결단</text>
        <text x="1296" y="464" text-anchor="end" font-size="22" class="lbl-blue">양도 vs 철거 600만 역산</text>

        <rect x="834" y="494" width="462" height="98" rx="16" class="wc-mint ink-thin"/>
        <text x="1065" y="534" text-anchor="middle" font-size="19.5" class="lbl">사이드 세트로 객단가를 2만 5천 원 위로 올리면</text>
        <text x="1065" y="572" text-anchor="middle" font-size="22" class="lbl-grn">주문 1건당 남는 돈이 3,817원 → 7,877원으로 2배!</text>
        """,
    ),
    "long10_s04_dec31_3step_radar.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 12월 31일 전 사장님 3단계 연말 결산 순서 -->
        <ellipse cx="345" cy="658" rx="255" ry="22" class="wc-blue"/>
        <rect x="78" y="88" width="534" height="82" rx="18" class="wc-blue ink"/>
        <text x="345" y="139" text-anchor="middle" font-size="23.5" class="lbl-blue">12월 31일 전 사장님 필수 체크리스트 3가지</text>

        <rect x="94" y="198" width="502" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="94" y="198" width="502" height="54" rx="18" class="wc-blue ink-thin"/>
        <text x="345" y="233" text-anchor="middle" font-size="20.5" class="lbl-blue">남은 보름 안에 챙기면 수백만 원이 남는 행동 순서</text>

        <rect x="118" y="272" width="454" height="96" rx="14" class="wc-mint ink-thin"/>
        <text x="138" y="308" font-size="19.5" class="lbl-grn">① 소상공인24 바우처 25만 + 배달·택배 30만</text>
        <text x="138" y="344" font-size="18" class="lbl-sub">연매출 1억 400만 미만이면 12.31 전 카드 포인트 등록</text>

        <rect x="118" y="382" width="454" height="96" rx="14" class="wc-amber ink-thin"/>
        <text x="138" y="418" font-size="19.5" class="lbl">② 1월 부가세 카드 1.3% · 면세 계산서 점검</text>
        <text x="138" y="454" font-size="18" class="lbl-sub">누락된 식자재 계산서·사업자카드 등록 및 노란우산 납입</text>

        <rect x="118" y="492" width="454" height="98" rx="14" class="wc-slate ink-thin"/>
        <text x="138" y="528" font-size="19.5" class="lbl-blue">③ 배달 25,000원 세트 개편 &amp; 한계매장 역산</text>
        <text x="138" y="564" font-size="18" class="lbl-sub">내년 시급 10,700원 시행 전 메뉴 단가·출구 손익분기 확정</text>

        <!-- RIGHT ZONE: 부자생각 실시간 정책 변화 레이더 & 9대 시뮬레이터 -->
        <ellipse cx="1065" cy="658" rx="255" ry="22" class="wc-mint"/>
        <rect x="782" y="88" width="566" height="82" rx="18" class="wc-mint ink"/>
        <text x="1065" y="139" text-anchor="middle" font-size="23.5" class="lbl-grn">과거 기준 vs 12월 확정 기준 · 5초 만에 대조!</text>

        <rect x="808" y="198" width="514" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="808" y="198" width="514" height="54" rx="18" class="wc-emerald ink-thin"/>
        <text x="1065" y="233" text-anchor="middle" font-size="19.5" class="lbl">boozathink.com · 정책 변화 레이더 &amp; 9대 계산기</text>

        <rect x="834" y="274" width="462" height="66" rx="14" class="wc-slate ink-thin"/>
        <text x="854" y="315" font-size="19.5" class="lbl">12월 확정 11대 정책·세법 전후 비교표 한눈에</text>

        <rect x="834" y="354" width="462" height="66" rx="14" class="wc-blue ink-thin"/>
        <text x="854" y="395" font-size="19.5" class="lbl-blue">1월 부가세·종소세 &amp; 배달 생존 메뉴가 즉시 역산</text>

        <rect x="834" y="434" width="462" height="66" rx="14" class="wc-mint ink-thin"/>
        <text x="854" y="475" font-size="19.5" class="lbl-grn">권리금 양도(8.8%) vs 철거 600만 손익분기 비교</text>

        <rect x="834" y="514" width="462" height="80" rx="14" fill="#1d4ed8" class="ink-thin"/>
        <text x="1065" y="548" text-anchor="middle" font-size="20.5" font-weight="900" fill="#ffffff">검색창에 ‘부자생각’ · boozathink.com</text>
        <text x="1065" y="578" text-anchor="middle" font-size="18.5" font-weight="800" fill="#fde047">12월 31일 지나기 전 내 매장 기준부터 지금 대조하세요!</text>
        """,
    ),
}

EP13_SVGS = {
    "ep13_s1_dec_news_3shock.jpg": (
        1024,
        1024,
        """
        <ellipse cx="512" cy="924" rx="390" ry="26" class="wc-coral"/>
        <rect x="72" y="68" width="880" height="106" rx="24" class="wc-coral ink"/>
        <text x="512" y="133" text-anchor="middle" font-size="32" class="lbl-red">12월 국회 확정 &amp; 연말 마감 3대 돈 뉴스!</text>

        <!-- Left Card: 12.31 마감 바우처 -->
        <rect x="72" y="208" width="420" height="492" rx="24" fill="#ffffff" class="ink"/>
        <rect x="72" y="208" width="420" height="72" rx="22" class="wc-amber ink-thin"/>
        <text x="282" y="254" text-anchor="middle" font-size="24.5" class="lbl">12월 31일 최종 마감!</text>

        <text x="102" y="334" font-size="21" class="lbl-sub">• 경영안정 바우처: +25만 원</text>
        <text x="102" y="390" font-size="21" class="lbl-sub">• 배달·택배비 지원: +30만 원</text>
        <text x="102" y="446" font-size="21" class="lbl-red">• 올해로 바우처 사업 종료!</text>

        <rect x="100" y="510" width="364" height="154" rx="20" class="wc-amber ink-thin"/>
        <text x="282" y="558" text-anchor="middle" font-size="20.5" class="lbl-sub">연매출 1억 400만 미만 매장</text>
        <text x="282" y="610" text-anchor="middle" font-size="30" class="lbl-red">합계 55만 원 방어!</text>
        <text x="282" y="646" text-anchor="middle" font-size="18.5" class="lbl">(내년 2.26까지 공과금·보험 차감)</text>

        <!-- Right Card: 12월 국회 통과 세법 -->
        <rect x="532" y="208" width="420" height="492" rx="24" fill="#ffffff" class="ink"/>
        <rect x="532" y="208" width="420" height="72" rx="22" class="wc-mint ink-thin"/>
        <text x="742" y="254" text-anchor="middle" font-size="24.5" class="lbl-grn">12월 국회 본회의 통과!</text>

        <text x="562" y="334" font-size="21" class="lbl-grn">• 카드 세액공제: 1.3% 유지</text>
        <text x="562" y="390" font-size="21" class="lbl-grn">• 연간 한도: 1,000만 사수!</text>
        <text x="562" y="446" font-size="21" class="lbl-blue">• 식당 의제매입: 9/109 연장</text>

        <rect x="560" y="510" width="364" height="154" rx="20" class="wc-mint ink-thin"/>
        <text x="742" y="558" text-anchor="middle" font-size="20.5" class="lbl-grn">반토막 축소(500만) 위기 철회</text>
        <text x="742" y="610" text-anchor="middle" font-size="30" class="lbl-grn">최대 500만 절세!</text>
        <text x="742" y="646" text-anchor="middle" font-size="18.5" class="lbl-blue">(식자재 9/109는 2028년까지!)</text>

        <rect x="72" y="738" width="880" height="142" rx="24" class="wc-blue ink"/>
        <text x="512" y="794" text-anchor="middle" font-size="25" class="lbl">반면 기대했던 ‘배달앱 수수료 15% 상한제’는 연내 입법 무산!</text>
        <text x="512" y="846" text-anchor="middle" font-size="29.5" class="lbl-blue">12월이 가기 전 챙길 돈과 바꿀 메뉴판을 딱 정리해 드립니다</text>
        """,
    ),
    "ep13_s2_vat_vs_delivery_reality.jpg": (
        1024,
        1024,
        """
        <ellipse cx="512" cy="924" rx="390" ry="26" class="wc-blue"/>
        <rect x="72" y="64" width="880" height="102" rx="24" class="wc-blue ink"/>
        <text x="512" y="127" text-anchor="middle" font-size="31" class="lbl-blue">연말 D-16 사장님 통장 지키는 3가지 숫자</text>

        <!-- Point 1 -->
        <rect x="72" y="196" width="880" height="214" rx="22" fill="#ffffff" class="ink"/>
        <rect x="98" y="218" width="234" height="48" rx="16" class="wc-amber ink-thin"/>
        <text x="215" y="250" text-anchor="middle" font-size="21.5" class="lbl">1 · 12.31 마감 바우처</text>
        <text x="352" y="251" font-size="24" class="lbl">전기·가스·4대보험 25만 원 카드 차감!</text>
        <text x="104" y="308" font-size="21.5" class="lbl-sub">• 중기부 수정공고(2026-673호): 12.31 신청 · 내년 2.26 사용</text>
        <text x="104" y="362" font-size="23" class="lbl-grn">→ 소상공인24에서 서류 없이 등록 (배달·택배 30만 별도!)</text>

        <!-- Point 2 -->
        <rect x="72" y="432" width="880" height="214" rx="22" fill="#ffffff" class="ink"/>
        <rect x="98" y="454" width="234" height="48" rx="16" class="wc-mint ink-thin"/>
        <text x="215" y="486" text-anchor="middle" font-size="21.5" class="lbl-grn">2 · 1월 부가세 방어</text>
        <text x="352" y="487" font-size="24" class="lbl">카드 1.3%·1,000만 &amp; 식자재 9/109 사수!</text>
        <text x="104" y="544" font-size="21.5" class="lbl-sub">• 면세 농축수산물 연 1.2억 계산서 매입 시 부가세 991만 공제</text>
        <text x="104" y="598" font-size="23" class="lbl-red">→ 단, 무증빙 현금 거래분은 공제 0원! 계산서 꼭 챙기세요</text>

        <!-- Point 3 -->
        <rect x="72" y="668" width="880" height="214" rx="22" fill="#ffffff" class="ink"/>
        <rect x="98" y="690" width="234" height="48" rx="16" class="wc-coral ink-thin"/>
        <text x="215" y="722" text-anchor="middle" font-size="21.5" class="lbl-red">3 · 배달 상한제 무산</text>
        <text x="352" y="723" font-size="24" class="lbl">16,000원 단품은 앱 공제만 32.1%!</text>
        <text x="104" y="780" font-size="21.5" class="lbl-sub">• 새해 실질시급 14,271원 시행 전 25,000원 세트 개편 필수</text>
        <text x="104" y="834" font-size="23" class="lbl-blue">→ 배달비 비중 13.6%로 급감, 건당 이익 3,817→7,877원 2배!</text>
        """,
    ),
    "ep13_s3_radar_5sec_check.jpg": (
        1024,
        1024,
        """
        <ellipse cx="512" cy="918" rx="370" ry="24" class="wc-mint"/>
        <rect x="72" y="74" width="880" height="108" rx="24" class="wc-mint ink"/>
        <text x="512" y="140" text-anchor="middle" font-size="31.5" class="lbl-grn">바뀐 12월 세법 · 내 매장 손익 5초 대조!</text>

        <rect x="92" y="218" width="840" height="516" rx="26" fill="#ffffff" class="ink"/>
        <rect x="92" y="218" width="840" height="74" rx="24" class="wc-blue ink-thin"/>
        <text x="512" y="265" text-anchor="middle" font-size="25.5" class="lbl-blue">부자생각 실시간 정책 변화 레이더 &amp; 9대 계산기</text>

        <rect x="132" y="322" width="760" height="90" rx="18" class="wc-slate ink-thin"/>
        <text x="164" y="377" font-size="24.5" class="lbl">✔ 과거 기준 vs 12월 국회 확정 기준 한눈에 비교</text>

        <rect x="132" y="432" width="760" height="90" rx="18" class="wc-amber ink-thin"/>
        <text x="164" y="487" font-size="24.5" class="lbl">✔ 1월 부가세 · 노란우산 절세액 1원 단위 자동 계산</text>

        <rect x="132" y="542" width="760" height="90" rx="18" class="wc-mint ink-thin"/>
        <text x="164" y="597" font-size="24.5" class="lbl-grn">✔ 상생요금제 구간별 배달 생존 메뉴가 5초 역산</text>

        <text x="512" y="694" text-anchor="middle" font-size="22.5" class="lbl-sub">회원가입 없이 웹에서 내 매장 매출·원가 바로 대입</text>

        <rect x="92" y="766" width="840" height="122" rx="24" fill="#1d4ed8" class="ink"/>
        <text x="512" y="818" text-anchor="middle" font-size="29" font-weight="900" fill="#ffffff">검색창에 ‘부자생각’ · boozathink.com</text>
        <text x="512" y="862" text-anchor="middle" font-size="23.5" font-weight="800" fill="#fde047">12월 31일 지나기 전 내 가게 놓친 혜택부터 확인하세요!</text>
        """,
    ),
}


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    ART_DIR.mkdir(parents=True, exist_ok=True)
    all_jobs = list(LONG10_SVGS.items()) + list(EP13_SVGS.items())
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
