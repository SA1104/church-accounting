# -*- coding: utf-8 -*-
"""
BOOZA THINK (부자생각) — Viral Real-Story × 2027 Paystub Anatomy 16:9 Main Episode Builder (`Long07`)
========================================================================================================
- Unified Topic (`2026-12-06`, paired with 9:16 `EP10` Shorts):
  〈“알바생이 저보다 한 달에 32만 원 더 가져갑니다” — 내년 시급 10,700원 같지만 실제로는 ‘14,270원(퇴직금 포함 15,340원)’ 나가는 이유와 12월에 안 바꾸면 망하는 근무표 공식〉
- 100% synced with `calc-engine.js` & `facts.js` (`2026-12-06`):
  * 15평 동네 디저트 카페 월 매출 3,500만 원 실제 차감: 원가 32%(1,120만) · 인건비(660만) · 월세관리비(350만) · 수수료배달비(490만) · 공과금부가세대출(688만) → 사장님 실수령 월 192만 원 (주 6일 12시간 = 월 312시간 근무 시 내 시급 6,154원!) vs 주 5일 칼퇴 직원 세전 224만 원 (+32만 원 역전!)
  * 2027.1.1 확정 고시: 최저시급 10,320→10,700원(+3.7%) + 국민연금 9.5→10.0% + 장기요양 13.14→13.90% (사업주 4대보험 10.87→11.15%)
    주 15h 이상 시 주휴 포함 12,840원 → 4대보험 포함 14,271원 → 1년 근속 퇴직금(8.3%) 포함 시 시간당 15,341원!
  * 일주일 단 30분 차이 절벽: 주 14.5시간(월 680,194원) vs 주 15.0시간(월 930,111원) = 매달 +249,917원(약 25만 원) 점프!
  * 스마트상점 국비 70% 보조(480만 기기 → 자부담 144만 원) + 피크타임 교대 재설계로 월 인건비 660만→470만 원(-190만 원) 절감 → 단 24일 만에 본전 회수 & 사장님 월급 192만→382만 원(연 +2,280만 원) 회복!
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
OUT_DIR = STUDIO_DIR / "output" / "long07_wage_cliff_story"
RAW_WAV_DIR = OUT_DIR / "_raw_wavs"
ART_DIR = Path(r"C:\Users\new-s\.gemini\antigravity\brain\b2b2a393-7c08-4108-b056-d470e6bacf61")
FFMPEG_EXE = imageio_ffmpeg.get_ffmpeg_exe()
SR = intro_lib.SR
FPS = intro_lib.FPS

LONG07_NAV_LABELS = [
    ("01", "사장보다 더 버는 직원"),
    ("02", "진짜 시급 14,271원"),
    ("03", "30분 절벽·24일 회수"),
    ("04", "월급 382만원 탈출"),
]

SCENES = [
    {
        "id": "long07_s01_cafe",
        "asset": ASSETS_DIR / "long07_s01_cafe_reversal_shock.jpg",
        "kicker": "현장 실화 해부 01 · “월 매출 3,500만 원 찍는데, 직원이 저보다 32만 원 더 가져갑니다”",
        "headline": "주 6일 12시간 일한 사장님 통장엔 192만 원(시급 6,154원), 칼퇴 직원은 224만 원!",
        "card_a": "월 매출 3,500만 원 동네 카페 실제 정산서",
        "card_b": "충격 역전 · 칼퇴 직원 vs 갈려 넣은 사장님",
        "cap_first": "월 매출 3,500만 원에서 원가 1,120만·인건비 660만·월세 350만·수수료와 세금을 빼면 192만 원만 남습니다.",
        "cap_second": "한 달 312시간 일한 사장님 시급은 6,154원인데 주 5일 칼퇴 직원은 224만 원을 받아 매달 32만 원 역전됩니다!",
        "voice": (
            "월 매출 삼천오백만 원이 찍히는 열다섯 평 동네 디저트 카페에서 제일 돈을 많이 가져가는 사람이 누군지 아십니까? "
            "사장님이 아닙니다. 주 오 일 일하고 저녁 여섯 시에 칼퇴근하는 정직원입니다! "
            "설마 그럴 리가 있냐고요? 실제 월말 정산서를 원 단위로 그대로 까보겠습니다. "
            "월 매출 삼천오백만 원에서 원두와 우유, 디저트 재료 원가 삼십이 퍼센트 천백이십만 원이 먼저 나갑니다. "
            "여기에 풀타임 직원 한 명과 주말 파트타임 세 명 인건비 육백육십만 원, 상가 월세와 관리비 삼백오십만 원, 배달과 카드 수수료 사백구십만 원, 공과금과 부가세 적립금, 창업 대출 원리금 육백팔십팔만 원까지 다 빼고 나면 사장님 통장에 남는 돈은 딱 백구십이만 원입니다! "
            "주 육 일, 하루 열두 시간씩 한 달 삼백열두 시간을 매장에 갈아 넣은 사장님의 실제 시급은 육천백오십사 원인데, 정작 칼퇴근하는 직원의 세전 월급은 이백이십사만 원이라 직원이 사장보다 매달 삼십이만 원을 더 가져가는 기막힌 역전이 벌어지고 있습니다!"
        ),
    },
    {
        "id": "long07_s02_hourly",
        "asset": ASSETS_DIR / "long07_s02_real_hourly_14270.jpg",
        "kicker": "현장 실화 해부 02 · 당장 2027년 1월 1일부터 최저시급 10,700원 + 국민연금 10% 동시 점프!",
        "headline": "명목 시급은 10,700원이지만 주 15시간 넘는 순간 통장에서 나가는 진짜 시급은 14,271원!",
        "card_a": "2026 현행 vs 2027.1.1 확정 동시 인상",
        "card_b": "10,700원 → 14,271원(퇴직포함 15,341원!) 해부",
        "cap_first": "2027년 1월 1일부터 최저시급 10,700원 인상과 함께 국민연금 10%·장기요양 13.90% 인상이 동시에 시행됩니다.",
        "cap_second": "주 15시간을 넘기면 주휴수당과 4대보험이 붙어 시간당 14,271원, 퇴직금까지 합치면 15,341원이 빠져나갑니다!",
        "voice": (
            "그런데 진짜 무서운 건 당장 내년 일 월 일 일부터 이 격차가 훨씬 더 벌어진다는 사실입니다! "
            "많은 사장님들이 내년 최저시급이 만 삼백이십 원에서 만 칠백 원으로 삼백팔십 원 오르는 것만 생각하시는데요, "
            "내년 일 월 일 일에는 연금개혁 시행으로 국민연금 요율이 구점오 퍼센트에서 십 퍼센트로 뛰고 장기요양보험료율까지 십삼점구영 퍼센트로 동시에 인상됩니다! "
            "그래서 주 십오 시간 이상 일하는 직원을 쓰면 명목 시급 만 칠백 원에 주휴수당 이십 퍼센트가 붙어 만 이천팔백사십 원이 되고, "
            "여기에 사업주가 내주는 사대보험 십일점일오 퍼센트가 더해져 통장에서 실제로 빠져나가는 진짜 시급은 만 사천이백칠십일 원으로 치솟습니다! "
            "만약 일 년 이상 일해 퇴직금 팔점삼 퍼센트까지 적립해야 한다면 시간당 무려 만 오천삼백사십일 원, 풀타임 한 명당 매달 이백육십칠만 원이 나가는 구조입니다!"
        ),
    },
    {
        "id": "long07_s03_cliff",
        "asset": ASSETS_DIR / "long07_s03_30min_cliff_kiosk.jpg",
        "kicker": "현장 실화 해부 03 · 일주일 ‘딱 30분’이 가르는 월 25만 원 절벽 & 국비 70% 무인화 공식",
        "headline": "주 14.5시간 68만 원 vs 주 15시간 93만 원! 피크 교대 + 국비 보조 무인화로 24일 만에 회수",
        "card_a": "해법 ① 일주일 30분 차이 = 월 25만 원 절벽",
        "card_b": "해법 ② 국비 70% 보조 테이블오더 24일 회수",
        "cap_first": "2027년 기준 주 14.5시간은 월 68만 원인데 단 30분 늘어난 주 15시간은 월 93만 원으로 매달 25만 원 점프합니다!",
        "cap_second": "스마트상점 국비 70% 보조로 자부담 144만 원에 테이블오더를 깔아 대기 인력을 줄이면 24일 만에 본전을 뽑습니다!",
        "voice": (
            "그렇다면 사장님은 그냥 손 놓고 당해야만 할까요? 절대 아닙니다. 일 월 급여가 터지기 전인 십이 월에 두 가지만 바꾸면 판이 완전히 뒤집힙니다! "
            "첫 번째 해법은 일주일 삼십 분이 가르는 인건비 절벽을 정밀하게 설계하는 것입니다. "
            "이천이십칠 년 기준으로 주 십사점오 시간 근무자는 주휴수당과 연금, 건보가 붙지 않아 월 육십팔만 원이지만, 딱 삼십 분 늘어난 주 십오 시간이 되는 순간 월 구십삼만 원으로 한 명당 매달 이십오만 원, 일 년 삼백만 원이 점프합니다! "
            "단, 서류만 쪼개는 꼼수는 노동청 적발 대상이니 반드시 손님이 몰리는 점심과 저녁 피크 시간대 실제 교대 인력으로 정식 편성하셔야 합니다. "
            "두 번째 해법은 한가한 시간대 주문과 결제 대기 인력을 기술로 대체하는 것입니다. "
            "스마트상점 기술보급사업으로 사백팔십만 원짜리 테이블오더와 키오스크를 국비 칠십 퍼센트 지원받아 자부담 백사십사만 원에 도입하면, 대기 인력을 줄여 아끼는 월 백구십만 원으로 단 이십사 일 만에 기계값 본전을 다 뽑습니다!"
        ),
    },
    {
        "id": "long07_s04_turnaround",
        "asset": ASSETS_DIR / "long07_s04_turnaround_382m.jpg",
        "kicker": "현장 실화 해부 04 · 매출 1원 안 늘리고 사장님 월급 192만 → 382만 원(+연 2,280만!) 되찾기",
        "headline": "12월 근로계약서 다시 쓰기 전, 우리 매장 2027 인건비와 무인화 본전 기간부터 3초 계산하세요",
        "card_a": "근무표·무인화 개편 전후 사장님 통장 비교",
        "card_b": "부자생각 주휴절벽 · 무인화 회수 시뮬레이터",
        "cap_first": "매출 3,500만 원 그대로 두고도 총인건비를 470만 원으로 구조화해 사장님 월급이 382만 원으로 두 배 회복됐습니다!",
        "cap_second": "검색창에 ‘부자생각’을 쳐서 우리 매장 알바 인원수를 넣고 2027년 상승액과 무인화 본전 개월 수를 확인하세요!",
        "voice": (
            "실제로 이 카페 사장님은 억지로 매출을 올리려 애쓰는 대신, 한가한 평일 오후 상주 인력을 피크타임 집중 근무표로 재편하고 테이블오더로 동선을 줄여 총인건비를 육백육십만 원에서 사백칠십만 원으로 낮췄습니다. "
            "그 결과 똑같은 삼천오백만 원 매출에서 사장님 통장에 남는 돈이 월 백구십이만 원에서 삼백팔십이만 원으로 두 배 뛰며, 일 년에 이천이백팔십만 원의 순수익을 되찾았습니다! "
            "기억하세요. 일 월 급여 명세서가 찍히고 나서 후회하면 이미 늦습니다. 십이 월에 근로계약서와 시간표를 다시 짜야 내 통장을 지킵니다. "
            "지금 검색창에 부자생각을 검색하셔서 주휴수당 절벽 및 무인화 회수 계산기에 우리 가게 알바 인원과 근무시간을 그대로 넣어보세요. "
            "내년 일 월부터 늘어나는 정확한 인건비와 키오스크 본전 뽑는 개월 수를 삼 초 만에 선명하게 확인하실 수 있습니다!"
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
    intro_lib.STEP_NAV_LABELS = LONG07_NAV_LABELS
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
    t_f1 = "2027 인건비·무인화 3초 진단"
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
            st_lbl = "2027 급여명세서 실전 해부"
            sw = int(dr16.textlength(st_lbl, font=f_stamp)) + 36
            dr16.rounded_rectangle([1836 - sw, 58, 1836, 104], radius=23, fill=(225, 29, 72, ga), outline=(253, 164, 175, ga), width=2)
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
        bw_bar = int(700 * sp)
        bx0 = cx - 350
        by0 = ly0 + target_lh + 28
        dr.rounded_rectangle([bx0, by0, bx0 + bw_bar, by0 + 82], radius=41, fill=(37, 99, 235, 255), outline=(147, 197, 253, 255), width=4)
        if sp > 0.55:
            t1 = "부자생각  ·  boozathink.com"
            f1 = intro_lib._font(37, True)
            dr.text((cx - dr.textlength(t1, font=f1) / 2, by0 + 18), t1, font=f1, fill=(255, 255, 255, 255))

        if p > 0.46:
            sp2 = min(1.0, (p - 0.46) / 0.25)
            t2 = "2027 주휴수당 15시간 절벽 & 테이블오더·키오스크 원금회수 3초 계산"
            f2 = intro_lib._font(27, True)
            dr.text((cx - dr.textlength(t2, font=f2) / 2, by0 + 106), t2, font=f2, fill=(5, 150, 105, int(255 * sp2)))

    return canvas.convert("RGB")


def render_hook_thumbnail_1280x720(brush_white_mint: Image.Image, out_jpg: Path) -> Path:
    """Ultra-High-CTR Viral Paystub Reversal Thumbnail (1280x720, ZERO spam words)."""
    buf_logo = io.BytesIO()
    brush_white_mint.save(buf_logo, format="PNG")
    logo_b64 = base64.b64encode(buf_logo.getvalue()).decode("ascii")

    s1_img = Image.open(ASSETS_DIR / "ep10_s1_staff_earns_more.jpg").convert("RGB").crop((68, 210, 956, 725))
    buf_art = io.BytesIO()
    s1_img.save(buf_art, format="JPEG", quality=95)
    art_b64 = base64.b64encode(buf_art.getvalue()).decode("ascii")

    html = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="UTF-8"><style>
    @import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css');
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      width: 1280px; height: 720px; overflow: hidden; position: relative;
      background: linear-gradient(114deg, #0f172a 0%, #1e1b4b 55.5%, #fff1f2 55.7%, #fff1f2 100%);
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
      font-size: 51px; font-weight: 900; color: #ffffff; line-height: 1.18; letter-spacing: -0.03em;
      text-shadow: 0 6px 20px rgba(0, 0, 0, 0.45); word-break: keep-all;
    }}
    .main-h .q {{ color: #fda4af; font-size: 40px; display: block; margin-bottom: 6px; }}
    .main-h .shock {{ color: #fde047; display: block; margin-top: 4px; }}
    .sim-strip {{
      background: rgba(255, 255, 255, 0.96); color: #1e3a8a; border-radius: 18px;
      padding: 13px 22px; font-size: 21.5px; font-weight: 900; box-shadow: 0 10px 24px rgba(15, 23, 42, 0.28);
    }}
    .cta {{
      background: #2563eb; color: #ffffff; border: 3px solid #6ee7b7; border-radius: 999px;
      padding: 12px 28px; font-size: 23.5px; font-weight: 900;
    }}
    .right-pad {{
      width: 478px; height: 630px; background: #ffffff; border: 4.5px solid #e11d48;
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
      border-radius: 16px; padding: 10px 18px; font-size: 20.5px; font-weight: 900;
    }}
    </style></head><body>
      <div class="left">
        <div class="brand-row">
          <img src="data:image/png;base64,{logo_b64}" />
          <span class="b-pill">2027.1.1 시행 D-25 비상</span>
        </div>
        <div class="main-h">
          <span class="q">“알바가 저보다 더 가져갑니다”</span>
          명목 10,700원의 착시
          <span class="shock">진짜 시급 14,270원!</span>
        </div>
        <div class="sim-strip">주 14.5h vs 15h 절벽 · 사장 월급 382만 탈출 공식</div>
        <div class="cta">우리 매장 3초 점검 ▶ boozathink.com</div>
      </div>
      <div class="right-pad">
        <div class="r-top">직원 224만 vs 사장 192만!</div>
        <img src="data:image/jpeg;base64,{art_b64}" />
        <div class="r-bot">12월 근무표·무인화 24일 본전 공식</div>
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
                intro_lib.sfx_fast_pen_flurry(dur_p, seed=1020 + idx_sc * 37 + int(off_t * 10)),
                gain=0.42,
            )

    intro_lib.mix_into(master_st, t0_b1, intro_lib.sfx_mid_brand_flash(d_bump1), gain=0.92)
    intro_lib.mix_into(master_st, t0_mid, intro_lib.sfx_mid_brand_flash(d_mid), gain=0.96)
    intro_lib.mix_into(master_st, t0_b3, intro_lib.sfx_mid_brand_flash(d_bump3), gain=0.92)
    intro_lib.mix_into(master_st, t0_fin - 0.04, intro_lib.sfx_finale_boozathink_chime(d_fin), gain=0.96)

    master_wav = OUT_DIR / "_long07_master_mix.wav"
    intro_lib.write_stereo_wav(master_wav, master_st)

    print("[3/5] Streaming 4 Live-Sketch 16:9 Scenes + Stingers + Finale to H.264 MP4...")
    mp4_out = OUT_DIR / "BOOZATHINK_Long07_Wage_Cliff_16x9_1080p.mp4"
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
        (n_b1, "부자생각  ·  10,700원 → 진짜 시급 14,271원 해부"),
        (n_mid, "부자생각  ·  일주일 30분 차이 = 월 25만 원 절벽"),
        (n_b3, "부자생각  ·  사장님 월급 382만 원 탈출 공식"),
    ]
    for idx, sc in enumerate(SCENES):
        p_out = None
        p_rat = 0.5
        if idx == 0:
            p_out = OUT_DIR / "Preview_Long07_Scene1.png"
            p_rat = 0.88
        elif idx == 1:
            p_out = OUT_DIR / "Preview_Long07_Scene2.png"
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
        OUT_DIR / "BOOZATHINK_Long07_Wage_Cliff_Thumbnail_1280x720.jpg",
    )

    shutil.copy2(thumb_jpg, ART_DIR / thumb_jpg.name)
    for pv in ("Preview_Long07_Scene1.png", "Preview_Long07_Scene2.png"):
        pvp = OUT_DIR / pv
        if pvp.exists():
            shutil.copy2(pvp, ART_DIR / pv)

    for w_p in tmp_wavs:
        w_p.unlink(missing_ok=True)
    master_wav.unlink(missing_ok=True)

    print(
        f"[LONG07 DONE] {mp4_out} ({mp4_out.stat().st_size:,} bytes, {total_dur:.2f}s) | "
        f"Thumb ({thumb_jpg.stat().st_size:,} bytes)"
    )


if __name__ == "__main__":
    main()
