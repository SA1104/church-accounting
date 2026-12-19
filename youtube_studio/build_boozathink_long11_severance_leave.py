# -*- coding: utf-8 -*-
"""
BOOZA THINK (부자생각) — Newly Launched 10th Simulator (#1 Voted 118 Votes: Severance & 5-Under Annual Leave) 16:9 Main Episode Builder (`Long11`)
==================================================================================================================================================
- Unified Topic (`2026-12-19`, paired with 9:16 `EP14` Shorts):
  〈“사장님, 저 1년 채우고 그만두는데 퇴직금이랑 연차수당 240만 원 정산해 주세요!” — 5인 미만 매장이 90% 당하는 ‘알바 퇴직금 통상임금 역전 함정’과 ‘연차수당 0원’의 법적 진실〉
- 100% synced with `https://boozathink.com/calculators/severance-annual-leave` & `part-time-severance-annual-leave-5under.js`:
  * 장면 1 (5인 미만 ‘퇴직금 100% 의무’ vs ‘연차수당 0원 법적 면제’):
    사장님과 가족 제외 상시 근로자 5인 미만 매장은 주 15시간 이상·1년 이상 근무한 알바·직원의 법정 퇴직금은 100% 지급 의무(퇴사 후 14일 이내)!
    반면 근로기준법 제11조·제60조에 따라 미사용 연차유급휴가수당과 야간·연장 50% 가산수당은 법적 지급 의무 0원 면제(단, 계약서에 유급연차 특약 기재 시 주의; 5인 이상 매장은 대법원 2021다227100 판례상 딱 365일 퇴사 시 최대 11일, 366일 이상 근무 시 최대 26일)!
  * 장면 2 (90%가 노동청 진정 맞는 ‘통상임금 하한 역전’ 함정):
    2027 시급 10,700원·주 20시간 1년(365일) 근무 알바의 월 세전 급여는 1,115,796원.
    단순 3개월 급여 ÷ 91일(1일 평균임금 36,784원) × 30일 = 1,103,535원만 보냈다가는 임금체불 진정!
    근로기준법 제2조 제2항에 따라 1일 통상임금(4시간 × 10,700원 = 42,800원)이 평균임금보다 높으므로 반드시 42,800원 × 30일 = 1,284,000원을 지급해야 함(주휴+4대보험+퇴직적립까지 합친 알바 진짜 시간당 원가는 15,502원)!
  * 장면 3 (일주일 30분 차이 ‘연 396만 원 절벽’ & ‘월급 내 퇴직금 분할 지급 무효’):
    주 14.5시간 알바 1년 총부담 816만 원 vs 주 15.0시간 알바 1년 총부담(퇴직금 포함) 1,212만 원 → 일주일 단 30분 차이로 1인당 연 396만 원 격차!
    재직 중 “월급에 퇴직금 10만 원 포함” 합의서는 판례상 무효(퇴사 시 이중 지급 위험) → 사장님 본인 명의 파킹통장에 매달 1인당 10만 7천 원(2명 21만 4천 원) 자동이체가 유일한 정답!
  * 장면 4 (새해 근로계약서 갱신 전 필수 3단계 & 투표 1위 신규 계산기·30초 통합진단 오픈):
    `boozathink.com/calculators/severance-annual-leave` 및 `boozathink.com/checkup` 5초 확인 안내!
- Audio: 100% locked to `match_eq_voice_master.py` (`1.06x` lively opening host reference curve, 28-band Match-EQ).
- Strictly ZERO promotional spam keywords!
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
OUT_DIR = STUDIO_DIR / "output" / "long11_severance_leave"
RAW_WAV_DIR = OUT_DIR / "_raw_wavs"
ART_DIR = Path(r"C:\Users\new-s\.gemini\antigravity\brain\b2b2a393-7c08-4108-b056-d470e6bacf61")
FFMPEG_EXE = imageio_ffmpeg.get_ffmpeg_exe()
SR = intro_lib.SR
FPS = intro_lib.FPS

LONG11_NAV_LABELS = [
    ("01", "5인미만 퇴직vs연차"),
    ("02", "통상임금 역전함정"),
    ("03", "30분절벽·적립공식"),
    ("04", "신규계산기 5초판독"),
]

SCENES = [
    {
        "id": "long11_s01_5under",
        "asset": ASSETS_DIR / "long11_s01_5under_sev_vs_leave.jpg",
        "kicker": "현장 노무 해부 01 · “사장님, 저 1년 채우고 그만두는데 퇴직금이랑 연차수당 합쳐 240만 원 주세요!”",
        "headline": "상시 5인 미만 매장은 ‘퇴직금 100% 지급 의무’지만 ‘미사용 연차수당은 0원 법적 면제’입니다",
        "card_a": "5인 미만 매장도 100% 지급 의무인 항목",
        "card_b": "5인 미만 매장에서 법적 0원 면제인 항목",
        "cap_first": "상시 근로자 5인 미만 사업장이라도 주 15시간 이상·1년 이상 일한 알바 퇴직금은 100% 지급 의무입니다.",
        "cap_second": "반면 연차유급휴가와 미사용 연차수당은 5인 미만 사업장에 적용되지 않아 법적 지급 의무가 0원입니다!",
        "voice": (
            "사장님, 저 이번 달로 딱 일 년 채우고 그만두는데 퇴직금이랑 안 쓴 연차수당 합쳐서 이백사십만 원 입금해 주세요! "
            "자영업자 커뮤니티에 매주 올라오는 실제 상황입니다. "
            "상시 근로자 오 인 미만 가게 사장님들 절반은 오 인 미만이라 퇴직금도 없는 줄 알았다며 버티다 노동청 진정을 맞으시고, "
            "나머지 절반은 신고당할까 봐 겁이 나서 법적으로 줄 의무조차 없는 연차수당까지 덜컥 얹어서 보내십니다! "
            "오늘 부자생각에서 이 경계선을 단번에 정리해 드리겠습니다. "
            "사장님 본인과 가족을 빼고 상시 근로자가 오 인 미만인 매장이라도, 일주일 소정근로시간이 열다섯 시간 이상이고 일 년 이상 일했다면 아르바이트생이라도 퇴사 후 열나흘 이내에 법정 퇴직금을 백 퍼센트 지급하셔야 합니다. "
            "반면 미사용 연차유급휴가수당과 밤 열 시 이후 야간 오십 퍼센트 가산수당은 근로기준법 제십일 조에 따라 오 인 미만 매장에는 적용되지 않습니다! "
            "단, 인터넷에서 받은 계약서 양식에 유급연차를 준다는 문구를 그대로 남겨두면 약정 지급 의무가 생길 수 있으니 계약서 문구만 정확히 정비하시면 됩니다. "
            "참고로 오 인 이상 매장에서 딱 일 년 삼백육십오 일만 채우고 퇴사할 때는 대법원 판례상 스물여섯 일이 아니라 최대 열한 일분만 정산하면 됩니다!"
        ),
    },
    {
        "id": "long11_s02_ordinary",
        "asset": ASSETS_DIR / "long11_s02_ordinary_wage_trap.jpg",
        "kicker": "현장 노무 해부 02 · 한 달 월급이 111만 원이니까 퇴직금도 111만 원 보냈는데 왜 임금체불 진정이 왔을까?",
        "headline": "시급제 알바는 91일 평균임금보다 ‘1일 통상임금’이 더 높습니다! 18만 원 덜 줬다간 노동청 출석합니다",
        "card_a": "흔한 실수 · 3개월 급여 ÷ 91일 평균임금(체불!)",
        "card_b": "법정 정답 · 근로기준법 제2조 제2항 통상임금!",
        "cap_first": "3개월 급여를 91일로 나눈 평균임금으로 계산하면 무급 휴무일이 섞여 110만 3천 원밖에 나오지 않습니다.",
        "cap_second": "근로기준법 제2조 제2항에 따라 더 높은 1일 통상임금(42,800원 × 30일 = 128만 4천 원)을 지급해야 적법합니다!",
        "voice": (
            "그런데 퇴직금을 당연히 챙겨주려고 마음먹은 선량한 사장님들조차 구십 퍼센트가 걸려 넘어지는 무서운 함정이 하나 더 있습니다! "
            "이천이십칠 년 최저시급 만 칠백 원으로 일주일에 스무 시간씩 일 년을 일한 알바생의 한 달 급여는 주휴수당을 포함해 약 백십일만 오천팔백 원입니다. "
            "그래서 대부분 한 달 월급만큼 주면 되겠지, 혹은 퇴직 전 석 달 급여를 구십일 일로 나눈 평균임금 방식대로 백십만 삼천오백 원을 송금하고 끝내십니다. "
            "그러면 며칠 뒤 고용노동청에서 임금체불 진정 출석 문자가 날아옵니다! 왜 그럴까요? "
            "바로 근로기준법 제이 조 제이 항, 산출된 평균임금이 통상임금보다 적으면 통상임금을 평균임금으로 한다는 강행 규정 때문입니다! "
            "석 달 급여를 구십일 일로 나누면 무급 휴무일까지 분모에 들어가 일당이 삼만 육천칠백팔십사 원으로 깎이지만, 하루 네 시간 소정근로에 시급 만 칠백 원을 곱한 일 일 통상임금은 사만 이천팔백 원으로 훨씬 높습니다. "
            "결국 사만 이천팔백 원에 삼십 일을 곱한 백이십팔만 사천 원을 줘야 적법하며, 퇴직금과 사대 보험까지 모두 합친 이 알바생의 진짜 시간당 원가는 만 칠백 원이 아니라 무려 만 오천오백이 원에 달합니다!"
        ),
    },
    {
        "id": "long11_s03_cliff",
        "asset": ASSETS_DIR / "long11_s03_30min_cliff_and_split_invalid.jpg",
        "kicker": "현장 노무 해부 03 · 일주일 30분 차이가 부르는 ‘연 396만 원 절벽’ & 월급 내 퇴직금 분할 지급의 위험!",
        "headline": "“월급에 퇴직금 10만 원씩 포함해 줄게” 합의서는 무효! 사장님 명의 파킹통장에 매달 자동이체하세요",
        "card_a": "주 14.5h vs 15.0h · 1년 396만 원 비용 절벽",
        "card_b": "분할지급 무효 위험 vs 파킹통장 월 적립 공식",
        "cap_first": "2027년 기준 주 14.5시간 알바(연 816만)와 주 15.0시간 알바(연 1,212만)는 30분 차이로 연 396만 원이 벌어집니다.",
        "cap_second": "재직 중 월급에 퇴직금을 쪼개 넣어 주는 약정은 판례상 무효이므로 사장님 파킹통장에 매달 별도 적립해야 안전합니다!",
        "voice": (
            "퇴직금까지 합산해 일 년 총지출을 비교해 보면 주 열다섯 시간 기준선이 얼마나 무서운 절벽인지 한눈에 드러납니다. "
            "주 열네 시간 반 일하는 초단시간 알바는 일 년간 총 팔백십육만 원이 들지만, 딱 삼십 분 늘어난 주 열다섯 시간 알바는 주휴수당과 사대 보험에 법정 퇴직금 구십육만 삼천 원까지 한꺼번에 얹혀 일 년에 천이백십이만 원, 알바 한 명당 연간 삼백구십육만 원이 더 빠져나갑니다! "
            "단, 서류만 열네 시간으로 적고 실제로 열여섯 시간씩 일하게 하면 퇴사할 때 전액 소급 추징당하니 피크타임 교대와 테이블오더로 실제 근무시간 자체를 줄이셔야 합니다. "
            "또 하나 절대 하시면 안 되는 실수가 퇴사 날 목돈이 부담스럽다고 매달 월급에 퇴직금 명목 십만 원씩 얹어 주는 분할 약정입니다! "
            "대법원 판례상 퇴직 전 분할 지급 약정은 무효라서, 나중에 직원이 퇴직금을 다시 청구하면 목돈을 두 번 물어내야 할 위험이 매우 큽니다. "
            "유일하고 완벽한 해법은 채용 첫 달부터 사장님 본인 명의의 파킹통장을 하나 만들어 주 스무 시간 알바 한 명당 매달 십만 칠천 원, 두 명이면 이십일만 사천 원씩 자동이체로 모아두는 것입니다! "
            "일 년을 안 채우고 그만두면 그 돈은 그대로 사장님 예비자금이 되고, 일 년을 넘겨 퇴사해도 월세 통장이 단 일 원도 흔들리지 않습니다!"
        ),
    },
    {
        "id": "long11_s04_action",
        "asset": ASSETS_DIR / "long11_s04_new_calc_and_checkup.jpg",
        "kicker": "현장 노무 해부 04 · 고객 투표 1위(118표) 신규 계산기 정식 오픈! 새해 근로계약 전 5초 만에 적립액 판독",
        "headline": "통상임금 역전 판독부터 매장 인원별 월 적립액, 30초 숨은 지원금 통합 진단까지 부자생각에서 확인하세요",
        "card_a": "2027 새해 근로계약 갱신 전 필수 체크 3가지",
        "card_b": "투표 1위 출시! 퇴직금·연차 계산기 & 30초 검진",
        "cap_first": "새해 시급 10,700원이 시행되기 전에 5인 미만 계약서 문구와 피크타임 시간표, 퇴직적립 통장부터 세팅하세요.",
        "cap_second": "검색창에 ‘부자생각’을 쳐서 우리 매장 인원별 법정 퇴직금과 놓친 연말 지원금을 30초 만에 한 번에 점검하세요!",
        "voice": (
            "새해 일 월 일 일 최저시급 만 칠백 원 시행 전에 딱 세 가지만 실행해 보세요! "
            "첫째, 오 인 미만 매장이라면 근로계약서에 불필요한 약정 연차 문구나 무효인 퇴직금 분할 문구가 없는지 점검하세요. "
            "둘째, 주 열네 시간 반 피크타임 교대와 주 열다섯 시간 이상 고용 중 우리 매장 동선에 맞는 일 년 총원가를 비교해 시간표를 확정하세요. "
            "셋째, 급여일마다 사장님 퇴직적립 파킹통장으로 들어갈 자동이체를 오늘 바로 걸어두세요. "
            "사장님들이 부자생각 투표 게시판에서 백열여덟 표로 일 위에 올려주신 직원 알바 퇴직금 및 오 인 미만 연차 월별 적립 계산기를 오늘 정식 오픈했습니다! "
            "지금 검색창에 부자생각을 검색하거나 고정댓글 링크를 누르시면, 통상임금 역전 함정 판독부터 우리 가게 인원별 월 적립 권장액, 그리고 연말 마감 바우처와 일 월 부가세 공제를 한 번에 찾아주는 삼십 초 통합 자가진단까지 회원가입 없이 바로 이용하실 수 있습니다!"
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
    intro_lib.STEP_NAV_LABELS = LONG11_NAV_LABELS
    img = intro_lib.build_16x9_architect_binder_static(
        step_idx=step_idx,
        scene_kicker=scene_kicker,
        scene_headline="",
        left_card_title=left_card_title,
        right_card_title=right_card_title,
        brush_indigo_cobalt=brush_indigo_cobalt,
    ).convert("RGBA")
    dr = ImageDraw.Draw(img, "RGBA")
    for sz in range(38, 22, -1):
        fh = intro_lib._font(sz, True)
        if dr.textlength(scene_headline, font=fh) <= 1365:
            dr.text((468, 120 + (38 - sz) // 2), scene_headline, font=fh, fill=(15, 23, 42, 255))
            break

    dr.rounded_rectangle([54, 862, 364, 1018], radius=24, fill=(240, 253, 244, 255), outline=(16, 185, 129, 255), width=3)
    f_f1 = intro_lib._font(18, True)
    t_f1 = "퇴직금·연차 적립액 5초 계산"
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
            st_lbl = "근로기준법 · 대법원 판례 검증"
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
            t2 = "직원·알바 퇴직금·연차 적립 계산기 & 30초 숨은 지원금 통합 진단"
            f2 = intro_lib._font(27, True)
            dr.text((cx - dr.textlength(t2, font=f2) / 2, by0 + 106), t2, font=f2, fill=(5, 150, 105, int(255 * sp2)))

    return canvas.convert("RGB")


def render_hook_thumbnail_1280x720(brush_white_mint: Image.Image, out_jpg: Path) -> Path:
    """High-CTR 5-Under Severance vs Annual Leave Thumbnail (1280x720, ZERO spam keywords)."""
    buf_logo = io.BytesIO()
    brush_white_mint.save(buf_logo, format="PNG")
    logo_b64 = base64.b64encode(buf_logo.getvalue()).decode("ascii")

    s1_img = Image.open(ASSETS_DIR / "ep14_s1_5under_sev_shock.jpg").convert("RGB").crop((68, 204, 956, 708))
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
      font-size: 48px; font-weight: 900; color: #ffffff; line-height: 1.18; letter-spacing: -0.03em;
      text-shadow: 0 6px 20px rgba(0, 0, 0, 0.45); word-break: keep-all;
    }}
    .main-h .q {{ color: #93c5fd; font-size: 35px; display: block; margin-bottom: 6px; }}
    .main-h .shock {{ color: #fde047; display: block; margin-top: 4px; }}
    .sim-strip {{
      background: rgba(255, 255, 255, 0.96); color: #1e3a8a; border-radius: 18px;
      padding: 13px 22px; font-size: 20.5px; font-weight: 900; box-shadow: 0 10px 24px rgba(15, 23, 42, 0.28);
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
      border-radius: 999px; padding: 8px 20px; font-size: 21.5px; font-weight: 900;
    }}
    .right-pad img {{ width: 442px; height: 420px; object-fit: contain; }}
    .r-bot {{
      background: #ecfdf5; color: #047857; border: 2.5px solid #6ee7b7;
      border-radius: 16px; padding: 10px 18px; font-size: 19.5px; font-weight: 900;
    }}
    </style></head><body>
      <div class="left">
        <div class="brand-row">
          <img src="data:image/png;base64,{logo_b64}" />
          <span class="b-pill">5인 미만 노무 · 투표 1위 출시</span>
        </div>
        <div class="main-h">
          <span class="q">“1년 일한 알바가 240만 원 달랍니다…”</span>
          퇴직금은 100% 의무,
          <span class="shock">연차수당은 0원입니다!</span>
        </div>
        <div class="sim-strip">90%가 진정 맞는 ‘통상임금 역전’ &amp; 월급 분할지급 무효 판례</div>
        <div class="cta">우리 매장 적립액 계산 ▶ boozathink.com</div>
      </div>
      <div class="right-pad">
        <div class="r-top">5인 미만 알바 퇴사 정산 기준표</div>
        <img src="data:image/jpeg;base64,{art_b64}" />
        <div class="r-bot">주 14.5h vs 15h = 연 396만 원 격차!</div>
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
    print(f"  [Chapter Timestamps] S1={t0_s1:.2f}s | S2={t0_s2:.2f}s | S3={t0_s3:.2f}s | S4={t0_s4:.2f}s")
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
                intro_lib.sfx_fast_pen_flurry(dur_p, seed=1219 + idx_sc * 37 + int(off_t * 10)),
                gain=0.42,
            )

    intro_lib.mix_into(master_st, t0_b1, intro_lib.sfx_mid_brand_flash(d_bump1), gain=0.92)
    intro_lib.mix_into(master_st, t0_mid, intro_lib.sfx_mid_brand_flash(d_mid), gain=0.96)
    intro_lib.mix_into(master_st, t0_b3, intro_lib.sfx_mid_brand_flash(d_bump3), gain=0.92)
    intro_lib.mix_into(master_st, t0_fin - 0.04, intro_lib.sfx_finale_boozathink_chime(d_fin), gain=0.96)

    master_wav = OUT_DIR / "_long11_master_mix.wav"
    intro_lib.write_stereo_wav(master_wav, master_st)

    print("[3/5] Streaming 4 Live-Sketch 16:9 Scenes + Stingers + Finale to H.264 MP4...")
    mp4_out = OUT_DIR / "BOOZATHINK_Long11_Severance_Leave_16x9_1080p.mp4"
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
        (n_b1, "부자생각  ·  핵심 ① 90%가 당하는 통상임금 역전"),
        (n_mid, "부자생각  ·  핵심 ② 30분 절벽 & 분할약정 무효"),
        (n_b3, "부자생각  ·  핵심 ③ 투표 1위 퇴직적립 계산기 오픈"),
    ]
    for idx, sc in enumerate(SCENES):
        p_out = None
        p_rat = 0.5
        if idx == 0:
            p_out = OUT_DIR / "Preview_Long11_Scene1.png"
            p_rat = 0.88
        elif idx == 1:
            p_out = OUT_DIR / "Preview_Long11_Scene2.png"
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
        OUT_DIR / "BOOZATHINK_Long11_Severance_Leave_Thumbnail_1280x720.jpg",
    )

    shutil.copy2(thumb_jpg, ART_DIR / thumb_jpg.name)
    for pv in ("Preview_Long11_Scene1.png", "Preview_Long11_Scene2.png"):
        pvp = OUT_DIR / pv
        if pvp.exists():
            shutil.copy2(pvp, ART_DIR / pv)

    for w_p in tmp_wavs:
        w_p.unlink(missing_ok=True)
    master_wav.unlink(missing_ok=True)

    print(
        f"[LONG11 DONE] {mp4_out} ({mp4_out.stat().st_size:,} bytes, {total_dur:.2f}s) | "
        f"Thumb ({thumb_jpg.stat().st_size:,} bytes)"
    )


if __name__ == "__main__":
    main()
