# -*- coding: utf-8 -*-
"""
Renders 7 Fountain-Pen + Pastel Watercolor Illustrations via Playwright Chromium SVG
for Unified Topic (`2026-12-19`, Newly Launched 10th Simulator #1 Voted 118 Votes: Severance & 5-Under Annual Leave):
  〈“사장님, 1년 채우고 그만두는데 퇴직금이랑 연차수당 240만 원 주세요!” — 5인 미만 매장이 90% 당하는 ‘알바 퇴직금 통상임금 역전 함정’과 ‘연차수당 0원’의 법적 진실〉
  - Long11 (16:9 Dual-Zone 1408x768): S01..S04
  - EP14 (9:16 Shorts Square 1024x1024): S1..S3
  - 100% synced with `E.severance({ year: 2027, wage: 10700, hours: 20, months: 12, size5: 0, staffCount: 2 })`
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
    <feTurbulence type="fractalNoise" baseFrequency="0.032" numOctaves="2" seed="103" result="noise"/>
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


LONG11_SVGS = {
    "long11_s01_5under_sev_vs_leave.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 5인 미만이라도 100% 지급 의무인 항목 -->
        <ellipse cx="345" cy="658" rx="255" ry="22" class="wc-coral"/>
        <rect x="78" y="88" width="534" height="82" rx="18" class="wc-coral ink"/>
        <text x="345" y="139" text-anchor="middle" font-size="23.5" class="lbl-red">5인 미만 매장도 ‘100% 지급 의무’ 항목!</text>

        <rect x="94" y="198" width="502" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="94" y="198" width="502" height="54" rx="18" class="wc-coral ink-thin"/>
        <text x="345" y="233" text-anchor="middle" font-size="20.5" class="lbl-red">직원 1명만 써도 예외 없이 적용되는 강행법규</text>

        <text x="120" y="294" font-size="19.5" class="lbl-sub">• 2027 법정 최저시급</text>
        <text x="570" y="294" text-anchor="end" font-size="21.5" class="lbl">10,700원 100% 의무</text>

        <text x="120" y="344" font-size="19.5" class="lbl-sub">• 주 15시간 이상 개근 시</text>
        <text x="570" y="344" text-anchor="end" font-size="21.5" class="lbl-red">주휴수당 100% 의무</text>

        <text x="120" y="394" font-size="19.5" class="lbl-red">• 주 15시간 · 1년 이상 근속</text>
        <text x="570" y="394" text-anchor="end" font-size="22.5" class="lbl-red">법정 퇴직금 100% 의무!</text>

        <line x1="120" y1="424" x2="570" y2="424" class="ink-thin"/>
        <text x="120" y="464" font-size="19.5" class="lbl">퇴사 후 법정 지급 기한</text>
        <text x="570" y="464" text-anchor="end" font-size="22.5" class="lbl-red">14일 이내 전액 지급!</text>

        <rect x="118" y="494" width="454" height="98" rx="16" class="wc-amber ink-thin"/>
        <text x="345" y="534" text-anchor="middle" font-size="19.5" class="lbl">“5인 미만이라 퇴직금 없는 줄 알았다”는 말은</text>
        <text x="345" y="572" text-anchor="middle" font-size="22" class="lbl-red">2010년 법 개정 이후 100% 임금체불이 됩니다!</text>

        <!-- RIGHT ZONE: 5인 미만 매장에서 법적 0원 면제되는 항목 -->
        <ellipse cx="1065" cy="658" rx="255" ry="22" class="wc-mint"/>
        <rect x="782" y="88" width="566" height="82" rx="18" class="wc-mint ink"/>
        <text x="1065" y="139" text-anchor="middle" font-size="23.5" class="lbl-grn">반면 5인 미만은 ‘연차수당 0원’ 법적 면제!</text>

        <rect x="808" y="198" width="514" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="808" y="198" width="514" height="54" rx="18" class="wc-mint ink-thin"/>
        <text x="1065" y="233" text-anchor="middle" font-size="20.5" class="lbl-grn">근로기준법 제11조 · 제60조 적용 제외 범위</text>

        <text x="834" y="294" font-size="19.5" class="lbl-grn">• 5인 미만 미사용 연차수당</text>
        <text x="1296" y="294" text-anchor="end" font-size="22.5" class="lbl-grn">법적 의무 0원 면제!</text>

        <text x="834" y="344" font-size="19.5" class="lbl-grn">• 야간·연장·휴일 50% 가산</text>
        <text x="1296" y="344" text-anchor="end" font-size="21.5" class="lbl-grn">미적용 (1.0배 시급)</text>

        <text x="834" y="394" font-size="19.5" class="lbl-blue">• 5인 이상 딱 365일 퇴사 시</text>
        <text x="1296" y="394" text-anchor="end" font-size="21.5" class="lbl-blue">최대 11일분 (판례 확정)</text>

        <line x1="834" y1="424" x2="1296" y2="424" class="ink-thin"/>
        <text x="834" y="464" font-size="19.5" class="lbl">5인 미만 매장 주의할 단 1가지</text>
        <text x="1296" y="464" text-anchor="end" font-size="21.5" class="lbl-red">계약서 연차 약정 주의!</text>

        <rect x="834" y="494" width="462" height="98" rx="16" class="wc-mint ink-thin"/>
        <text x="1065" y="534" text-anchor="middle" font-size="19.5" class="lbl">5인 미만은 퇴직금만 정확히 주면 적법하며,</text>
        <text x="1065" y="572" text-anchor="middle" font-size="22" class="lbl-grn">주 20시간 기준 1인당 47만 원 연차 부담이 없습니다!</text>
        """,
    ),
    "long11_s02_ordinary_wage_trap.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 한 달 월급(평균임금)으로 줬다가 노동청 출석하는 함정 -->
        <ellipse cx="345" cy="658" rx="255" ry="22" class="wc-coral"/>
        <rect x="78" y="88" width="534" height="82" rx="18" class="wc-coral ink"/>
        <text x="345" y="139" text-anchor="middle" font-size="23.5" class="lbl-red">함정 · “월급이 111만 원이니 퇴직금도 111만?”</text>

        <rect x="94" y="198" width="502" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="94" y="198" width="502" height="54" rx="18" class="wc-slate ink-thin"/>
        <text x="345" y="233" text-anchor="middle" font-size="20.5" class="lbl-sub">2027 시급 10,700원 · 주 20시간 1년(365일) 근무</text>

        <text x="120" y="294" font-size="19.5" class="lbl-sub">• 매달 지급한 세전 급여</text>
        <text x="570" y="294" text-anchor="end" font-size="21.5" class="lbl">월 1,115,796원</text>

        <text x="120" y="344" font-size="19.5" class="lbl-sub">• 퇴직 전 3개월 급여 ÷ 91일</text>
        <text x="570" y="344" text-anchor="end" font-size="21.5" class="lbl">일당 36,784원</text>

        <text x="120" y="394" font-size="19.5" class="lbl-red">• 평균임금 × 30일 계산액</text>
        <text x="570" y="394" text-anchor="end" font-size="22" class="lbl-red">1,103,535원</text>

        <line x1="120" y1="424" x2="570" y2="424" class="ink-thin"/>
        <text x="120" y="464" font-size="19.5" class="lbl">이 금액만 송금했을 때 결과</text>
        <text x="570" y="464" text-anchor="end" font-size="23" class="lbl-red">18만 원 체불 진정!</text>

        <rect x="118" y="494" width="454" height="98" rx="16" class="wc-coral ink-thin"/>
        <text x="345" y="534" text-anchor="middle" font-size="19.5" class="lbl">91일 분모에 무급 휴무일까지 섞여 일당이 깎여</text>
        <text x="345" y="572" text-anchor="middle" font-size="22" class="lbl-red">1일 통상임금보다 낮아지는 역전이 터집니다!</text>

        <!-- RIGHT ZONE: 근로기준법 제2조 제2항 통상임금 하한 보호 정답 -->
        <ellipse cx="1065" cy="658" rx="255" ry="22" class="wc-blue"/>
        <rect x="782" y="88" width="566" height="82" rx="18" class="wc-blue ink"/>
        <text x="1065" y="139" text-anchor="middle" font-size="23.5" class="lbl-blue">법정 정답 · 근로기준법 제2조 제2항 통상임금!</text>

        <rect x="808" y="198" width="514" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="808" y="198" width="514" height="54" rx="18" class="wc-blue ink-thin"/>
        <text x="1065" y="233" text-anchor="middle" font-size="20.5" class="lbl-blue">평균임금이 통상임금보다 적으면 통상임금 적용!</text>

        <text x="834" y="294" font-size="19.5" class="lbl-blue">• 1일 통상임금 (4h × 10,700)</text>
        <text x="1296" y="294" text-anchor="end" font-size="22" class="lbl-blue">일당 42,800원!</text>

        <text x="834" y="344" font-size="19.5" class="lbl-grn">• 1년(365일) 법정 퇴직금</text>
        <text x="1296" y="344" text-anchor="end" font-size="23" class="lbl-grn">1,284,000원!</text>

        <text x="834" y="394" font-size="19.5" class="lbl-sub">• 풀타임(주 40h) 1년 퇴직금</text>
        <text x="1296" y="394" text-anchor="end" font-size="22" class="lbl">2,568,000원!</text>

        <line x1="834" y1="424" x2="1296" y2="424" class="ink-thin"/>
        <text x="834" y="464" font-size="19.5" class="lbl">퇴직·보험 포함 진짜 알바 시급</text>
        <text x="1296" y="464" text-anchor="end" font-size="23.5" class="lbl-red">시간당 15,502원!</text>

        <rect x="834" y="494" width="462" height="98" rx="16" class="wc-amber ink-thin"/>
        <text x="1065" y="534" text-anchor="middle" font-size="19.5" class="lbl">시급 10,700원만 보고 채용하면 큰일 납니다!</text>
        <text x="1065" y="572" text-anchor="middle" font-size="21.5" class="lbl-blue">주휴+4대보험+퇴직적립 합친 15,502원이 진짜 원가!</text>
        """,
    ),
    "long11_s03_30min_cliff_and_split_invalid.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 일주일 단 30분 차이! 14.5시간 vs 15시간 연 396만 원 절벽 -->
        <ellipse cx="345" cy="658" rx="255" ry="22" class="wc-amber"/>
        <rect x="78" y="88" width="534" height="82" rx="18" class="wc-amber ink"/>
        <text x="345" y="139" text-anchor="middle" font-size="23.5" class="lbl">일주일 30분 차이 · 1년 396만 원 인건비 절벽!</text>

        <rect x="94" y="198" width="502" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="94" y="198" width="502" height="54" rx="18" class="wc-amber ink-thin"/>
        <text x="345" y="233" text-anchor="middle" font-size="20.5" class="lbl">2027 시급 10,700원 알바 1명 12개월 누적 총부담</text>

        <text x="120" y="294" font-size="19.5" class="lbl-grn">• 주 14.5시간 (주휴·퇴직 0)</text>
        <text x="570" y="294" text-anchor="end" font-size="22" class="lbl-grn">연 816만 원</text>

        <text x="120" y="344" font-size="19.5" class="lbl-red">• 주 15.0시간 (주휴·보험·퇴직)</text>
        <text x="570" y="344" text-anchor="end" font-size="22" class="lbl-red">연 1,212만 원!</text>

        <text x="120" y="394" font-size="19.5" class="lbl-sub">• 5인 이상 연차(11일) 포함 시</text>
        <text x="570" y="394" text-anchor="end" font-size="21.5" class="lbl-red">연 1,248만 원!</text>

        <line x1="120" y1="424" x2="570" y2="424" class="ink-thin"/>
        <text x="120" y="464" font-size="19.5" class="lbl">단 30분 차이 1년 추가 지출</text>
        <text x="570" y="464" text-anchor="end" font-size="23.5" class="lbl-red">1인당 +396만 원!</text>

        <rect x="118" y="494" width="454" height="98" rx="16" class="wc-slate ink-thin"/>
        <text x="345" y="534" text-anchor="middle" font-size="19.5" class="lbl">단, 서류만 14시간이고 실제 16시간 일하면 소급 추징!</text>
        <text x="345" y="572" text-anchor="middle" font-size="21.5" class="lbl-blue">피크타임 교대 + 테이블오더로 실제 시간을 줄이세요</text>

        <!-- RIGHT ZONE: 월급에 퇴직금 분할 지급 무효 vs 파킹통장 월 적립 정답 -->
        <ellipse cx="1065" cy="658" rx="255" ry="22" class="wc-mint"/>
        <rect x="782" y="88" width="566" height="82" rx="18" class="wc-mint ink"/>
        <text x="1065" y="139" text-anchor="middle" font-size="23.5" class="lbl-grn">월급 내 분할 지급은 무효! 파킹통장에 모으세요</text>

        <rect x="808" y="198" width="514" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="808" y="198" width="514" height="54" rx="18" class="wc-mint ink-thin"/>
        <text x="1065" y="233" text-anchor="middle" font-size="20.5" class="lbl-grn">퇴사 날 월세 통장 안 흔들리는 유일한 안전장치</text>

        <text x="834" y="294" font-size="19.5" class="lbl-red">• “월급에 퇴직금 포함” 합의서</text>
        <text x="1296" y="294" text-anchor="end" font-size="21.5" class="lbl-red">판례상 무효(이중지급!)</text>

        <text x="834" y="344" font-size="19.5" class="lbl-grn">• 주 20h 알바 1명 월 적립액</text>
        <text x="1296" y="344" text-anchor="end" font-size="22" class="lbl-grn">월 107,000원 이체</text>

        <text x="834" y="394" font-size="19.5" class="lbl-blue">• 주 20h 알바 2명 매장 적립</text>
        <text x="1296" y="394" text-anchor="end" font-size="22" class="lbl-blue">월 214,000원 이체!</text>

        <line x1="834" y1="424" x2="1296" y2="424" class="ink-thin"/>
        <text x="834" y="464" font-size="19.5" class="lbl">1년 미만 중도 퇴사 시 적립금</text>
        <text x="1296" y="464" text-anchor="end" font-size="22.5" class="lbl-grn">100% 사장님 예비자금!</text>

        <rect x="834" y="494" width="462" height="98" rx="16" class="wc-mint ink-thin"/>
        <text x="1065" y="534" text-anchor="middle" font-size="19.5" class="lbl">사장님 명의 파킹통장에 매달 자동이체만 걸어두면</text>
        <text x="1065" y="572" text-anchor="middle" font-size="22" class="lbl-grn">이자는 사장님이 받고 퇴사 날엔 분쟁 0건 완료!</text>
        """,
    ),
    "long11_s04_new_calc_and_checkup.jpg": (
        1408,
        768,
        """
        <!-- LEFT ZONE: 2027 새해 근로계약서 갱신 전 필수 점검 3가지 -->
        <ellipse cx="345" cy="658" rx="255" ry="22" class="wc-blue"/>
        <rect x="78" y="88" width="534" height="82" rx="18" class="wc-blue ink"/>
        <text x="345" y="139" text-anchor="middle" font-size="23.5" class="lbl-blue">2027 새해 근로계약 갱신 전 필수 체크 3가지</text>

        <rect x="94" y="198" width="502" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="94" y="198" width="502" height="54" rx="18" class="wc-blue ink-thin"/>
        <text x="345" y="233" text-anchor="middle" font-size="20.5" class="lbl-blue">1월 1일 시급 10,700원 적용 전 반드시 끝낼 준비</text>

        <rect x="118" y="272" width="454" height="96" rx="14" class="wc-mint ink-thin"/>
        <text x="138" y="308" font-size="19.5" class="lbl-grn">① 5인 미만 전용 근로계약서 문구 확인</text>
        <text x="138" y="344" font-size="18" class="lbl-sub">불필요한 약정 유급연차 조항 및 퇴직금 분할 문구 삭제</text>

        <rect x="118" y="382" width="454" height="96" rx="14" class="wc-amber ink-thin"/>
        <text x="138" y="418" font-size="19.5" class="lbl">② 피크타임 14.5h vs 15h+ 시간표 비교</text>
        <text x="138" y="454" font-size="18" class="lbl-sub">주휴·4대보험·퇴직금 합산 1년 총원가로 인력 구성 결정</text>

        <rect x="118" y="492" width="454" height="98" rx="14" class="wc-slate ink-thin"/>
        <text x="138" y="528" font-size="19.5" class="lbl-blue">③ 급여일마다 ‘퇴직적립 파킹통장’ 자동이체</text>
        <text x="138" y="564" font-size="18" class="lbl-sub">인원별 법정 통상임금 퇴직금의 1/12씩 매달 자동 분리</text>

        <!-- RIGHT ZONE: 투표 1위 출시! 퇴직금·연차 계산기 & 30초 통합 진단 -->
        <ellipse cx="1065" cy="658" rx="255" ry="22" class="wc-mint"/>
        <rect x="782" y="88" width="566" height="82" rx="18" class="wc-mint ink"/>
        <text x="1065" y="139" text-anchor="middle" font-size="23.5" class="lbl-grn">투표 1위 출시! 우리 매장 퇴직적립액 5초 계산!</text>

        <rect x="808" y="198" width="514" height="422" rx="20" fill="#ffffff" class="ink"/>
        <rect x="808" y="198" width="514" height="54" rx="18" class="wc-emerald ink-thin"/>
        <text x="1065" y="233" text-anchor="middle" font-size="19.5" class="lbl">boozathink.com · 퇴직금 계산기 &amp; 30초 통합진단</text>

        <rect x="834" y="274" width="462" height="66" rx="14" class="wc-slate ink-thin"/>
        <text x="854" y="315" font-size="19.5" class="lbl">평균임금 vs 통상임금 하한 보호 1원 단위 판독</text>

        <rect x="834" y="354" width="462" height="66" rx="14" class="wc-blue ink-thin"/>
        <text x="854" y="395" font-size="19.5" class="lbl-blue">5인 미만 연차 면제 &amp; 365일 퇴사 11일 판례 반영</text>

        <rect x="834" y="434" width="462" height="66" rx="14" class="wc-mint ink-thin"/>
        <text x="854" y="475" font-size="19.5" class="lbl-grn">놓친 바우처·부가세·대환 ‘30초 통합 진단’ 오픈!</text>

        <rect x="834" y="514" width="462" height="80" rx="14" fill="#1d4ed8" class="ink-thin"/>
        <text x="1065" y="548" text-anchor="middle" font-size="20.5" font-weight="900" fill="#ffffff">검색창에 ‘부자생각’ · boozathink.com</text>
        <text x="1065" y="578" text-anchor="middle" font-size="18.5" font-weight="800" fill="#fde047">새해 근로계약서 쓰기 전 우리 가게 적립액부터 찍어보세요!</text>
        """,
    ),
}

EP14_SVGS = {
    "ep14_s1_5under_sev_shock.jpg": (
        1024,
        1024,
        """
        <ellipse cx="512" cy="924" rx="390" ry="26" class="wc-coral"/>
        <rect x="72" y="68" width="880" height="106" rx="24" class="wc-coral ink"/>
        <text x="512" y="133" text-anchor="middle" font-size="31.5" class="lbl-red">5인 미만 알바 1년 퇴사 · 퇴직금 vs 연차수당!</text>

        <!-- Left Card -->
        <rect x="72" y="208" width="420" height="492" rx="24" fill="#ffffff" class="ink"/>
        <rect x="72" y="208" width="420" height="72" rx="22" class="wc-coral ink-thin"/>
        <text x="282" y="254" text-anchor="middle" font-size="24.5" class="lbl-red">법정 퇴직금 (100% 의무!)</text>

        <text x="102" y="334" font-size="21" class="lbl-sub">• 기준: 주 15시간 · 1년 이상</text>
        <text x="102" y="390" font-size="21" class="lbl-red">• 5인 미만도 100% 지급!</text>
        <text x="102" y="446" font-size="21" class="lbl-red">• 통상임금 하한 보호 적용!</text>

        <rect x="100" y="510" width="364" height="154" rx="20" class="wc-amber ink-thin"/>
        <text x="282" y="558" text-anchor="middle" font-size="20.5" class="lbl-sub">2027 시급 10,700원 · 주 20h</text>
        <text x="282" y="610" text-anchor="middle" font-size="30" class="lbl-red">1,284,000원!</text>
        <text x="282" y="646" text-anchor="middle" font-size="18.5" class="lbl">(평균임금 110만 지급 시 체불!)</text>

        <!-- Right Card -->
        <rect x="532" y="208" width="420" height="492" rx="24" fill="#ffffff" class="ink"/>
        <rect x="532" y="208" width="420" height="72" rx="22" class="wc-mint ink-thin"/>
        <text x="742" y="254" text-anchor="middle" font-size="24.5" class="lbl-grn">미사용 연차수당 (면제!)</text>

        <text x="562" y="334" font-size="21" class="lbl-grn">• 상시 5인 미만: 적용 제외</text>
        <text x="562" y="390" font-size="21" class="lbl-grn">• 야간·연장 50% 가산: 면제</text>
        <text x="562" y="446" font-size="21" class="lbl-blue">• 5인 이상 365일 퇴사: 11일</text>

        <rect x="560" y="510" width="364" height="154" rx="20" class="wc-mint ink-thin"/>
        <text x="742" y="558" text-anchor="middle" font-size="20.5" class="lbl-grn">상시 근로자 5인 미만 매장</text>
        <text x="742" y="610" text-anchor="middle" font-size="31" class="lbl-grn">법적 의무 0원!</text>
        <text x="742" y="646" text-anchor="middle" font-size="18.5" class="lbl-blue">(단, 계약서 연차 약정 주의!)</text>

        <rect x="72" y="738" width="880" height="142" rx="24" class="wc-blue ink"/>
        <text x="512" y="794" text-anchor="middle" font-size="25" class="lbl">5인 미만 매장은 연차수당 의무는 0원이지만 퇴직금은 100% 의무!</text>
        <text x="512" y="846" text-anchor="middle" font-size="29.5" class="lbl-blue">특히 월급대로 110만 원만 줬다간 노동청 진정을 맞습니다!</text>
        """,
    ),
    "ep14_s2_ordinary_trap_and_reserve.jpg": (
        1024,
        1024,
        """
        <ellipse cx="512" cy="924" rx="390" ry="26" class="wc-blue"/>
        <rect x="72" y="64" width="880" height="102" rx="24" class="wc-blue ink"/>
        <text x="512" y="127" text-anchor="middle" font-size="31" class="lbl-blue">알바 퇴직금 분쟁 막는 3가지 결정적 숫자</text>

        <!-- Point 1 -->
        <rect x="72" y="196" width="880" height="214" rx="22" fill="#ffffff" class="ink"/>
        <rect x="98" y="218" width="234" height="48" rx="16" class="wc-coral ink-thin"/>
        <text x="215" y="250" text-anchor="middle" font-size="21.5" class="lbl-red">1 · 통상임금 역전</text>
        <text x="352" y="251" font-size="24" class="lbl">월급 111만 원인데 퇴직금은 128만 원!</text>
        <text x="104" y="308" font-size="21.5" class="lbl-sub">• 1일 평균임금(36,784원)보다 1일 통상임금(42,800원)이 높음</text>
        <text x="104" y="362" font-size="23" class="lbl-red">→ 근로기준법 제2조 제2항에 따라 1,284,000원 지급 필수!</text>

        <!-- Point 2 -->
        <rect x="72" y="432" width="880" height="214" rx="22" fill="#ffffff" class="ink"/>
        <rect x="98" y="454" width="234" height="48" rx="16" class="wc-amber ink-thin"/>
        <text x="215" y="486" text-anchor="middle" font-size="21.5" class="lbl">2 · 30분 차이 절벽</text>
        <text x="352" y="487" font-size="24" class="lbl">주 14.5h vs 15.0h = 연 396만 원 격차!</text>
        <text x="104" y="544" font-size="21.5" class="lbl-sub">• 주 14.5h(연 816만) vs 주 15.0h(주휴+보험+퇴직 = 연 1,212만)</text>
        <text x="104" y="598" font-size="23" class="lbl-blue">→ 퇴직·보험까지 합친 진짜 알바 원가는 시간당 15,502원!</text>

        <!-- Point 3 -->
        <rect x="72" y="668" width="880" height="214" rx="22" fill="#ffffff" class="ink"/>
        <rect x="98" y="690" width="234" height="48" rx="16" class="wc-mint ink-thin"/>
        <text x="215" y="722" text-anchor="middle" font-size="21.5" class="lbl-grn">3 · 분할약정 무효</text>
        <text x="352" y="723" font-size="24" class="lbl">월급에 쪼개 주지 말고 파킹통장 적립!</text>
        <text x="104" y="780" font-size="21.5" class="lbl-sub">• 재직 중 매달 퇴직금 포함 지급 약정은 무효 (이중 지급 위험)</text>
        <text x="104" y="834" font-size="23" class="lbl-grn">→ 사장님 별도 통장에 1인당 월 10.7만 원씩 자동이체가 정답!</text>
        """,
    ),
    "ep14_s3_new_calc_5sec.jpg": (
        1024,
        1024,
        """
        <ellipse cx="512" cy="918" rx="370" ry="24" class="wc-mint"/>
        <rect x="72" y="74" width="880" height="108" rx="24" class="wc-mint ink"/>
        <text x="512" y="140" text-anchor="middle" font-size="31" class="lbl-grn">투표 1위 출시! 우리 가게 퇴직적립액 5초 계산</text>

        <rect x="92" y="218" width="840" height="516" rx="26" fill="#ffffff" class="ink"/>
        <rect x="92" y="218" width="840" height="74" rx="24" class="wc-blue ink-thin"/>
        <text x="512" y="265" text-anchor="middle" font-size="25" class="lbl-blue">부자생각 퇴직금 · 5인미만 연차 월별 적립 계산기</text>

        <rect x="132" y="322" width="760" height="90" rx="18" class="wc-slate ink-thin"/>
        <text x="164" y="377" font-size="24.5" class="lbl">✔ 평균임금 vs 통상임금 하한 보호 자동 비교</text>

        <rect x="132" y="432" width="760" height="90" rx="18" class="wc-amber ink-thin"/>
        <text x="164" y="487" font-size="24.5" class="lbl">✔ 5인 미만 연차 면제 &amp; 365일 퇴사 11일 판례 반영</text>

        <rect x="132" y="542" width="760" height="90" rx="18" class="wc-mint ink-thin"/>
        <text x="164" y="597" font-size="24.5" class="lbl-grn">✔ 매장 인원별 매달 떼어둘 퇴직적립금 즉시 산출</text>

        <text x="512" y="694" text-anchor="middle" font-size="22.5" class="lbl-sub">회원가입 없이 슬라이더로 시급·근무시간·인원수 바로 대입</text>

        <rect x="92" y="766" width="840" height="122" rx="24" fill="#1d4ed8" class="ink"/>
        <text x="512" y="818" text-anchor="middle" font-size="29" font-weight="900" fill="#ffffff">검색창에 ‘부자생각’ · boozathink.com</text>
        <text x="512" y="862" text-anchor="middle" font-size="23.5" font-weight="800" fill="#fde047">새해 근로계약서 쓰기 전 우리 매장 적립액부터 확인하세요!</text>
        """,
    ),
}


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    ART_DIR.mkdir(parents=True, exist_ok=True)
    all_jobs = list(LONG11_SVGS.items()) + list(EP14_SVGS.items())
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
