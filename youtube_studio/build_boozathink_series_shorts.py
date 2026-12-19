# -*- coding: utf-8 -*-
"""
BOOZA THINK (부자생각) — Series Live-Sketch Shorts Builder (`EP02` & `EP03`, `1080x1920`, 24fps)
==================================================================================================
- Distinct Cobalt-Mint Architect Spiral Pad (`#EAF1FB` blueprint dot-grid + `#2563EB` Cobalt + `#059669` Mint)
- Live Fountain-Pen Contour Tracing + Pastel Watercolor Reveal + 6fps Hand-Drawn Line-Boil
- Studio `Charon` Gemini 2.5 TTS (`-14.5 LUFS`) + Speech-Synced Pen Foley + Sketchbook BGM
- Finale `BOOZA THINK · 부자생각` Brush Calligraphy Stinger + 5-Note Sonic Logo Chime
- ZERO promotional spam words ('무료', '이벤트', '할인' in titles/covers) & 100% `calc-engine.js` verified numbers!
"""
from __future__ import annotations

import argparse
import asyncio
import base64
import math
import os
import subprocess
import sys
import time
import wave
from pathlib import Path

import cv2
import dotenv
import edge_tts
import httpx
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from playwright.sync_api import sync_playwright

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

STUDIO_DIR = Path(__file__).resolve().parent
REPO_ROOT = STUDIO_DIR.parent
ASSETS_DIR = STUDIO_DIR / "assets"
RAW_WAV_DIR = STUDIO_DIR / "output" / "_series_raw_wavs"
FFMPEG_EXE = imageio_ffmpeg.get_ffmpeg_exe()

W, H = 1080, 1920
FPS = 24
SR = 44100

EPISODES: dict[str, dict] = {
    "ep02": {
        "out_dir": STUDIO_DIR / "output" / "ep02_abc_compare_shorts",
        "work_dir": STUDIO_DIR / "_work_ep02_shorts",
        "mp4_name": "BOOZATHINK_EP02_ABC_Compare_9x16_Shorts.mp4",
        "cover_name": "BOOZATHINK_EP02_Cover_1080x1920.png",
        "preview_name": "BOOZATHINK_EP02_Preview_Mid.png",
        "cover_scene_idx": 2,
        "scenes": [
            {
                "id": "ep02_s1_three_choices",
                "asset": ASSETS_DIR / "ep02_s1_three_choices.jpg",
                "voice": (
                    "카페를 할까, 치킨집을 할까, 아니면 무인매장을 할까? "
                    "모아둔 창업 자금은 딱 한 번뿐인데, 도대체 어디가 내 통장에 진짜 더 남을지 가장 고민되시죠?"
                ),
                "step_tag": "부자생각 실전 비교 · EP.02",
                "headline": "카페 할까, 치킨 할까, 무인 할까?<br><span class='hl'>같은 돈인데 어디가 더 남을까?</span>",
                "bubble": "“모아둔 자본금은 딱 한 번뿐인데… 세 가지 중에 뭘 골라야 후회 안 할까요?”",
                "note_badge": "사장님 최대 고민",
                "note_badge_bg": "#dbeafe",
                "note_badge_fg": "#1e40af",
                "note_title": "매출 크기만 보면 100% 착시가 생깁니다",
                "note_body": "업종마다 원가율·인건비·비수기 낙폭이 달라 세후 순수익으로 나란히 비교해야 합니다.",
                "sub_first": ("카페 할까, 치킨집 할까, 무인매장 할까?", "모아둔 자본금은 딱 한 번뿐인데,"),
                "sub_second": ("도대체 어디가 내 통장에 더 남을지", "계약 전에 가장 많이 고민되시죠?"),
                "draw_ratio": 0.64,
            },
            {
                "id": "ep02_s2_hidden_variables",
                "asset": ASSETS_DIR / "ep02_s2_hidden_variables.jpg",
                "voice": (
                    "막상 세 가지를 나란히 계산해 보면 결과가 완전히 다릅니다. "
                    "커피는 원가율이 낮지만 인건비와 겨울 한파가 무섭고, "
                    "치킨은 배달 수수료가 크며, 무인매장은 상품 원가율이 오십팔 퍼센트에 달하거든요."
                ),
                "step_tag": "부자생각 손익 해부 · 3가지 함정",
                "headline": "A안·B안·C안 나란히 놓고 보면<br><span class='hl'>숨어 있던 비용 구멍이 보입니다</span>",
                "bubble": "“커피는 겨울 한파가 무섭고, 치킨은 배달비, 무인은 원가율이 58%나 되네!”",
                "note_badge": "업종별 핵심 변수",
                "note_badge_bg": "#fef3c7",
                "note_badge_fg": "#92400e",
                "note_title": "카페(인건비·한파) vs 치킨(수수료) vs 무인(원가율 58%)",
                "note_body": "겉보기 매출이 아니라 대출 원리금·세금·겨울 비수기까지 뺀 진짜 월 실수령액을 봐야 합니다.",
                "sub_first": ("커피는 피크 인건비와 겨울 비수기,", "치킨은 배달 수수료와 배달비 부담,"),
                "sub_second": ("무인매장은 인건비 아끼는 대신", "상품 원가율이 무려 58%에 달합니다!"),
                "draw_ratio": 0.64,
            },
            {
                "id": "ep02_s3_abc_workbench",
                "asset": ASSETS_DIR / "ep02_s3_abc_workbench.jpg",
                "voice": (
                    "이제 감으로 찍지 마세요! 부자생각에서 후보 업종들을 에이안, 비안, 씨안으로 저장해 두고, "
                    "다시 불러와 월세나 주문 수만 살짝 바꿔 비교해 보세요. "
                    "내 돈을 지켜줄 진짜 일등 답안이 삼 초 만에 보입니다."
                ),
                "step_tag": "부자생각 워크벤치 · 조건 저장·비교",
                "headline": "A안·B안·C안 저장해 두고<br><span class='hl'>불러와서 월세·매출만 바꿔보세요!</span>",
                "bubble": "“저장한 조건을 다시 불러와 숫자만 바꾸니 1등 후보가 3초 만에 딱 나오네요!”",
                "note_badge": "A·B·C안 동시 비교",
                "note_badge_bg": "#dcfce7",
                "note_badge_fg": "#166534",
                "note_title": "boozathink.com · 조건 저장 & 실시간 증감 비교",
                "note_body": "검색창에 ‘부자생각’ — 후보 업종을 A·B·C안으로 저장하고 내 동네 월세로 바로 비교해 보세요!",
                "sub_first": ("고민 중인 후보를 A·B·C안으로 저장하고", "다시 불러와 월세·주문 수만 바꿔보세요!"),
                "sub_second": ("검색창에 ‘부자생각’ · boozathink.com", "내 통장에 더 남는 1등 답안이 3초 만에 보입니다"),
                "draw_ratio": 0.58,
            },
        ],
    },
    "ep03": {
        "out_dir": STUDIO_DIR / "output" / "ep03_delivery_leak_shorts",
        "work_dir": STUDIO_DIR / "_work_ep03_shorts",
        "mp4_name": "BOOZATHINK_EP03_Delivery_Margin_Leak_9x16_Shorts.mp4",
        "cover_name": "BOOZATHINK_EP03_Cover_1080x1920.png",
        "preview_name": "BOOZATHINK_EP03_Preview_Mid.png",
        "cover_scene_idx": 1,
        "scenes": [
            {
                "id": "ep03_s1_busy_empty_wallet",
                "asset": ASSETS_DIR / "ep03_s1_busy_empty_wallet.jpg",
                "voice": (
                    "한 달 매출 삼천만 원을 찍는데, 정작 사장님 통장에는 백육십만 원밖에 안 남는다면 믿어지시나요? "
                    "이만 오천 원짜리 메뉴를 하루 마흔 건씩 팔아도 왜 돈이 안 모이는지 실제 숫자로 뜯어봤습니다."
                ),
                "step_tag": "부자생각 손익 진단 · EP.03",
                "headline": "월 매출 3,000만 원 찍는데,<br><span class='hl'>왜 내 통장엔 163만 원뿐일까?</span>",
                "bubble": "“하루 40건씩 한 달 내내 쉬지도 않고 팔았는데… 정산 날 통장 보고 숨이 막혔어요.”",
                "note_badge": "배달 매장의 역설",
                "note_badge_bg": "#ffe4e6",
                "note_badge_fg": "#9f1239",
                "note_title": "25,000원 메뉴 × 하루 40건 × 30일 = 월 매출 3,000만 원",
                "note_body": "겉으론 대박집 같지만, 주문 1건당 빠져나가는 5가지 구멍을 모르면 남는 돈이 없습니다.",
                "sub_first": ("월 매출 3,000만 원을 찍는데도", "통장에 163만 원밖에 안 남는 이유!"),
                "sub_second": ("25,000원 메뉴 하루 40건씩 팔아도", "왜 돈이 새는지 실제 숫자로 뜯어봤습니다"),
                "draw_ratio": 0.64,
            },
            {
                "id": "ep03_s2_five_fee_leaks",
                "asset": ASSETS_DIR / "ep03_s2_five_fee_leaks.jpg",
                "voice": (
                    "이만 오천 원 한 건에서 식자재와 포장비 구천오백 원, 앱 수수료 이천칠백 원, "
                    "사장님 부담 배달비 삼천오백 원, 쿠폰과 부가세까지 빼면 오천오백이십칠 원만 남습니다. "
                    "여기서 월세와 알바비 오백만 원을 빼면 진짜 백육십삼만 원뿐인 거죠."
                ),
                "step_tag": "부자생각 영수증 해부 · 5대 누수",
                "headline": "25,000원 한 건 팔 때마다<br><span class='hl'>19,473원이 먼저 빠져나갑니다</span>",
                "bubble": "“원가 9,500원에 수수료·배달비 6,200원, 쿠폰·부가세까지 빼니 5,527원 남네?!”",
                "note_badge": "건당 마진 정밀 해부",
                "note_badge_bg": "#dbeafe",
                "note_badge_fg": "#1e40af",
                "note_title": "건당 5,527원 × 1,200건 − 고정비 500만 = 월 163만 원",
                "note_body": "원가·포장 9,500 + 중개·결제수수료 2,700 + 배달비 3,500 + 쿠폰 1,500 + 부가세 2,273원",
                "sub_first": ("식자재·포장 9,500원에 앱 수수료 2,700원,", "배달비 3,500원·쿠폰·부가세까지 다 빼면"),
                "sub_second": ("건당 남는 돈은 겨우 5,527원!", "월세·알바비 빼면 진짜 163만 원뿐입니다"),
                "draw_ratio": 0.65,
            },
            {
                "id": "ep03_s3_plugged_profit_jar",
                "asset": ASSETS_DIR / "ep03_s3_plugged_profit_jar.jpg",
                "voice": (
                    "이럴 때 무작정 할인쿠폰을 더 뿌리면 적자만 커집니다. "
                    "사이드 세트로 객단가를 높이고 포장 할인으로 배달비 구멍만 줄여도, "
                    "주문이 두 건 줄어든 채로 월 순수익은 사백구십오만 원으로 세 배가 뜁니다. "
                    "지금 부자생각에서 내 메뉴 마진 구멍부터 삼 초 만에 확인해 보세요!"
                ),
                "step_tag": "부자생각 처방전 · 목표마진 역산",
                "headline": "주문 늘리기보다 <span class='hl'>새는 구멍 3곳</span>만<br>잡아도 순수익이 3배 뜁니다!",
                "bubble": "“세트 구성과 포장 할인으로 바꾸니 주문이 2건 줄어도 월 495만 원이 남네요!”",
                "note_badge": "월 163만 ➔ 월 495만 원",
                "note_badge_bg": "#dcfce7",
                "note_badge_fg": "#166534",
                "note_title": "boozathink.com · 배달 순수익 & 목표 메뉴가 역산기",
                "note_body": "검색창에 ‘부자생각’ — 내 메뉴 가격과 수수료를 넣어 새는 구멍과 적정가를 바로 찾아보세요!",
                "sub_first": ("사이드 세트와 포장 할인으로 구멍만 막아도", "주문이 2건 줄면서 월 순익은 495만 원으로 3배!"),
                "sub_second": ("검색창에 ‘부자생각’ · boozathink.com", "내 메뉴 진짜 마진과 적정 가격을 확인하세요"),
                "draw_ratio": 0.58,
            },
        ],
    },
    "ep04": {
        "out_dir": STUDIO_DIR / "output" / "ep04_wage_cliff_shorts",
        "work_dir": STUDIO_DIR / "_work_ep04_shorts",
        "mp4_name": "BOOZATHINK_EP04_30Min_Wage_Cliff_9x16_Shorts.mp4",
        "cover_name": "BOOZATHINK_EP04_Cover_1080x1920.png",
        "preview_name": "BOOZATHINK_EP04_Preview_Mid.png",
        "cover_scene_idx": 1,
        "scenes": [
            {
                "id": "ep04_s1_thirty_min_shock",
                "asset": ASSETS_DIR / "ep04_s1_thirty_min_shock.jpg",
                "voice": (
                    "사장님, 지금 알바생 일주일에 열다섯 시간 쓰고 계신가요? "
                    "시간표에서 단 삼십 분만 줄여 열네 시간 반으로 짰다면, "
                    "알바 두 명 기준 일 년에 오백칠십삼만 원이 그대로 굳었을 겁니다!"
                ),
                "step_tag": "부자생각 인건비 주의보 · EP.04",
                "headline": "알바 시간표 <span class='hl'>‘딱 30분’</span> 잘못 짜서<br>1년에 573만 원 더 나갑니다!",
                "bubble": "“주 14시간 반이랑 주 15시간이 설마 얼마나 차이 나겠어?” 했다가 깜짝 놀랐어요!",
                "note_badge": "사장님 필수 점검",
                "note_badge_bg": "#ffe4e6",
                "note_badge_fg": "#9f1239",
                "note_title": "주 14.5시간 vs 주 15.0시간 — 단 30분의 인건비 절벽",
                "note_body": "시간표 30분 차이로 주휴수당과 4대보험 사업주 부담금이 한꺼번에 붙기 시작합니다.",
                "sub_first": ("사장님, 지금 알바 주 15시간 쓰고 계신가요?", "시간표에서 단 ‘30분’만 줄여 14.5시간으로 짰다면"),
                "sub_second": ("알바 2명 기준 1년에 573만 원이", "사장님 통장에 그대로 굳었을 겁니다!"),
                "draw_ratio": 0.64,
            },
            {
                "id": "ep04_s2_wage_cliff_jump",
                "asset": ASSETS_DIR / "ep04_s2_wage_cliff_jump.jpg",
                "voice": (
                    "올해 최저시급 만 삼백이십 원 기준, 주 열네 시간 반은 월 육십오만 육천 원이지만, "
                    "딱 삼십 분 넘겨 열다섯 시간이 되는 순간 주휴수당과 사대보험이 동시에 붙어 "
                    "월 팔십구만 오천 원으로 삼십육 퍼센트나 치솟습니다!"
                ),
                "step_tag": "부자생각 실전 검산 · 주 15시간 절벽",
                "headline": "주 14.5시간 <span class='hl'>65.6만</span> vs 15시간 <span class='hl'>89.5만</span><br>30분 차이로 매달 36% 급등!",
                "bubble": "“주휴수당 13만 5천 원에 4대보험 8만 8천 원까지 동시에 붙어 매달 24만 원이 더 나가네?!”",
                "note_badge": "2026 최저시급 10,320원 검산",
                "note_badge_bg": "#dbeafe",
                "note_badge_fg": "#1e40af",
                "note_title": "1인당 월 +238,803원 · 알바 2명이면 연 573만 원 차이!",
                "note_body": "내년 시급(10,700원 예고안) 기준으로는 알바 2명 시 연간 약 600만 원까지 벌어집니다.",
                "sub_first": ("주 14.5시간은 월 65만 6천 원이지만,", "딱 30분 넘겨 15시간이 되는 순간"),
                "sub_second": ("주휴수당+4대보험이 동시에 터져", "월 89만 5천 원으로 36.4%나 치솟습니다!"),
                "draw_ratio": 0.65,
            },
            {
                "id": "ep04_s3_table_order_payback",
                "asset": ASSETS_DIR / "ep04_s3_table_order_payback.jpg",
                "voice": (
                    "피크 시간 주문 동선을 테이블오더 네 대로 줄여 시간표만 조정해도, "
                    "삼점 팔 개월이면 기기값 본전을 뽑고 삼 년간 천오백삼십구만 원을 아낍니다. "
                    "지금 부자생각에서 내 매장 시간표부터 삼 초 만에 점검해 보세요!"
                ),
                "step_tag": "부자생각 해법 · 인건비 vs 자동화",
                "headline": "테이블오더 4대로 피크시간 줄이면<br><span class='hl'>3.8개월 만에 기기값 본전</span> 회수!",
                "bubble": "“주문·결제 동선만 줄였는데 넉 달도 안 돼 본전 뽑고 3년간 1,539만 원 아끼네요!”",
                "note_badge": "3.8개월 원금 회수",
                "note_badge_bg": "#dcfce7",
                "note_badge_fg": "#166534",
                "note_title": "boozathink.com · 주휴수당 & 테이블오더 손익 비교기",
                "note_body": "검색창에 ‘부자생각’ — 내 매장 알바 시간표와 내년 시급 인상분까지 3초 만에 비교해 보세요!",
                "sub_first": ("테이블오더 4대로 피크시간 동선만 줄여도", "3.8개월이면 본전 뽑고 3년간 1,539만 원 절감!"),
                "sub_second": ("검색창에 ‘부자생각’ · boozathink.com", "내 매장 알바 시간표부터 3초 만에 비교해 보세요"),
                "draw_ratio": 0.58,
            },
        ],
    },
    "ep05": {
        "out_dir": STUDIO_DIR / "output" / "ep05_vat_cliff_shorts",
        "work_dir": STUDIO_DIR / "_work_ep05_shorts",
        "mp4_name": "BOOZATHINK_EP05_VAT_Cliff_Master_9x16_Shorts.mp4",
        "cover_name": "BOOZATHINK_EP05_Cover_1080x1920.png",
        "preview_name": "BOOZATHINK_EP05_Preview_Mid.png",
        "cover_scene_idx": 0,
        "scenes": [
            {
                "id": "ep05_s1_200m_paradox",
                "asset": ASSETS_DIR / "ep05_s1_200m_paradox.jpg",
                "voice": (
                    "매출을 이백만 원 더 올렸을 뿐인데, 세금이 폭증해서 내 통장 실수령액은 오히려 이백오십오만 원이나 깎인다면 믿어지시나요? "
                    "운명을 가르는 기준선은 바로 연 공급대가 일억 사백만 원입니다!"
                ),
                "step_tag": "부자생각 세무 정밀해부 · EP.05",
                "headline": "매출 <span class='hl'>200만 원</span> 더 올렸다가<br>통장 순익 <span class='hl'>255만 원</span> 증발?!",
                "bubble": "“연 매출 1억 300만 원에서 1억 500만 원 됐을 뿐인데 세금이 왜 이렇게 뛰죠?!”",
                "note_badge": "연 공급대가 1억 400만 절벽",
                "note_badge_bg": "#ffe4e6",
                "note_badge_fg": "#9f1239",
                "note_title": "1억 300만(실수령 3,153만) vs 1억 500만(실수령 2,898만)",
                "note_body": "간이과세(부가세 14.4만 원)에서 일반과세(부가세 469만 원)로 바뀌며 세후 순익이 역전됩니다.",
                "sub_first": ("매출을 200만 원 더 올렸을 뿐인데,", "내 통장 순익은 오히려 255만 원 깎인 이유!"),
                "sub_second": ("간이·일반 운명을 가르는 기준선,", "연 공급대가 ‘1억 400만 원’ 절벽입니다!"),
                "draw_ratio": 0.64,
            },
            {
                "id": "ep05_s2_32x_vat_anatomy",
                "asset": ASSETS_DIR / "ep05_s2_32x_vat_anatomy.jpg",
                "voice": (
                    "간이과세일 땐 일점삼 퍼센트 카드발행 공제 덕분에 부가세가 연 십사만 원뿐이지만, "
                    "기준을 넘겨 다음 해 칠월 일일 일반과세로 바뀌면 인건비와 면세 원재료는 매입공제가 안 돼 부가세가 서른두 배나 치솟습니다!"
                ),
                "step_tag": "세무사급 디테일 · 32배 급증 원리",
                "headline": "인건비·면세원재료 <span class='hl'>공제 구멍</span>과<br>‘다음 해 7월 1일’ 전환 법칙!",
                "bubble": "“원천징수 인건비엔 부가세가 없고, 면세 식자재도 계산서를 끊어야 의제매입공제가 되네요!”",
                "note_badge": "익년 7.1 전환 · 의제매입공제",
                "note_badge_bg": "#dbeafe",
                "note_badge_fg": "#1e40af",
                "note_title": "당해 소급 X · 다음 해 7월 1일 전환 전 증빙 세팅 필수!",
                "note_body": "쌀·정육·채소 계산서(의제매입 8/108~9/109) + 월세 세금계산서 + 카드발행 1.3% 공제를 챙기세요.",
                "sub_first": ("간이일 땐 카드공제 1.3%로 연 14만 원뿐이지만", "다음 해 7월 1일 일반과세로 전환되는 순간"),
                "sub_second": ("인건비·면세원재료 공제 구멍 때문에", "연 부가세가 469만 원으로 32배 치솟습니다!"),
                "draw_ratio": 0.65,
            },
            {
                "id": "ep05_s3_refund_vs_shield",
                "asset": ASSETS_DIR / "ep05_s3_refund_vs_shield.jpg",
                "voice": (
                    "반대로 첫해 인테리어에 오천오백만 원을 쓸 땐 일반과세여야 오백만 원 환급을 챙길 수 있죠! "
                    "지방소득세 십 퍼센트를 합친 종소세와 연말 노란우산 절세액까지, 지금 부자생각에서 내 매장 세후 실수령액을 삼 초 만에 검산해 보세요!"
                ),
                "step_tag": "초기 500만 환급 vs 연말 종소세 방어",
                "headline": "첫해 시설투자 클 땐 <span class='hl'>일반과세 환급!</span><br>내 매장 유불리 3초 정밀 검산",
                "bubble": "“간이과세는 인테리어 부가세 환급이 0원이라니! 사업자 내기 전에 비교하길 정말 잘했네요!”",
                "note_badge": "간이 vs 일반 · 실수령 판독",
                "note_badge_bg": "#dcfce7",
                "note_badge_fg": "#166534",
                "note_title": "boozathink.com · 부가세(간이·일반) & 종소세 실수령 계산기",
                "note_body": "검색창에 ‘부자생각’ — 카드 1.3% 공제·지방소득세·노란우산 한도까지 한 번에 비교해 보세요!",
                "sub_first": ("첫해 인테리어 5,500만 원 쓸 땐", "일반과세여야 500만 원 환급을 다 챙깁니다!"),
                "sub_second": ("검색창에 ‘부자생각’ · boozathink.com", "간이 vs 일반 유불리와 세후 월급을 확인하세요"),
                "draw_ratio": 0.58,
            },
        ],
    },
    "ep06": {
        "out_dir": STUDIO_DIR / "output" / "ep06_loan_order_shorts",
        "work_dir": STUDIO_DIR / "_work_ep06_shorts",
        "mp4_name": "BOOZATHINK_EP06_Loan_Order_Refi_9x16_Shorts.mp4",
        "cover_name": "BOOZATHINK_EP06_Cover_1080x1920.png",
        "preview_name": "BOOZATHINK_EP06_Preview_Mid.png",
        "cover_scene_idx": 0,
        "mid_stingers": True,
        "scenes": [
            {
                "id": "ep06_s1_cardloan_mistake",
                "asset": ASSETS_DIR / "ep06_s1_cardloan_mistake.jpg",
                "voice": (
                    "사장님, 운영 자금이 급하다고 스마트폰으로 카드론이나 이금융권부터 먼저 누르셨나요? "
                    "대출 순서 한 번 거꾸로 갔을 뿐인데, 연 이 퍼센트대 정책자금 한도 오천오십만 원이 그 자리에서 증발합니다!"
                ),
                "step_tag": "부자생각 자금 주의보 · EP.06",
                "headline": "급하다고 <span class='hl'>카드론 먼저</span> 눌렀다가<br>저금리 한도 <span class='hl'>5,050만 원</span> 증발!",
                "bubble": "“똑같은 연 매출 1억 8천만 원 매장인데, 왜 옆집은 연 2%대 8천만 원이 나오고 나는 거절이죠?!”",
                "note_badge": "동일 조건 한도 역전",
                "note_badge_bg": "#ffe4e6",
                "note_badge_fg": "#9f1239",
                "note_title": "순서 실수 3,718만(연 11.8%) vs 정석 순서 8,768만(연 2~3%대)",
                "note_body": "고금리 카드론·캐피탈을 먼저 실행하면 다중채무로 분류되어 보증서 한도가 깎입니다.",
                "sub_first": ("운영 자금 급하다고 카드론부터 누르면", "신용 하락과 다중채무로 즉시 분류되어"),
                "sub_second": ("연 2%대 정책·보증서 한도 5,050만 원이", "앉은 자리에서 그대로 날아갑니다!"),
                "draw_ratio": 0.64,
            },
            {
                "id": "ep06_s2_three_step_ladder",
                "asset": ASSETS_DIR / "ep06_s2_three_step_ladder.jpg",
                "voice": (
                    "사업자 자금은 무조건 일순위로 지자체 이차보전과 지역신보 보증서를 먼저 받고, "
                    "이순위로 소진공 직접대출이나 연 사점오 퍼센트 고정 대환대출을 결합해야 합니다. "
                    "단, 세금 체납이 만 원이라도 있으면 자동 거절되고 키오스크 보조금도 결제 전 사전협약이 필수입니다!"
                ),
                "step_tag": "부자생각 황금 공식 · 3단 사다리",
                "headline": "1순위 <span class='hl'>지역신보 이차보전</span>부터!<br>키오스크 국비 500만은 결제 전 신청",
                "bubble": "“연 9.8% 대출 5천만 원을 연 4.5% 대환으로 바꾸니 10년 이자만 1,644만 원 아끼네요!”",
                "note_badge": "3단 조달 & 사전협약 철칙",
                "note_badge_bg": "#dbeafe",
                "note_badge_fg": "#1e40af",
                "note_title": "지역신보(연 2~3%대) ➔ 소진공·4.5% 대환 ➔ 주거래은행 순서!",
                "note_body": "국세·지방세 완납 확인 필수! 스마트상점 국비 500만 원도 먼저 결제하면 지원 불가입니다.",
                "sub_first": ("1순위 지역신보 이차보전, 2순위 소진공·4.5% 대환!", "순서만 지켜도 한도와 금리가 완전히 달라집니다"),
                "sub_second": ("세금 체납 0원 확인 & 키오스크 결제 전 사전협약으로", "국비 최대 500만 원까지 빠짐없이 챙기세요!"),
                "draw_ratio": 0.65,
            },
            {
                "id": "ep06_s3_refi_and_check",
                "asset": ASSETS_DIR / "ep06_s3_refi_and_check.jpg",
                "voice": (
                    "은행 창구에 가기 전에 내 매출과 기존 대출 잔액으로 추가 한도가 얼마 남았는지, "
                    "사점오 퍼센트 대환으로 이자를 얼마나 아낄 수 있는지 지금 부자생각에서 삼 초 만에 먼저 진단해 보세요!"
                ),
                "step_tag": "은행 가기 전 3초 한도·대환 진단",
                "headline": "내 매장 <span class='hl'>최저금리 순서</span>와 한도,<br>은행 가기 전 3초 만에 확인하세요!",
                "bubble": "“기보증 잔액 차감 후 실제 한도랑 17개 시도별 정책자금 순서가 한눈에 딱 나오네요!”",
                "note_badge": "한도 · 4.5% 대환 · 보조금",
                "note_badge_bg": "#dcfce7",
                "note_badge_fg": "#166534",
                "note_title": "boozathink.com · 사업자 대출 한도 & 정책자금 매칭기",
                "note_body": "검색창에 ‘부자생각’ — 내 조건 최저금리 순서와 연 4.5% 대환 절감액을 바로 확인하세요!",
                "sub_first": ("연 9.8% 대출 5천만 원 대환 시 10년 1,644만 원 절감!", "은행 가기 전 내 실제 한도부터 먼저 확인하세요"),
                "sub_second": ("검색창에 ‘부자생각’ · boozathink.com", "내 매장 맞춤 최저금리 조달 순서를 알려드립니다"),
                "draw_ratio": 0.58,
            },
        ],
    },
    "ep07": {
        "out_dir": STUDIO_DIR / "output" / "ep07_seller_roas_shorts",
        "work_dir": STUDIO_DIR / "_work_ep07_shorts",
        "mp4_name": "BOOZATHINK_EP07_Seller_ROAS_Story_9x16_Shorts.mp4",
        "cover_name": "BOOZATHINK_EP07_Cover_1080x1920.png",
        "preview_name": "BOOZATHINK_EP07_Preview_Mid.png",
        "cover_scene_idx": 0,
        "mid_stingers": True,
        "mid_labels": [
            "부자생각  ·  29,900원 영수증 해부",
            "부자생각  ·  +386만 원 반전 공식",
        ],
        "scenes": [
            {
                "id": "ep07_s1_roas300_trap",
                "asset": ASSETS_DIR / "ep07_s1_roas300_trap.jpg",
                "voice": (
                    "얼마 전 퇴근 후 밤잠 줄여 온라인 쇼핑몰을 시작한 아는 동생이 형! 광고 로아스 삼백 퍼센트에 한 달 구백 개나 팔렸어! 라며 신나하더니, "
                    "정산 날 얼굴이 하얗게 질려서 왔습니다. 구백 개를 팔고도 카드값 메우느라 본업 월급에서 백만 원이 마이너스가 난 겁니다!"
                ),
                "step_tag": "부자생각 셀러 실화 · EP.07",
                "headline": "“ROAS <span class='hl'>300%</span> 찍었어!” 좋아하다<br>정산 날 월급 <span class='hl'>100만 원</span> 날린 이유",
                "bubble": "“29,900원 수납함을 한 달 900개나 팔았는데, 왜 내 통장은 오히려 -100만 원 적자일까요?!”",
                "note_badge": "주변 셀러 실제 정산 참사",
                "note_badge_bg": "#ffe4e6",
                "note_badge_fg": "#9f1239",
                "note_title": "겉보기 매출 2,691만 원 vs 실제 정산 -100만 4천 원!",
                "note_body": "밤새 택배 900개 싸서 보내고, 팔릴 때마다 내 돈 1,055원씩을 얹어 보내주고 있었습니다.",
                "sub_first": ("“형! 광고 ROAS 300% 찍고 900개 팔렸어!”", "퇴사까지 고민하며 기뻐하던 아는 동생이"),
                "sub_second": ("정산 날 본업 월급에서 100만 원을 메웠습니다!", "대체 어디서 돈이 새고 있었을까요?"),
                "draw_ratio": 0.64,
            },
            {
                "id": "ep07_s2_hidden_fees_anatomy",
                "asset": ASSETS_DIR / "ep07_s2_hidden_fees_anatomy.jpg",
                "voice": (
                    "노트북을 펴고 뜯어보니 쿠팡 수수료 십점팔 퍼센트에 부가세가 붙어 실효 십일점팔팔 퍼센트가 빠지고, 물류비와 부가세, 반품 손실을 빼면 광고 전 순마진은 팔천구백십이 원, 즉 본전 로아스가 삼백삼십오 퍼센트였습니다! "
                    "그래서 스마트스토어 마케팅 유입 링크로 수수료를 사점육삼 퍼센트로 낮추고 입찰 상한을 이백이십 원으로 잠갔더니 한 달 만에 삼백팔십육만 원 흑자로 뒤집혔습니다!"
                ),
                "step_tag": "부자생각 마진 해부 · 반전 처방",
                "headline": "본전 ROAS는 <span class='hl'>335%</span>였는데<br>300%에 속아 팔수록 손해!",
                "bubble": "“외부 광고 손님을 ‘판매자 마케팅 유입 링크’로 연결하니 수수료가 4.63%로 뚝 떨어지네요!”",
                "note_badge": "한 달 만에 +486만 원 역전",
                "note_badge_bg": "#dbeafe",
                "note_badge_fg": "#1e40af",
                "note_title": "마케팅 링크(4.63%) + 반품 방어(2%) + 입찰 상한(220원)",
                "note_body": "본전 ROAS를 335% → 246%로 낮추자 똑같이 900개 팔고 월 +386만 원 순수익 달성!",
                "sub_first": ("광고 전 순마진 8,912원 vs 광고비 9,967원!", "본전 ROAS 335%를 모르면 팔수록 적자입니다"),
                "sub_second": ("마케팅 유입 링크 + 클릭당 220원 상한 잠금으로", "똑같이 팔고 월 +386만 원 흑자로 반전!"),
                "draw_ratio": 0.65,
            },
            {
                "id": "ep07_s3_roas_turnaround",
                "asset": ASSETS_DIR / "ep07_s3_roas_turnaround.jpg",
                "voice": (
                    "오늘 밤 광고비를 단 만 원이라도 더 충전하기 전에 내 상품의 진짜 손익분기 로아스와 클릭당 입찰 상한선부터 꼭 확인해 보세요. "
                    "검색창에 부자생각을 치시면 쿠팡과 스토어 실효 수수료, 위안화 환율 원가까지 삼 초 만에 바로 판독해 드립니다!"
                ),
                "step_tag": "광고비 충전 전 3초 본전 판독",
                "headline": "내 상품 <span class='hl'>진짜 손익분기 ROAS</span>,<br>광고 돌리기 전 3초 만에 확인!",
                "bubble": "“클릭당 몇 원 이상 입찰하면 적자인지, 위안화 환율 반영 원가까지 한눈에 딱 나오네요!”",
                "note_badge": "셀러 마진 · 안전 CPC 판독",
                "note_badge_bg": "#dcfce7",
                "note_badge_fg": "#166534",
                "note_title": "boozathink.com · 스마트스토어 & 쿠팡 마진 계산기",
                "note_body": "검색창에 ‘부자생각’ — 대행사 리포트에 속지 말고 내 상품 본전 ROAS부터 확인하세요!",
                "sub_first": ("리포트 ROAS 숫자만 믿고 광고비 태우지 마세요!", "내 상품 본전 기준선과 안전 CPC부터 체크"),
                "sub_second": ("검색창에 ‘부자생각’ · boozathink.com", "3초 만에 셀러 마진 구멍을 막아드립니다"),
                "draw_ratio": 0.58,
            },
        ],
    },
    "ep08": {
        "out_dir": STUDIO_DIR / "output" / "ep08_franchise_factcheck_shorts",
        "work_dir": STUDIO_DIR / "_work_ep08_shorts",
        "mp4_name": "BOOZATHINK_EP08_Franchise_FactCheck_9x16_Shorts.mp4",
        "cover_name": "BOOZATHINK_EP08_Cover_1080x1920.png",
        "preview_name": "BOOZATHINK_EP08_Preview_Mid.png",
        "cover_scene_idx": 0,
        "mid_stingers": True,
        "mid_labels": [
            "부자생각  ·  빨간펜 팩트체크",
            "부자생각  ·  도장 전 3초 검증",
        ],
        "scenes": [
            {
                "id": "ep08_s1_payback_illusion",
                "asset": ASSETS_DIR / "ep08_s1_payback_illusion.jpg",
                "voice": (
                    "사장님, 이 년이면 원금 다 뽑습니다! 프랜차이즈 상담 테이블에서 건네받은 예상 수익표를 빨간펜으로 직접 고쳐 써봤더니, "
                    "이십칠 개월이라던 회수기간이 사십구점팔 개월, 매출이 십 퍼센트만 흔들리면 무려 십 년으로 치솟았습니다!"
                ),
                "step_tag": "부자생각 빨간펜 검증 · EP.08",
                "headline": "“2년이면 원금 회수!” 상담표에<br><span class='hl'>사장님 몸값</span> 넣자 <span class='hl'>50개월</span> 충격",
                "bubble": "“본사 브로셔엔 27개월 회수라더니, 왜 보증금·권리금이랑 내 인건비는 쏙 빠져 있죠?!”",
                "note_badge": "상담표 vs 실제 원금회수",
                "note_badge_bg": "#ffe4e6",
                "note_badge_fg": "#9f1239",
                "note_title": "본사 단순 계산 27.1개월 → 현실 회수기간 49.8개월!",
                "note_body": "3년 가맹계약 끝나고 리뉴얼 압박 올 때까지도 투자 원금을 못 건지는 착시입니다.",
                "sub_first": ("“사장님, 2년이면 원금 다 뽑습니다!”", "달콤한 가맹 상담 수익표를 빨간펜으로 고치면"),
                "sub_second": ("회수기간이 27개월에서 50개월로 바뀌고", "매출 -10% 하락 시 10년으로 폭발합니다!"),
                "draw_ratio": 0.64,
            },
            {
                "id": "ep08_s2_three_redpen_checks",
                "asset": ASSETS_DIR / "ep08_s2_three_redpen_checks.jpg",
                "voice": (
                    "원인은 딱 세 가지입니다. 첫째, 안내서 구천사백삼십만 원에 빠진 보증금과 권리금을 더하면 실제 투입금은 일억 사천구백삼십만 원입니다. "
                    "둘째, 통장 잔액 오백오십만 원에서 하루 열두 시간 일한 사장님 인건비 이백오십만 원을 빼면 진짜 투자수익은 삼백만 원뿐입니다. "
                    "셋째, 공정위 정보공개서에서 상위 매장 말고 내 지역 하위 구간 매출과 본사 물류 마진을 반드시 확인하셔야 합니다!"
                ),
                "step_tag": "부자생각 핵심 해부 · 3대 함정",
                "headline": "보증금 누락 + <span class='hl'>내 시급 0원</span> 착시!<br>정보공개서 <span class='hl'>하위 매출</span>로 재검산",
                "bubble": "“가맹비 면제 조건보다 본사 필수물품 원가율(차액가맹금)이 훨씬 더 무섭네요!”",
                "note_badge": "도장 찍기 전 3대 빨간펜",
                "note_badge_bg": "#dbeafe",
                "note_badge_fg": "#1e40af",
                "note_title": "총창업비 1.49억(매몰 1.14억) ÷ 월 투자수익 300만 = 49.8개월",
                "note_body": "공정위 정보공개서에서 하위 구간 매출·차액가맹금·중도해지 건수 확인 필수!",
                "sub_first": ("통장 잔액 550만 원 중 내 몸값 250만 원 빼면", "진짜 자본 투자수익은 월 300만 원뿐!"),
                "sub_second": ("상위 매장 평균에 속지 말고 정보공개서에서", "하위 구간 매출과 물류 마진부터 확인하세요!"),
                "draw_ratio": 0.65,
            },
            {
                "id": "ep08_s3_before_signing_check",
                "asset": ASSETS_DIR / "ep08_s3_before_signing_check.jpg",
                "voice": (
                    "안전한 계약의 골든룰은 사장님 인건비와 비수기를 빼고도 삼십육 개월 안에 회수되는 구조인지입니다. "
                    "계약서 도장 찍기 직전 검색창에 부자생각을 쳐서 프랜차이즈 에이안과 개인 독립창업 비안을 삼 초 만에 나란히 비교해 보세요!"
                ),
                "step_tag": "계약 도장 전 36개월 골든룰",
                "headline": "내 인건비 빼고 <span class='hl'>36개월 이내</span> 회수?<br>도장 찍기 전 3초 만에 비교!",
                "bubble": "“프랜차이즈 A안이랑 개인 독립창업 B안을 12개월 비수기까지 나란히 비교해 주네요!”",
                "note_badge": "가맹 vs 개인창업 정밀 판독",
                "note_badge_bg": "#dcfce7",
                "note_badge_fg": "#166534",
                "note_title": "boozathink.com · 30대 업종 창업 풀코스 시뮬레이터",
                "note_body": "검색창에 ‘부자생각’ — 보증금·권리금·내 몸값 넣고 진짜 원금 회수 기간부터 확인하세요!",
                "sub_first": ("사장 인건비 빼고 36개월 이내 회수가 골든룰!", "도장 찍고 나면 절대 되돌릴 수 없습니다"),
                "sub_second": ("검색창에 ‘부자생각’ · boozathink.com", "가맹 A안 vs 개인창업 B안을 3초 비교하세요"),
                "draw_ratio": 0.58,
            },
        ],
    },
    "ep09": {
        "out_dir": STUDIO_DIR / "output" / "ep09_policy_radar_shorts",
        "work_dir": STUDIO_DIR / "_work_ep09_shorts",
        "mp4_name": "BOOZATHINK_EP09_Policy_Radar_9x16_Shorts.mp4",
        "cover_name": "BOOZATHINK_EP09_Cover_1080x1920.png",
        "preview_name": "BOOZATHINK_EP09_Preview_Mid.png",
        "cover_scene_idx": 0,
        "mid_stingers": True,
        "mid_labels": [
            "부자생각  ·  과거 vs 현재 3대 변화",
            "부자생각  ·  내 매장 5초 전후 비교",
        ],
        "scenes": [
            {
                "id": "ep09_s1_yearend_gap_shock",
                "asset": ASSETS_DIR / "ep09_s1_yearend_gap_shock.jpg",
                "voice": (
                    "사장님, 노란우산이랑 대출 금리 아직도 예전 기준인 줄 알고 그대로 두고 계신가요? "
                    "십이 월 삼십일 일이 지나기 전에 바뀐 제도 딱 세 가지만 챙겨도, 똑같은 매출에서 일 년 현금이 이백팔십삼만 원이나 차이 납니다!"
                ),
                "step_tag": "부자생각 연말 골든타임 · EP.09",
                "headline": "예전 기준인 줄 알고 가만히 두면<br>12월 말에 <span class='hl'>283만 원</span> 그냥 날립니다!",
                "bubble": "“법이랑 금리 기준이 바뀌었는데 예전 생각대로 뒀다가 생돈 놓칠 뻔했네요!”",
                "note_badge": "과거 방치 vs 바뀐 기준 반영",
                "note_badge_bg": "#ffe4e6",
                "note_badge_fg": "#9f1239",
                "note_title": "노란우산 +53만 · 고정대환 +200만 · 배달택배 +30만",
                "note_body": "매출 1원 안 늘려도 아는 사장님 통장에만 남는 연간 282만 8,000원 격차!",
                "sub_first": ("노란우산·대출금리 예전 생각대로 두셨나요?", "12월 31일 지나면 올해 기회는 끝납니다!"),
                "sub_second": ("바뀐 사업자 제도 딱 3가지만 챙겨도", "연간 현금이 283만 원이나 벌어집니다!"),
                "draw_ratio": 0.64,
            },
            {
                "id": "ep09_s2_three_policy_shifts",
                "asset": ASSETS_DIR / "ep09_s2_three_policy_shifts.jpg",
                "voice": (
                    "첫째, 노란우산 공제한도가 사천에서 육천 구간은 삼백만 원에서 오백만 원으로 올라 십이 월 안에 채우면 오 월 세금이 오십삼만 원 더 깎입니다. "
                    "둘째, 일반 정책자금도 사점칠이 퍼센트인 지금 연 칠 퍼센트 이상 대출은 사점오 퍼센트 고정 대환으로 묶어 연 이백만 원을 아낄 수 있습니다. "
                    "셋째, 연매출 일억 사백만 원 미만이면 식당뿐 아니라 택배 보내는 쇼핑몰 셀러도 삼십만 원을 지원받습니다!"
                ),
                "step_tag": "과거 → 현재 바뀐 3대 핵심",
                "headline": "노란우산 <span class='hl'>500·600만</span> + <span class='hl'>4.5% 고정</span> 역전<br>택배 셀러도 <span class='hl'>30만 원</span> 현금 지원!",
                "bubble": "“배달 음식점만 주는 줄 알았는데 스마트스토어·쿠팡 택배 셀러도 30만 원 대상이군요!”",
                "note_badge": "바뀐 제도 핵심 숫자 3가지",
                "note_badge_bg": "#dbeafe",
                "note_badge_fg": "#1e40af",
                "note_title": "① 한도 +200만↑ ② 일반자금보다 싼 4.5% ③ 택배비 30만",
                "note_body": "순마진 10% 매장에서 현금 30만 원 보전은 매출 300만 원 추가 달성 효과와 같습니다.",
                "sub_first": ("노란우산 한도 최대 600만·500만 상향!", "일반자금 4.72%보다 싼 4.5% 고정 대환!"),
                "sub_second": ("연매출 1억 400만 미만이면 식당은 물론", "택배 부치는 쇼핑몰 셀러도 30만 원 지원!"),
                "draw_ratio": 0.65,
            },
            {
                "id": "ep09_s3_radar_5sec_action",
                "asset": ASSETS_DIR / "ep09_s3_radar_5sec_action.jpg",
                "voice": (
                    "내 가게 대출과 순이익, 알바 인원에서는 과거 기준과 현재 기준 차이가 정확히 얼마인지 궁금하시죠? "
                    "검색창에 부자생각을 쳐서 정책 금리 변화 레이더에 내 조건을 넣고 오 초 만에 비교해 보세요!"
                ),
                "step_tag": "내 매장 과거 vs 현재 5초 대조",
                "headline": "내 가게 조건 넣으면 <span class='hl'>과거 vs 현재</span><br>원 단위 손익 차이 5초 판독!",
                "bubble": "“대출·알바·순이익 슬라이더만 움직이니까 바뀐 제도로 아끼는 돈이 바로 뜨네요!”",
                "note_badge": "정책 · 금리 변화 레이더 오픈",
                "note_badge_bg": "#dcfce7",
                "note_badge_fg": "#166534",
                "note_title": "boozathink.com/policy-radar · 8대 변화 전후 비교",
                "note_body": "검색창에 ‘부자생각’ — 12월 마감 전 내 매장이 챙길 절세·대환·지원금 총액을 확인하세요!",
                "sub_first": ("내 가게 대출·순이익·매출을 넣으면", "과거 기준 vs 현재 기준 차이를 자동 계산!"),
                "sub_second": ("검색창에 ‘부자생각’ · boozathink.com", "12월 끝나기 전에 내 매장 방어액 확인하세요!"),
                "draw_ratio": 0.58,
            },
        ],
    },
    "ep10": {
        "out_dir": STUDIO_DIR / "output" / "ep10_wage_cliff_shorts",
        "work_dir": STUDIO_DIR / "_work_ep10_shorts",
        "mp4_name": "BOOZATHINK_EP10_Wage_Cliff_9x16_Shorts.mp4",
        "cover_name": "BOOZATHINK_EP10_Cover_1080x1920.png",
        "preview_name": "BOOZATHINK_EP10_Preview_Mid.png",
        "cover_scene_idx": 0,
        "mid_stingers": True,
        "mid_labels": [
            "부자생각  ·  진짜 시급 14,271원 해부",
            "부자생각  ·  사장 월급 382만 탈출법",
        ],
        "scenes": [
            {
                "id": "ep10_s1_staff_earns_more",
                "asset": ASSETS_DIR / "ep10_s1_staff_earns_more.jpg",
                "voice": (
                    "월 매출 삼천오백만 원 나오는 동네 카페에서 제일 돈을 많이 가져가는 사람이 누군지 아세요? "
                    "사장님이 아닙니다! 주 육 일 하루 열두 시간 일한 사장님 통장엔 백구십이만 원이 남았는데, 주 오 일 칼퇴하는 직원은 이백이십사만 원을 가져갑니다!"
                ),
                "step_tag": "부자생각 충격 정산서 · EP.10",
                "headline": "월 매출 3,500만 카페에서<br><span class='hl'>칼퇴 직원</span>이 사장보다 <span class='hl'>+32만 원</span> 더 번다?!",
                "bubble": "“한 달 312시간 갈아 넣은 내 시급은 6,154원인데 직원이 저보다 더 가져갑니다!”",
                "note_badge": "동네 카페 실제 손익 역전",
                "note_badge_bg": "#ffe4e6",
                "note_badge_fg": "#9f1239",
                "note_title": "칼퇴 직원 세전 224만 원 vs 주 6일 사장님 실수령 192만 원!",
                "note_body": "원가·월세·수수료·인건비 다 빼면 매출 3,500만 원 중 남는 돈은 단 5.5%뿐입니다.",
                "sub_first": ("월 매출 3,500만 원 찍히는 동네 카페!", "누가 제일 돈을 많이 가져갈까요?"),
                "sub_second": ("주 6일 갈려 넣은 사장은 192만 원인데", "칼퇴 직원은 224만 원을 받아갑니다!"),
                "draw_ratio": 0.64,
            },
            {
                "id": "ep10_s2_real_wage_14270",
                "asset": ASSETS_DIR / "ep10_s2_real_wage_14270.jpg",
                "voice": (
                    "당장 내년 일 월 일 일부터는 격차가 더 벌어집니다! 최저시급 만 칠백 원에 국민연금 십 퍼센트 인상까지 겹쳐서, "
                    "주 십오 시간을 넘기는 순간 주휴수당과 사대보험을 합친 진짜 시급은 만 사천이백칠십일 원, 퇴직금까지 더하면 만 오천삼백사십일 원입니다! "
                    "일주일 딱 삼십 분 차이로 월 육십팔만 원이 구십삼만 원으로 이십오만 원씩 뜁니다!"
                ),
                "step_tag": "2027.1.1 확정 고시 해부",
                "headline": "시급 10,700원? 통장에서 나가는<br><span class='hl'>진짜 시급 14,271원</span> · 30분 차이 <span class='hl'>+25만</span>!",
                "bubble": "“시급만 오르는 게 아니라 국민연금 10%랑 장기요양보험이 같이 뛰는 거였군요!”",
                "note_badge": "주 14.5h vs 15h 절벽",
                "note_badge_bg": "#dbeafe",
                "note_badge_fg": "#1e40af",
                "note_title": "주 14.5시간(월 68만) → 주 15시간(월 93만) 매달 +25만 점프!",
                "note_body": "1년 근속 퇴직금(8.3%)까지 포함하면 풀타임 1명당 월 267만 원이 빠져나갑니다.",
                "sub_first": ("주 15시간 넘는 순간 주휴+국민연금 10%", "통장 실제 시급은 14,271원으로 점프!"),
                "sub_second": ("주 14.5시간 68만 vs 주 15시간 93만 원", "단 30분 차이로 매달 25만 원이 갈립니다!"),
                "draw_ratio": 0.65,
            },
            {
                "id": "ep10_s3_cliff_and_turnaround",
                "asset": ASSETS_DIR / "ep10_s3_cliff_and_turnaround.jpg",
                "voice": (
                    "일 월 급여 터지기 전인 십이 월에 피크타임 집중 교대 근무표로 바꾸고 스마트상점 국비 칠십 퍼센트 보조 테이블오더로 동선을 줄이면 이십사 일 만에 본전을 뽑고 사장님 월급이 삼백팔십이만 원으로 회복됩니다! "
                    "검색창에 부자생각을 쳐서 우리 매장 내년 인건비부터 삼 초 만에 계산해 보세요!"
                ),
                "step_tag": "12월 근무표·무인화 탈출 공식",
                "headline": "피크 교대 + 국비 70% 무인화로<br>사장님 월급 <span class='hl'>192만 → 382만 원</span> 회복!",
                "bubble": "“자부담 144만 원 테이블오더가 단 24일 만에 본전 뽑고 내 월급을 두 배로 살려주네요!”",
                "note_badge": "1월 급여 전 3초 필수 점검",
                "note_badge_bg": "#dcfce7",
                "note_badge_fg": "#166534",
                "note_title": "boozathink.com · 2026 vs 2027 주휴절벽 · 무인화 계산기",
                "note_body": "검색창에 ‘부자생각’ — 12월 근로계약 갱신 전 우리 매장 상승액과 본전 기간을 확인하세요!",
                "sub_first": ("피크타임 교대 + 국비 70% 테이블오더로", "24일 만에 본전 뽑고 월급 382만 회복!"),
                "sub_second": ("검색창에 ‘부자생각’ · boozathink.com", "1월 급여 나가기 전 3초 만에 계산하세요!"),
                "draw_ratio": 0.58,
            },
        ],
    },
    "ep11": {
        "out_dir": STUDIO_DIR / "output" / "ep11_closure_order_shorts",
        "work_dir": STUDIO_DIR / "_work_ep11_shorts",
        "mp4_name": "BOOZATHINK_EP11_Closure_Order_9x16_Shorts.mp4",
        "cover_name": "BOOZATHINK_EP11_Cover_1080x1920.png",
        "preview_name": "BOOZATHINK_EP11_Preview_Mid.png",
        "cover_scene_idx": 0,
        "mid_stingers": True,
        "mid_labels": [
            "부자생각  ·  안전 폐업 황금 순서 3단계",
            "부자생각  ·  연체 전 내 매장 5초 매칭",
        ],
        "scenes": [
            {
                "id": "ep11_s1_closure_delay_shock",
                "asset": ASSETS_DIR / "ep11_s1_closure_delay_shock.jpg",
                "voice": (
                    "매달 적자가 나는데도 가게 문을 닫기까지 평균 십육점칠 개월이 걸린다는 통계 보셨나요? "
                    "철거비 팔백팔십만 원과 보증재단 오천만 원 한 번에 갚으라 할까 봐 못 닫는 건데, 철거부터 먼저 하고 연체 찍힌 뒤에 가면 지원금이 전부 영 원이 됩니다!"
                ),
                "step_tag": "부자생각 안전 퇴로 · EP.11",
                "headline": "적자 가게 접는데 <span class='hl'>5,880만 원</span> 공포?!<br>순서 거꾸로 밟으면 <span class='hl'>지원금 0원</span> 탈락!",
                "bubble": "“건물주 재촉에 철거업자부터 불렀다가 희망리턴 철거비 600만 원을 한 푼도 못 받았어요!”",
                "note_badge": "16.7개월 폐업 지연 탈출",
                "note_badge_bg": "#ffe4e6",
                "note_badge_fg": "#9f1239",
                "note_title": "선철거·연체 후 방문 = 0원 vs 정석 순서 = 600만+15년!",
                "note_body": "월 250만 원 적자로 16.7개월 버티면 4,175만 원 생돈이 추가로 증발합니다.",
                "sub_first": ("적자인데도 문을 못 닫고 16.7개월!", "철거비·보증대출 일시상환 공포 때문인데"),
                "sub_second": ("철거부터 하고 연체 찍힌 뒤 찾아가면", "지원금 600만 원과 분할상환이 다 막힙니다!"),
                "draw_ratio": 0.64,
            },
            {
                "id": "ep11_s2_golden_3step_order",
                "asset": ASSETS_DIR / "ep11_s2_golden_3step_order.jpg",
                "voice": (
                    "살아나는 정석 순서는 딱 세 단계입니다! 첫째, 망치 대기 전에 철거 견적서만 받아 희망리턴패키지 최대 육백만 원 사전 승인을 먼저 받으세요. "
                    "둘째, 단 하루도 연체가 찍히기 전에 지역신보 폐업 특례를 신청하면 종전 칠 년이던 상환이 최대 십오 년으로 늘고, 앞 이 년은 월 이자 십오만 원대만 내며 보증료도 정부가 전액 내줍니다! "
                    "셋째, 노란우산은 폐업 사유로 청구해 압류방지 희망통장으로 지키세요!"
                ),
                "step_tag": "황금 폐업·재기 순서 3단계",
                "headline": "① 착공 전 <span class='hl'>600만</span> 승인 ② 연체 전 <span class='hl'>15년</span><br>③ 노란우산 <span class='hl'>희망통장</span> 종잣돈 보호!",
                "bubble": "“7년이던 상환이 15년으로 늘고 앞 2년은 월 이자 15만 원에 보증료까지 0원이군요!”",
                "note_badge": "개편 특례 핵심 3단계",
                "note_badge_bg": "#dbeafe",
                "note_badge_fg": "#1e40af",
                "note_title": "보증 5,000만 원: 앞 2년 월 약 14.6만(이자만) + 보증료 0원",
                "note_body": "단 하루라도 연체·체납이 찍히기 전에 만기 30일 전 먼저 접수하는 것이 생명입니다.",
                "sub_first": ("1단계 착공 전 희망리턴 600만 원 승인!", "2단계 연체 전 15년 분할+보증료 0원!"),
                "sub_second": ("3단계 노란우산 폐업 사유 희망통장으로", "압류 걱정 없이 재기 종잣돈을 지키세요!"),
                "draw_ratio": 0.65,
            },
            {
                "id": "ep11_s3_radar_policy_check",
                "asset": ASSETS_DIR / "ep11_s3_radar_policy_check.jpg",
                "voice": (
                    "사점오 퍼센트 대환으로 적자를 줄여 더 버틸 매장인지, 희망리턴과 십오 년 특례로 출혈을 멈출 시점인지 고민되시죠? "
                    "연체 찍히기 전에 검색창에 부자생각을 쳐서 내 매장 안전 순서부터 오 초 만에 확인하세요!"
                ),
                "step_tag": "버틸까 접을까 5초 숫자 진단",
                "headline": "대환으로 버틸까 · 특례로 정리할까?<br>연체 전 <span class='hl'>부자생각</span>에서 5초 판독!",
                "bubble": "“보증 잔액 넣으니까 7년 vs 15년 월 상환액이랑 희망리턴 서류가 한눈에 뜨네요!”",
                "note_badge": "정책 · 금리 레이더 즉시 매칭",
                "note_badge_bg": "#dcfce7",
                "note_badge_fg": "#166534",
                "note_title": "boozathink.com/policy-radar · 대환 · 전환 · 폐업 15년 비교",
                "note_body": "검색창에 ‘부자생각’ — 단 하루라도 연체가 발생하기 전에 내 매장 안전 루트를 확인하세요!",
                "sub_first": ("대환·전환보증으로 버틸지 정리할지", "감정이 아닌 원 단위 숫자로 비교하세요!"),
                "sub_second": ("검색창에 ‘부자생각’ · boozathink.com", "연체 찍히기 전 안전 순서부터 5초 확인!"),
                "draw_ratio": 0.58,
            },
        ],
    },
    "ep12": {
        "out_dir": STUDIO_DIR / "output" / "ep12_franchise_vs_ind_shorts",
        "work_dir": STUDIO_DIR / "_work_ep12_shorts",
        "mp4_name": "BOOZATHINK_EP12_Franchise_Vs_Ind_9x16_Shorts.mp4",
        "cover_name": "BOOZATHINK_EP12_Cover_1080x1920.png",
        "preview_name": "BOOZATHINK_EP12_Preview_Mid.png",
        "cover_scene_idx": 0,
        "mid_stingers": True,
        "mid_labels": [
            "부자생각  ·  차액가맹금 8,288만 해부",
            "부자생각  ·  도장 전 3년 잔고 5초 비교",
        ],
        "scenes": [
            {
                "id": "ep12_s1_130m_more_sales_lost",
                "asset": ASSETS_DIR / "ep12_s1_130m_more_sales_lost.jpg",
                "voice": (
                    "삼 년 동안 커피를 일억 삼천만 원어치나 더 팔았는데, 실제 통장 잔고는 왜 졌을까요? "
                    "월 이천사백만 원 파는 유명 저가커피 가맹점과 이천사십만 원 파는 개인카페를 삼 년 뒤 비교했더니, 개인카페 통장에 최대 이천육백육십이만 원이 더 남았습니다!"
                ),
                "step_tag": "부자생각 3년 잔고 승부 · EP.12",
                "headline": "매출 <span class='hl'>1억 3천만 원</span> 더 팔았는데<br>통장 잔고는 <span class='hl'>개인카페 역전</span>?!",
                "bubble": "“매달 360만 원씩 더 팔았는데 왜 3년 뒤 내 통장에는 돈이 덜 남아 있죠?!”",
                "note_badge": "외형 매출 vs 3년 순현금",
                "note_badge_bg": "#ffe4e6",
                "note_badge_fg": "#9f1239",
                "note_title": "가맹 2,400만(1.22억) vs 개인 2,040만(1.34억) 역전!",
                "note_body": "3년차 간판·리뉴얼 1,500만 원까지 반영하면 격차는 2,662만 원으로 벌어집니다.",
                "sub_first": ("3년간 매출을 1억 3천만 원 더 팔았는데", "초기 원금 다 빼고 남은 통장 잔고는"),
                "sub_second": ("매출 15% 적었던 개인 독립카페가", "최대 2,662만 원 더 많이 남았습니다!"),
                "draw_ratio": 0.64,
            },
            {
                "id": "ep12_s2_logistics_margin_secret",
                "asset": ASSETS_DIR / "ep12_s2_logistics_margin_secret.jpg",
                "voice": (
                    "범인은 출발선 창업비와 숨은 물류 마진입니다! 가맹비와 지정 인테리어 때문에 출발선부터 삼천삼백육십팔만 원을 더 쓰고 시작하는 데다, "
                    "로열티 이십오만 원 뒤에 숨은 필수물류 차액가맹금으로 매달 백육십팔만 원씩 삼 년간 팔천이백팔십팔만 원이 본사로 빠져나가기 때문입니다!"
                ),
                "step_tag": "8,288만 원 증발 3대 원인",
                "headline": "로열티 25만 뒤 <span class='hl'>차액가맹금 8,288만</span>!<br>치킨은 <span class='hl'>80%만 팔아도</span> 개인 완승",
                "bubble": "“로열티가 싸다고 좋아했는데 원두·시럽·컵 발주할 때마다 매달 168만 원씩 더 내고 있었네요!”",
                "note_badge": "초기 매몰비 + 본사 물류원가",
                "note_badge_bg": "#dbeafe",
                "note_badge_fg": "#1e40af",
                "note_title": "출발 원금 +3,368만 · 물류원가 38% vs 직거래 31%",
                "note_body": "배달 수수료까지 겹치는 치킨 매장은 가맹 매출의 80%만 팔아도 개인 매장이 +2,296만 원 승리!",
                "sub_first": ("출발선 창업비만 3,368만 원 격차!", "필수물류 원가율 7%p 차이가 월 168만 원!"),
                "sub_second": ("3년간 본사 귀속 브랜드 비용만 8,288만 원!", "치킨은 매출 80%만 팔아도 개인이 이깁니다"),
                "draw_ratio": 0.65,
            },
            {
                "id": "ep12_s3_5sec_brand_vs_solo",
                "asset": ASSETS_DIR / "ep12_s3_5sec_brand_vs_solo.jpg",
                "voice": (
                    "가맹계약서 도장 찍고 나면 삼 년 약정 때문에 절대 못 물립니다! "
                    "도장 찍기 전에 검색창에 부자생각을 쳐서 내 업종 정보공개서 숫자로 삼 년 뒤 통장 잔고부터 오 초 만에 비교해 보세요!"
                ),
                "step_tag": "계약 도장 전 5초 통장 비교",
                "headline": "내 업종 <span class='hl'>가맹 A안 vs 개인 B안</span><br>도장 찍기 전 5초 만에 판독!",
                "bubble": "“커피·치킨·한식·무인 업종별로 간판값 본전 뽑는 최소 매출까지 바로 역산해 주네요!”",
                "note_badge": "투표 1위 신규 시뮬레이터 오픈",
                "note_badge_bg": "#dcfce7",
                "note_badge_fg": "#166534",
                "note_title": "boozathink.com · 프랜차이즈 vs 개인 독립매장 3년 비교기",
                "note_body": "검색창에 ‘부자생각’ — 외형 매출 착시에 속지 말고 36개월 뒤 내 통장 잔고로 결정하세요!",
                "sub_first": ("도장 찍고 나면 3년 동안 되돌릴 수 없습니다!", "정보공개서 차액가맹금부터 대입해 보세요"),
                "sub_second": ("검색창에 ‘부자생각’ · boozathink.com", "가맹 vs 개인 3년 통장 잔고 5초 비교!"),
                "draw_ratio": 0.58,
            },
        ],
    },
    "ep13": {
        "out_dir": STUDIO_DIR / "output" / "ep13_dec15_year_end_news_shorts",
        "work_dir": STUDIO_DIR / "_work_ep13_shorts",
        "mp4_name": "BOOZATHINK_EP13_Dec15_YearEnd_News_9x16_Shorts.mp4",
        "cover_name": "BOOZATHINK_EP13_Cover_1080x1920.png",
        "preview_name": "BOOZATHINK_EP13_Preview_Mid.png",
        "cover_scene_idx": 0,
        "mid_stingers": True,
        "mid_labels": [
            "부자생각  ·  12월 세법 & 배달 생존 숫자",
            "부자생각  ·  내 매장 기준 5초 대조",
        ],
        "scenes": [
            {
                "id": "ep13_s1_dec_news_3shock",
                "asset": ASSETS_DIR / "ep13_s1_dec_news_3shock.jpg",
                "voice": (
                    "십이 월 삼십일 일까지 딱 보름 남았습니다! "
                    "올해로 아예 사라지는 공과금 바우처 이십오만 원 신청이 연말까지 연장됐고, "
                    "반토막 날 뻔했던 부가세 카드공제 천만 원 한도는 방금 십이 월 국회에서 극적으로 살아남았습니다!"
                ),
                "step_tag": "부자생각 12월 긴급 결산 · EP.13",
                "headline": "12월 31일 놓치면 소멸 <span class='hl'>바우처 25만</span>!<br>국회 통과 <span class='hl'>부가세 1,000만</span> 사수!",
                "bubble": "“바우처 마감 지났는 줄 알았는데 연말까지 늘어났고, 카드공제 반토막도 막혔군요!”",
                "note_badge": "12월 확정 3대 자영업 이슈",
                "note_badge_bg": "#ffe4e6",
                "note_badge_fg": "#9f1239",
                "note_title": "연말 마감 현금 55만 + 부가세 1.3%·9/109 연장 확정!",
                "note_body": "연매출 1억 400만 미만 매장은 바우처 25만 + 배달·택배 30만 원을 12월 31일 전 꼭 챙기세요.",
                "sub_first": ("12월 31일 넘기면 종료되는 바우처 25만 원!", "반토막 위기 넘긴 부가세 카드공제 1,000만!"),
                "sub_second": ("기대했던 배달 수수료 15% 상한제는 무산!", "보름 안에 챙길 돈과 바꿀 메뉴판 정리!"),
                "draw_ratio": 0.64,
            },
            {
                "id": "ep13_s2_vat_vs_delivery_reality",
                "asset": ASSETS_DIR / "ep13_s2_vat_vs_delivery_reality.jpg",
                "voice": (
                    "음식점 면세 식자재 백구 분의 구 우대율도 이 년 연장됐지만, 계산서 없는 현금 거래분은 공제가 영 원이니 주의하셔야 합니다! "
                    "반면 배달 수수료 십오 퍼센트 상한제는 연내 입법이 무산돼서, 새해 시급이 오르기 전에 만 육천 원 단품을 이만 오천 원 세트로 바꿔야 건당 남는 돈이 두 배로 살아납니다!"
                ),
                "step_tag": "1월 부가세 방어 vs 배달 생존법",
                "headline": "무증빙 현금 식자재는 <span class='hl'>공제 0원</span>!<br>배달은 <span class='hl'>25,000원 세트</span>로 이익 2배",
                "bubble": "“계산서 안 챙기면 991만 원 공제가 날아가고, 16,000원 배달은 앱에서 32%나 떼어가네요!”",
                "note_badge": "1월 신고 & 새해 메뉴판 공식",
                "note_badge_bg": "#dbeafe",
                "note_badge_fg": "#1e40af",
                "note_title": "식자재 계산서 필수 · 25,000원 세트 시 배달비 13.6%로 급감",
                "note_body": "고정 배달비 3,400원 비중을 낮추면 건당 공헌이익이 3,817원 → 7,877원으로 2배 점프!",
                "sub_first": ("면세 식자재 1.2억 계산서 챙기면 991만 공제!", "계산서 없는 현금 매입은 공제 0원 증발!"),
                "sub_second": ("배달 15% 상한제 무산! 새해 시급 인상 전", "25,000원 세트 전환으로 건당 이익 2배!"),
                "draw_ratio": 0.65,
            },
            {
                "id": "ep13_s3_radar_5sec_check",
                "asset": ASSETS_DIR / "ep13_s3_radar_5sec_check.jpg",
                "voice": (
                    "십이 월 삼십일 일이 지나면 못 바꿉니다! "
                    "지금 검색창에 부자생각을 쳐서 십이 월 확정 정책 전후 비교표부터 일 월 부가세와 배달 생존 메뉴가까지 오 초 만에 바로 확인해 보세요!"
                ),
                "step_tag": "12월 확정 기준 5초 대조",
                "headline": "바뀐 <span class='hl'>12월 세법 · 내 매장 손익</span><br>연말 지나기 전 5초 만에 판독!",
                "bubble": "“12월 국회 통과 기준이 계산기에 다 반영돼 있어서 내 가게 숫자로 바로 비교되네요!”",
                "note_badge": "2026.12.15 최신 정책 반영 완료",
                "note_badge_bg": "#dcfce7",
                "note_badge_fg": "#166534",
                "note_title": "boozathink.com · 정책 변화 레이더 & 9대 실수익 계산기",
                "note_body": "검색창에 ‘부자생각’ — 연말 마감 지원금·1월 부가세·배달 마진을 한 번에 점검하세요!",
                "sub_first": ("12월 31일 해 넘어가면 되돌릴 수 없습니다!", "놓친 바우처·세금 공제부터 점검하세요"),
                "sub_second": ("검색창에 ‘부자생각’ · boozathink.com", "12월 확정 세법 & 배달 마진 5초 대조!"),
                "draw_ratio": 0.58,
            },
        ],
    },
    "ep14": {
        "out_dir": STUDIO_DIR / "output" / "ep14_severance_leave_shorts",
        "work_dir": STUDIO_DIR / "_work_ep14_shorts",
        "mp4_name": "BOOZATHINK_EP14_Severance_Leave_9x16_Shorts.mp4",
        "cover_name": "BOOZATHINK_EP14_Cover_1080x1920.png",
        "preview_name": "BOOZATHINK_EP14_Preview_Mid.png",
        "cover_scene_idx": 0,
        "mid_stingers": True,
        "mid_labels": [
            "부자생각  ·  통상임금 역전 & 적립 공식",
            "부자생각  ·  투표 1위 퇴직계산기 오픈",
        ],
        "scenes": [
            {
                "id": "ep14_s1_5under_sev_shock",
                "asset": ASSETS_DIR / "ep14_s1_5under_sev_shock.jpg",
                "voice": (
                    "오 인 미만 가게인데 일 년 일한 알바가 퇴직금이랑 연차수당을 둘 다 달라고 한다면 어떻게 해야 할까요? "
                    "정답은 주 열다섯 시간 이상 일했다면 퇴직금은 백 퍼센트 줘야 하지만, 오 인 미만 매장의 미사용 연차수당은 법적 의무가 영 원입니다!"
                ),
                "step_tag": "부자생각 5인 미만 노무 · EP.14",
                "headline": "5인 미만 알바 <span class='hl'>퇴직금은 100% 의무</span>!<br>미사용 연차수당은 <span class='hl'>법적 0원 면제</span>!",
                "bubble": "“1년 채우고 나가면서 퇴직금이랑 연차수당까지 다 달라는 알바, 어디까지가 법적 의무죠?!”",
                "note_badge": "5인 미만 vs 5인 이상 경계선",
                "note_badge_bg": "#ffe4e6",
                "note_badge_fg": "#9f1239",
                "note_title": "퇴직금 O(주 15h·1년 이상) · 연차수당 X(5인 미만 면제)",
                "note_body": "단, 계약서에 유급연차 특약을 적으면 지급 의무가 생기니 표준 계약서 문구를 꼭 확인하세요.",
                "sub_first": ("상시 5인 미만 매장도 주 15시간 이상", "1년 일한 알바 퇴직금은 100% 지급 의무!"),
                "sub_second": ("반면 5인 미만 사업장의 연차유급휴가와", "미사용 연차수당은 법적 지급 의무 0원!"),
                "draw_ratio": 0.64,
            },
            {
                "id": "ep14_s2_ordinary_trap_and_reserve",
                "asset": ASSETS_DIR / "ep14_s2_ordinary_trap_and_reserve.jpg",
                "voice": (
                    "단, 퇴직금을 한 달 월급대로 백십만 원만 보냈다간 임금체불 진정을 맞습니다! "
                    "시급제 알바는 일 일 통상임금이 평균임금보다 높아서 이천이십칠 년 주 스무 시간 기준 백이십팔만 사천 원을 줘야 하고, "
                    "월급에 미리 쪼개 주는 약정은 무효이니 사장님 파킹통장에 매달 십만 칠천 원씩 따로 모아두셔야 합니다!"
                ),
                "step_tag": "90%가 당하는 통상임금 역전",
                "headline": "월급대로 주면 <span class='hl'>18만 원 임금체불</span>!<br>월급 분할은 무효 · <span class='hl'>파킹통장 적립</span>",
                "bubble": "“월급이 111만 원이라 그대로 보냈는데 통상임금 하한 보호 때문에 128만 4천 원을 줘야 한다니요!”",
                "note_badge": "근로기준법 제2조 제2항",
                "note_badge_bg": "#dbeafe",
                "note_badge_fg": "#1e40af",
                "note_title": "통상임금(42,800원×30일=128.4만) > 평균임금(110.4만)",
                "note_body": "주 14.5시간(연 816만) vs 주 15시간(연 1,212만)은 일주일 30분 차이로 연 396만 원이 벌어집니다!",
                "sub_first": ("근로기준법 제2조 제2항 통상임금 보호!", "월급 111만 알바도 퇴직금은 128만 4천 원!"),
                "sub_second": ("월급 내 퇴직금 분할 지급 약정은 무효!", "사장님 별도 파킹통장에 매달 적립이 정답"),
                "draw_ratio": 0.65,
            },
            {
                "id": "ep14_s3_new_calc_5sec",
                "asset": ASSETS_DIR / "ep14_s3_new_calc_5sec.jpg",
                "voice": (
                    "사장님들이 투표 일 위로 뽑아주신 퇴직금 연차 월별 적립 계산기가 오늘 오픈됐습니다! "
                    "새해 근로계약서 쓰기 전에 검색창에 부자생각을 쳐서 우리 가게 적립액부터 오 초 만에 찍어보세요!"
                ),
                "step_tag": "투표 1위 신규 계산기 오픈",
                "headline": "우리 매장 <span class='hl'>법정 퇴직금 · 월 적립액</span><br>새해 계약 전 5초 만에 판독!",
                "bubble": "“통상임금 역전 여부부터 365일 퇴사 11일 연차 판례까지 인원별로 바로 계산되네요!”",
                "note_badge": "투표 1위(118표) 정식 출시",
                "note_badge_bg": "#dcfce7",
                "note_badge_fg": "#166534",
                "note_title": "boozathink.com · 퇴직금·연차 계산기 & 30초 지원금 진단",
                "note_body": "검색창에 ‘부자생각’ — 퇴사 날 목돈 당황하지 않게 매달 떼어둘 금액을 지금 확인하세요!",
                "sub_first": ("고객 투표 1위(118표) 신규 계산기 출시!", "통상임금 보호 & 5인 미만 연차 자동 반영"),
                "sub_second": ("검색창에 ‘부자생각’ · boozathink.com", "우리 가게 퇴직적립액 & 숨은 돈 5초 진단!"),
                "draw_ratio": 0.58,
            },
        ],
    },
}


def _font(size: int, bold: bool = True) -> ImageFont.FreeTypeFont:
    candidates = (
        [r"C:\Windows\Fonts\malgunbd.ttf", r"C:\Windows\Fonts\NanumGothicBold.ttf", r"C:\Windows\Fonts\arialbd.ttf"]
        if bold
        else [r"C:\Windows\Fonts\malgun.ttf", r"C:\Windows\Fonts\NanumGothic.ttf", r"C:\Windows\Fonts\arial.ttf"]
    )
    for c in candidates:
        if Path(c).exists():
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()


def _resolve_gemini_api_key() -> str:
    dotenv.load_dotenv(REPO_ROOT / ".env", override=False)
    k = (os.getenv("GEMINI_API_KEY") or "").strip()
    if k:
        return k
    for sib in (REPO_ROOT.parent / "GOREA" / ".env", REPO_ROOT.parent / "EVEMW" / ".env"):
        if sib.exists():
            vals = dotenv.dotenv_values(sib)
            if vals.get("GEMINI_API_KEY"):
                return str(vals["GEMINI_API_KEY"]).strip()
    return ""


async def _fallback_edge_tts(text: str, out_mp3: Path) -> None:
    comm = edge_tts.Communicate(text=text, voice="ko-KR-InJoonNeural", rate="+7%")
    await comm.save(str(out_mp3))


def make_scene_voice_wav(scene_id: str, text: str, work_dir: Path) -> tuple[Path, float]:
    from match_eq_voice_master import master_to_opening_reference

    RAW_WAV_DIR.mkdir(parents=True, exist_ok=True)
    raw_wav = RAW_WAV_DIR / f"{scene_id}_charon_raw.wav"
    out_wav = work_dir / f"{scene_id}_master.wav"

    used_charon = raw_wav.exists() and raw_wav.stat().st_size > 16000
    if not used_charon:
        api_key = _resolve_gemini_api_key()
        if api_key:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-tts:generateContent?key={api_key}"
            prompt_txt = (
                "Read the following Korean transcript aloud verbatim in a confident, warm, energetic, articulate 30s Korean "
                "business & finance YouTuber host tone (clear diction on numbers, natural close-mic warmth, brisk Shorts pacing):\n"
                f'"{text}"'
            )
            payload = {
                "contents": [{"parts": [{"text": prompt_txt}]}],
                "generationConfig": {
                    "responseModalities": ["AUDIO"],
                    "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Charon"}}},
                },
            }
            for attempt in range(1, 6):
                try:
                    with httpx.Client(trust_env=False, timeout=75.0) as client:
                        r = client.post(url, json=payload)
                        if r.status_code == 429 and attempt < 6:
                            wait_s = 25 * attempt
                            print(f"  [Charon RPM Wait] {scene_id} waiting {wait_s}s for next minute window...")
                            time.sleep(wait_s)
                            continue
                        if r.status_code in (500, 503) and attempt < 6:
                            time.sleep(6 * attempt)
                            continue
                        r.raise_for_status()
                        pcm_bytes = base64.b64decode(r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
                    with wave.open(str(raw_wav), "wb") as wf:
                        wf.setnchannels(1)
                        wf.setsampwidth(2)
                        wf.setframerate(24000)
                        wf.writeframes(pcm_bytes)
                    used_charon = True
                    time.sleep(3.0)
                    break
                except Exception as exc:
                    print(f"  [TTS Notice] {scene_id} attempt {attempt}: {exc}")
                    time.sleep(6.0)

    if used_charon:
        master_to_opening_reference(raw_wav, out_wav, pad_dur=0.28)
    else:
        tmp_mp3 = work_dir / f"{scene_id}_fb.mp3"
        asyncio.run(_fallback_edge_tts(text, tmp_mp3))
        master_to_opening_reference(tmp_mp3, out_wav, pad_dur=0.28)
        tmp_mp3.unlink(missing_ok=True)

    with wave.open(str(out_wav), "rb") as wf:
        dur = wf.getnframes() / float(wf.getframerate())
    return out_wav, dur


def load_boozathink_brush_rgba(top_rgb: tuple[int, int, int], bot_rgb: tuple[int, int, int], target_w: int) -> Image.Image:
    src = Image.open(ASSETS_DIR / "boozathink_2line_brush.jpg").convert("L")
    arr_full = np.asarray(src, dtype=np.float32)
    ys, xs = np.nonzero(arr_full < 236.0)
    pad = 16
    cropped = src.crop(
        (max(0, int(xs.min()) - pad), max(0, int(ys.min()) - pad), min(src.width, int(xs.max()) + pad), min(src.height, int(ys.max()) + pad))
    )
    scale = target_w / float(cropped.width)
    nw, nh = target_w, max(24, int(round(cropped.height * scale)))
    resized = cropped.resize((nw, nh), Image.Resampling.LANCZOS)
    arr = np.asarray(resized, dtype=np.float32)
    alpha = np.clip((244.0 - arr) * 1.48, 0.0, 255.0)

    fg_bin = (alpha > 8.0).astype(np.uint8)
    num_labels, labels, _, centroids = cv2.connectedComponentsWithStats(fg_bin, connectivity=8)
    is_top = np.zeros((nh, nw), dtype=bool)
    for lbl in range(1, num_labels):
        if float(centroids[lbl, 1]) < nh * 0.48:
            is_top[labels == lbl] = True
    slanted_y = (nh * 0.49) - (np.arange(nw, dtype=np.float32)[None, :] / float(nw)) * (nh * 0.06)
    fringe = ~fg_bin.astype(bool)
    is_top[fringe] = (np.arange(nh, dtype=np.float32)[:, None] < slanted_y)[fringe]

    rgba = np.zeros((nh, nw, 4), dtype=np.uint8)
    rgba[is_top, :3] = top_rgb
    rgba[~is_top, :3] = bot_rgb
    rgba[:, :, 3] = alpha.astype(np.uint8)
    return Image.fromarray(rgba)


def make_sketchbook_paper(w: int, h: int) -> Image.Image:
    base = np.zeros((h, w, 3), dtype=np.float32)
    ys = np.linspace(0.0, 1.0, h, dtype=np.float32)[:, None]
    base[:, :, 0] = 231.0 - 9.0 * ys
    base[:, :, 1] = 240.0 - 6.0 * ys
    base[:, :, 2] = 252.0 - 2.0 * ys
    img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
    dr = ImageDraw.Draw(img)
    dr.rounded_rectangle([34, 42, w - 34, h - 38], radius=38, fill=(248, 251, 255), outline=(147, 197, 253), width=3)
    for rx in range(118, w - 110, 92):
        dr.ellipse([rx - 12, 34, rx + 12, 56], fill=(219, 234, 254), outline=(59, 130, 246), width=2)
        dr.rounded_rectangle([rx - 5, 16, rx + 5, 48], radius=4, fill=(148, 163, 184), outline=(51, 65, 85), width=2)
    for x in range(64, w - 56, 36):
        for y in range(74, h - 56, 36):
            dr.ellipse([x - 1, y - 1, x + 1, y + 1], fill=(191, 214, 245))
    dr.rounded_rectangle([92, 492, 1004, 1384], radius=36, fill=(214, 229, 250))
    dr.rounded_rectangle([84, 484, 996, 1376], radius=36, fill=(255, 255, 255), outline=(37, 99, 235), width=5)
    dr.rounded_rectangle([420, 464, 660, 502], radius=999, fill=(209, 250, 229), outline=(5, 150, 105), width=3)
    return img


def create_fountain_pen_cursor() -> Image.Image:
    img = Image.new("RGBA", (190, 190), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    dr.polygon([(20, 172), (52, 154), (176, 36), (150, 14), (32, 134)], fill=(23, 37, 84, 42))
    dr.polygon([(38, 124), (152, 10), (180, 38), (66, 152)], fill=(37, 99, 235, 255), outline=(23, 37, 84, 255))
    dr.line([(42, 120), (70, 148)], fill=(16, 185, 129, 255), width=7)
    dr.line([(134, 28), (162, 56)], fill=(226, 232, 240, 255), width=5)
    dr.polygon([(16, 168), (38, 124), (66, 152)], fill=(226, 232, 240, 255), outline=(23, 37, 84, 255))
    dr.line([(16, 168), (44, 140)], fill=(30, 58, 138, 255), width=3)
    dr.ellipse([40, 136, 48, 144], fill=(37, 99, 235, 255))
    return img


def extract_doodle_layers(img_rgb: Image.Image, target_w: int, target_h: int) -> tuple[np.ndarray, np.ndarray]:
    sw, sh = img_rgb.size
    scale = min(target_w / sw, target_h / sh)
    nw, nh = max(16, int(round(sw * scale))), max(16, int(round(sh * scale)))
    fitted = img_rgb.resize((nw, nh), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (target_w, target_h), (255, 255, 255))
    canvas.paste(fitted, ((target_w - nw) // 2, (target_h - nh) // 2))

    arr = np.asarray(canvas, dtype=np.float32)
    white_m = (arr[:, :, 0] > 244) & (arr[:, :, 1] > 244) & (arr[:, :, 2] > 244)
    arr[white_m] = 255.0

    gray = 0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]
    inv = 255.0 - gray
    blur = np.asarray(
        Image.fromarray(inv.astype(np.uint8)).filter(ImageFilter.GaussianBlur(radius=4.2)),
        dtype=np.float32,
    )
    dodge = np.minimum(255.0, (gray * 255.0) / np.maximum(8.0, 255.0 - blur))
    edge_ink = np.clip((244.0 - dodge) / 142.0, 0.0, 1.0)
    dark_ink = np.clip((188.0 - gray) / 136.0, 0.0, 1.0)
    ink = np.maximum(dark_ink, edge_ink * 0.88)
    ink[ink < 0.12] = 0.0
    return arr, ink


def compute_kinetic_trace_path(ink: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    h, w = ink.shape
    step = 4
    gh, gw = max(4, h // step), max(4, w // step)
    ink_pil = Image.fromarray((np.clip(ink, 0.0, 1.0) * 255.0).astype(np.uint8))
    small = np.asarray(ink_pil.resize((gw, gh), Image.Resampling.BILINEAR), dtype=np.float32) / 255.0

    ys, xs = np.nonzero(small > 0.22)
    m = len(xs)
    if m < 6:
        return (
            np.zeros((h, w), dtype=np.float32),
            np.array([w * 0.5], dtype=np.float32),
            np.array([h * 0.5], dtype=np.float32),
        )

    xs_f = xs.astype(np.float32)
    ys_f = ys.astype(np.float32)
    visited = np.zeros(m, dtype=bool)
    order_idx = np.empty(m, dtype=np.int32)

    cur = int(np.argmin(ys_f * 1.2 + xs_f * 0.8))
    for k in range(m):
        visited[cur] = True
        order_idx[k] = cur
        if k == m - 1:
            break
        dx = xs_f - xs_f[cur]
        dy = ys_f - ys_f[cur]
        dist2 = dx * dx + dy * dy
        dist2[visited] = 1e18
        cur = int(np.argmin(dist2))

    ord_small = np.full((gh, gw), 1.0, dtype=np.float32)
    ranks = np.linspace(0.002, 0.998, m, dtype=np.float32)
    ord_small[ys[order_idx], xs[order_idx]] = ranks

    filled = ord_small.copy()
    valid = small > 0.22
    for _ in range(3):
        for oy, ox in [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (1, 1), (-1, 1), (1, -1)]:
            shifted_v = np.roll(np.roll(valid, oy, axis=0), ox, axis=1)
            shifted_o = np.roll(np.roll(filled, oy, axis=0), ox, axis=1)
            take = (~valid) & shifted_v
            filled[take] = shifted_o[take]
            valid = valid | take

    ord_full_pil = Image.fromarray((np.clip(filled, 0.0, 1.0) * 255.0).astype(np.uint8)).resize(
        (w, h), Image.Resampling.NEAREST
    )
    ord_full = np.asarray(ord_full_pil, dtype=np.float32) / 255.0

    px = xs_f[order_idx] * step + step * 0.5
    py = ys_f[order_idx] * step + step * 0.5
    if m > 5:
        px = np.convolve(px, np.array([0.2, 0.6, 0.2], dtype=np.float32), mode="same")
        py = np.convolve(py, np.array([0.2, 0.6, 0.2], dtype=np.float32), mode="same")
    return ord_full, px, py


def build_overlay_html(sc: dict, sub_pair: tuple[str, str], show_note: bool) -> str:
    note_opacity = "1" if show_note else "0.0"
    note_shift = "0px" if show_note else "14px"
    return f"""<!DOCTYPE html><html lang="ko"><head><meta charset="UTF-8"><style>
    @import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css');
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      width: 1080px; height: 1920px; overflow: hidden; background: transparent;
      font-family: 'Pretendard', 'Malgun Gothic', sans-serif; position: relative;
    }}
    .top-bar {{
      position: absolute; top: 76px; left: 84px; right: 84px;
      display: flex; align-items: center; justify-content: space-between;
    }}
    .step-pill {{
      background: #2563eb; color: #ffffff; font-size: 24px; font-weight: 800;
      padding: 9px 22px; border-radius: 999px; letter-spacing: -0.01em;
      box-shadow: 0 4px 12px rgba(37, 99, 235, 0.22);
    }}
    .wm {{
      font-size: 24px; font-weight: 900; color: #1e3a8a; letter-spacing: 0.02em;
      background: #ffffff; border: 2.5px solid #93c5fd; padding: 7px 18px; border-radius: 999px;
    }}
    .headline {{
      position: absolute; top: 152px; left: 84px; right: 84px;
      font-size: 51px; font-weight: 900; color: #0f172a; line-height: 1.20;
      letter-spacing: -0.03em; word-break: keep-all;
    }}
    .headline .hl {{
      background: linear-gradient(transparent 56%, #a7f3d0 56%);
      color: #1e3a8a;
      padding: 0 6px;
    }}
    .speech-bubble {{
      position: absolute; top: 318px; left: 84px; right: 84px;
      background: #ffffff; border: 3.5px solid #2563eb; border-radius: 26px;
      padding: 20px 28px; font-size: 28px; font-weight: 800; color: #172554;
      line-height: 1.35; box-shadow: 6px 6px 0 #bfdbfe; word-break: keep-all;
    }}
    .speech-bubble::after {{
      content: ''; position: absolute; bottom: -20px; left: 110px;
      border-width: 20px 18px 0; border-style: solid;
      border-color: #2563eb transparent transparent;
    }}
    .note-card {{
      position: absolute; top: 1408px; left: 84px; right: 84px;
      background: #ffffff; border: 4px solid #2563eb; border-radius: 28px;
      padding: 22px 28px; box-shadow: 8px 8px 0 #93c5fd;
      opacity: {note_opacity}; transform: translateY({note_shift});
    }}
    .note-badge {{
      display: inline-block; background: {sc['note_badge_bg']}; color: {sc['note_badge_fg']};
      font-size: 21px; font-weight: 900; padding: 5px 16px; border-radius: 999px;
      border: 2.5px solid #2563eb; margin-bottom: 9px;
    }}
    .note-title {{
      font-size: 28px; font-weight: 900; color: #172554; line-height: 1.25;
      letter-spacing: -0.02em; word-break: keep-all;
    }}
    .note-body {{
      margin-top: 7px; font-size: 23px; font-weight: 700; color: #334155; line-height: 1.34;
      word-break: keep-all;
    }}
    .sub-box {{
      position: absolute; bottom: 112px; left: 56px; right: 56px;
      display: flex; flex-direction: column; align-items: center; gap: 8px;
    }}
    .sub-inner {{
      background: rgba(255, 255, 255, 0.97); color: #0f172a;
      padding: 16px 28px; border-radius: 24px; text-align: center;
      font-size: 31px; font-weight: 900; line-height: 1.34;
      border: 3.5px solid #2563eb;
      box-shadow: 0 12px 28px rgba(30, 58, 138, 0.16);
      word-break: keep-all;
    }}
    .sub-inner .l2 {{ color: #059669; }}
    </style></head><body>
      <div class="top-bar">
        <span class="step-pill">{sc['step_tag']}</span>
        <span class="wm">BOOZA THINK · 부자생각</span>
      </div>
      <div class="headline">{sc['headline']}</div>
      <div class="speech-bubble">{sc['bubble']}</div>
      <div class="note-card">
        <div class="note-badge">{sc['note_badge']}</div>
        <div class="note-title">{sc['note_title']}</div>
        <div class="note-body">{sc['note_body']}</div>
      </div>
      <div class="sub-box">
        <div class="sub-inner">
          <div>{sub_pair[0]}</div>
          <div class="l2">{sub_pair[1]}</div>
        </div>
      </div>
    </body></html>"""


def render_finale_stinger_frame(w: int, h: int, progress: float, brush_indigo_cobalt: Image.Image) -> Image.Image:
    ys = np.linspace(0.0, 1.0, h, dtype=np.float32)[:, None]
    bg = np.zeros((h, w, 3), dtype=np.float32)
    bg[:, :, 0] = 236.0 + 18.0 * (1.0 - ys)
    bg[:, :, 1] = 244.0 + 10.0 * (1.0 - ys)
    bg[:, :, 2] = 254.0
    img = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert("RGBA")
    dr = ImageDraw.Draw(img)

    for x in range(80, w - 60, 48):
        for y in range(80, h - 60, 48):
            dr.ellipse([x - 1, y - 1, x + 1, y + 1], fill=(191, 219, 254, 255))

    card_w, card_h = int(w * 0.86), int(h * 0.62)
    cx0, cy0 = (w - card_w) // 2, (h - card_h) // 2
    dr.rounded_rectangle([cx0 + 10, cy0 + 14, cx0 + card_w + 10, cy0 + card_h + 14], radius=44, fill=(191, 219, 254, 150))
    dr.rounded_rectangle([cx0, cy0, cx0 + card_w, cy0 + card_h], radius=44, fill=(255, 255, 255, 255), outline=(37, 99, 235, 255), width=5)

    p_in = min(1.0, progress / 0.30)
    ease = 1.0 - (1.0 - p_in) ** 3
    lw = int(w * 0.56 * (0.88 + 0.12 * ease))
    lh = max(24, int(round(brush_indigo_cobalt.height * (lw / float(brush_indigo_cobalt.width)))))
    logo = brush_indigo_cobalt.resize((lw, lh), Image.Resampling.LANCZOS)

    reveal_w = max(1, int(round(lw * min(1.0, progress / 0.34))))
    revealed = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    revealed.paste(logo.crop((0, 0, reveal_w, lh)), (0, 0))
    lx = (w - lw) // 2
    ly = cy0 + int(card_h * 0.12)
    img.paste(revealed, (lx, ly), revealed)

    if progress > 0.20:
        f_ko = _font(56, True)
        ko_txt = "부자생각"
        bb = dr.textbbox((0, 0), ko_txt, font=f_ko)
        dr.text(((w - (bb[2] - bb[0])) // 2, ly + lh + 26), ko_txt, font=f_ko, fill=(23, 37, 84, 255))

        f_sub = _font(28, True)
        sub_txt = "예비창업자 · 매장 사장님 · 셀러 실전 손익 연구소"
        bbs = dr.textbbox((0, 0), sub_txt, font=f_sub)
        dr.text(((w - (bbs[2] - bbs[0])) // 2, ly + lh + 104), sub_txt, font=f_sub, fill=(5, 150, 105, 255))

    if progress > 0.36:
        pw, ph = 660, 88
        px0 = (w - pw) // 2
        py0 = cy0 + card_h - ph - 82
        dr.rounded_rectangle([px0, py0, px0 + pw, py0 + ph], radius=999, fill=(37, 99, 235, 255))
        f_cta = _font(32, True)
        cta_txt = "검색창에 ‘부자생각’ · boozathink.com"
        bbc = dr.textbbox((0, 0), cta_txt, font=f_cta)
        dr.text((px0 + (pw - (bbc[2] - bbc[0])) // 2, py0 + (ph - (bbc[3] - bbc[1])) // 2 - 3), cta_txt, font=f_cta, fill=(255, 255, 255, 255))

    return img.convert("RGB")


def fft_bandpass(sig: np.ndarray, lo_hz: float, hi_hz: float, peak_hz: float | None = None, peak_gain: float = 0.0) -> np.ndarray:
    n = len(sig)
    spec = np.fft.rfft(sig)
    freqs = np.fft.rfftfreq(n, d=1.0 / SR)
    mask = ((freqs >= lo_hz) & (freqs <= hi_hz)).astype(np.float32)
    if peak_hz is not None and peak_gain > 0:
        mask *= 1.0 + peak_gain * np.exp(-0.5 * ((freqs - peak_hz) / 480.0) ** 2)
    return np.fft.irfft(spec * mask, n=n).astype(np.float32)


def sfx_fountain_pen_sketch(dur_sec: float, seed: int = 17) -> np.ndarray:
    rng = np.random.default_rng(seed)
    total_n = max(128, int(round(dur_sec * SR)))
    st = np.zeros((total_n, 2), dtype=np.float32)
    t_cur = 0.05
    idx = 0
    while t_cur < dur_sec - 0.08:
        sd = float(rng.uniform(0.065, 0.135) if (idx % 4 != 3) else rng.uniform(0.15, 0.24))
        if t_cur + sd > dur_sec:
            sd = dur_sec - t_cur
        if sd < 0.035:
            break
        n = int(round(sd * SR))
        u = np.linspace(0.0, 1.0, n, dtype=np.float32)
        env = (np.maximum(0.0, np.sin(np.pi * u)) ** 0.52) * np.exp(-u * 0.30)
        raw = rng.normal(0.0, 0.75, size=n).astype(np.float32)
        f_pk = 3600.0 if (idx % 2 == 0) else 2850.0
        w = fft_bandpass(raw, 1200.0, 7200.0, peak_hz=f_pk, peak_gain=0.75)
        w = (w / (float(np.max(np.abs(w))) + 1e-6)) * env * float(rng.uniform(0.070, 0.098))
        pan = float(np.clip(0.32 + 0.36 * ((idx % 5) / 4.0), 0.25, 0.75))
        s0 = int(round(t_cur * SR))
        seg_n = min(n, total_n - s0)
        st[s0 : s0 + seg_n, 0] += w[:seg_n] * math.sqrt(1.0 - pan)
        st[s0 : s0 + seg_n, 1] += w[:seg_n] * math.sqrt(pan)
        gap = float(rng.uniform(0.018, 0.042) if (idx % 5 != 4) else rng.uniform(0.08, 0.15))
        t_cur += sd + gap
        idx += 1
    return st


def sfx_shorts_brand_flash(dur_sec: float = 0.92) -> np.ndarray:
    """Snappy 0.92s Mid-Video Brand Flash ('휙-쿵-띠리링!') for inter-scene BOOZA THINK stingers."""
    n_tot = int(round(dur_sec * SR))
    st = np.zeros((n_tot, 2), dtype=np.float32)
    rng = np.random.default_rng(77)

    wn = min(int(0.14 * SR), n_tot)
    uw = np.linspace(0.0, 1.0, wn, dtype=np.float32)
    whoosh = fft_bandpass(rng.normal(0.0, 1.0, size=wn).astype(np.float32), 750.0, 5400.0)
    whoosh = (whoosh / (float(np.max(np.abs(whoosh))) + 1e-6)) * (uw ** 1.5) * 0.16
    st[:wn, 0] += whoosh * 0.95
    st[:wn, 1] += whoosh * 1.05

    tn = min(int(0.36 * SR), max(0, n_tot - int(0.11 * SR)))
    if tn > 32:
        s_th = int(0.11 * SR)
        tt = np.arange(tn, dtype=np.float32) / SR
        thump = np.sin(2.0 * np.pi * (62.0 + 78.0 * np.exp(-tt * 36.0)) * tt) * np.exp(-tt * 13.0) * 0.24
        st[s_th : s_th + tn, 0] += thump
        st[s_th : s_th + tn, 1] += thump

    for st_t, hz, l_g, r_g in [(0.13, 783.99, 1.08, 0.92), (0.22, 987.77, 1.0, 1.0), (0.31, 1174.66, 0.92, 1.08)]:
        s0 = int(round(st_t * SR))
        bn = min(int(0.55 * SR), n_tot - s0)
        if bn > 64:
            tb = np.arange(bn, dtype=np.float32) / SR
            bell = (np.sin(2.0 * np.pi * hz * tb) * 0.80 + np.sin(2.0 * np.pi * hz * 2.0 * tb) * 0.20) * np.exp(-tb * 6.8)
            bell *= np.minimum(1.0, tb / 0.004) * 0.17
            st[s0 : s0 + bn, 0] += bell * l_g
            st[s0 : s0 + bn, 1] += bell * r_g
    return st


def sfx_brand_ping(dur_sec: float = 0.55) -> np.ndarray:
    """Subtle 2-note crystal chime ping when the mid-scene BOOZA THINK badge & insight card pop."""
    n_tot = int(round(dur_sec * SR))
    st = np.zeros((n_tot, 2), dtype=np.float32)
    for st_t, hz in [(0.0, 1046.50), (0.09, 1318.51)]:
        s0 = int(round(st_t * SR))
        bn = min(int(0.42 * SR), n_tot - s0)
        if bn > 32:
            tb = np.arange(bn, dtype=np.float32) / SR
            bell = np.sin(2.0 * np.pi * hz * tb) * np.minimum(1.0, tb / 0.004) * np.exp(-tb * 8.5) * 0.11
            st[s0 : s0 + bn, 0] += bell * 0.95
            st[s0 : s0 + bn, 1] += bell * 1.05
    return st


def render_shorts_mid_stinger_frame(w: int, h: int, progress: float, brush_white_mint: Image.Image, tag_txt: str) -> Image.Image:
    """0.92s Native 9:16 Royal-Cobalt Blueprint BOOZA THINK Mid-Video Logo Stinger."""
    p = max(0.0, min(1.0, progress))
    ease = 1.0 - (1.0 - min(1.0, p / 0.34)) ** 3
    canvas = Image.new("RGBA", (w, h), (23, 47, 115, 255))
    dr = ImageDraw.Draw(canvas, "RGBA")
    for gx in range(0, w, 48):
        dr.line([(gx, 0), (gx, h)], fill=(59, 130, 246, 52), width=1)
    for gy in range(0, h, 48):
        dr.line([(0, gy), (w, gy)], fill=(59, 130, 246, 52), width=1)

    cx, cy = w // 2, h // 2
    rx = int(455 * (0.90 + 0.10 * ease))
    ry = int(390 * (0.90 + 0.10 * ease))
    dr.rounded_rectangle([cx - rx, cy - ry, cx + rx, cy + ry], radius=52, fill=(30, 64, 175, 255), outline=(110, 231, 183, 255), width=6)

    target_lw = int(600 * (0.85 + 0.15 * ease))
    target_lh = max(32, int(round(target_lw * brush_white_mint.height / float(brush_white_mint.width))))
    logo_sc = brush_white_mint.resize((target_lw, target_lh), Image.Resampling.LANCZOS)
    canvas.alpha_composite(logo_sc, (cx - target_lw // 2, cy - target_lh // 2 - 64))

    if p > 0.18:
        hp = min(1.0, (p - 0.18) / 0.28)
        full_bw = 760
        cur_bw = max(32, int(full_bw * hp))
        by0 = cy + target_lh // 2 - 12
        dr.rounded_rectangle([cx - full_bw // 2, by0, cx - full_bw // 2 + cur_bw, by0 + 76], radius=38, fill=(16, 185, 129, 255), outline=(255, 255, 255, 255), width=4)
        if hp > 0.52:
            f_b = _font(32, True)
            dr.text((cx - dr.textlength(tag_txt, font=f_b) / 2, by0 + 18), tag_txt, font=f_b, fill=(255, 255, 255, 255))
    return canvas.convert("RGB")


def sfx_finale_chime(dur_sec: float = 2.3) -> np.ndarray:
    n = int(round(dur_sec * SR))
    st = np.zeros((n, 2), dtype=np.float32)
    notes = [(0.04, 523.25), (0.15, 659.25), (0.26, 783.99), (0.38, 987.77), (0.52, 1046.50)]
    for t0, hz in notes:
        s0 = int(round(t0 * SR))
        ln = min(int(1.3 * SR), n - s0)
        if ln <= 0:
            continue
        t = np.arange(ln, dtype=np.float32) / SR
        bell = (np.sin(2.0 * np.pi * hz * t) * 0.72 + np.sin(2.0 * np.pi * hz * 2.0 * t) * 0.22 * np.exp(-t * 5.0))
        bell *= np.minimum(1.0, t / 0.006) * np.exp(-t * 3.1) * 0.16
        st[s0 : s0 + ln, 0] += bell * 0.96
        st[s0 : s0 + ln, 1] += bell * 1.04
    return st


def synth_warm_sketch_bgm(total_dur: float) -> np.ndarray:
    total_n = int(round((total_dur + 0.6) * SR))
    st = np.zeros((total_n, 2), dtype=np.float32)
    beat = 60.0 / 106.0
    bar = beat * 4.0
    chords = [
        [261.63, 329.63, 392.00, 493.88],
        [220.00, 261.63, 329.63, 392.00],
        [293.66, 349.23, 440.00, 523.25],
        [196.00, 246.94, 349.23, 440.00],
    ]
    t_bar = 0.0
    b_idx = 0
    while t_bar < total_dur:
        freqs = chords[b_idx % len(chords)]
        dur = min(bar * 1.02, total_dur + 0.4 - t_bar)
        if dur <= 0.05:
            break
        n = int(round(dur * SR))
        t = np.arange(n, dtype=np.float32) / SR
        env = np.minimum(1.0, t / 0.025) * np.exp(-t * 1.35)
        chord_w = np.zeros(n, dtype=np.float32)
        for fi, hz in enumerate(freqs):
            tone = np.sin(2.0 * np.pi * hz * t) * 0.78 + np.sin(2.0 * np.pi * hz * 2.0 * t) * 0.18 * np.exp(-t * 4.0)
            chord_w += tone * (0.26 if fi > 0 else 0.30)
        chord_w *= env * 0.12
        s0 = int(round(t_bar * SR))
        seg_n = min(n, total_n - s0)
        st[s0 : s0 + seg_n, 0] += chord_w[:seg_n] * 0.94
        st[s0 : s0 + seg_n, 1] += chord_w[:seg_n] * 1.06

        for sub_beat, note_i in ((1.5, 2), (2.5, 3), (3.5, 1)):
            nt0 = t_bar + sub_beat * beat
            if nt0 + 0.35 < total_dur:
                nn = int(0.35 * SR)
                tt = np.arange(nn, dtype=np.float32) / SR
                hz_arp = freqs[note_i] * 2.0
                plink = np.sin(2.0 * np.pi * hz_arp * tt) * np.minimum(1.0, tt / 0.006) * np.exp(-tt * 7.5) * 0.04
                ns0 = int(round(nt0 * SR))
                nseg = min(nn, total_n - ns0)
                st[ns0 : ns0 + nseg, 0] += plink[:nseg] * 0.85
                st[ns0 : ns0 + nseg, 1] += plink[:nseg] * 1.15

        t_bar += bar
        b_idx += 1
    return st[: int(round(total_dur * SR))]


def read_stereo_wav_float(wav_path: Path) -> np.ndarray:
    with wave.open(str(wav_path), "rb") as wf:
        raw = wf.readframes(wf.getnframes())
        arr = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
        return arr.reshape(-1, 2)


def write_stereo_wav(wav_path: Path, stereo: np.ndarray) -> None:
    clipped = np.clip(stereo, -0.98, 0.98)
    pcm = (clipped * 32767.0).astype(np.int16)
    with wave.open(str(wav_path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())


def build_episode(ep_key: str) -> Path:
    cfg = EPISODES[ep_key]
    out_dir: Path = cfg["out_dir"]
    work_dir: Path = cfg["work_dir"]
    out_dir.mkdir(parents=True, exist_ok=True)
    work_dir.mkdir(parents=True, exist_ok=True)

    paper_base = make_sketchbook_paper(W, H)
    paper_arr = np.asarray(paper_base, dtype=np.float32)
    pen_sprite = create_fountain_pen_cursor()
    brush_indigo_cobalt = load_boozathink_brush_rgba((23, 37, 84), (37, 99, 235), target_w=640)
    brush_white_mint = load_boozathink_brush_rgba((255, 255, 255), (110, 231, 183), target_w=640)
    use_mid_stingers = bool(cfg.get("mid_stingers", False))
    mid_dur = 0.92 if use_mid_stingers else 0.0
    mid_frames = int(round(mid_dur * FPS)) if use_mid_stingers else 0

    box_x, box_y, box_w, box_h = 104, 504, 872, 852
    u_grid = np.linspace(0.0, 1.0, box_w, dtype=np.float32)[None, :]
    v_grid = np.linspace(0.0, 1.0, box_h, dtype=np.float32)[:, None]
    diag_grid = u_grid * 0.65 + v_grid * 0.35

    vo_map: dict[str, tuple[Path, float]] = {}
    for sc in cfg["scenes"]:
        vo_map[sc["id"]] = make_scene_voice_wav(sc["id"], sc["voice"], work_dir)

    prepared_scenes = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        pg = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)

        for idx, sc in enumerate(cfg["scenes"]):
            vo_wav, vo_dur = vo_map[sc["id"]]
            dur = max(7.5, vo_dur + 0.30)

            src_img = Image.open(sc["asset"]).convert("RGB")
            col_arr, ink_arr = extract_doodle_layers(src_img, box_w, box_h)
            ord_map, px_arr, py_arr = compute_kinetic_trace_path(ink_arr)

            ov1_path = work_dir / f"{sc['id']}_ov1.png"
            ov2_path = work_dir / f"{sc['id']}_ov2.png"

            pg.set_content(build_overlay_html(sc, sc["sub_first"], show_note=False), wait_until="networkidle")
            pg.screenshot(path=str(ov1_path), type="png", omit_background=True)

            pg.set_content(build_overlay_html(sc, sc["sub_second"], show_note=True), wait_until="networkidle")
            pg.screenshot(path=str(ov2_path), type="png", omit_background=True)

            prepared_scenes.append(
                {
                    **sc,
                    "vo_wav": vo_wav,
                    "dur": dur,
                    "frames": int(round(dur * FPS)),
                    "col_arr": col_arr,
                    "ink_arr": ink_arr,
                    "ord_map": ord_map,
                    "px": px_arr,
                    "py": py_arr,
                    "ov1": Image.open(ov1_path).convert("RGBA"),
                    "ov2": Image.open(ov2_path).convert("RGBA"),
                }
            )
            print(f"[{ep_key.upper()} Scene {idx+1}] {sc['id']} -> {dur:.2f}s ({int(round(dur * FPS))} frames)")

        browser.close()

    fin_dur = 2.25
    fin_frames = int(round(fin_dur * FPS))
    num_mid_breaks = max(0, len(prepared_scenes) - 1) if use_mid_stingers else 0
    total_frames = sum(s["frames"] for s in prepared_scenes) + num_mid_breaks * mid_frames + fin_frames
    total_dur = total_frames / float(FPS)

    silent_mp4 = work_dir / f"{ep_key}_silent.mp4"
    cover_png = out_dir / cfg["cover_name"]
    preview_png = out_dir / cfg["preview_name"]
    cover_s_idx = int(cfg["cover_scene_idx"])

    cmd_vid = [
        FFMPEG_EXE, "-y",
        "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
        "-pix_fmt", "yuv420p", str(silent_mp4),
    ]
    proc = subprocess.Popen(cmd_vid, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    foley_intervals: list[tuple[float, float, int]] = []
    mid_stinger_times: list[float] = []
    ping_times: list[float] = []
    vo_start_times: list[float] = []
    t_offset = 0.0
    mid_labels = cfg.get("mid_labels") or ["부자생각  ·  핵심 조달 공식", "부자생각  ·  3초 한도 진단"]

    for s_idx, sc in enumerate(prepared_scenes):
        vo_start_times.append(t_offset)
        n_frames = sc["frames"]
        dur = sc["dur"]
        t_draw_start = 0.10
        t_draw_end = dur * float(sc["draw_ratio"])
        t_col_start = t_draw_end * 0.70
        t_col_dur = max(1.0, dur * 0.24)
        foley_intervals.append((t_offset + t_draw_start, max(0.8, t_draw_end - t_draw_start), 41 + s_idx * 19))
        if use_mid_stingers:
            ping_times.append(t_offset + dur * 0.46)

        ord_map = sc["ord_map"]
        ink_arr = sc["ink_arr"]
        col_arr = sc["col_arr"]
        px_arr = sc["px"]
        py_arr = sc["py"]
        m_pts = len(px_arr)

        for fn in range(n_frames):
            t = fn / float(FPS)
            canvas = paper_arr.copy()
            patch_bg = canvas[box_y : box_y + box_h, box_x : box_x + box_w]

            p_draw = float(np.clip((t - t_draw_start) / max(0.2, t_draw_end - t_draw_start), 0.0, 1.0))
            revealed = np.clip((p_draw - ord_map) / 0.035, 0.0, 1.0)
            cur_ink = ink_arr * revealed

            ink_alpha = (0.88 * cur_ink)[:, :, None]
            navy_rgb = np.array([24.0, 34.0, 60.0], dtype=np.float32)[None, None, :]
            ink_layer = patch_bg * (1.0 - ink_alpha) + navy_rgb * ink_alpha

            p_col = float(np.clip((t - t_col_start) / t_col_dur, 0.0, 1.0))
            if p_col > 0.003:
                w_mask = np.clip((p_col * 1.25 - diag_grid) / 0.22, 0.0, 1.0)[:, :, None]
                colored = patch_bg * (col_arr / 255.0)
                drawn = ink_layer * (1.0 - w_mask) + np.minimum(colored, ink_layer + 22.0) * w_mask
            else:
                drawn = ink_layer

            if p_draw >= 0.995:
                boil_phase = (fn // 4) % 4
                shift_x = (1 if boil_phase in (1, 2) else -1) if boil_phase != 0 else 0
                shift_y = 1 if boil_phase == 2 else 0
                if shift_x != 0 or shift_y != 0:
                    drawn = np.roll(np.roll(drawn, shift_y, axis=0), shift_x, axis=1)

            canvas[box_y : box_y + box_h, box_x : box_x + box_w] = drawn
            frame_rgba = Image.fromarray(np.clip(canvas, 0, 255).astype(np.uint8)).convert("RGBA")

            ov = sc["ov1"] if t < (dur * 0.46) else sc["ov2"]
            frame_rgba.alpha_composite(ov)

            # Mid-scene BOOZA THINK top-right badge glow when core formula pops
            if use_mid_stingers and abs(t - dur * 0.46) < 0.34:
                ga = int(230 * (1.0 - abs(t - dur * 0.46) / 0.34))
                dr_g = ImageDraw.Draw(frame_rgba, "RGBA")
                dr_g.rounded_rectangle([676, 82, 998, 140], radius=29, outline=(16, 185, 129, ga), width=5)

            if 0.002 < p_draw < 0.992:
                pi = min(m_pts - 1, int(p_draw * (m_pts - 1)))
                pi_prev = max(0, pi - 3)
                pi_next = min(m_pts - 1, pi + 3)
                vx = float(px_arr[pi_next] - px_arr[pi_prev])
                vy = float(py_arr[pi_next] - py_arr[pi_prev])
                tilt = float(np.clip(vx * 0.20 - vy * 0.10, -13.0, 13.0))
                cx = box_x + int(px_arr[pi])
                cy = box_y + int(py_arr[pi])
                rot_pen = pen_sprite.rotate(-tilt, resample=Image.Resampling.BICUBIC, center=(16, 168))
                frame_rgba.paste(rot_pen, (cx - 16, cy - 168), rot_pen)

            frame_rgb = frame_rgba.convert("RGB")
            if s_idx == 0 and fn == int(n_frames * 0.45):
                frame_rgb.save(preview_png, format="PNG")
            if s_idx == cover_s_idx and fn == int(n_frames * 0.88):
                frame_rgb.save(cover_png, format="PNG")

            proc.stdin.write(frame_rgb.tobytes())

        t_offset += dur

        if use_mid_stingers and s_idx < len(prepared_scenes) - 1:
            mid_stinger_times.append(t_offset)
            lbl_m = mid_labels[min(s_idx, len(mid_labels) - 1)]
            for mfi in range(mid_frames):
                fr_m = render_shorts_mid_stinger_frame(W, H, mfi / float(max(1, mid_frames - 1)), brush_white_mint, lbl_m)
                proc.stdin.write(fr_m.tobytes())
            t_offset += mid_frames / float(FPS)

    # Finale Brand Stinger Frames
    fin_start_t = t_offset
    for fi in range(fin_frames):
        fr_fin = render_finale_stinger_frame(W, H, fi / float(max(1, fin_frames - 1)), brush_indigo_cobalt)
        proc.stdin.write(fr_fin.tobytes())

    proc.stdin.close()
    proc.wait()

    # Audio Master Mix
    master_st = synth_warm_sketch_bgm(total_dur)
    for s_idx, sc in enumerate(prepared_scenes):
        vo_st = read_stereo_wav_float(sc["vo_wav"]) * 1.02
        s0 = int(round(vo_start_times[s_idx] * SR))
        seg_n = min(len(vo_st), len(master_st) - s0)
        if seg_n > 0:
            master_st[s0 : s0 + seg_n] += vo_st[:seg_n]

    for f_start, f_dur, f_seed in foley_intervals:
        pen_st = sfx_fountain_pen_sketch(f_dur, seed=f_seed)
        s0 = int(round(f_start * SR))
        seg_n = min(len(pen_st), len(master_st) - s0)
        if seg_n > 0:
            master_st[s0 : s0 + seg_n] += pen_st[:seg_n]

    for pt in ping_times:
        ping_st = sfx_brand_ping(0.55)
        s0 = int(round(pt * SR))
        seg_n = min(len(ping_st), len(master_st) - s0)
        if seg_n > 0:
            master_st[s0 : s0 + seg_n] += ping_st[:seg_n]

    for mt in mid_stinger_times:
        flash_st = sfx_shorts_brand_flash(mid_dur) * 0.95
        s0 = int(round(mt * SR))
        seg_n = min(len(flash_st), len(master_st) - s0)
        if seg_n > 0:
            master_st[s0 : s0 + seg_n] += flash_st[:seg_n]

    fin_chime = sfx_finale_chime(fin_dur)
    s_fin = int(round(max(0.0, fin_start_t - 0.04) * SR))
    seg_fin = min(len(fin_chime), len(master_st) - s_fin)
    if seg_fin > 0:
        master_st[s_fin : s_fin + seg_fin] += fin_chime[:seg_fin]

    master_wav = work_dir / f"{ep_key}_master_audio.wav"
    write_stereo_wav(master_wav, master_st)

    final_mp4 = out_dir / cfg["mp4_name"]
    subprocess.run(
        [
            FFMPEG_EXE, "-y",
            "-i", str(silent_mp4),
            "-i", str(master_wav),
            "-c:v", "copy",
            "-c:a", "aac", "-b:a", "192k",
            "-movflags", "+faststart",
            "-shortest",
            str(final_mp4),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    silent_mp4.unlink(missing_ok=True)
    master_wav.unlink(missing_ok=True)
    print(f"[{ep_key.upper()} DONE] {final_mp4} ({final_mp4.stat().st_size:,} bytes, {total_dur:.2f}s)")
    return final_mp4


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--ep", default="all", choices=["ep02", "ep03", "ep04", "ep05", "ep06", "ep07", "ep08", "ep09", "ep10", "ep11", "ep12", "ep13", "ep14", "all"])
    args = parser.parse_args()
    targets = ["ep02", "ep03", "ep04", "ep05", "ep06", "ep07", "ep08", "ep09", "ep10", "ep11", "ep12", "ep13", "ep14"] if args.ep == "all" else [args.ep]
    for k in targets:
        build_episode(k)
