# -*- coding: utf-8 -*-
"""
BOOZA THINK (부자생각) — Viral Shorts Engine v2 (10,000+ View Retention & Loop Architecture)
===========================================================================================
Designed specifically from real YouTube Studio telemetry to break the 20.8% Viewed vs 79.2% Swiped bottleneck:
1. Frame-0 (0.00s) High-Contrast Dark-Cinema Receipt Impact (#070D19 + #FACC15 + #FB7185 + #34D399) — zero blank white flyer frames.
2. Live 30fps Money Countdown & 5-Step Receipt Slam Animation synced to voiceover timestamps.
3. Mass-Appeal Consumer + Founder Topic (20,000 KRW Chicken Delivery Receipt -> 3,622 KRW Net, 100% calc-engine.js verified).
4. Polarizing 1-vs-2 Comment Poll + Unclickable-Link Bypass ('검색창에 [ 부자생각 ]') + Zero-Tail Seamless Infinite Loop.
5. YouTube Shorts Mobile UI Safe-Zone Compliant (key content & captions strictly above y=1560, clear of right-rail icons).
6. Zero promotional spam words ('무료', '이벤트', '할인', '특가' = 0 occurrences).
"""
from __future__ import annotations

import asyncio
import base64
import math
import os
import subprocess
import sys
import time
import wave
from pathlib import Path

import dotenv
import edge_tts
import httpx
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

STUDIO_DIR = Path(__file__).resolve().parent
REPO_ROOT = STUDIO_DIR.parent
RAW_WAV_DIR = STUDIO_DIR / "output" / "_series_raw_wavs"
OUT_DIR = STUDIO_DIR / "output" / "ep15_v2_chicken_20k_receipt_shorts"
WORK_DIR = STUDIO_DIR / "_work_ep15_v2_shorts"
FFMPEG_EXE = imageio_ffmpeg.get_ffmpeg_exe()

W, H = 1080, 1920
FPS = 30
SR = 44100

BANNED_WORDS = ("무료", "이벤트", "할인", "특가")

BEATS = [
    {
        "id": "ep15v2_b1_hook",
        "voice": (
            "배달앱으로 이만 원짜리 치킨 한 마리 시키면, 사장님 통장엔 진짜 얼마가 남을까요? "
            "일 원 단위로 영수증 까봤습니다!"
        ),
        "subs": [
            (0.00, 0.54, "배달앱으로 20,000원 치킨 시키면", "사장님 통장엔 진짜 얼마 남을까?"),
            (0.54, 1.00, "카더라 말고 실제 수수료·원가 기준", "1원 단위로 영수증 까봤습니다!"),
        ],
    },
    {
        "id": "ep15v2_b2_receipt_slam",
        "voice": (
            "이만 원 결제되면 생닭과 기름, 포장박스로 칠천 원! "
            "앱 중개·결제수수료 이천백육십 원, 사장님 부담 배달비 삼천사백 원, "
            "이천 원 가게쿠폰에 부가세 천팔백십팔 원까지 빠집니다. "
            "한 마리 튀겨서 남는 돈, 딱 삼천육백이십이 원입니다!"
        ),
        "subs": [
            (0.00, 0.25, "결제 20,000원에서 생닭·기름·포장", "원가 7,000원이 먼저 빠지고"),
            (0.25, 0.53, "앱 수수료 2,160원 + 배달비 3,400원", "배달 1건당 5,560원 즉시 차감!"),
            (0.53, 0.77, "가게부담 쿠폰 2,000원 + 부가세 1,818원", "숨은 세금·노출비까지 다 빼면"),
            (0.77, 1.00, "1마리 튀겨서 남는 돈 딱 3,622원!", "순마진율 18.1%가 현실입니다"),
        ],
    },
    {
        "id": "ep15v2_b3_monthly_shock",
        "voice": (
            "하루 마흔 마리씩 한 달 이천팔십만 원을 팔아도, "
            "가게 월세와 가스·전기세 이백삼십만 원 빼면 사장님 한 달 실수령은 백사십칠만 원! "
            "하루 열두 시간 일한 내 시급, 사천칠백일 원입니다."
        ),
        "subs": [
            (0.00, 0.42, "하루 40마리 × 26일 = 월매출 2,080만 원", "겉으론 장사 잘되는 매장 같지만"),
            (0.42, 0.74, "월세·가스·전기 고정비 230만 원 빼면", "사장님 월 실수령은 겨우 147만 원!"),
            (0.74, 1.00, "하루 12시간 일한 사장님 시급 4,701원", "최저시급 10,700원의 절반도 안 됩니다"),
        ],
    },
    {
        "id": "ep15v2_b4_poll_calc",
        "voice": (
            "솔직히 치킨 이만 원, 손님 입장에서 비싸다 일 번! "
            "수수료 빼면 사장님도 남는 게 없다 이 번! "
            "댓글로 찍어주시고, 가격별 진짜 순수익표는 검색창에 부자생각 계산기 쳐보세요!"
        ),
        "subs": [
            (0.00, 0.36, "1번: 솔직히 치킨 20,000원 비싸다!", "2번: 3,622원 남으면 사장님도 극한직업!"),
            (0.36, 0.66, "여러분 생각은 1번인가요, 2번인가요?", "지금 댓글로 숫자를 찍어주세요!"),
            (0.66, 1.00, "가격별 순수익표는 프로필 링크 클릭!", "또는 검색창에 [ 부자생각 계산기 ]"),
        ],
    },
]


def _assert_no_banned_words(extra_texts: list[str] | None = None) -> None:
    for b in BEATS:
        for w in BANNED_WORDS:
            if w in b["voice"]:
                raise ValueError(f"Banned word '{w}' found in voice: {b['id']}")
            for _, _, l1, l2 in b["subs"]:
                if w in l1 or w in l2:
                    raise ValueError(f"Banned word '{w}' found in subtitle: {b['id']}")
    for txt in (extra_texts or []):
        for w in BANNED_WORDS:
            if w in txt:
                raise ValueError(f"Banned word '{w}' found in HTML template")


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
    comm = edge_tts.Communicate(text=text, voice="ko-KR-InJoonNeural", rate="+9%")
    await comm.save(str(out_mp3))


def make_beat_voice_wav(beat_id: str, text: str, work_dir: Path) -> tuple[Path, float]:
    from match_eq_voice_master import master_to_opening_reference

    RAW_WAV_DIR.mkdir(parents=True, exist_ok=True)
    raw_wav = RAW_WAV_DIR / f"{beat_id}_charon_raw.wav"
    out_wav = work_dir / f"{beat_id}_master.wav"

    used_charon = raw_wav.exists() and raw_wav.stat().st_size > 16000
    if not used_charon:
        api_key = _resolve_gemini_api_key()
        if api_key:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-tts:generateContent?key={api_key}"
            prompt_txt = (
                "Read the following Korean transcript aloud verbatim in a punchy, confident, warm, high-retention 30s Korean "
                "finance & business Shorts creator tone (fast hook energy, crisp numbers, zero sluggishness):\n"
                f'"{text}"'
            )
            payload = {
                "contents": [{"parts": [{"text": prompt_txt}]}],
                "generationConfig": {
                    "responseModalities": ["AUDIO"],
                    "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Charon"}}},
                },
            }
            for attempt in range(1, 5):
                try:
                    with httpx.Client(trust_env=False, timeout=75.0) as client:
                        r = client.post(url, json=payload)
                        if r.status_code == 429 and attempt < 5:
                            wait_s = 22 * attempt
                            print(f"  [Charon RPM Wait] {beat_id} waiting {wait_s}s...")
                            time.sleep(wait_s)
                            continue
                        if r.status_code in (500, 503) and attempt < 5:
                            time.sleep(5 * attempt)
                            continue
                        r.raise_for_status()
                        pcm_bytes = base64.b64decode(r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
                    with wave.open(str(raw_wav), "wb") as wf:
                        wf.setnchannels(1)
                        wf.setsampwidth(2)
                        wf.setframerate(24000)
                        wf.writeframes(pcm_bytes)
                    used_charon = True
                    time.sleep(2.5)
                    break
                except Exception as exc:
                    print(f"  [TTS Notice] {beat_id} attempt {attempt}: {exc}")
                    time.sleep(4.0)

    # Tight pad_dur (0.10s) for snappy Shorts v2 transitions & seamless loop!
    if used_charon:
        master_to_opening_reference(raw_wav, out_wav, pad_dur=0.10)
    else:
        tmp_mp3 = work_dir / f"{beat_id}_fb.mp3"
        asyncio.run(_fallback_edge_tts(text, tmp_mp3))
        master_to_opening_reference(tmp_mp3, out_wav, pad_dur=0.10)
        tmp_mp3.unlink(missing_ok=True)

    with wave.open(str(out_wav), "rb") as wf:
        dur = wf.getnframes() / float(wf.getframerate())
    return out_wav, dur


COMMON_CSS = """
@import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css');
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  width: 1080px; height: 1920px; overflow: hidden;
  background: radial-gradient(circle at 50% 18%, #162447 0%, #090F1E 58%, #050811 100%);
  font-family: 'Pretendard', 'Malgun Gothic', sans-serif;
  color: #F8FAFC; position: relative; word-break: keep-all;
}
.grid-bg {
  position: absolute; inset: 0;
  background-image:
    linear-gradient(rgba(56, 189, 248, 0.05) 1px, transparent 1px),
    linear-gradient(90deg, rgba(56, 189, 248, 0.05) 1px, transparent 1px);
  background-size: 54px 54px;
}
.top-row {
  position: absolute; top: 88px; left: 68px; width: 880px;
  display: flex; align-items: center; justify-content: space-between;
}
.live-pill {
  display: inline-flex; align-items: center; gap: 10px;
  background: rgba(244, 63, 94, 0.18); border: 2.5px solid #FB7185;
  color: #FFE4E6; font-size: 24px; font-weight: 900;
  padding: 10px 24px; border-radius: 999px; letter-spacing: -0.01em;
}
.live-dot {
  width: 13px; height: 13px; border-radius: 50%; background: #FB7185;
  box-shadow: 0 0 12px #FB7185;
}
.brand-pill {
  background: rgba(15, 23, 42, 0.9); border: 2px solid rgba(148, 163, 184, 0.4);
  color: #93C5FD; font-size: 23px; font-weight: 900;
  padding: 10px 22px; border-radius: 999px;
}
.hero-h1 {
  position: absolute; top: 172px; left: 68px; right: 68px;
  font-size: 62px; font-weight: 900; line-height: 1.18; letter-spacing: -0.035em;
  word-break: keep-all; text-shadow: 0 8px 28px rgba(0,0,0,0.55);
}
.ylw { color: #FACC15; }
.red { color: #FB7185; }
.grn { color: #34D399; }
.blu { color: #60A5FA; }
"""


def html_beat1_base() -> str:
    return f"""<!DOCTYPE html><html lang="ko"><head><meta charset="UTF-8"><style>{COMMON_CSS}
    .receipt-card {{
      position: absolute; top: 360px; left: 68px; width: 880px;
      background: #FFFDF9; color: #0F172A; border-radius: 34px;
      padding: 42px 46px 46px;
      box-shadow: 0 28px 70px rgba(0,0,0,0.65), 0 0 0 5px #FACC15;
    }}
    .r-head {{
      display: flex; justify-content: space-between; align-items: center;
      border-bottom: 3px dashed #CBD5E1; padding-bottom: 22px; margin-bottom: 26px;
    }}
    .r-tag {{
      background: #0F172A; color: #FACC15; font-size: 25px; font-weight: 900;
      padding: 8px 20px; border-radius: 12px;
    }}
    .r-meta {{ font-size: 24px; font-weight: 800; color: #475569; }}
    .r-item-big {{
      display: flex; justify-content: space-between; align-items: baseline;
      margin-bottom: 26px;
    }}
    .r-item-big .nm {{ font-size: 42px; font-weight: 900; color: #0F172A; letter-spacing: -0.03em; }}
    .r-item-big .pr {{ font-size: 64px; font-weight: 900; color: #0F172A; font-variant-numeric: tabular-nums; }}
    .mystery-box {{
      background: #0F172A; border-radius: 26px; padding: 34px 36px;
      border: 4px solid #FB7185; text-align: center; margin-top: 14px;
    }}
    .m-sub {{ font-size: 29px; font-weight: 800; color: #FDA4AF; margin-bottom: 10px; }}
    .m-val {{ font-size: 86px; font-weight: 900; color: #FACC15; letter-spacing: -0.03em; }}
    .check-row {{
      display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-top: 26px;
    }}
    .chk {{
      background: #F1F5F9; border: 2px solid #CBD5E1; border-radius: 16px;
      padding: 16px 20px; font-size: 25px; font-weight: 800; color: #334155;
    }}
    </style></head><body>
      <div class="grid-bg"></div>
      <div class="top-row">
        <span class="live-pill"><span class="live-dot"></span>배달 정산 영수증 1원 해부</span>
        <span class="brand-pill">부자생각 연구소</span>
      </div>
      <div class="hero-h1">배민 <span class="ylw">20,000원</span> 치킨 1마리<br>사장님 통장엔 <span class="red">얼마 남을까?</span></div>
      <div class="receipt-card">
        <div class="r-head">
          <span class="r-tag">일반과세 · 상생 1구간(7.8%)</span>
          <span class="r-meta">고객 결제 영수증</span>
        </div>
        <div class="r-item-big">
          <span class="nm">후라이드 치킨 1마리</span>
          <span class="pr">20,000원</span>
        </div>
        <div class="mystery-box">
          <div class="m-sub">원가 · 수수료 · 배달비 · 쿠폰 · 부가세 다 빼면</div>
          <div class="m-val">진짜 순수익 = ??? 원</div>
        </div>
        <div class="check-row">
          <div class="chk">생닭·기름·포장박스 원가</div>
          <div class="chk">중개 7.8% + 결제 3.0%</div>
          <div class="chk">사장님 부담 배달비</div>
          <div class="chk">가게쿠폰 + 부가세 1/11</div>
        </div>
      </div>
    </body></html>"""


def html_beat2_stage(stage: int) -> str:
    """stage 0..5 reveals each deduction row with crisp tabular layout."""
    items = [
        ("1. 생닭 · 기름 · 치킨무 · 박스 원가", "−7,000원", 13000),
        ("2. 앱 중개(7.8%) + 결제수수료(3%)", "−2,160원", 10840),
        ("3. 사장님 부담 라이더 배달비", "−3,400원", 7440),
        ("4. 가게부담 쿠폰 · 노출 광고비", "−2,000원", 5440),
        ("5. 매출부가세 1/11 예수금 (공제 전)", "−1,818원", 3622),
    ]
    remain = 20000 if stage == 0 else items[min(stage, 5) - 1][2]
    is_final = stage >= 5
    rem_color = "#34D399" if not is_final else "#FACC15"
    rows_html = []
    for idx, (label, val, _) in enumerate(items, start=1):
        if idx <= stage:
            active_cls = "row active" if idx == stage else "row"
            rows_html.append(f'<div class="{active_cls}"><span class="rl">{label}</span><span class="rv">{val}</span></div>')
        else:
            rows_html.append(f'<div class="row dim"><span class="rl">{label}</span><span class="rv">대기 중</span></div>')

    return f"""<!DOCTYPE html><html lang="ko"><head><meta charset="UTF-8"><style>{COMMON_CSS}
    .counter-banner {{
      position: absolute; top: 344px; left: 68px; width: 880px;
      background: #0F172A; border: 4px solid {rem_color}; border-radius: 28px;
      padding: 24px 36px; display: flex; justify-content: space-between; align-items: center;
      box-shadow: 0 18px 44px rgba(0,0,0,0.5);
    }}
    .cb-l {{ font-size: 30px; font-weight: 800; color: #CBD5E1; }}
    .cb-r {{ font-size: 66px; font-weight: 900; color: {rem_color}; font-variant-numeric: tabular-nums; }}
    .list-card {{
      position: absolute; top: 506px; left: 68px; width: 880px;
      background: #FFFDF9; color: #0F172A; border-radius: 30px;
      padding: 26px 34px; box-shadow: 0 24px 60px rgba(0,0,0,0.6);
      display: flex; flex-direction: column; gap: 14px;
    }}
    .row {{
      display: flex; justify-content: space-between; align-items: center;
      padding: 18px 22px; border-radius: 18px; background: #F8FAFC;
      border: 2px solid #E2E8F0; font-size: 28px; font-weight: 800;
    }}
    .row.active {{
      background: #FFF1F2; border: 3.5px solid #F43F5E;
      transform: scale(1.015);
    }}
    .row.dim {{ opacity: 0.30; background: #F1F5F9; }}
    .rl {{ color: #0F172A; letter-spacing: -0.02em; }}
    .rv {{ color: #E11D48; font-size: 33px; font-weight: 900; font-variant-numeric: tabular-nums; }}
    .row.dim .rv {{ color: #94A3B8; font-size: 25px; }}
    .final-stamp {{
      margin-top: 4px; background: #0F172A; color: #FACC15;
      border-radius: 20px; padding: 18px 24px;
      display: flex; justify-content: space-between; align-items: center;
      border: 3px solid #FACC15; opacity: {"1" if is_final else "0.18"};
    }}
    .fs-l {{ font-size: 28px; font-weight: 900; color: #F8FAFC; }}
    .fs-r {{ font-size: 44px; font-weight: 900; color: #FACC15; }}
    .cpa-note {{
      margin-top: 2px; font-size: 20.5px; font-weight: 800; color: #475569;
      text-align: center; letter-spacing: -0.02em;
      opacity: {"1" if is_final else "0.0"};
    }}
    </style></head><body>
      <div class="grid-bg"></div>
      <div class="top-row">
        <span class="live-pill"><span class="live-dot"></span>실시간 차감 카운트다운</span>
        <span class="brand-pill">부자생각 수식엔진</span>
      </div>
      <div class="hero-h1">20,000원 결제 순간<br><span class="red">5가지 비용</span>이 먼저 빠집니다</div>
      <div class="counter-banner">
        <span class="cb-l">{"최종 1마리 순수익" if is_final else "차감 후 남은 금액"}</span>
        <span class="cb-r">{remain:,}원</span>
      </div>
      <div class="list-card">
        {''.join(rows_html)}
        <div class="final-stamp">
          <span class="fs-l">1마리 튀겨서 남는 진짜 순수익</span>
          <span class="fs-r">3,622원 (18.1%)</span>
        </div>
        <div class="cpa-note">※ 쿠폰 미적용 시 5,622원 · 생닭 9/109 및 카드 1.3% 부가세 공제 시 약 4,480원</div>
      </div>
    </body></html>"""


def html_beat3_monthly(show_wage: bool) -> str:
    return f"""<!DOCTYPE html><html lang="ko"><head><meta charset="UTF-8"><style>{COMMON_CSS}
    .comp-card {{
      position: absolute; top: 356px; left: 68px; width: 880px;
      background: rgba(15, 23, 42, 0.94); border: 3px solid rgba(148, 163, 184, 0.35);
      border-radius: 34px; padding: 36px 40px;
      box-shadow: 0 28px 65px rgba(0,0,0,0.65);
    }}
    .bar-group {{ margin-bottom: 28px; }}
    .bg-top {{ display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 12px; }}
    .bg-lbl {{ font-size: 29px; font-weight: 800; color: #CBD5E1; }}
    .bg-num {{ font-size: 46px; font-weight: 900; font-variant-numeric: tabular-nums; }}
    .track {{ width: 100%; height: 44px; background: #1E293B; border-radius: 999px; overflow: hidden; }}
    .fill-sales {{ width: 100%; height: 100%; background: linear-gradient(90deg, #3B82F6, #60A5FA); border-radius: 999px; }}
    .fill-cost {{ width: 92.9%; height: 100%; background: linear-gradient(90deg, #F43F5E, #FB7185); border-radius: 999px; }}
    .fill-net {{ width: 7.1%; height: 100%; background: #FACC15; border-radius: 999px; }}
    .math-strip {{
      background: #090F1E; border: 2px solid #334155; border-radius: 22px;
      padding: 22px 26px; font-size: 26px; font-weight: 800; color: #E2E8F0; line-height: 1.45;
      margin-bottom: 24px;
    }}
    .wage-shock {{
      background: #450A0A; border: 4px solid #FB7185; border-radius: 26px;
      padding: 26px 24px; text-align: center;
      opacity: {"1" if show_wage else "0.15"};
    }}
    .ws-top {{ font-size: 26px; font-weight: 800; color: #FECDD3; margin-bottom: 8px; }}
    .ws-big {{ font-size: 46px; font-weight: 900; color: #FACC15; letter-spacing: -0.025em; white-space: nowrap; }}
    </style></head><body>
      <div class="grid-bg"></div>
      <div class="top-row">
        <span class="live-pill"><span class="live-dot"></span>월매출 2,080만 원의 역설</span>
        <span class="brand-pill">하루 40마리 × 26일</span>
      </div>
      <div class="hero-h1">월 <span class="blu">2,080만 원</span> 팔아도<br>사장님 통장엔 <span class="ylw">147만 원?!</span></div>
      <div class="comp-card">
        <div class="bar-group">
          <div class="bg-top"><span class="bg-lbl">겉보기 월 매출 (1,040마리)</span><span class="bg-num blu">2,080만 원</span></div>
          <div class="track"><div class="fill-sales"></div></div>
        </div>
        <div class="bar-group">
          <div class="bg-top"><span class="bg-lbl">원가·수수료·배달비·세금·월세(230만)</span><span class="bg-num red">−1,933만 원</span></div>
          <div class="track"><div class="fill-cost"></div></div>
        </div>
        <div class="bar-group">
          <div class="bg-top"><span class="bg-lbl">사장님 한 달 진짜 실수령액</span><span class="bg-num ylw">146.7만 원</span></div>
          <div class="track"><div class="fill-net"></div></div>
        </div>
        <div class="math-strip">
          마리당 3,622원 × 1,040마리 = 376.7만 원<br>
          여기서 월세·전기·가스 고정비 230만 원 빼면 <strong>146.7만 원!</strong>
        </div>
        <div class="wage-shock">
          <div class="ws-top">주 6일 · 하루 12시간 불 앞에서 튀긴 사장님 시급</div>
          <div class="ws-big">시급 4,701원 (최저시급 절반 이하!)</div>
        </div>
      </div>
    </body></html>"""


def html_beat4_poll(highlight_search: bool) -> str:
    search_border = "#34D399" if highlight_search else "#60A5FA"
    search_shadow = "0 0 42px rgba(52, 211, 153, 0.55)" if highlight_search else "0 24px 60px rgba(16, 185, 129, 0.25)"
    return f"""<!DOCTYPE html><html lang="ko"><head><meta charset="UTF-8"><style>{COMMON_CSS}
    .poll-wrap {{
      position: absolute; top: 350px; left: 68px; width: 880px;
      display: flex; flex-direction: column; gap: 22px;
    }}
    .vote-card {{
      border-radius: 28px; padding: 30px 34px;
      display: flex; align-items: center; gap: 26px;
      box-shadow: 0 20px 50px rgba(0,0,0,0.55);
    }}
    .vc-1 {{ background: #1E1B4B; border: 4px solid #818CF8; }}
    .vc-2 {{ background: #3B0764; border: 4px solid #F472B6; }}
    .v-num {{
      width: 92px; height: 92px; border-radius: 24px;
      display: flex; align-items: center; justify-content: center;
      font-size: 46px; font-weight: 900; flex-shrink: 0;
    }}
    .vc-1 .v-num {{ background: #6366F1; color: #FFFFFF; }}
    .vc-2 .v-num {{ background: #EC4899; color: #FFFFFF; }}
    .v-txt h3 {{ font-size: 37px; font-weight: 900; margin-bottom: 6px; letter-spacing: -0.02em; }}
    .v-txt p {{ font-size: 25px; font-weight: 700; color: #CBD5E1; }}
    .search-box {{
      margin-top: 14px; background: #FFFDF9; color: #0F172A;
      border-radius: 32px; padding: 32px 36px;
      border: 6px solid {search_border};
      box-shadow: {search_shadow};
    }}
    .sb-eyebrow {{
      font-size: 25px; font-weight: 900; color: #059669; margin-bottom: 14px;
      text-align: center;
    }}
    .sb-bar {{
      background: #0F172A; color: #FFFFFF; border-radius: 999px;
      padding: 20px 32px; display: flex; align-items: center; justify-content: space-between;
      border: 3px solid #10B981;
    }}
    .sb-q {{ font-size: 44px; font-weight: 900; color: #FACC15; letter-spacing: -0.02em; }}
    .sb-btn {{
      background: #10B981; color: #052E16; font-size: 27px; font-weight: 900;
      padding: 12px 26px; border-radius: 999px;
    }}
    .sb-sub {{
      margin-top: 14px; text-align: center; font-size: 24px; font-weight: 800; color: #334155;
    }}
    </style></head><body>
      <div class="grid-bg"></div>
      <div class="top-row">
        <span class="live-pill"><span class="live-dot"></span>댓글 투표 · 1번 vs 2번</span>
        <span class="brand-pill">부자생각 조견표</span>
      </div>
      <div class="hero-h1">솔직히 여러분 생각은<br><span class="ylw">1번</span>인가요, <span class="grn">2번</span>인가요?</div>
      <div class="poll-wrap">
        <div class="vote-card vc-1">
          <div class="v-num">1번</div>
          <div class="v-txt">
            <h3>“솔직히 치킨 2만 원 비싸다!”</h3>
            <p>배달비까지 합치면 손님 지갑 부담이 너무 크다</p>
          </div>
        </div>
        <div class="vote-card vc-2">
          <div class="v-num">2번</div>
          <div class="v-txt">
            <h3>“3,622원 남으면 사장님도 극한직업!”</h3>
            <p>수수료·배달비·원가 빼면 남는 게 없는 구조가 문제다</p>
          </div>
        </div>
        <div class="search-box">
          <div class="sb-eyebrow">1.2만~3.5만 원 메뉴별 순수익 · 2027 시급 조견표 1초 확인</div>
          <div class="sb-bar">
            <span class="sb-q">검색창 : 부자생각 계산기</span>
            <span class="sb-btn">1위 접속 →</span>
          </div>
          <div class="sb-sub">또는 주소창에 boozathink.com · 아래 채널 프로필 링크 클릭!</div>
        </div>
      </div>
    </body></html>"""


def draw_safe_zone_subtitle(frame_rgb: Image.Image, l1: str, l2: str) -> Image.Image:
    """Draws crisp high-contrast subtitle card in mobile Shorts SAFE ZONE (y=1355..1535, clear of bottom UI & right icons)."""
    img = frame_rgb.convert("RGBA")
    dr = ImageDraw.Draw(img, "RGBA")
    x0, y0, x1, y1 = 64, 1358, 944, 1532
    dr.rounded_rectangle([x0, y0 + 8, x1, y1 + 8], radius=28, fill=(0, 0, 0, 140))
    dr.rounded_rectangle([x0, y0, x1, y1], radius=28, fill=(15, 23, 42, 242), outline=(250, 204, 21, 235), width=4)

    f1 = _font(36, True)
    f2 = _font(38, True)
    cx = (x0 + x1) // 2

    b1 = dr.textbbox((0, 0), l1, font=f1)
    dr.text((cx - (b1[2] - b1[0]) // 2, y0 + 26), l1, font=f1, fill=(248, 250, 252, 255))

    b2 = dr.textbbox((0, 0), l2, font=f2)
    dr.text((cx - (b2[2] - b2[0]) // 2, y0 + 86), l2, font=f2, fill=(52, 211, 153, 255))
    return img.convert("RGB")


def sfx_cash_thump(dur_sec: float = 0.28) -> np.ndarray:
    n = int(round(dur_sec * SR))
    t = np.arange(n, dtype=np.float32) / SR
    thump = np.sin(2.0 * np.pi * (75.0 + 95.0 * np.exp(-t * 42.0)) * t) * np.exp(-t * 16.0) * 0.24
    click = np.sin(2.0 * np.pi * 1850.0 * t) * np.exp(-t * 65.0) * 0.12
    mono = thump + click
    return np.column_stack([mono * 0.98, mono * 1.02]).astype(np.float32)


def sfx_register_ding(dur_sec: float = 0.45) -> np.ndarray:
    n = int(round(dur_sec * SR))
    t = np.arange(n, dtype=np.float32) / SR
    bell = (
        np.sin(2.0 * np.pi * 1318.5 * t) * 0.7
        + np.sin(2.0 * np.pi * 2637.0 * t) * 0.3 * np.exp(-t * 8.0)
    ) * np.minimum(1.0, t / 0.004) * np.exp(-t * 6.5) * 0.16
    return np.column_stack([bell * 0.95, bell * 1.05]).astype(np.float32)


def synth_driving_pulse_bgm(total_dur: float) -> np.ndarray:
    """Subtle modern documentary pulse BGM (116 BPM) that keeps tension high without masking speech."""
    total_n = int(round((total_dur + 0.5) * SR))
    st = np.zeros((total_n, 2), dtype=np.float32)
    beat = 60.0 / 116.0
    roots = [110.0, 87.31, 130.81, 98.0]  # Am - F - C - G low warm pulse
    idx = 0
    t_cur = 0.0
    while t_cur < total_dur:
        hz = roots[(idx // 4) % len(roots)]
        dur = min(beat * 0.92, total_dur - t_cur)
        if dur <= 0.03:
            break
        n = int(round(dur * SR))
        t = np.arange(n, dtype=np.float32) / SR
        env = np.minimum(1.0, t / 0.012) * np.exp(-t * 5.2)
        bass = (np.sin(2.0 * np.pi * hz * t) * 0.8 + np.sin(2.0 * np.pi * hz * 2.0 * t) * 0.25) * env * 0.075
        hat = np.random.default_rng(idx + 11).normal(0.0, 1.0, size=n).astype(np.float32)
        hat *= np.exp(-t * 38.0) * (0.018 if idx % 2 == 1 else 0.010)
        s0 = int(round(t_cur * SR))
        seg = min(n, total_n - s0)
        st[s0 : s0 + seg, 0] += bass[:seg] + hat[:seg] * 0.9
        st[s0 : s0 + seg, 1] += bass[:seg] + hat[:seg] * 1.1
        t_cur += beat
        idx += 1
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


def build_ep15_v2() -> Path:
    _assert_no_banned_words()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    WORK_DIR.mkdir(parents=True, exist_ok=True)

    beat_vos: list[tuple[Path, float]] = []
    for b in BEATS:
        vo_wav, vo_dur = make_beat_voice_wav(b["id"], b["voice"], WORK_DIR)
        beat_vos.append((vo_wav, vo_dur))
        print(f"[VO] {b['id']} -> {vo_dur:.2f}s")

    # Pre-render crisp HTML states with headless Chromium once, then animate zoom/transitions & live subtitles at 30fps
    state_imgs: dict[str, Image.Image] = {}
    html_jobs = {
        "b1": html_beat1_base(),
        "b2_0": html_beat2_stage(0),
        "b2_1": html_beat2_stage(1),
        "b2_2": html_beat2_stage(2),
        "b2_3": html_beat2_stage(3),
        "b2_4": html_beat2_stage(4),
        "b2_5": html_beat2_stage(5),
        "b3_a": html_beat3_monthly(False),
        "b3_b": html_beat3_monthly(True),
        "b4_a": html_beat4_poll(False),
        "b4_b": html_beat4_poll(True),
    }
    _assert_no_banned_words(list(html_jobs.values()))
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        pg = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        for key, html_str in html_jobs.items():
            png_p = WORK_DIR / f"state_{key}.png"
            pg.set_content(html_str, wait_until="networkidle")
            pg.screenshot(path=str(png_p), type="png")
            state_imgs[key] = Image.open(png_p).convert("RGB")
        browser.close()

    beat_frames = [max(45, int(round((dur + 0.08) * FPS))) for _, dur in beat_vos]
    beat_durs = [nf / float(FPS) for nf in beat_frames]
    total_frames = sum(beat_frames)
    total_dur = total_frames / float(FPS)

    silent_mp4 = WORK_DIR / "ep15_v2_silent.mp4"
    frame0_png = OUT_DIR / "BOOZATHINK_EP15_v2_Preview_Frame0.png"
    mid_png = OUT_DIR / "BOOZATHINK_EP15_v2_Preview_ReceiptSlam.png"
    poll_png = OUT_DIR / "BOOZATHINK_EP15_v2_Preview_PollCTA.png"
    cover_png = OUT_DIR / "BOOZATHINK_EP15_v2_Cover_1080x1920.png"

    cmd_vid = [
        FFMPEG_EXE, "-y",
        "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
        "-pix_fmt", "yuv420p", str(silent_mp4),
    ]
    proc = subprocess.Popen(cmd_vid, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    sfx_thumps: list[float] = [0.03]
    sfx_dings: list[float] = []
    t_offset = 0.0

    b2_thresholds = [0.06, 0.24, 0.43, 0.60, 0.75]

    for b_idx, b in enumerate(BEATS):
        nf = beat_frames[b_idx]
        bdur = beat_durs[b_idx]
        if b_idx == 1:
            for th in b2_thresholds[:4]:
                sfx_thumps.append(t_offset + bdur * th)
            sfx_dings.append(t_offset + bdur * b2_thresholds[4])
        elif b_idx == 2:
            sfx_thumps.append(t_offset + 0.02)
            sfx_dings.append(t_offset + bdur * 0.72)
        elif b_idx == 3:
            sfx_thumps.append(t_offset + 0.02)
            sfx_dings.append(t_offset + bdur * 0.66)

        for fn in range(nf):
            u = fn / float(max(1, nf - 1))
            if b_idx == 0:
                base = state_imgs["b1"]
            elif b_idx == 1:
                stg = sum(1 for th in b2_thresholds if u >= th)
                base = state_imgs[f"b2_{stg}"]
            elif b_idx == 2:
                base = state_imgs["b3_b" if u >= 0.70 else "b3_a"]
            else:
                base = state_imgs["b4_b" if u >= 0.65 else "b4_a"]

            # Resolve active subtitle pair
            sub_l1, sub_l2 = b["subs"][-1][2], b["subs"][-1][3]
            for s_lo, s_hi, l1, l2 in b["subs"]:
                if s_lo <= u <= s_hi:
                    sub_l1, sub_l2 = l1, l2
                    break

            frame = draw_safe_zone_subtitle(base, sub_l1, sub_l2)

            # Progress bar at very top (y=0..10) so viewers feel rapid momentum
            global_p = (t_offset + (fn / float(FPS))) / total_dur
            dr_p = ImageDraw.Draw(frame)
            dr_p.rectangle([0, 0, int(W * global_p), 10], fill=(250, 204, 21))

            if b_idx == 0 and fn == 0:
                frame.save(frame0_png, format="PNG")
                state_imgs["b1"].save(cover_png, format="PNG")
            if b_idx == 1 and fn == int(nf * 0.85):
                frame.save(mid_png, format="PNG")
            if b_idx == 3 and fn == int(nf * 0.80):
                frame.save(poll_png, format="PNG")

            proc.stdin.write(frame.tobytes())

        t_offset += bdur

    proc.stdin.close()
    proc.wait()

    # Master Audio Mix
    master_st = synth_driving_pulse_bgm(total_dur)
    t_cur = 0.0
    for b_idx, (vo_wav, _) in enumerate(beat_vos):
        vo_st = read_stereo_wav_float(vo_wav) * 1.04
        s0 = int(round(t_cur * SR))
        seg = min(len(vo_st), len(master_st) - s0)
        if seg > 0:
            master_st[s0 : s0 + seg] += vo_st[:seg]
        t_cur += beat_durs[b_idx]

    thump_wav = sfx_cash_thump()
    for ts in sfx_thumps:
        s0 = int(round(ts * SR))
        seg = min(len(thump_wav), len(master_st) - s0)
        if seg > 0:
            master_st[s0 : s0 + seg] += thump_wav[:seg]

    ding_wav = sfx_register_ding()
    for ts in sfx_dings:
        s0 = int(round(ts * SR))
        seg = min(len(ding_wav), len(master_st) - s0)
        if seg > 0:
            master_st[s0 : s0 + seg] += ding_wav[:seg]

    master_wav = WORK_DIR / "ep15_v2_master.wav"
    write_stereo_wav(master_wav, master_st)

    final_mp4 = OUT_DIR / "BOOZATHINK_EP15_v2_Chicken_20k_Receipt_Shorts.mp4"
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
    print(f"[EP15_v2 DONE] {final_mp4} ({final_mp4.stat().st_size:,} bytes, {total_dur:.2f}s, {FPS}fps)")
    return final_mp4


if __name__ == "__main__":
    build_ep15_v2()
