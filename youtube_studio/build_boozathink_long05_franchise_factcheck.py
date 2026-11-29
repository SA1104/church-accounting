# -*- coding: utf-8 -*-
"""
BOOZA THINK (부자생각) — Expert Red-Pen Fact-Check 16:9 Main Episode Builder (`Long05`: 프랜차이즈 예상수익표 빨간펜 팩트체크)
=================================================================================================================================
- Unified Topic (`2026-11-29`, paired with 9:16 `EP08` Shorts):
  〈“사장님, 2년이면 원금 다 뽑습니다!” — 프랜차이즈 상담표의 숨은 함정 3가지를 빨간펜으로 고쳐보니 회수기간이 27개월 → 50개월(매출 -10% 시 123개월!)로 바뀐 이유〉
- Distinct Non-Storytelling Format: Authoritative "Red-Pen Contract & Disclosure Statement Audit (계약서·정보공개서 빨간펜 팩트체크)"
- 100% `franchise-startup-payback.js` + `calc-engine.js` verified figures:
  * 18평 치킨·외식 가맹점 본사 안내표 9,430만 원 + 누락된 점포 보증금(3,000만)·권리금(2,000만)·예비비(500만) = 총 창업비 1억 4,930만 원 (소멸성 매몰비용 1억 1,430만 원)
  * 월 매출 4,500만 원 기준 식자재 42%(1,890만)·배달 15%(675만)·알바(600만)·월세관리비(330만)·로열티/공과금/세금/대출이자 차감 후 통장 잔액 = 월 550만 원
  * 본사 단순 계산: 14,930만 ÷ 550만 = 27.1개월 (사장님 주 6일 하루 12시간 노동 가치를 ‘0원’으로 둔 착시!)
  * 사장님 대체 인건비(월 250만 원) 차감 시 진짜 투자수익 = 월 300만 원 → 회수기간 49.8개월(4년 2개월)! (보증금 제외 매몰비용 기준도 38.1개월로 3년 계약기간 초과)
  * 매출 -10%(월 4,050만 원) 하락 시 고정비 레버리지로 월 투자수익 121만 원 급락 → 회수기간 123.4개월(10년 3개월)!
  * 도장 찍기 전 정보공개서 4대 방어선(지역 하위 매출 대입 · 차액가맹금/필수물품 · 영업지역 반경/해지건수 · 가맹금 예치제도) + 부자생각 36개월 골든룰 검산!
- ZERO promotional spam words ('무료', '이벤트', '할인', '특가') anywhere!
"""
from __future__ import annotations

import asyncio
import base64
import io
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

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ASSETS_DIR = STUDIO_DIR / "assets"
OUT_DIR = STUDIO_DIR / "output" / "long05_franchise_factcheck"
RAW_WAV_DIR = OUT_DIR / "_raw_wavs"
FFMPEG_EXE = imageio_ffmpeg.get_ffmpeg_exe()
SR = intro_lib.SR
FPS = intro_lib.FPS

LONG05_NAV_LABELS = [
    ("01", "총창업비의 착시"),
    ("02", "사장 시급 0원 함정"),
    ("03", "-10% 절벽·방어선"),
    ("04", "36개월 골든룰"),
]

SCENES = [
    {
        "id": "long05_s01_brochure",
        "asset": ASSETS_DIR / "long05_s01_brochure_vs_total_cost.jpg",
        "kicker": "FACT CHECK 01 · 가맹 상담 브로셔의 첫 번째 빈칸 — “9천만 원대에 차려서 2년이면 다 뽑습니다!”",
        "headline": "본사 안내표엔 9,430만 원? 통장에서 실제 빠져나가는 돈은 1억 4,930만 원입니다",
        "card_a": "본사 홍보 브로셔 (본사 납부금만 합산)",
        "card_b": "빨간펜 검증 ① 점포 보증금·권리금 합산 총액",
        "cap_first": "창업 상담 브로셔에는 가맹비·인테리어·주방설비처럼 본사에 내는 9,430만 원만 적혀 있는 경우가 많습니다.",
        "cap_second": "하지만 상가 보증금 3,000만 원과 권리금·예비비 2,500만 원을 더하면 실제 투자금은 1억 4,930만 원에 달합니다!",
        "voice": (
            "프랜차이즈 창업 상담 테이블에 앉으면 가장 많이 듣는 말이 있습니다. "
            "사장님, 구천만 원대에 오픈하셔서 월 오백오십만 원씩 남기면 이 년 안에 원금 다 뽑습니다, 라는 달콤한 브리핑인데요. "
            "오늘 부자생각에서는 이 예상 수익표를 화면에 그대로 띄워놓고, 빨간펜으로 숨은 숫자 세 가지를 직접 고쳐 써보겠습니다. "
            "첫 번째 빨간펜 포인트는 총 창업비의 빈칸입니다. 열여덟 평 외식 가맹점 안내서에는 가맹비와 교육비, 인테리어와 주방설비를 합쳐 구천사백삼십만 원만 적혀 있지만, "
            "실제 사장님 통장에서는 상가 보증금 삼천만 원과 바닥 권리금, 오픈 예비비 이천오백만 원이 추가로 빠져나가 총 일억 사천구백삼십만 원이 투입됩니다. "
            "나중에 돌려받는 보증금을 빼더라도 장사로 벌어서 메워야 할 소멸성 매몰비용만 일억 천사백삼십만 원입니다."
        ),
    },
    {
        "id": "long05_s02_labor",
        "asset": ASSETS_DIR / "long05_s02_owner_labor_trap.jpg",
        "kicker": "FACT CHECK 02 · ‘27개월 회수’ 계산식에 숨겨진 치명적 착시 — 사장님 시급이 0원?!",
        "headline": "하루 12시간 일한 사장님 몸값 250만 원을 빼면, 27개월이 아니라 50개월 걸립니다!",
        "card_a": "월 매출 4,500만 원 가맹점 원 단위 지출 해부",
        "card_b": "빨간펜 검증 ② 27.1개월 → 진짜 회수 49.8개월!",
        "cap_first": "월 매출 4,500만 원에서 본사 물류 42%, 배달비 15%, 알바비·월세·로열티·세금을 빼면 통장에 550만 원이 남습니다.",
        "cap_second": "여기서 주 6일 일한 사장님 대체 인건비 250만 원을 빼면 진짜 투자수익은 월 300만 원, 회수에 4년 2개월이 걸립니다!",
        "voice": (
            "두 번째 빨간펜 포인트는 이십칠 개월 회수라는 숫자입니다. "
            "월 매출 사천오백만 원이 나오는 매장에서 본사 필수물품 식자재 사십이 퍼센트 천팔백구십만 원, 배달 수수료와 배달비 육백칠십오만 원, 알바 인건비 육백만 원, 월세와 로열티, 부가세 적립과 대출이자까지 다 빼면 통장에 오백오십만 원이 찍힙니다. "
            "본사는 일억 사천구백삼십만 원을 오백오십만 원으로 나눠 이십칠점일 개월이면 본전을 뽑는다고 말하지만, 여기엔 결정적인 함정이 있습니다. "
            "사장님이 주 육 일, 하루 열두 시간씩 매장을 지킨 노동의 대가를 영 원으로 계산한 것입니다. "
            "다른 매장에서 매니저로 일해도 받았을 최소 대체 인건비 이백오십만 원을 빼고 나면 순수하게 내 투자금이 벌어준 돈은 월 삼백만 원뿐이고, 실제 회수기간은 사십구점팔 개월, 사 년 이 개월로 늘어납니다. "
            "삼 년 가맹계약이 끝나고 인테리어 리뉴얼 요구가 들어올 때까지도 원금을 다 못 건진다는 뜻입니다."
        ),
    },
    {
        "id": "long05_s03_drop",
        "asset": ASSETS_DIR / "long05_s03_sales_drop_asymmetry.jpg",
        "kicker": "FACT CHECK 03 · 매출이 딱 10%만 꺾여도 회수기간 10년 폭발! & 공정위 정보공개서 4대 방어선",
        "headline": "매출 -10% 하락 시 회수기간 123.4개월! 도장 찍기 전 정보공개서 4가지를 꼭 확인하세요",
        "card_a": "매출 -10% 흔들릴 때 벌어지는 비대칭 절벽",
        "card_b": "공정거래위원회 정보공개서 필수 방어선 4가지",
        "cap_first": "고정비 비중이 높은 가맹점은 매출이 딱 10%만 줄어도 월 투자수익이 121만 원으로 꺾여 회수에 10년 넘게 걸립니다.",
        "cap_second": "공정위 정보공개서에서 지역 하위 구간 매출, 차액가맹금 물류 마진, 해지 건수, 예치제도를 반드시 점검하세요!",
        "voice": (
            "세 번째 빨간펜 포인트는 매출 십 퍼센트 하락의 비대칭 절벽입니다. "
            "근처에 경쟁 매장이 하나 생겨 월 매출이 사천오백만 원에서 사천오십만 원으로 딱 십 퍼센트만 줄면 어떻게 될까요. "
            "월세와 알바비, 로열티 같은 고정비는 그대로 나가기 때문에 월 투자수익이 삼백만 원에서 백이십일만 원으로 급감하고, 회수기간은 백이십삼점사 개월, 십 년 삼 개월로 늘어납니다. "
            "그래서 계약서 도장을 찍기 전 공정거래위원회 가맹사업거래 사이트에서 정보공개서 네 가지를 반드시 열람하셔야 합니다. "
            "첫째, 최상위 매장 매출이 아니라 내 지역 하위 구간 매출로 계산해 볼 것. "
            "둘째, 가맹비 면제 조건에 현혹되지 말고 본사 물류 마진인 차액가맹금과 필수물품 원가율을 확인할 것. "
            "셋째, 영업지역 보호 반경과 최근 삼 년간 중도 해지 건수를 확인할 것. "
            "넷째, 가맹금은 본사 계좌 직입금이 아니라 법정 예치기관에 예치하는지 확인하는 것입니다."
        ),
    },
    {
        "id": "long05_s04_check",
        "asset": ASSETS_DIR / "long05_s04_startup_master_check.jpg",
        "kicker": "FACT CHECK 04 · 계약서 도장 찍기 직전, 내 돈 1억 5천만 원 지키는 ‘36개월 골든룰’ 3초 검산!",
        "headline": "하위 매출·비수기·내 몸값을 넣고도 36개월 안에 회수되는지 부자생각에서 비교하세요",
        "card_a": "도장 보류 계약 vs 검증 통과 계약 기준선",
        "card_b": "부자생각 창업 풀코스 · 원금회수 시뮬레이터",
        "cap_first": "사장님 대체 인건비와 겨울 비수기를 반영하고도 36개월 이내에 매몰비용이 회수되어야 안전한 가맹 계약입니다.",
        "cap_second": "검색창에 ‘부자생각(boozathink.com)’을 쳐서 프랜차이즈 A안과 개인 독립창업 B안을 3초 만에 나란히 비교해 보세요!",
        "voice": (
            "기억하세요. 안전한 프랜차이즈 계약의 황금 기준선은 사장님 본인의 인건비와 계절 비수기를 모두 반영하고도 삼십육 개월, 즉 삼 년 안에 투자 원금이 회수되는 구조인지입니다. "
            "계약서에 도장을 찍고 나면 그때부터는 되돌릴 수 없습니다. "
            "지금 고민 중인 브랜드가 있다면 검색창에 부자생각을 검색하셔서 창업 풀코스 시뮬레이터에 보증금과 인테리어, 정보공개서 하위 구간 매출을 그대로 넣어보세요. "
            "열두 달 계절별 현금흐름과 세금, 대출 원리금은 물론 프랜차이즈 에이안과 개인 독립매장 비안 중 어디가 내 통장에 진짜 더 남는지 삼 초 만에 선명하게 비교해 보실 수 있습니다."
        ),
    },
]


async def _edge_tts_ko(text: str, out_mp3: Path) -> None:
    comm = edge_tts.Communicate(text=text, voice="ko-KR-InJoonNeural", rate="+6%")
    await comm.save(str(out_mp3))


def _master_warm_consistent_voice(in_wav: Path, out_wav: Path) -> None:
    """
    Eliminates voice thinning & pitch-brightness drift across scenes and within long paragraphs:
    1) Trims silence + gentle natural pace (atempo=1.02, NO +2dB @ 3200Hz harshness boost, NO single-pass dynamic loudnorm pumping).
    2) Applies adaptive chest-voice spectral tilt (110-260Hz warm body + >2.6kHz de-thinning) so every 3s segment
       maintains a rich, uniform baritone spectral balance (centroid ~2150Hz, bass_ratio ~0.38) and steady linear RMS.
    """
    trimmed_wav = out_wav.with_suffix(".trim.wav")
    af = (
        "silenceremove=start_periods=1:start_silence=0.04:start_threshold=-42dB,"
        "areverse,silenceremove=start_periods=1:start_silence=0.07:start_threshold=-42dB,areverse,"
        "atempo=1.02,apad=pad_dur=0.26"
    )
    subprocess.run(
        [FFMPEG_EXE, "-y", "-i", str(in_wav), "-af", af, "-ar", str(SR), "-ac", "1", "-c:a", "pcm_s16le", str(trimmed_wav)],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    with wave.open(str(trimmed_wav), "rb") as wf:
        pcm = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    trimmed_wav.unlink(missing_ok=True)

    # Windowed overlap-add spectral tilt & steady RMS leveling (4s Hann windows, 2s hop)
    win_n = int(4.0 * SR)
    hop_n = int(2.0 * SR)
    if len(pcm) < win_n:
        win_n = len(pcm)
        hop_n = max(1, win_n // 2)

    out_mono = np.zeros_like(pcm)
    wsum = np.zeros_like(pcm)
    hann = np.hanning(win_n).astype(np.float32)
    freqs = np.fft.rfftfreq(win_n, d=1.0 / SR)

    pos = 0
    while pos < len(pcm):
        end = min(len(pcm), pos + win_n)
        seg = np.zeros(win_n, dtype=np.float32)
        seg[: end - pos] = pcm[pos:end]
        spec = np.fft.rfft(seg * hann)
        mag = np.abs(spec)

        band_tot = float(np.sum(mag[(freqs >= 85.0) & (freqs <= 4200.0)])) + 1e-9
        bass_r = float(np.sum(mag[(freqs >= 85.0) & (freqs <= 300.0)])) / band_tot
        cent = float(np.sum(freqs * mag) / (np.sum(mag) + 1e-9))

        # Adaptive warm baritone EQ curve: boost chest (100-260Hz) & tame thin upper-mids (2400-6500Hz) when thin
        need_bass_db = float(np.clip((0.38 - bass_r) * 34.0, 0.5, 6.5))
        tame_hi_db = float(np.clip((cent - 2080.0) / 155.0, 0.0, 5.2))

        chest_bell = need_bass_db * np.exp(-0.5 * ((freqs - 165.0) / 85.0) ** 2)
        warm_lowmid = (need_bass_db * 0.45) * np.exp(-0.5 * ((freqs - 340.0) / 130.0) ** 2)
        hi_shelf = -tame_hi_db / (1.0 + np.exp(-(freqs - 2450.0) / 420.0))
        sub_cut = -12.0 * np.exp(-0.5 * (freqs / 52.0) ** 2)
        eq_gain = (10.0 ** ((chest_bell + warm_lowmid + hi_shelf + sub_cut) / 20.0)).astype(np.float32)

        filt = np.fft.irfft(spec * eq_gain, n=win_n).astype(np.float32)
        out_mono[pos:end] += filt[: end - pos] * hann[: end - pos]
        wsum[pos:end] += (hann[: end - pos] ** 2)
        if end == len(pcm):
            break
        pos += hop_n

    out_mono = out_mono / np.maximum(wsum, 1e-4)

    # Smooth macro-envelope leveler (prevents volume drop across sentences without pumping)
    active = np.abs(out_mono) > 0.015
    target_rms = 0.175
    cur_rms = float(np.sqrt(np.mean(out_mono[active] ** 2) + 1e-9)) if np.any(active) else 0.15
    out_mono *= target_rms / max(0.04, cur_rms)

    # Gentle broadcast soft-knee limiter at -1.2 dBFS (0.87)
    lim = 0.87
    over = np.abs(out_mono) > lim
    out_mono[over] = np.sign(out_mono[over]) * (lim + (1.0 - lim) * np.tanh((np.abs(out_mono[over]) - lim) / 0.13))

    stereo = np.column_stack([out_mono, out_mono])
    intro_lib.write_stereo_wav(out_wav, stereo)


def make_scene_master_wav(scene_id: str, text: str) -> Path:
    RAW_WAV_DIR.mkdir(parents=True, exist_ok=True)
    raw_wav = RAW_WAV_DIR / f"{scene_id}_charon_baritone.wav"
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
                "Read the following Korean transcript aloud verbatim in a calm, deep, resonant, warm low-baritone Korean "
                "male documentary anchor voice. Maintain a grounded chest-voice register and consistent low pitch from the "
                "first syllable to the last syllable without raising pitch or thinning out:\n"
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
                        if r.status_code == 429 and attempt < 5:
                            wait_s = 25 * attempt
                            print(f"  [Charon RPM Wait] {scene_id} waiting {wait_s}s for next minute window...")
                            time.sleep(wait_s)
                            continue
                        r.raise_for_status()
                        b64_pcm = r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]
                    with wave.open(str(raw_wav), "wb") as wf:
                        wf.setnchannels(1)
                        wf.setsampwidth(2)
                        wf.setframerate(24000)
                        wf.writeframes(base64.b64decode(b64_pcm))
                    used_charon = True
                    time.sleep(4.0)
                    break
                except Exception as exc:
                    print(f"  [TTS Notice] {scene_id} attempt {attempt}: {exc}")
                    if attempt == 3:
                        break
                    time.sleep(8.0)

    if used_charon:
        _master_warm_consistent_voice(raw_wav, out_wav)
    else:
        tmp_mp3 = OUT_DIR / f"_{scene_id}_fb.mp3"
        asyncio.run(_edge_tts_ko(text, tmp_mp3))
        _master_warm_consistent_voice(tmp_mp3, out_wav)
        tmp_mp3.unlink(missing_ok=True)
    return out_wav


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
        full_bw = 740
        cur_bw = max(28, int(full_bw * hp))
        by0 = cy + target_lh // 2 - 18
        dr.rounded_rectangle([cx - full_bw // 2, by0, cx - full_bw // 2 + cur_bw, by0 + 74], radius=37, fill=(16, 185, 129, 255), outline=(255, 255, 255, 255), width=4)
        if hp > 0.52:
            f_b = intro_lib._font(31, True)
            dr.text((cx - dr.textlength(subtitle_txt, font=f_b) / 2, by0 + 18), subtitle_txt, font=f_b, fill=(255, 255, 255, 255))
    return canvas.convert("RGB")


def build_clean_16x9_binder_static(
    step_idx: int,
    scene_kicker: str,
    scene_headline: str,
    left_card_title: str,
    right_card_title: str,
    brush_indigo_cobalt: Image.Image,
) -> Image.Image:
    intro_lib.STEP_NAV_LABELS = LONG05_NAV_LABELS
    img = intro_lib.build_16x9_architect_binder_static(
        step_idx=step_idx,
        scene_kicker=scene_kicker,
        scene_headline="",
        left_card_title=left_card_title,
        right_card_title=right_card_title,
        brush_indigo_cobalt=brush_indigo_cobalt,
    ).convert("RGBA")
    dr = ImageDraw.Draw(img, "RGBA")
    for sz in range(38, 24, -1):
        fh = intro_lib._font(sz, True)
        if dr.textlength(scene_headline, font=fh) <= 1365:
            dr.text((468, 120 + (38 - sz) // 2), scene_headline, font=fh, fill=(15, 23, 42, 255))
            break

    dr.rounded_rectangle([54, 862, 364, 1018], radius=24, fill=(240, 253, 244, 255), outline=(16, 185, 129, 255), width=3)
    f_f1 = intro_lib._font(19, True)
    t_f1 = "가맹 vs 개인창업 12개월 검증"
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
            st_lbl = "BOOZA THINK 팩트체크"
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
        bw_bar = int(680 * sp)
        bx0 = cx - 340
        by0 = ly0 + target_lh + 28
        dr.rounded_rectangle([bx0, by0, bx0 + bw_bar, by0 + 82], radius=41, fill=(37, 99, 235, 255), outline=(147, 197, 253, 255), width=4)
        if sp > 0.55:
            t1 = "부자생각  ·  boozathink.com"
            f1 = intro_lib._font(38, True)
            dr.text((cx - dr.textlength(t1, font=f1) / 2, by0 + 17), t1, font=f1, fill=(255, 255, 255, 255))

        if p > 0.46:
            sp2 = min(1.0, (p - 0.46) / 0.25)
            t2 = "프랜차이즈 A안 vs 개인창업 B안 · 12개월 계절 손익 & 원금회수 판독"
            f2 = intro_lib._font(27, True)
            dr.text((cx - dr.textlength(t2, font=f2) / 2, by0 + 106), t2, font=f2, fill=(5, 150, 105, int(255 * sp2)))

    return canvas.convert("RGB")


def render_hook_thumbnail_1280x720(brush_white_mint: Image.Image, out_jpg: Path) -> Path:
    """High-CTR Red-Pen Franchise Fact-Check Thumbnail (1280x720, ZERO spam words)."""
    buf_logo = io.BytesIO()
    brush_white_mint.save(buf_logo, format="PNG")
    logo_b64 = base64.b64encode(buf_logo.getvalue()).decode("ascii")

    s1_img = Image.open(ASSETS_DIR / "ep08_s1_payback_illusion.jpg").convert("RGB").crop((90, 235, 934, 760))
    buf_art = io.BytesIO()
    s1_img.save(buf_art, format="JPEG", quality=95)
    art_b64 = base64.b64encode(buf_art.getvalue()).decode("ascii")

    html = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="UTF-8"><style>
    @import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css');
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      width: 1280px; height: 720px; overflow: hidden; position: relative;
      background: linear-gradient(114deg, #0f172a 0%, #172554 55.5%, #eaf2fc 55.7%, #eaf2fc 100%);
      font-family: 'Pretendard', 'Malgun Gothic', sans-serif;
      padding: 38px 44px; display: flex; align-items: center; justify-content: space-between;
    }}
    .left {{ width: 685px; display: flex; flex-direction: column; align-items: flex-start; gap: 17px; z-index: 2; }}
    .brand-row {{ display: flex; align-items: center; gap: 16px; }}
    .brand-row img {{ height: 70px; width: auto; filter: drop-shadow(0 6px 14px rgba(0,0,0,0.4)); }}
    .b-pill {{
      background: #e11d48; color: #ffffff; font-size: 23px; font-weight: 900;
      padding: 8px 20px; border-radius: 999px; border: 2.5px solid #fda4af;
      box-shadow: 0 8px 20px rgba(225, 29, 72, 0.35);
    }}
    .main-h {{
      font-size: 52px; font-weight: 900; color: #ffffff; line-height: 1.18; letter-spacing: -0.03em;
      text-shadow: 0 6px 20px rgba(0, 0, 0, 0.45); word-break: keep-all;
    }}
    .main-h .q {{ color: #93c5fd; font-size: 42px; display: block; margin-bottom: 6px; }}
    .main-h .shock {{ color: #fde047; display: block; margin-top: 4px; }}
    .sim-strip {{
      background: rgba(255, 255, 255, 0.96); color: #1e3a8a; border-radius: 18px;
      padding: 13px 22px; font-size: 22px; font-weight: 900; box-shadow: 0 10px 24px rgba(15, 23, 42, 0.28);
    }}
    .cta {{
      background: #2563eb; color: #ffffff; border: 3px solid #6ee7b7; border-radius: 999px;
      padding: 12px 28px; font-size: 24px; font-weight: 900;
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
    .right-pad img {{ width: 440px; height: 420px; object-fit: contain; }}
    .r-bot {{
      background: #ecfdf5; color: #047857; border: 2.5px solid #6ee7b7;
      border-radius: 16px; padding: 10px 18px; font-size: 21px; font-weight: 900;
    }}
    </style></head><body>
      <div class="left">
        <div class="brand-row">
          <img src="data:image/png;base64,{logo_b64}" />
          <span class="b-pill">프랜차이즈 수익표 빨간펜 검증</span>
        </div>
        <div class="main-h">
          <span class="q">“2년이면 원금 다 뽑습니다!”</span>
          사장님 몸값 넣었더니
          <span class="shock">27개월 → 50개월의 충격</span>
        </div>
        <div class="sim-strip">매몰비용 1.14억 · 매출 -10% 시 10년 · 정보공개서 해부</div>
        <div class="cta">도장 찍기 전 3초 검증 ▶ boozathink.com</div>
      </div>
      <div class="right-pad">
        <div class="r-top">본사 27개월 vs 현실 50개월!</div>
        <img src="data:image/jpeg;base64,{art_b64}" />
        <div class="r-bot">가맹 계약 전 필수 36개월 골든룰</div>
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
    print("[1/5] Synthesizing 4 Red-Pen Fact-Check Scene Voiceovers (-14.5 LUFS)...")
    vo_arrays: list[np.ndarray] = []
    vo_durs: list[float] = []
    tmp_wavs: list[Path] = []
    for sc in SCENES:
        w_path = make_scene_master_wav(sc["id"], sc["voice"])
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
                intro_lib.sfx_fast_pen_flurry(dur_p, seed=940 + idx_sc * 37 + int(off_t * 10)),
                gain=0.42,
            )

    intro_lib.mix_into(master_st, t0_b1, intro_lib.sfx_mid_brand_flash(d_bump1), gain=0.92)
    intro_lib.mix_into(master_st, t0_mid, intro_lib.sfx_mid_brand_flash(d_mid), gain=0.96)
    intro_lib.mix_into(master_st, t0_b3, intro_lib.sfx_mid_brand_flash(d_bump3), gain=0.92)
    intro_lib.mix_into(master_st, t0_fin - 0.04, intro_lib.sfx_finale_boozathink_chime(d_fin), gain=0.96)

    master_wav = OUT_DIR / "_long05_master_mix.wav"
    intro_lib.write_stereo_wav(master_wav, master_st)

    print("[3/5] Streaming 4 Live-Sketch 16:9 Fact-Check Scenes + 3 Inter-Scene BOOZA THINK Stingers + Finale to H.264 MP4...")
    mp4_out = OUT_DIR / "BOOZATHINK_Long05_Franchise_FactCheck_16x9_1080p.mp4"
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
        (n_b1, "부자생각  ·  빨간펜 검증 ② 사장 시급 0원 함정"),
        (n_mid, "부자생각  ·  정보공개서 4대 방어선 해부"),
        (n_b3, "부자생각  ·  도장 찍기 전 36개월 골든룰"),
    ]
    for idx, sc in enumerate(SCENES):
        p_out = None
        p_rat = 0.5
        if idx == 0:
            p_out = OUT_DIR / "Preview_Long05_Scene1.png"
            p_rat = 0.49
        elif idx == 2:
            p_out = OUT_DIR / "Preview_Long05_Scene3.png"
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
        OUT_DIR / "BOOZATHINK_Long05_Franchise_Thumbnail_1280x720.jpg",
    )

    for w_p in tmp_wavs:
        w_p.unlink(missing_ok=True)
    master_wav.unlink(missing_ok=True)

    print(
        f"[LONG05 DONE] {mp4_out} ({mp4_out.stat().st_size:,} bytes, {total_dur:.2f}s) | "
        f"Thumb ({thumb_jpg.stat().st_size:,} bytes)"
    )


if __name__ == "__main__":
    main()
