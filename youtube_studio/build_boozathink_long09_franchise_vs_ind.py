# -*- coding: utf-8 -*-
"""
BOOZA THINK (부자생각) — #1 Voted Topic '프랜차이즈 가맹점 vs 개인 독립매장 3년 통장 잔고 역전' 16:9 Main Episode Builder (`Long09`)
====================================================================================================================
- Unified Topic (`2026-12-10`, paired with 9:16 `EP12` Shorts):
  〈3년 동안 매출을 1억 3천만 원 더 팔았는데 통장 잔고는 왜 졌을까요? — 유명 저가커피 가맹점(월 2,400만) vs 개인카페(월 2,040만), 본사 물류 ‘차액가맹금 8,288만 원’의 소름 돋는 역전 실화〉
- 100% synced with `E.franchiseVsInd({ biz: 'coffee', frSales: 2400, indRatio: 85 })` & `franchise-vs-independent-3year-profit.js`:
  * 겉보기 매출: 전용 12평 유명 저가커피 가맹점 월 2,400만 원 vs 개인 독립카페 월 2,040만 원(85%) → 3년간 가맹점이 매출을 1억 2,960만 원 더 올림!
  * 충격 반전: 초기 매몰 창업비를 모두 회수하고 3년(36개월) 뒤 통장에 실제로 남은 순현금은 가맹점 1억 2,215만 원 vs 개인카페 1억 3,377만 원으로 매출 덜 판 개인카페가 +1,162만 원 역전승(3~5년차 간판·리뉴얼 1,500만 원 발생 시 +2,662만 원 격차)!
  * 원인 해부: ① 출발선 매몰 창업비 격차 3,368만 원(가맹·교육비 800만+지정 인테리어 7,800만=8,600만 vs 개인 분리시공 5,400만−스마트상점 국비 168만=5,232만) + ② “로열티 월 25만 원뿐” 뒤에 숨은 필수물류 차액가맹금(원가율 38% vs 직거래 31% = 월 168만 원 숨은 물류비) → 3년간 본사 귀속 누적 총비용 8,288만 원!
  * 업종 확장: 치킨 배달 15평은 물류원가(46%) + 배달앱 수수료(14%) 이중 공제로 개인 매장이 매출 80%(월 2,560만 vs 가맹 3,200만, 3년간 2.3억 덜 팖)만 팔아도 +2,296만 원 완승!
  * 계약 전 행동 수칙: 공정위 정보공개서 3대 숫자(내 지역 평당 평균 매출, 차액가맹금 비율, 평당 인테리어·감리비) 확인 및 `boozathink.com/calculators/franchise-vs-independent` 5초 비교!
- Audio: 100% locked to `match_eq_voice_master.py` (`1.06x` lively opening host reference curve, 28-band Match-EQ).
- ZERO promotional spam words ('무료', '이벤트', '할인', '특가' = 0)!
"""
from __future__ import annotations

import asyncio
import base64
import io
import shutil
import subprocess
import sys
import time
import wave
from pathlib import Path

import edge_tts
import httpx
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

STUDIO_DIR = Path(__file__).resolve().parent
if str(STUDIO_DIR) not in sys.path:
    sys.path.insert(0, str(STUDIO_DIR))

import build_boozathink_official_channel_intro as intro_lib  # noqa: E402
from match_eq_voice_master import master_to_opening_reference  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ASSETS_DIR = STUDIO_DIR / "assets"
OUT_DIR = STUDIO_DIR / "output" / "long09_franchise_vs_ind"
RAW_WAV_DIR = OUT_DIR / "_raw_wavs"
ART_DIR = Path(r"C:\Users\new-s\.gemini\antigravity\brain\b2b2a393-7c08-4108-b056-d470e6bacf61")
FFMPEG_EXE = imageio_ffmpeg.get_ffmpeg_exe()
SR = intro_lib.SR
FPS = intro_lib.FPS

LONG09_NAV_LABELS = [
    ("01", "매출 1.3억의 착시"),
    ("02", "차액가맹금 8,288만"),
    ("03", "3년 잔고 역전표"),
    ("04", "정보공개서 3대 검증"),
]

SCENES = [
    {
        "id": "long09_s01_illusion",
        "asset": ASSETS_DIR / "long09_s01_sales_win_bank_lose.jpg",
        "kicker": "현장 손익 해부 01 · 3년 동안 매출을 1억 2,960만 원 더 팔았는데 통장 잔고는 왜 졌을까?",
        "headline": "유명 저가커피 가맹점(월 2,400만) vs 내 브랜드 개인카페(월 2,040만), 3년 뒤 통장의 충격 반전",
        "card_a": "겉보기 매출 (가맹점이 매달 360만 원 압승)",
        "card_b": "3년 뒤 실제 통장 (매출 적은 개인카페 역전!)",
        "cap_first": "가맹점이 월 2,400만 원, 개인카페가 85%인 월 2,040만 원을 팔면 3년 매출은 가맹점이 1억 3천만 원 앞섭니다.",
        "cap_second": "하지만 초기 창업비를 다 건지고 3년 뒤 통장에 남은 순현금은 개인카페가 최대 2,662만 원 더 많았습니다!",
        "voice": (
            "창업 상담 테이블에 앉으면 어김없이 이런 말을 듣습니다. 사장님, 저희 브랜드는 한 달 평균 매출이 이천사백만 원이라 동네 개인카페보다 훨씬 많이 남습니다! "
            "정말 그럴까요? 똑같은 열두 평 매장에서 임대료와 인건비가 완전히 같을 때, 월 매출 이천사백만 원인 유명 저가커피 가맹점과 그 매출의 팔십오 퍼센트인 이천사십만 원만 파는 개인 독립카페의 삼 년 뒤 통장 잔고를 원 단위로 찍어봤습니다! "
            "삼십육 개월 동안 가맹점은 개인카페보다 무려 일억 이천구백육십만 원어치 커피를 더 팔았습니다. "
            "누가 봐도 가맹점주 통장에 돈이 훨씬 많이 쌓였어야 정상입니다. "
            "그런데 초기 창업 원금을 모두 회수하고 삼 년 뒤 손에 쥔 진짜 순현금은 가맹점이 일억 이천이백십오만 원, 매출을 일억 삼천만 원 덜 판 개인카페가 일억 삼천삼백칠십칠만 원이었습니다! "
            "여기에 삼 년 차 간판과 인테리어 리뉴얼 비용 천오백만 원까지 반영하면 격차는 이천육백육십이만 원으로 벌어집니다. 대체 일억 삼천만 원 더 팔아 번 돈은 어디로 사라진 걸까요?"
        ),
    },
    {
        "id": "long09_s02_drain",
        "asset": ASSETS_DIR / "long09_s02_hidden_8288m_drain.jpg",
        "kicker": "현장 손익 해부 02 · “로열티 월 25만 원뿐입니다” 뒤에 숨어 있는 8,288만 원의 정체!",
        "headline": "출발선 시공비 격차 3,368만 원 + 발주서마다 빠져나가는 필수물류 ‘차액가맹금’ 월 168만 원",
        "card_a": "함정 ① 로열티 뒤에 숨은 차액가맹금(물류마진)",
        "card_b": "함정 ② 출발선부터 3,368만 원 벌어지는 원금",
        "cap_first": "본사 필수물류 원가율 38%와 개인 직거래 원가율 31%의 7%p 차이가 매달 168만 원의 숨은 물류 로열티가 됩니다.",
        "cap_second": "가맹비·지정 인테리어 8,600만 원 vs 개인 시공·국비보조 5,232만 원! 출발선부터 3,368만 원 차이가 납니다.",
        "voice": (
            "돈이 증발한 원인은 크게 두 가지입니다. 첫 번째는 로열티 월 이십오만 원뿐이라는 달콤한 말 뒤에 숨은 차액가맹금, 즉 본사 물류 마진입니다! "
            "국내 외식과 커피 가맹본부의 진짜 수익원은 월 로열티가 아니라 원두, 시럽, 파우더, 로고 박힌 컵홀더처럼 본사 코드를 통해서만 사야 하는 필수 물품에 붙는 유통 마진입니다. "
            "개인카페가 로스터리와 부자재 도매 직거래로 원가율을 삼십일 퍼센트에 맞출 때, 가맹점은 본사 물류 단가 때문에 원가율이 삼십팔 퍼센트까지 올라갑니다. "
            "매출 이천사백만 원에서 이 칠 퍼센트포인트 차이는 매달 백육십팔만 원의 숨은 로열티를 발주할 때마다 본사에 더 내는 것과 똑같습니다! "
            "두 번째는 출발선에서 이미 벌어지는 초기 매몰 창업비입니다. 보증금을 빼고 영업으로 건져야 하는 돈이 가맹점은 가맹비와 교육비 팔백만 원에 본사 지정 인테리어 칠천팔백만 원을 합쳐 팔천육백만 원인 반면, "
            "분리 발주와 스마트상점 키오스크 국비보조 백육십팔만 원을 챙긴 개인 매장은 오천이백삼십이만 원으로 출발선부터 삼천삼백육십팔만 원을 아끼고 시작합니다!"
        ),
    },
    {
        "id": "long09_s03_reversal",
        "asset": ASSETS_DIR / "long09_s03_36month_reversal_table.jpg",
        "kicker": "현장 손익 해부 03 · 원금회수 10.1개월 vs 14.9개월! 치킨 배달은 매출 80%만 팔아도 역전!",
        "headline": "가맹점이 간판값 본전을 뽑으려면 개인 매장보다 최소 1.2배 이상 팔아야 하고, 치킨은 격차가 더 큽니다",
        "card_a": "커피 원금회수 속도 & 1.2배 매출 법칙",
        "card_b": "치킨 배달 15평 · 2.3억 덜 팔고 +2,296만 승리!",
        "cap_first": "개인카페는 10.1개월 만에 원금을 모두 회수해 가맹점(14.9개월)보다 거의 반년 먼저 순수익 구간에 진입합니다.",
        "cap_second": "본사 물류원가(46%)와 배달 수수료(14%)가 겹치는 치킨 매장은 가맹의 80%만 팔아도 개인 매장이 완승합니다!",
        "voice": (
            "일반과세 부가가치세까지 정확히 빼고 원금 회수 속도를 재보면 차이는 더 선명해집니다. "
            "가맹점은 한 달 순수익이 오백칠십팔만 원으로 팔천육백만 원 원금을 건지는 데 십사점구 개월이 걸리지만, 개인카페는 월 오백십칠만 원 순수익으로 오천이백삼십이만 원 원금을 단 십점일 개월, 거의 다섯 달이나 먼저 끝내고 그때부터 통장에 현금을 쌓기 시작합니다! "
            "수학적으로 역산해 보면 가맹점이 높은 초기비와 물류 마진을 이기려면 같은 자리 개인 매장보다 매출을 최소 일점이 배 이상 삼 년 내내 더 올려야 본전입니다. "
            "특히 본사 물류 마진과 배달앱 수수료가 이중으로 빠지는 열다섯 평 치킨 배달 매장은 역전이 훨씬 극적입니다! "
            "가맹점이 월 삼천이백만 원을 팔아도 원육과 박스 본사 물류원가 사십육 퍼센트에 배달 수수료 십사 퍼센트가 빠지면서 삼 년간 본사로 흘러가는 비용만 일억 삼천구백만 원에 달합니다. "
            "결국 그 매출의 팔십 퍼센트인 월 이천오백육십만 원만 직거래로 파는 개인 치킨집이 삼 년 뒤 통장에 이천이백구십육만 원을 더 남기며 완승을 거둡니다!"
        ),
    },
    {
        "id": "long09_s04_action",
        "asset": ASSETS_DIR / "long09_s04_disclosure_3checks.jpg",
        "kicker": "현장 손익 해부 04 · 가맹계약서 도장 찍기 14일 전, 정보공개서에서 반드시 뽑아야 할 숫자 3개!",
        "headline": "내 창업 지역 평당 매출 · 차액가맹금 비율 · 평당 인테리어 단가를 부자생각 비교기에 넣어 5초 검증하세요",
        "card_a": "공정위 정보공개서 필수 추출 숫자 3가지",
        "card_b": "부자생각 프랜차이즈 vs 개인 3년 비교기",
        "cap_first": "영업사원 홍보물 대신 공정위 정보공개서에서 내 지역 평당 매출, 차액가맹금 비율, 평당 시공비를 뽑아야 합니다.",
        "cap_second": "검색창에 ‘부자생각’을 쳐서 내 업종 가맹 A안과 개인 B안의 3년 뒤 실제 통장 잔고를 5초 만에 비교하세요!",
        "voice": (
            "그렇다면 프랜차이즈 창업은 무조건 피해야 할까요? 아닙니다! 브랜드 파워가 워낙 강력해서 개인 매장 대비 일점삼 배 이상의 압도적인 매출 격차를 삼 년 내내 만들어 주는 우량 브랜드라면 가맹점이 훌륭한 무기가 됩니다. "
            "핵심은 영업사원의 구두 설명이 아니라 가맹계약 십사 일 전에 받는 공정거래위원회 정보공개서에서 딱 세 가지 숫자를 직접 뽑아 검증하는 것입니다! "
            "첫째, 전국 상위 매장이 섞인 평균 말고 내가 들어갈 시도 지역의 평당 평균 매출액. "
            "둘째, 가맹점당 평균 차액가맹금 비율이 매출의 몇 퍼센트인지. "
            "셋째, 평당 인테리어 단가와 자체 시공 시 별도 감리비가 얼마인지입니다. "
            "한 번 도장을 찍으면 삼 년 약정과 위약금 때문에 절대 되돌릴 수 없습니다. "
            "지금 검색창에 부자생각을 검색해서 프랜차이즈 대 개인 독립매장 삼 년 비교기를 열어보세요. "
            "커피, 치킨, 한식, 무인 매장 중 내 업종을 고르고 정보공개서 숫자를 슬라이더로 넣으면 삼 년 뒤 어느 쪽 통장에 얼마가 더 남는지 오 초 만에 확인하실 수 있습니다!"
        ),
    },
]


async def _edge_tts_ko(text: str, out_mp3: Path) -> None:
    comm = edge_tts.Communicate(text=text, voice="ko-KR-InJoonNeural", rate="+6%")
    await comm.save(str(out_mp3))


def make_scene_master_wav(scene_id: str, text: str) -> Path:
    RAW_WAV_DIR.mkdir(parents=True, exist_ok=True)
    raw_wav = RAW_WAV_DIR / f"{scene_id}_charon_raw.wav"
    out_wav = OUT_DIR / f"_{scene_id}_master.wav"

    used_charon = raw_wav.exists() and raw_wav.stat().st_size > 16000
    if not used_charon:
        try:
            api_key = intro_lib._resolve_gemini_api_key()
        except Exception:
            api_key = ""
        if api_key:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-tts:generateContent?key={api_key}"
            prompt_txt = (
                "Read the following Korean transcript aloud verbatim in a confident, warm, energetic, articulate 30s Korean "
                "business & finance YouTuber host tone (clear diction on numbers, natural close-mic warmth, consistent energy from start to finish):\n"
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
                    with httpx.Client(trust_env=False, timeout=80.0) as client:
                        r = client.post(url, json=payload)
                        if r.status_code == 429 and attempt < 6:
                            wait_s = 25 * attempt
                            print(f"  [Charon RPM Wait] {scene_id} waiting {wait_s}s for next minute window...")
                            time.sleep(wait_s)
                            continue
                        r.raise_for_status()
                        pcm_bytes = base64.b64decode(r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
                    with wave.open(str(raw_wav), "wb") as wf:
                        wf.setnchannels(1)
                        wf.setsampwidth(2)
                        wf.setframerate(24000)
                        wf.writeframes(pcm_bytes)
                    used_charon = True
                    time.sleep(4.0)
                    break
                except Exception as exc:
                    print(f"  [TTS Notice] {scene_id} attempt {attempt}: {exc}")
                    time.sleep(8.0)

    if used_charon:
        master_to_opening_reference(raw_wav, out_wav, pad_dur=0.26)
    else:
        tmp_mp3 = OUT_DIR / f"_{scene_id}_fb.mp3"
        asyncio.run(_edge_tts_ko(text, tmp_mp3))
        master_to_opening_reference(tmp_mp3, out_wav, pad_dur=0.26)
        tmp_mp3.unlink(missing_ok=True)
    return out_wav


def inspect_voice_consistency(wav_path: Path, label: str) -> None:
    st = intro_lib.read_stereo_wav(wav_path)
    mono = st[:, 0]
    voiced = mono[np.abs(mono) > 0.02]
    if len(voiced) < SR // 4:
        return
    rms = float(np.sqrt(np.mean(voiced ** 2)))
    mag = np.abs(np.fft.rfft(voiced))
    freqs = np.fft.rfftfreq(len(voiced), d=1.0 / SR)
    centroid = float(np.sum(freqs * mag) / (np.sum(mag) + 1e-9))
    print(f"  [Voice Tone Lock] {label}: active_rms={rms:.3f}, centroid={centroid:.0f}Hz, dur={len(mono)/SR:.2f}s")


def sfx_brand_ping_16x9(dur_sec: float = 0.58) -> np.ndarray:
    n_tot = int(round(dur_sec * SR))
    st = np.zeros((n_tot, 2), dtype=np.float32)
    for st_t, hz in [(0.0, 1046.50), (0.095, 1318.51)]:
        s0 = int(round(st_t * SR))
        bn = min(int(0.45 * SR), n_tot - s0)
        if bn > 32:
            tb = np.arange(bn, dtype=np.float32) / SR
            bell = np.sin(2.0 * np.pi * hz * tb) * np.minimum(1.0, tb / 0.004) * np.exp(-tb * 8.2) * 0.13
            st[s0 : s0 + bn, 0] += bell * 0.94
            st[s0 : s0 + bn, 1] += bell * 1.06
    return st


def render_custom_midpoint_stinger(w: int, h: int, progress: float, brush_white_mint: Image.Image, subtitle_txt: str) -> Image.Image:
    p = max(0.0, min(1.0, progress))
    ease = 1.0 - (1.0 - min(1.0, p / 0.35)) ** 3
    canvas = Image.new("RGBA", (w, h), (23, 47, 115, 255))
    dr = ImageDraw.Draw(canvas, "RGBA")
    for gx in range(0, w, 48):
        dr.line([(gx, 0), (gx, h)], fill=(59, 130, 246, 48), width=1)
    for gy in range(0, h, 48):
        dr.line([(0, gy), (w, gy)], fill=(59, 130, 246, 48), width=1)

    cx, cy = w // 2, h // 2
    rx = int(490 * (0.92 + 0.08 * ease))
    ry = int(400 * (0.92 + 0.08 * ease))
    dr.rounded_rectangle([cx - rx, cy - ry, cx + rx, cy + ry], radius=56, fill=(30, 64, 175, 255), outline=(110, 231, 183, 255), width=6)

    target_lw = int(590 * (0.86 + 0.14 * ease))
    target_lh = max(32, int(round(target_lw * brush_white_mint.height / float(brush_white_mint.width))))
    logo_sc = brush_white_mint.resize((target_lw, target_lh), Image.Resampling.LANCZOS)
    canvas.alpha_composite(logo_sc, (cx - target_lw // 2, cy - target_lh // 2 - 58))

    if p > 0.20:
        hp = min(1.0, (p - 0.20) / 0.28)
        full_bw = 760
        cur_bw = max(28, int(full_bw * hp))
        by0 = cy + target_lh // 2 - 18
        dr.rounded_rectangle([cx - full_bw // 2, by0, cx - full_bw // 2 + cur_bw, by0 + 74], radius=37, fill=(16, 185, 129, 255), outline=(255, 255, 255, 255), width=4)
        if hp > 0.52:
            f_b = intro_lib._font(30, True)
            dr.text((cx - dr.textlength(subtitle_txt, font=f_b) / 2, by0 + 19), subtitle_txt, font=f_b, fill=(255, 255, 255, 255))
    return canvas.convert("RGB")


def build_clean_16x9_binder_static(
    step_idx: int,
    scene_kicker: str,
    scene_headline: str,
    left_card_title: str,
    right_card_title: str,
    brush_indigo_cobalt: Image.Image,
) -> Image.Image:
    intro_lib.STEP_NAV_LABELS = LONG09_NAV_LABELS
    img = intro_lib.build_16x9_architect_binder_static(
        step_idx=step_idx,
        scene_kicker=scene_kicker,
        scene_headline="",
        left_card_title=left_card_title,
        right_card_title=right_card_title,
        brush_indigo_cobalt=brush_indigo_cobalt,
    ).convert("RGBA")
    dr = ImageDraw.Draw(img, "RGBA")
    for sz in range(38, 23, -1):
        fh = intro_lib._font(sz, True)
        if dr.textlength(scene_headline, font=fh) <= 1365:
            dr.text((468, 120 + (38 - sz) // 2), scene_headline, font=fh, fill=(15, 23, 42, 255))
            break

    dr.rounded_rectangle([54, 862, 364, 1018], radius=24, fill=(240, 253, 244, 255), outline=(16, 185, 129, 255), width=3)
    f_f1 = intro_lib._font(18, True)
    t_f1 = "가맹 vs 개인 3년 잔고 5초 비교"
    dr.text((209 - dr.textlength(t_f1, font=f_f1) / 2, 886), t_f1, font=f_f1, fill=(5, 150, 105, 255))
    dr.rounded_rectangle([74, 928, 344, 994], radius=33, fill=(37, 99, 235, 255))
    f_u = intro_lib._font(25, True)
    t_u = "boozathink.com"
    dr.text((209 - dr.textlength(t_u, font=f_u) / 2, 944), t_u, font=f_u, fill=(255, 255, 255, 255))
    return img.convert("RGB")


def stream_16x9_scene(
    proc_stdin,
    step_idx: int,
    asset_path: Path,
    pen_sprite: Image.Image,
    brush_indigo_cobalt: Image.Image,
    scene_kicker: str,
    scene_headline: str,
    card_a_title: str,
    card_b_title: str,
    cap_first: str,
    cap_second: str,
    duration_sec: float,
    preview_out: Path | None = None,
    preview_ratio: float = 0.5,
) -> None:
    n_frames = max(12, int(round(duration_sec * FPS)))
    preview_fn = int(n_frames * preview_ratio)
    src_full = Image.open(asset_path).convert("RGB")
    mid_src = src_full.width // 2
    src_left = src_full.crop((0, 0, mid_src, src_full.height))
    src_right = src_full.crop((mid_src, 0, src_full.width, src_full.height))

    w16, h16 = 628, 568
    col16_a, ink16_a, ord16_a, px16_a, py16_a = intro_lib._trace_ink_box(src_left, w16, h16)
    col16_b, ink16_b, ord16_b, px16_b, py16_b = intro_lib._trace_ink_box(src_right, w16, h16)
    diag16 = (
        np.linspace(0.0, 1.0, w16, dtype=np.float32)[None, :] * 0.65
        + np.linspace(0.0, 1.0, h16, dtype=np.float32)[:, None] * 0.35
    )
    base16_arr = np.asarray(
        build_clean_16x9_binder_static(step_idx, scene_kicker, scene_headline, card_a_title, card_b_title, brush_indigo_cobalt),
        dtype=np.float32,
    )
    ink_rgb = np.array([24.0, 38.0, 74.0], dtype=np.float32)[None, None, :]

    t_l0, t_l1 = 0.10, duration_sec * 0.38
    t_lc0, t_lc1 = duration_sec * 0.28, duration_sec * 0.46
    t_r0, t_r1 = duration_sec * 0.48, duration_sec * 0.82
    t_rc0, t_rc1 = duration_sec * 0.72, duration_sec * 0.92
    ping_at = duration_sec * 0.48

    f_stamp = intro_lib._font(20, True)

    def _fit_cap_font(dr_obj: ImageDraw.ImageDraw, txt: str):
        for sz in range(29, 21, -1):
            fc = intro_lib._font(sz, True)
            if dr_obj.textlength(txt, font=fc) <= 1310:
                return fc, sz
        return intro_lib._font(21, True), 21

    def _apply_draw(patch: np.ndarray, ink_m: np.ndarray, col_m: np.ndarray, ord_m: np.ndarray, p_d: float, p_c: float) -> np.ndarray:
        rev = np.clip((p_d - ord_m) / 0.038, 0.0, 1.0)
        ia = (0.88 * ink_m * rev)[:, :, None]
        layer = patch * (1.0 - ia) + ink_rgb * ia
        if p_c > 0.003:
            wm = np.clip((p_c * 1.25 - diag16) / 0.22, 0.0, 1.0)[:, :, None]
            colored = patch * (col_m / 255.0)
            layer = layer * (1.0 - wm) + np.minimum(colored, layer + 20.0) * wm
        return layer

    c16 = np.empty_like(base16_arr)
    for fn in range(n_frames):
        t = fn / float(FPS)
        np.copyto(c16, base16_arr)
        pen16 = None

        if t >= t_l0:
            pl = float(np.clip((t - t_l0) / max(0.15, t_l1 - t_l0), 0.0, 1.0))
            pcl = float(np.clip((t - t_lc0) / max(0.15, t_lc1 - t_lc0), 0.0, 1.0))
            c16[266 : 266 + h16, 484 : 484 + w16] = _apply_draw(c16[266 : 266 + h16, 484 : 484 + w16], ink16_a, col16_a, ord16_a, pl, pcl)
            if pl < 0.992:
                i16 = min(len(px16_a) - 1, int(pl * (len(px16_a) - 1)))
                pen16 = (484 + int(px16_a[i16]), 266 + int(py16_a[i16]))

        if t >= t_r0:
            pr = float(np.clip((t - t_r0) / max(0.15, t_r1 - t_r0), 0.0, 1.0))
            pcr = float(np.clip((t - t_rc0) / max(0.15, t_rc1 - t_rc0), 0.0, 1.0))
            c16[266 : 266 + h16, 1192 : 1192 + w16] = _apply_draw(c16[266 : 266 + h16, 1192 : 1192 + w16], ink16_b, col16_b, ord16_b, pr, pcr)
            if pr < 0.992:
                i16 = min(len(px16_b) - 1, int(pr * (len(px16_b) - 1)))
                pen16 = (1192 + int(px16_b[i16]), 266 + int(py16_b[i16]))

        im16 = Image.fromarray(np.clip(c16, 0, 255).astype(np.uint8)).convert("RGBA")
        dr16 = ImageDraw.Draw(im16, "RGBA")

        cur_c16 = cap_first if t < (duration_sec * 0.48) else cap_second
        dr16.rounded_rectangle([468, 876, 1836, 1018], radius=24, fill=(248, 250, 252, 255), outline=(37, 99, 235, 255), width=3)
        dr16.rounded_rectangle([468, 876, 488, 1018], radius=10, fill=(37, 99, 235, 255))
        f_cap, cap_sz = _fit_cap_font(dr16, cur_c16)
        tw16 = dr16.textlength(cur_c16, font=f_cap)
        dr16.text((1160 - tw16 / 2, 947 - cap_sz * 0.65), cur_c16, font=f_cap, fill=(15, 23, 42, 255))

        if abs(t - ping_at) < 0.68:
            ga = int(245 * (1.0 - abs(t - ping_at) / 0.68))
            dr16.rounded_rectangle([48, 52, 370, 304], radius=26, outline=(16, 185, 129, ga), width=6)
            st_lbl = "프랜차이즈 vs 개인 3년 검증"
            sw = int(dr16.textlength(st_lbl, font=f_stamp)) + 36
            dr16.rounded_rectangle([1836 - sw, 58, 1836, 104], radius=23, fill=(5, 150, 105, ga), outline=(110, 231, 183, ga), width=2)
            dr16.text((1836 - sw + 18, 69), st_lbl, font=f_stamp, fill=(255, 255, 255, ga))

        if pen16 is not None:
            im16.paste(pen_sprite, (pen16[0] - 14, pen16[1] - 160), pen_sprite)

        fr_rgb = im16.convert("RGB")
        if preview_out is not None and fn == preview_fn:
            fr_rgb.save(preview_out)
        proc_stdin.write(fr_rgb.tobytes())


def render_clean_finale_stinger_frame(w: int, h: int, progress: float, brush_indigo_cobalt: Image.Image) -> Image.Image:
    p = max(0.0, min(1.0, progress))
    canvas = Image.new("RGBA", (w, h), (232, 241, 253, 255))
    dr = ImageDraw.Draw(canvas, "RGBA")
    dr.rounded_rectangle([42, 42, w - 42, h - 42], radius=38, fill=(255, 255, 255, 255), outline=(37, 99, 235, 255), width=5)

    for rx in range(140, w - 120, 120):
        dr.rounded_rectangle([rx - 9, 22, rx + 9, 64], radius=8, fill=(148, 163, 184, 255), outline=(71, 85, 105, 255), width=2)

    cx, cy = w // 2, h // 2
    target_lw = 650
    target_lh = int(round(target_lw * brush_indigo_cobalt.height / float(brush_indigo_cobalt.width)))
    logo_full = brush_indigo_cobalt.resize((target_lw, target_lh), Image.Resampling.LANCZOS)

    rev_w = max(2, int(target_lw * min(1.0, p / 0.44)))
    ly0 = cy - target_lh // 2 - 105
    canvas.alpha_composite(logo_full.crop((0, 0, rev_w, target_lh)), (cx - target_lw // 2, ly0))

    if p > 0.28:
        sp = min(1.0, (p - 0.28) / 0.28)
        bw_bar = int(760 * sp)
        bx0 = cx - 380
        by0 = ly0 + target_lh + 28
        dr.rounded_rectangle([bx0, by0, bx0 + bw_bar, by0 + 82], radius=41, fill=(37, 99, 235, 255), outline=(147, 197, 253, 255), width=4)
        if sp > 0.55:
            t1 = "부자생각  ·  boozathink.com"
            f1 = intro_lib._font(34, True)
            dr.text((cx - dr.textlength(t1, font=f1) / 2, by0 + 20), t1, font=f1, fill=(255, 255, 255, 255))

        if p > 0.46:
            sp2 = min(1.0, (p - 0.46) / 0.25)
            t2 = "프랜차이즈 vs 개인 독립매장 3년 통장 잔고 · 차액가맹금 5초 비교"
            f2 = intro_lib._font(27, True)
            dr.text((cx - dr.textlength(t2, font=f2) / 2, by0 + 106), t2, font=f2, fill=(5, 150, 105, int(255 * sp2)))

    return canvas.convert("RGB")


def render_hook_thumbnail_1280x720(brush_white_mint: Image.Image, out_jpg: Path) -> Path:
    """High-CTR Franchise vs Independent 3-Year Reversal Thumbnail (1280x720, ZERO spam words)."""
    buf_logo = io.BytesIO()
    brush_white_mint.save(buf_logo, format="PNG")
    logo_b64 = base64.b64encode(buf_logo.getvalue()).decode("ascii")

    s1_img = Image.open(ASSETS_DIR / "ep12_s1_130m_more_sales_lost.jpg").convert("RGB").crop((68, 204, 956, 708))
    buf_art = io.BytesIO()
    s1_img.save(buf_art, format="JPEG", quality=95)
    art_b64 = base64.b64encode(buf_art.getvalue()).decode("ascii")

    html = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="UTF-8"><style>
    @import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css');
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      width: 1280px; height: 720px; overflow: hidden; position: relative;
      background: linear-gradient(114deg, #0f172a 0%, #172554 55.5%, #eff6ff 55.7%, #eff6ff 100%);
      font-family: 'Pretendard', 'Malgun Gothic', sans-serif;
      padding: 38px 44px; display: flex; align-items: center; justify-content: space-between;
    }}
    .left {{ width: 685px; display: flex; flex-direction: column; align-items: flex-start; gap: 16px; z-index: 2; }}
    .brand-row {{ display: flex; align-items: center; gap: 16px; }}
    .brand-row img {{ height: 70px; width: auto; filter: drop-shadow(0 6px 14px rgba(0,0,0,0.4)); }}
    .b-pill {{
      background: #e11d48; color: #ffffff; font-size: 23px; font-weight: 900;
      padding: 8px 20px; border-radius: 999px; border: 2.5px solid #fda4af;
      box-shadow: 0 8px 20px rgba(225, 29, 72, 0.38);
    }}
    .main-h {{
      font-size: 49px; font-weight: 900; color: #ffffff; line-height: 1.18; letter-spacing: -0.03em;
      text-shadow: 0 6px 20px rgba(0, 0, 0, 0.45); word-break: keep-all;
    }}
    .main-h .q {{ color: #93c5fd; font-size: 37px; display: block; margin-bottom: 6px; }}
    .main-h .shock {{ color: #fde047; display: block; margin-top: 4px; }}
    .sim-strip {{
      background: rgba(255, 255, 255, 0.96); color: #1e3a8a; border-radius: 18px;
      padding: 13px 22px; font-size: 21px; font-weight: 900; box-shadow: 0 10px 24px rgba(15, 23, 42, 0.28);
    }}
    .cta {{
      background: #059669; color: #ffffff; border: 3px solid #a7f3d0; border-radius: 999px;
      padding: 12px 28px; font-size: 23.5px; font-weight: 900;
    }}
    .right-pad {{
      width: 478px; height: 630px; background: #ffffff; border: 4.5px solid #2563eb;
      border-radius: 30px; box-shadow: 0 22px 46px rgba(15, 23, 42, 0.25);
      display: flex; flex-direction: column; align-items: center; justify-content: space-between;
      padding: 20px 16px; position: relative;
    }}
    .r-top {{
      background: #ffe4e6; color: #be123c; border: 2.5px solid #fb7185;
      border-radius: 999px; padding: 8px 20px; font-size: 22px; font-weight: 900;
    }}
    .right-pad img {{ width: 442px; height: 420px; object-fit: contain; }}
    .r-bot {{
      background: #ecfdf5; color: #047857; border: 2.5px solid #6ee7b7;
      border-radius: 16px; padding: 10px 18px; font-size: 20px; font-weight: 900;
    }}
    </style></head><body>
      <div class="left">
        <div class="brand-row">
          <img src="data:image/png;base64,{logo_b64}" />
          <span class="b-pill">프랜차이즈 vs 개인 3년 승부</span>
        </div>
        <div class="main-h">
          <span class="q">“매출을 1억 3천만 원 더 팔았는데…”</span>
          3년 뒤 통장 찍어보니
          <span class="shock">개인카페 +2,662만 역전!</span>
        </div>
        <div class="sim-strip">로열티 25만 뒤에 숨은 물류 ‘차액가맹금’ 8,288만 원 해부</div>
        <div class="cta">내 업종 3년 잔고 비교 ▶ boozathink.com</div>
      </div>
      <div class="right-pad">
        <div class="r-top">가맹 2,400만 vs 개인 2,040만</div>
        <img src="data:image/jpeg;base64,{art_b64}" />
        <div class="r-bot">치킨은 매출 80%만 팔아도 개인 완승!</div>
      </div>
    </body></html>"""

    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        pg = b.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1)
        pg.set_content(html, wait_until="networkidle")
        pg.screenshot(path=str(out_jpg), type="jpeg", quality=95)
        b.close()
    return out_jpg


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    ART_DIR.mkdir(parents=True, exist_ok=True)
    print("[1/5] Synthesizing 4 Scene Voiceovers (Locked to 1.06x Opening Host Reference)...")
    vo_arrays: list[np.ndarray] = []
    vo_durs: list[float] = []
    tmp_wavs: list[Path] = []
    for sc in SCENES:
        w_path = make_scene_master_wav(sc["id"], sc["voice"])
        inspect_voice_consistency(w_path, sc["id"])
        tmp_wavs.append(w_path)
        st = intro_lib.read_stereo_wav(w_path)
        vo_arrays.append(st)
        vo_durs.append(len(st) / float(SR))

    d_bump1 = 0.95
    d_mid = 1.20
    d_bump3 = 0.95
    d_fin = 2.95

    brush_indigo_cobalt = intro_lib.load_boozathink_brush_rgba((23, 37, 84), (37, 99, 235), target_w=680)
    brush_white_mint = intro_lib.load_boozathink_brush_rgba((255, 255, 255), (110, 231, 183), target_w=680)
    pen_sprite = intro_lib.create_cobalt_pen_cursor_rgba()

    scene_frame_counts = [max(12, int(round(d * FPS))) for d in vo_durs]
    n_b1 = int(round(d_bump1 * FPS))
    n_mid = int(round(d_mid * FPS))
    n_b3 = int(round(d_bump3 * FPS))
    n_fin = int(round(d_fin * FPS))

    t0_s1 = 0.0
    t0_b1 = t0_s1 + scene_frame_counts[0] / float(FPS)
    t0_s2 = t0_b1 + n_b1 / float(FPS)
    t0_mid = t0_s2 + scene_frame_counts[1] / float(FPS)
    t0_s3 = t0_mid + n_mid / float(FPS)
    t0_b3 = t0_s3 + scene_frame_counts[2] / float(FPS)
    t0_s4 = t0_b3 + n_b3 / float(FPS)
    t0_fin = t0_s4 + scene_frame_counts[3] / float(FPS)

    total_frames = sum(scene_frame_counts) + n_b1 + n_mid + n_b3 + n_fin
    total_dur = total_frames / float(FPS)

    print(f"[2/5] Mixing Broadcast Audio + Mid-Scene Chimes & 3 Inter-Scene Sonic Stingers ({total_dur:.2f}s)...")
    master_st = intro_lib.synth_calm_lounge_bgm(total_dur) * 0.15
    starts = [t0_s1, t0_s2, t0_s3, t0_s4]
    for idx_sc, base_t in enumerate(starts):
        dur_s = vo_durs[idx_sc]
        ping_at = dur_s * 0.48
        foley_cues = [(0.10, max(0.4, dur_s * 0.38 - 0.10)), (dur_s * 0.48, max(0.4, dur_s * 0.82 - dur_s * 0.48))]
        intro_lib.mix_into(master_st, base_t, vo_arrays[idx_sc], gain=1.02)
        intro_lib.mix_into(master_st, base_t + ping_at, sfx_brand_ping_16x9(0.58), gain=0.95)
        for off_t, dur_p in foley_cues:
            intro_lib.mix_into(
                master_st,
                base_t + off_t,
                intro_lib.sfx_fast_pen_flurry(dur_p, seed=1160 + idx_sc * 37 + int(off_t * 10)),
                gain=0.42,
            )

    intro_lib.mix_into(master_st, t0_b1, intro_lib.sfx_mid_brand_flash(d_bump1), gain=0.92)
    intro_lib.mix_into(master_st, t0_mid, intro_lib.sfx_mid_brand_flash(d_mid), gain=0.96)
    intro_lib.mix_into(master_st, t0_b3, intro_lib.sfx_mid_brand_flash(d_bump3), gain=0.92)
    intro_lib.mix_into(master_st, t0_fin - 0.04, intro_lib.sfx_finale_boozathink_chime(d_fin), gain=0.96)

    master_wav = OUT_DIR / "_long09_master_mix.wav"
    intro_lib.write_stereo_wav(master_wav, master_st)

    print("[3/5] Streaming 4 Live-Sketch 16:9 Scenes + Stingers + Finale to H.264 MP4...")
    mp4_out = OUT_DIR / "BOOZATHINK_Long09_Franchise_Vs_Ind_16x9_1080p.mp4"
    cmd_16 = [
        FFMPEG_EXE, "-y",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", str(FPS), "-i", "-",
        "-i", str(master_wav),
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest",
        str(mp4_out),
    ]
    p16 = subprocess.Popen(cmd_16, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    bumpers = [
        (n_b1, "부자생각  ·  핵심 ① 로열티 뒤의 차액가맹금 8,288만"),
        (n_mid, "부자생각  ·  핵심 ② 원금회수 10개월 vs 치킨 80% 역전"),
        (n_b3, "부자생각  ·  핵심 ③ 도장 전 정보공개서 3대 숫자 검증"),
    ]
    for idx, sc in enumerate(SCENES):
        p_out = None
        p_rat = 0.5
        if idx == 0:
            p_out = OUT_DIR / "Preview_Long09_Scene1.png"
            p_rat = 0.88
        elif idx == 2:
            p_out = OUT_DIR / "Preview_Long09_Scene3.png"
            p_rat = 0.88
        stream_16x9_scene(
            proc_stdin=p16.stdin,
            step_idx=idx,
            asset_path=sc["asset"],
            pen_sprite=pen_sprite,
            brush_indigo_cobalt=brush_indigo_cobalt,
            scene_kicker=sc["kicker"],
            scene_headline=sc["headline"],
            card_a_title=sc["card_a"],
            card_b_title=sc["card_b"],
            cap_first=sc["cap_first"],
            cap_second=sc["cap_second"],
            duration_sec=vo_durs[idx],
            preview_out=p_out,
            preview_ratio=p_rat,
        )
        if idx < len(bumpers):
            nb, b_txt = bumpers[idx]
            for i in range(nb):
                fr_b = render_custom_midpoint_stinger(1920, 1080, i / float(max(1, nb - 1)), brush_white_mint, b_txt)
                p16.stdin.write(fr_b.tobytes())

    for i in range(n_fin):
        fr_f = render_clean_finale_stinger_frame(1920, 1080, i / float(max(1, n_fin - 1)), brush_indigo_cobalt)
        p16.stdin.write(fr_f.tobytes())

    p16.stdin.close()
    p16.wait()

    print("[4/5] Rendering High-CTR 1280x720 Thumbnail...")
    thumb_jpg = render_hook_thumbnail_1280x720(
        brush_white_mint,
        OUT_DIR / "BOOZATHINK_Long09_Franchise_Vs_Ind_Thumbnail_1280x720.jpg",
    )

    shutil.copy2(thumb_jpg, ART_DIR / thumb_jpg.name)
    for pv in ("Preview_Long09_Scene1.png", "Preview_Long09_Scene3.png"):
        pvp = OUT_DIR / pv
        if pvp.exists():
            shutil.copy2(pvp, ART_DIR / pv)

    for w_p in tmp_wavs:
        w_p.unlink(missing_ok=True)
    master_wav.unlink(missing_ok=True)

    print(
        f"[LONG09 DONE] {mp4_out} ({mp4_out.stat().st_size:,} bytes, {total_dur:.2f}s) | "
        f"Thumb ({thumb_jpg.stat().st_size:,} bytes)"
    )


if __name__ == "__main__":
    main()
