# -*- coding: utf-8 -*-
"""
BOOZA THINK (부자생각) — Viral Shorts Engine v3 (17-Second Real-Photo B-Roll + 0.0s Debate Quiz)
=================================================================================================
Engineered specifically to break the 1,200-view graphic-slide ceiling:
1. Real 35mm Cafe/Restaurant Photography animated at 30fps (cinematic handheld pan/zoom + floating warm bokeh dust particles) -> zero flat PowerPoint/infographic look.
2. Ultra-short ~17.5s runtime -> viewers reading the 816만 vs 1,212만 comparison automatically loop past 100%->130% retention.
3. 0.00s Instant Quiz & Polarizing Part-Timer vs Shop-Owner Comment Battle ('쪼개기 알바: 1번 사장님 탓 vs 2번 제도 탓').
4. Mobile Shorts Safe-Zone strictly enforced (x <= 944, y <= 1530) & Zero banned words ('무료', '이벤트', '할인', '특가' = 0).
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
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont
from playwright.sync_api import sync_playwright

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

STUDIO_DIR = Path(__file__).resolve().parent
REPO_ROOT = STUDIO_DIR.parent
ASSETS_DIR = STUDIO_DIR / "assets"
RAW_WAV_DIR = STUDIO_DIR / "output" / "_series_raw_wavs"
OUT_DIR = STUDIO_DIR / "output" / "ep16_v3_17s_wage_cliff_quiz_shorts"
WORK_DIR = STUDIO_DIR / "_work_ep16_v3_shorts"
FFMPEG_EXE = imageio_ffmpeg.get_ffmpeg_exe()

W, H = 1080, 1920
FPS = 30
SR = 44100

BANNED_WORDS = ("무료", "이벤트", "할인", "특가")

CUTS = [
    {
        "id": "ep16v3_c1_quiz0s",
        "photo": ASSETS_DIR / "v3_photo2_coffee_counter.jpg",
        "motion": ("zoom_in", 1.00, 1.11),
        "voice": (
            "일월 일일 시급 만 칠백 원! "
            "주 십사 점 오 시간 알바랑 주 십오 시간 알바, 일 년 쓰면 얼마 차이 날까요?"
        ),
        "subs": [
            (0.00, 0.45, "1월 1일 시급 10,700원 시행!", "주 14.5시간 vs 주 15시간 알바"),
            (0.45, 1.00, "딱 30분 더 썼을 뿐인데", "1년 뒤 통장에서 얼마 차이 날까?"),
        ],
    },
    {
        "id": "ep16v3_c2_396m_reveal",
        "photo": ASSETS_DIR / "v3_photo1_espresso_pour.jpg",
        "motion": ("pan_down", 1.08, 1.02),
        "voice": (
            "정답은 무려 삼백구십육만 원! "
            "딱 삼십 분 넘는 순간 주휴수당, 사대보험, 퇴직금 구십육만 원이 동시에 터지거든요."
        ),
        "subs": [
            (0.00, 0.44, "정답은 무려 연 +396만 원 차이!", "14.5h(816만) vs 15.0h(1,212만)"),
            (0.44, 1.00, "주휴수당 + 4대보험 + 퇴직금 96만 원이", "주 15시간 되는 순간 동시에 터집니다!"),
        ],
    },
    {
        "id": "ep16v3_c3_debate_loop",
        "photo": ASSETS_DIR / "v3_photo3_bistro_bokeh.jpg",
        "motion": ("zoom_in", 1.02, 1.12),
        "voice": (
            "요즘 주 십사 시간 쪼개기 알바만 뽑는 거, 사장님 탓일까요 제도 탓일까요? "
            "시간별 월급표는 프로필 링크, 부자생각 계산기!"
        ),
        "subs": [
            (0.00, 0.56, "주 14시간 쪼개기 알바, 누구 탓?", "1번 사장님 탓 vs 2번 제도 탓 (댓글!)"),
            (0.56, 1.00, "주 10~40시간 월급·퇴직금 조견표는", "프로필 링크 · 검색 [ 부자생각 계산기 ]"),
        ],
    },
]


def _assert_no_banned_words(extra_html: list[str]) -> None:
    for c in CUTS:
        for w in BANNED_WORDS:
            if w in c["voice"]:
                raise ValueError(f"Banned word {w} in {c['id']}")
            for _, _, l1, l2 in c["subs"]:
                if w in l1 or w in l2:
                    raise ValueError(f"Banned word {w} in {c['id']} sub")
    for h in extra_html:
        for w in BANNED_WORDS:
            if w in h:
                raise ValueError(f"Banned word {w} in overlay HTML")


def _font(size: int, bold: bool = True) -> ImageFont.FreeTypeFont:
    candidates = (
        [r"C:\Windows\Fonts\malgunbd.ttf", r"C:\Windows\Fonts\NanumGothicBold.ttf"]
        if bold
        else [r"C:\Windows\Fonts\malgun.ttf", r"C:\Windows\Fonts\NanumGothic.ttf"]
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
    comm = edge_tts.Communicate(text=text, voice="ko-KR-InJoonNeural", rate="+11%")
    await comm.save(str(out_mp3))


def make_cut_voice_wav(cut_id: str, text: str, work_dir: Path) -> tuple[Path, float]:
    from match_eq_voice_master import master_to_opening_reference

    RAW_WAV_DIR.mkdir(parents=True, exist_ok=True)
    raw_wav = RAW_WAV_DIR / f"{cut_id}_charon_raw.wav"
    out_wav = work_dir / f"{cut_id}_master.wav"

    used_charon = raw_wav.exists() and raw_wav.stat().st_size > 12000
    if not used_charon:
        api_key = _resolve_gemini_api_key()
        if api_key:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-tts:generateContent?key={api_key}"
            prompt_txt = (
                "Read the following Korean transcript aloud verbatim in a fast, punchy, confident, high-energy 30s Korean "
                "finance Shorts creator tone (snappy quiz hook, zero pause between sentences, crisp numbers):\n"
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
                            time.sleep(22 * attempt)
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
                    time.sleep(2.0)
                    break
                except Exception as exc:
                    print(f"  [TTS Notice] {cut_id} attempt {attempt}: {exc}")
                    time.sleep(3.5)

    # Zero-drag tight pad (0.05s) so total video stays ~17-18s and loops seamlessly!
    if used_charon:
        master_to_opening_reference(raw_wav, out_wav, pad_dur=0.05)
    else:
        tmp_mp3 = work_dir / f"{cut_id}_fb.mp3"
        asyncio.run(_fallback_edge_tts(text, tmp_mp3))
        master_to_opening_reference(tmp_mp3, out_wav, pad_dur=0.05)
        tmp_mp3.unlink(missing_ok=True)

    with wave.open(str(out_wav), "rb") as wf:
        dur = wf.getnframes() / float(wf.getframerate())
    return out_wav, dur


def prepare_cinema_plate(photo_path: Path) -> Image.Image:
    """Fits real 35mm photograph to 1240x2200 (headroom for 30fps handheld camera motion) + moody cinema dark grade."""
    src = Image.open(photo_path).convert("RGB")
    tw, th = int(W * 1.16), int(H * 1.16)
    scale = max(tw / src.width, th / src.height)
    nw, nh = int(round(src.width * scale)), int(round(src.height * scale))
    fitted = src.resize((nw, nh), Image.Resampling.LANCZOS)
    cx = (nw - tw) // 2
    cy = (nh - th) // 2
    plate = fitted.crop((cx, cy, cx + tw, cy + th))
    plate = plate.filter(ImageFilter.GaussianBlur(radius=1.6))
    plate = ImageEnhance.Brightness(plate).enhance(0.42)
    plate = ImageEnhance.Contrast(plate).enhance(1.18)
    plate = ImageEnhance.Color(plate).enhance(1.12)
    return plate


def render_moving_broll_frame(plate: Image.Image, u: float, mode: str, z0: float, z1: float, particles: list[tuple[float, float, float, float]]) -> Image.Image:
    """30fps smooth cinema camera movement + floating warm bokeh light dust + dark top/bottom gradient vignette."""
    pw, ph = plate.size
    z = z0 + (z1 - z0) * u
    cw = int(round(W / z))
    ch = int(round(H / z))
    cw = min(pw, max(400, cw))
    ch = min(ph, max(700, ch))

    # Handheld subtle organic drift
    drift_x = math.sin(u * math.pi * 1.6) * 18.0
    drift_y = (u - 0.5) * 70.0 if mode == "pan_down" else math.cos(u * math.pi * 1.4) * 16.0

    x0 = int(np.clip((pw - cw) * 0.5 + drift_x, 0, pw - cw))
    y0 = int(np.clip((ph - ch) * 0.5 + drift_y, 0, ph - ch))
    cropped = plate.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.Resampling.BILINEAR)

    rgba = cropped.convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov, "RGBA")

    # Floating warm bokeh light orbs (gives instant living video depth)
    for px, py, rad, spd in particles:
        yy = (py - u * spd * 220.0) % H
        xx = (px + math.sin(u * 4.0 + py * 0.01) * 22.0) % W
        dr.ellipse([xx - rad, yy - rad, xx + rad, yy + rad], fill=(253, 224, 71, 28))

    # Top & bottom readability cinema gradient
    arr = np.asarray(rgba, dtype=np.float32)
    ys = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None, None]
    vignette = 1.0 - 0.42 * (np.maximum(0.0, 0.30 - ys) / 0.30) - 0.55 * (np.maximum(0.0, ys - 0.62) / 0.38)
    arr[:, :, :3] *= vignette
    out = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    out.alpha_composite(ov)
    return out


OVERLAY_CSS = """
@import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css');
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  width: 1080px; height: 1920px; overflow: hidden; background: transparent;
  font-family: 'Pretendard', 'Malgun Gothic', sans-serif; color: #FFFFFF;
  position: relative; word-break: keep-all;
}
.safe-wrap { position: absolute; top: 96px; left: 66px; width: 876px; }
.kicker {
  display: inline-flex; align-items: center; gap: 10px;
  background: rgba(225, 29, 72, 0.92); color: #FFFFFF;
  font-size: 25px; font-weight: 900; padding: 10px 24px; border-radius: 999px;
  box-shadow: 0 10px 28px rgba(0,0,0,0.45); margin-bottom: 22px;
}
.big-q {
  font-size: 68px; font-weight: 900; line-height: 1.17; letter-spacing: -0.035em;
  text-shadow: 0 6px 26px rgba(0,0,0,0.88), 0 2px 6px rgba(0,0,0,0.95);
}
.ylw { color: #FACC15; }
.red { color: #FB7185; }
.grn { color: #34D399; }
.glass {
  margin-top: 34px;
  background: rgba(9, 14, 28, 0.84);
  border: 3px solid rgba(255, 255, 255, 0.24);
  border-radius: 32px; padding: 34px 36px;
  box-shadow: 0 26px 64px rgba(0,0,0,0.68);
}
"""


def overlay_cut1() -> str:
    return f"""<!DOCTYPE html><html lang="ko"><head><meta charset="UTF-8"><style>{OVERLAY_CSS}
    .quiz-grid {{ display: grid; gap: 20px; margin-top: 38px; }}
    .q-opt {{
      background: rgba(15, 23, 42, 0.88); border: 4px solid #60A5FA;
      border-radius: 26px; padding: 28px 32px;
      display: flex; justify-content: space-between; align-items: center;
      box-shadow: 0 20px 50px rgba(0,0,0,0.6);
    }}
    .q-opt.opt2 {{ border-color: #FACC15; background: rgba(30, 27, 75, 0.90); }}
    .qo-l {{ font-size: 36px; font-weight: 900; color: #F8FAFC; }}
    .qo-r {{ font-size: 52px; font-weight: 900; color: #60A5FA; }}
    .q-opt.opt2 .qo-r {{ color: #FACC15; }}
    .hint-bar {{
      margin-top: 26px; text-align: center; font-size: 29px; font-weight: 900;
      color: #FDE68A; text-shadow: 0 4px 16px rgba(0,0,0,0.9);
    }}
    </style></head><body>
      <div class="safe-wrap">
        <div class="kicker">2027. 1. 1. 시급 10,700원 시행 · 3초 퀴즈</div>
        <div class="big-q">알바 <span class="grn">주 14.5시간</span> vs <span class="red">15시간</span><br>1년 쓰면 <span class="ylw">얼마 차이</span> 날까?</div>
        <div class="quiz-grid">
          <div class="q-opt">
            <span class="qo-l">① 겨우 30분 차인데…</span>
            <span class="qo-r">연 35만 원?</span>
          </div>
          <div class="q-opt opt2">
            <span class="qo-l">② 법정 수당 다 터지면…</span>
            <span class="qo-r">연 396만 원?</span>
          </div>
        </div>
        <div class="hint-bar">▼ 정답 보고 현직 사장님들도 깜짝 놀랍니다</div>
      </div>
    </body></html>"""


def overlay_cut2() -> str:
    return f"""<!DOCTYPE html><html lang="ko"><head><meta charset="UTF-8"><style>{OVERLAY_CSS}
    .cmp-row {{
      display: flex; justify-content: space-between; align-items: center;
      padding: 22px 24px; border-radius: 20px; margin-bottom: 16px;
      background: rgba(30, 41, 59, 0.85); border: 2.5px solid #475569;
    }}
    .cmp-row.danger {{ background: rgba(69, 10, 10, 0.90); border: 3.5px solid #FB7185; }}
    .cl-title {{ font-size: 33px; font-weight: 900; display: block; }}
    .cl-sub {{ font-size: 22px; font-weight: 700; color: #CBD5E1; margin-top: 4px; display: block; }}
    .cr-val {{ font-size: 48px; font-weight: 900; font-variant-numeric: tabular-nums; }}
    .boom-box {{
      margin-top: 12px; background: #FACC15; color: #0F172A;
      border-radius: 22px; padding: 24px 28px; text-align: center;
    }}
    .bb-sm {{ font-size: 25px; font-weight: 900; display: block; margin-bottom: 4px; }}
    .bb-lg {{ font-size: 52px; font-weight: 900; letter-spacing: -0.03em; }}
    </style></head><body>
      <div class="safe-wrap">
        <div class="kicker">2027 고용노동부 확정 고시 실측</div>
        <div class="big-q">딱 <span class="red">30분</span> 넘겼을 뿐인데<br>1년에 <span class="ylw">396만 원</span> 더 나갑니다!</div>
        <div class="glass">
          <div class="cmp-row">
            <div>
              <span class="cl-title grn">주 14.5시간 (초단시간)</span>
              <span class="cl-sub">주휴수당 0원 · 국민/건보 0원 · 퇴직금 0원</span>
            </div>
            <span class="cr-val grn">816만 원</span>
          </div>
          <div class="cmp-row danger">
            <div>
              <span class="cl-title red">주 15.0시간 (+30분)</span>
              <span class="cl-sub">주휴+4대보험(+300만) + 퇴직금(+96만) 동시 폭발</span>
            </div>
            <span class="cr-val ylw">1,212만 원</span>
          </div>
          <div class="boom-box">
            <span class="bb-sm">주 30분 차이가 만든 1년 인건비 절벽</span>
            <span class="bb-lg">1인당 연 +396만 원 격차!</span>
          </div>
        </div>
      </div>
    </body></html>"""


def overlay_cut3() -> str:
    return f"""<!DOCTYPE html><html lang="ko"><head><meta charset="UTF-8"><style>{OVERLAY_CSS}
    .vs-card {{
      border-radius: 24px; padding: 24px 28px; margin-bottom: 16px;
      display: flex; align-items: center; gap: 22px;
    }}
    .vs1 {{ background: rgba(30, 27, 75, 0.92); border: 3.5px solid #818CF8; }}
    .vs2 {{ background: rgba(69, 10, 10, 0.92); border: 3.5px solid #FB7185; }}
    .tag {{
      background: #6366F1; color: #FFF; font-size: 34px; font-weight: 900;
      padding: 14px 22px; border-radius: 18px; flex-shrink: 0;
    }}
    .vs2 .tag {{ background: #E11D48; }}
    .vt {{ font-size: 33px; font-weight: 900; line-height: 1.28; }}
    .cta-pill {{
      margin-top: 22px; background: #FFFDF9; color: #0F172A;
      border-radius: 28px; padding: 24px 28px; border: 5px solid #34D399;
      text-align: center; box-shadow: 0 20px 50px rgba(0,0,0,0.65);
    }}
    .cp-1 {{ font-size: 23px; font-weight: 900; color: #059669; margin-bottom: 8px; }}
    .cp-2 {{
      background: #0F172A; color: #FACC15; font-size: 38px; font-weight: 900;
      padding: 14px 24px; border-radius: 999px; display: inline-block;
    }}
    .cp-3 {{ font-size: 22px; font-weight: 800; color: #334155; margin-top: 8px; }}
    </style></head><body>
      <div class="safe-wrap">
        <div class="kicker">댓글 투표 · 사장님 vs 알바생</div>
        <div class="big-q">주 14시간 <span class="ylw">쪼개기 알바</span>,<br>솔직히 <span class="red">누구 탓</span>일까요?</div>
        <div class="glass" style="padding: 26px 28px;">
          <div class="vs-card vs1">
            <span class="tag">1번</span>
            <span class="vt">“치사하게 30분 깎아서<br>수당 안 주는 사장님 탓!”</span>
          </div>
          <div class="vs-card vs2">
            <span class="tag">2번</span>
            <span class="vt">“30분에 396만 원 뛰게 만든<br>주휴·퇴직금 제도 탓!”</span>
          </div>
          <div class="cta-pill">
            <div class="cp-1">주 10~40시간 전체 월급 · 주휴 · 퇴직금 조견표</div>
            <div class="cp-2">검색창 : 부자생각 계산기</div>
            <div class="cp-3">또는 아래 채널 프로필 링크 1클릭 접속!</div>
          </div>
        </div>
      </div>
    </body></html>"""


def draw_punch_subtitle(frame_rgba: Image.Image, l1: str, l2: str) -> Image.Image:
    dr = ImageDraw.Draw(frame_rgba, "RGBA")
    x0, y0, x1, y1 = 66, 1368, 942, 1528
    dr.rounded_rectangle([x0, y0 + 6, x1, y1 + 6], radius=26, fill=(0, 0, 0, 165))
    dr.rounded_rectangle([x0, y0, x1, y1], radius=26, fill=(9, 14, 28, 238), outline=(250, 204, 21, 240), width=4)
    f1 = _font(35, True)
    f2 = _font(37, True)
    cx = (x0 + x1) // 2
    b1 = dr.textbbox((0, 0), l1, font=f1)
    dr.text((cx - (b1[2] - b1[0]) // 2, y0 + 22), l1, font=f1, fill=(248, 250, 252, 255))
    b2 = dr.textbbox((0, 0), l2, font=f2)
    dr.text((cx - (b2[2] - b2[0]) // 2, y0 + 80), l2, font=f2, fill=(52, 211, 153, 255))
    return frame_rgba.convert("RGB")


def sfx_whoosh_hit(dur_sec: float = 0.24) -> np.ndarray:
    n = int(round(dur_sec * SR))
    t = np.arange(n, dtype=np.float32) / SR
    hit = np.sin(2.0 * np.pi * (82.0 + 110.0 * np.exp(-t * 45.0)) * t) * np.exp(-t * 17.0) * 0.25
    snap = np.sin(2.0 * np.pi * 2100.0 * t) * np.exp(-t * 75.0) * 0.11
    m = hit + snap
    return np.column_stack([m * 0.97, m * 1.03]).astype(np.float32)


def synth_fast_ticking_bgm(total_dur: float) -> np.ndarray:
    """124 BPM high-retention quiz-clock & bass pulse BGM."""
    total_n = int(round((total_dur + 0.4) * SR))
    st = np.zeros((total_n, 2), dtype=np.float32)
    beat = 60.0 / 124.0
    roots = [110.0, 130.81, 98.0, 87.31]
    idx = 0
    t_cur = 0.0
    while t_cur < total_dur:
        hz = roots[(idx // 4) % len(roots)]
        dur = min(beat * 0.90, total_dur - t_cur)
        if dur <= 0.02:
            break
        n = int(round(dur * SR))
        t = np.arange(n, dtype=np.float32) / SR
        bass = np.sin(2.0 * np.pi * hz * t) * np.minimum(1.0, t / 0.01) * np.exp(-t * 5.8) * 0.075
        tick_f = 1600.0 if idx % 2 == 0 else 1200.0
        tick = np.sin(2.0 * np.pi * tick_f * t) * np.exp(-t * 55.0) * 0.032
        s0 = int(round(t_cur * SR))
        seg = min(n, total_n - s0)
        st[s0 : s0 + seg, 0] += bass[:seg] + tick[:seg] * 0.9
        st[s0 : s0 + seg, 1] += bass[:seg] + tick[:seg] * 1.1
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


def build_ep16_v3() -> Path:
    htmls = [overlay_cut1(), overlay_cut2(), overlay_cut3()]
    _assert_no_banned_words(htmls)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    WORK_DIR.mkdir(parents=True, exist_ok=True)

    cut_vos: list[tuple[Path, float]] = []
    for c in CUTS:
        vo_wav, vo_dur = make_cut_voice_wav(c["id"], c["voice"], WORK_DIR)
        cut_vos.append((vo_wav, vo_dur))
        print(f"[VO v3] {c['id']} -> {vo_dur:.2f}s")

    overlays: list[Image.Image] = []
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        for idx, h_str in enumerate(htmls):
            ov_p = WORK_DIR / f"ov_c{idx+1}.png"
            pg.set_content(h_str, wait_until="networkidle")
            pg.screenshot(path=str(ov_p), type="png", omit_background=True)
            overlays.append(Image.open(ov_p).convert("RGBA"))
        b.close()

    plates = [prepare_cinema_plate(c["photo"]) for c in CUTS]
    rng = np.random.default_rng(2027)
    particles = [
        (float(rng.uniform(60, W - 60)), float(rng.uniform(0, H)), float(rng.uniform(8, 26)), float(rng.uniform(0.4, 1.2)))
        for _ in range(18)
    ]

    cut_frames = [max(30, int(round((dur + 0.04) * FPS))) for _, dur in cut_vos]
    cut_durs = [nf / float(FPS) for nf in cut_frames]
    total_frames = sum(cut_frames)
    total_dur = total_frames / float(FPS)

    silent_mp4 = WORK_DIR / "ep16_v3_silent.mp4"
    p_c1 = OUT_DIR / "BOOZATHINK_EP16_v3_Preview_Cut1_Quiz.png"
    p_c2 = OUT_DIR / "BOOZATHINK_EP16_v3_Preview_Cut2_Reveal.png"
    p_c3 = OUT_DIR / "BOOZATHINK_EP16_v3_Preview_Cut3_Debate.png"
    cover_png = OUT_DIR / "BOOZATHINK_EP16_v3_Cover_1080x1920.png"

    cmd_vid = [
        FFMPEG_EXE, "-y",
        "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
        "-pix_fmt", "yuv420p", str(silent_mp4),
    ]
    proc = subprocess.Popen(cmd_vid, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    hit_times: list[float] = [0.02]
    t_off = 0.0

    for c_idx, c in enumerate(CUTS):
        nf = cut_frames[c_idx]
        cdur = cut_durs[c_idx]
        if c_idx > 0:
            hit_times.append(t_off + 0.01)
        m_mode, z0, z1 = c["motion"]

        for fn in range(nf):
            u = fn / float(max(1, nf - 1))
            bg_rgba = render_moving_broll_frame(plates[c_idx], u, m_mode, z0, z1, particles)
            bg_rgba.alpha_composite(overlays[c_idx])

            sub_l1, sub_l2 = c["subs"][-1][2], c["subs"][-1][3]
            for s_lo, s_hi, l1, l2 in c["subs"]:
                if s_lo <= u <= s_hi:
                    sub_l1, sub_l2 = l1, l2
                    break

            frame = draw_punch_subtitle(bg_rgba, sub_l1, sub_l2)
            gp = (t_off + fn / float(FPS)) / total_dur
            ImageDraw.Draw(frame).rectangle([0, 0, int(W * gp), 10], fill=(250, 204, 21))

            if c_idx == 0 and fn == 0:
                frame.save(p_c1, format="PNG")
                frame.save(cover_png, format="PNG")
            if c_idx == 1 and fn == int(nf * 0.5):
                frame.save(p_c2, format="PNG")
            if c_idx == 2 and fn == int(nf * 0.65):
                frame.save(p_c3, format="PNG")

            proc.stdin.write(frame.tobytes())

        t_off += cdur

    proc.stdin.close()
    proc.wait()

    master_st = synth_fast_ticking_bgm(total_dur)
    t_cur = 0.0
    for c_idx, (vo_wav, _) in enumerate(cut_vos):
        vo_st = read_stereo_wav_float(vo_wav) * 1.05
        s0 = int(round(t_cur * SR))
        seg = min(len(vo_st), len(master_st) - s0)
        if seg > 0:
            master_st[s0 : s0 + seg] += vo_st[:seg]
        t_cur += cut_durs[c_idx]

    hit_st = sfx_whoosh_hit()
    for ht in hit_times:
        s0 = int(round(ht * SR))
        seg = min(len(hit_st), len(master_st) - s0)
        if seg > 0:
            master_st[s0 : s0 + seg] += hit_st[:seg]

    master_wav = WORK_DIR / "ep16_v3_master.wav"
    write_stereo_wav(master_wav, master_st)

    final_mp4 = OUT_DIR / "BOOZATHINK_EP16_v3_17s_WageCliff_Quiz_Shorts.mp4"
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
    print(f"[EP16_v3 DONE] {final_mp4} ({final_mp4.stat().st_size:,} bytes, {total_dur:.2f}s, {FPS}fps)")
    return final_mp4


if __name__ == "__main__":
    build_ep16_v3()
