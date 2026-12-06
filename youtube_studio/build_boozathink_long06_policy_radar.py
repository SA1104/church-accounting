# -*- coding: utf-8 -*-
"""
BOOZA THINK (부자생각) — Year-End Before-vs-After Policy & Rate Comparison 16:9 Main Episode Builder (`Long06`)
==============================================================================================================
- Unified Topic (`2026-12-03`, paired with 9:16 `EP09` Shorts):
  〈12월 31일 지나면 못 바꿉니다 — 예전 기준인 줄 알고 가만히 뒀다가 연 283만 원 놓치는 바뀐 사업자 제도 3가지〉
- Distinct Visual & Editorial Format: Intuitive "Past Standard vs Present Reformed Standard (과거 기준 vs 현재 기준 직관 대조)"
  100% synced with `https://boozathink.com/policy-radar` & `facts.js` / `rates.js` (`2026-12-03`):
  * 변화 1 (노란우산 소득공제 한도 상향): 4천만 이하 500만→600만, 4천~6천만 300만→500만(+200만↑), 법인 대표 총급여 7천만→8천만 완화!
    순이익 5,500만 원(세율 26.4%) 사장님이 12월 31일 전 500만 원 채우면 종소세 절세액 79.2만 → 132만 원 (+52.8만 원 추가 환급!)
  * 변화 2 (기준금리 3.25% & 소진공 일반자금 4.72% vs 연 4.50% 고정 대환 역전):
    한국은행 기준금리 3.25%·소진공 4분기 일반안정 4.72%(4.12%+0.6%p) 시대에 오히려 저금리 대환대출(연 4.50% 고정·최대 5,000만·10년 분할)이 더 낮은 역전 현상!
    연 8.5% 사업자대출 5,000만 원 전환 시 연 이자 425만 → 225만 원 (+200만 원 절감!) + 지역신보 중도상환수수료 면제 전환보증 & 폐업 15년 분할(보증료 정부 지원) 안내.
  * 변화 3 (영세 배달·택배비 최대 30만 원 신규 현금성 지원 + 카드 0.4% 차액 소급 환급):
    직전 연매출 1억 400만 원 미만 소상공인 대상 업체당 최대 30만 원 지원 — 배달 음식점(무증빙 신속지급)뿐 아니라 택배 보내는 스마트스토어·쿠팡 셀러(운송장 확인지급)도 대상!
    순마진 10% 매장에서 30만 원 보전 = 매출 300만 원 추가 달성 효과!
  * 종합 합산 (Scene 4): 52.8만 + 200만 + 30만 = 연간 282만 8,000원 현금 방어 + `boozathink.com/policy-radar` 5초 전후 비교 안내!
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
OUT_DIR = STUDIO_DIR / "output" / "long06_policy_radar"
RAW_WAV_DIR = OUT_DIR / "_raw_wavs"
ART_DIR = Path(r"C:\Users\new-s\.gemini\antigravity\brain\b2b2a393-7c08-4108-b056-d470e6bacf61")
FFMPEG_EXE = imageio_ffmpeg.get_ffmpeg_exe()
SR = intro_lib.SR
FPS = intro_lib.FPS

LONG06_NAV_LABELS = [
    ("01", "노란우산 한도상향"),
    ("02", "4.5% 금리역전 대환"),
    ("03", "배달·택배 30만원"),
    ("04", "과거vs현재 5초비교"),
]

SCENES = [
    {
        "id": "long06_s01_umbrella",
        "asset": ASSETS_DIR / "long06_s01_umbrella_before_after.jpg",
        "kicker": "과거 vs 현재 비교 01 · 12월 31일 넘기면 끝! 노란우산 소득공제 한도 ‘최대 +200만 원’ 상향",
        "headline": "예전 한도인 줄 알고 그대로 두셨나요? 바뀐 한도 채우면 5월 세금이 53만 원 더 줄어듭니다",
        "card_a": "과거 기준 (예전 한도 그대로 자동이체 방치)",
        "card_b": "현재 개편 기준 (최대 600만 · 4~6천 구간 500만!)",
        "cap_first": "순이익 4,000만~6,000만 원 구간 사장님은 과거에 연 300만 원까지만 소득공제가 적용되었습니다.",
        "cap_second": "개편 후 연 500만 원까지 공제 한도가 올라, 12월 말 전 채우면 세금이 79만 원에서 132만 원으로 깎입니다!",
        "voice": (
            "장사하시느라 바빠서 뉴스 한 줄 못 챙겨 보신 사장님들, 십이 월 삼십일 일이 지나기 전에 딱 세 가지만 점검해 보세요! "
            "법과 금리 기준이 이미 바뀌었는데 예전 생각대로 가만히 두면, 매출은 똑같이 올려놓고도 일 년에 이백팔십만 원 넘는 현금을 그냥 놓치게 됩니다. "
            "오늘 부자생각에서는 과거 기준과 현재 바뀐 기준을 화면 양쪽에 나란히 놓고 원 단위로 비교해 드리겠습니다. "
            "첫 번째 변화는 십이 월 말로 마감되는 노란우산공제 한도 상향입니다! "
            "사천만 원 이하 구간은 오백만 원에서 육백만 원으로 올랐고, 특히 변화 폭이 가장 큰 사천만 원에서 육천만 원 사이 사장님은 예전엔 연 삼백만 원까지만 공제됐지만 지금은 오백만 원까지 무려 이백만 원이나 한도가 늘었습니다! "
            "순이익 오천오백만 원인 사장님이 늘어난 오백만 원 한도를 십이 월 안에 추가 납입으로 채우면 내년 오 월 종합소득세 절세액이 칠십구만 이천 원에서 백삼십이만 원으로, 앉은 자리에서 오십이만 팔천 원을 더 돌려받습니다. "
            "단, 급전이 필요해 중도 해지하면 기타소득세가 부과되니 여유 현금 안에서만 채우시는 게 핵심입니다!"
        ),
    },
    {
        "id": "long06_s02_rate",
        "asset": ASSETS_DIR / "long06_s02_rate_inversion_defense.jpg",
        "kicker": "과거 vs 현재 비교 02 · 기준금리 3.25% & 소진공 일반자금 4.72% 시대에 나타난 ‘4.50% 고정대환’ 역전!",
        "headline": "일반 정책자금이 4.72%인데 대환대출은 4.50% 고정! 고금리 5,000만 원 바꾸면 연 200만 원 절감",
        "card_a": "변동금리 현실 (기준금리 3.25% · 일반자금 4.72%)",
        "card_b": "금리 역전 해법 (연 4.50% 고정대환 + 전환·15년 특례)",
        "cap_first": "한국은행 기준금리가 3.25%로 오르면서 소진공 4분기 일반 정책자금 금리도 연 4.72% 수준까지 올라왔습니다.",
        "cap_second": "반면 연 7% 이상 대출을 바꿔주는 저금리 대환은 연 4.50% 고정이라 5,000만 원 전환 시 연 200만 원 아낍니다!",
        "voice": (
            "두 번째 변화는 기준금리 삼점이오 퍼센트 시대에 벌어진 놀라운 금리 역전 현상입니다! "
            "예전 이점칠오 퍼센트 시절 생각하고 언젠가 금리가 내려가겠지 하며 연 팔점오 퍼센트 변동금리 대출 오천만 원을 그대로 두면 일 년 이자만 사백이십오만 원이 빠져나갑니다. "
            "심지어 지금은 사분기 소진공 일반경영안정자금 기본 금리도 연 사점칠이 퍼센트인데요, "
            "정작 연 칠 퍼센트 이상 고금리 사업자대출을 갈아타는 소상공인 저금리 대환대출은 기업당 오천만 원까지 연 사점오영 퍼센트 고정금리로 묶여 있습니다! "
            "일반 변동 정책자금보다 오히려 고정 대환 금리가 더 낮은 역전 구간이 열린 겁니다. 오천만 원을 팔점오에서 사점오 고정으로 바꾸면 첫해에만 이백만 원을 아낍니다! "
            "여기에 보증재단 원금 상환이 버거운 정상 매장에는 중도상환수수료가 면제되는 전환보증이 새로 생겼고, 부득이하게 폐업하는 성실상환 사장님은 상환 기간이 종전 칠 년에서 최대 십오 년으로 두 배 넘게 늘어나고 보증료까지 정부가 전액 지원합니다!"
        ),
    },
    {
        "id": "long06_s03_delivery",
        "asset": ASSETS_DIR / "long06_s03_delivery_parcel_300k.jpg",
        "kicker": "과거 vs 현재 비교 03 · 식당 배달비만 주는 줄 알았던 ‘30만 원 신규 지원’, 택배 보내는 셀러도 대상!",
        "headline": "연매출 1억 400만 원 미만이면 배달 음식점도, 택배 부치는 쇼핑몰 셀러도 최대 30만 원 보전!",
        "card_a": "과거 기준 & 흔한 오해 (“식당만 주는 거 아니야?”)",
        "card_b": "현재 신규 기준 (식당 신속지급 · 택배셀러 확인지급!)",
        "cap_first": "예전에는 배달앱 라이더 비용이나 쇼핑몰 택배 발송비에 대한 정부 직접 보조금이 전혀 없었습니다.",
        "cap_second": "현재 연매출 1억 400만 원 미만이면 식당뿐 아니라 일반 택배 셀러도 최대 30만 원을 지원받습니다!",
        "voice": (
            "세 번째 변화는 온라인 쇼핑몰 사장님들이 절반 넘게 놓치고 계신 영세 소상공인 배달 택배비 삼십만 원 신규 지원입니다! "
            "이름 때문에 배달 음식점만 받는 줄 아시는데요, 직전 연매출 일억 사백만 원 미만인 영세 소상공인이라면 스마트스토어나 쿠팡에서 일반 택배로 물건을 보내는 셀러분들도 똑같이 최대 삼십만 원 대상입니다! "
            "배달의민족이나 쿠팡이츠를 쓰는 외식업 매장은 서류 낼 것도 없이 사업자번호만 입력하면 신속지급으로 들어가고, "
            "우체국이나 대한통운, 한진택배를 쓰시는 셀러분들은 택배 정산내역서나 운송장만 올리면 확인지급으로 삼십만 원을 돌려받습니다. "
            "순마진 십 퍼센트 매장에서 현금 삼십만 원은 매출 삼백만 원어치를 더 판 것과 똑같은 순이익 효과입니다! "
            "아울러 창업한 지 육 개월 지난 사장님이라면 초기에 이 퍼센트대로 더 냈던 카드 수수료가 영세 우대율 영점사 퍼센트로 소급돼 통장으로 환급됐는지도 여신금융협회 통합조회 사이트에서 꼭 함께 확인하세요!"
        ),
    },
    {
        "id": "long06_s04_radar",
        "asset": ASSETS_DIR / "long06_s04_total_radar_check.jpg",
        "kicker": "과거 vs 현재 비교 04 · 매출 1원 안 늘리고 연 283만 원 지키는 공식 — 내 매장 조건 5초 대입!",
        "headline": "내 대출·순이익·알바 인원을 넣으면 과거 기준 vs 현재 기준 차이를 5초 만에 보여드립니다",
        "card_a": "오늘 확인한 3대 변화 연간 현금 효과 합산",
        "card_b": "부자생각 ‘정책·금리 변화 레이더’ (/policy-radar)",
        "cap_first": "노란우산 추가 절세 52.8만 원, 4.5% 대환 200만 원, 배달·택배비 30만 원을 합치면 연 282.8만 원입니다!",
        "cap_second": "검색창에 ‘부자생각’을 쳐서 정책·금리 변화 레이더에 내 매장 조건을 넣고 5초 만에 비교해 보세요!",
        "voice": (
            "정리해 볼까요? 오늘 비교한 세 가지만 제때 챙겨도 노란우산 상향 추가 절세 오십이만 팔천 원, 사점오 퍼센트 고정 대환 이백만 원, 배달 택배비 지원 삼십만 원까지 매출을 단 일 원도 억지로 늘리지 않고 일 년 순현금 이백팔십이만 팔천 원을 지킬 수 있습니다! "
            "여기에 당장 내년 일 월 일 일부터 최저시급 만 칠백 원과 국민연금 십 퍼센트 인상이 동시에 시행되기 때문에 십이 월 안에 알바 근무표까지 미리 점검해 두셔야 합니다. "
            "내 가게 조건에서는 과거 기준과 현재 기준 차이가 정확히 몇 원이나 나는지 궁금하시다면 지금 검색창에 부자생각을 검색해 보세요. "
            "새로 오픈한 정책 금리 변화 레이더 화면에서 내 대출 잔액과 순이익, 직원 수 슬라이더만 움직이면 바뀐 제도로 아끼는 현금을 오 초 만에 한눈에 확인하실 수 있습니다!"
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
    intro_lib.STEP_NAV_LABELS = LONG06_NAV_LABELS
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
    t_f1 = "정책·금리 과거vs현재 레이더"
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
            st_lbl = "과거 → 현재 개편 비교"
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
            t1 = "부자생각  ·  boozathink.com/policy-radar"
            f1 = intro_lib._font(33, True)
            dr.text((cx - dr.textlength(t1, font=f1) / 2, by0 + 20), t1, font=f1, fill=(255, 255, 255, 255))

        if p > 0.46:
            sp2 = min(1.0, (p - 0.46) / 0.25)
            t2 = "사업자 정책 · 대출금리 변화 레이더 — 과거 기준 vs 현재 기준 5초 대조"
            f2 = intro_lib._font(27, True)
            dr.text((cx - dr.textlength(t2, font=f2) / 2, by0 + 106), t2, font=f2, fill=(5, 150, 105, int(255 * sp2)))

    return canvas.convert("RGB")


def render_hook_thumbnail_1280x720(brush_white_mint: Image.Image, out_jpg: Path) -> Path:
    """High-CTR Year-End Before-vs-After Policy & Rate Thumbnail (1280x720, ZERO spam words)."""
    buf_logo = io.BytesIO()
    brush_white_mint.save(buf_logo, format="PNG")
    logo_b64 = base64.b64encode(buf_logo.getvalue()).decode("ascii")

    s1_img = Image.open(ASSETS_DIR / "ep09_s1_yearend_gap_shock.jpg").convert("RGB").crop((68, 210, 956, 730))
    buf_art = io.BytesIO()
    s1_img.save(buf_art, format="JPEG", quality=95)
    art_b64 = base64.b64encode(buf_art.getvalue()).decode("ascii")

    html = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="UTF-8"><style>
    @import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css');
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      width: 1280px; height: 720px; overflow: hidden; position: relative;
      background: linear-gradient(114deg, #0f172a 0%, #172554 55.5%, #ecfdf5 55.7%, #ecfdf5 100%);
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
      font-size: 51px; font-weight: 900; color: #ffffff; line-height: 1.18; letter-spacing: -0.03em;
      text-shadow: 0 6px 20px rgba(0, 0, 0, 0.45); word-break: keep-all;
    }}
    .main-h .q {{ color: #93c5fd; font-size: 40px; display: block; margin-bottom: 6px; }}
    .main-h .shock {{ color: #fde047; display: block; margin-top: 4px; }}
    .sim-strip {{
      background: rgba(255, 255, 255, 0.96); color: #1e3a8a; border-radius: 18px;
      padding: 13px 22px; font-size: 21.5px; font-weight: 900; box-shadow: 0 10px 24px rgba(15, 23, 42, 0.28);
    }}
    .cta {{
      background: #059669; color: #ffffff; border: 3px solid #a7f3d0; border-radius: 999px;
      padding: 12px 28px; font-size: 23.5px; font-weight: 900;
    }}
    .right-pad {{
      width: 478px; height: 630px; background: #ffffff; border: 4.5px solid #059669;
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
      background: #dbeafe; color: #1e40af; border: 2.5px solid #93c5fd;
      border-radius: 16px; padding: 10px 18px; font-size: 21px; font-weight: 900;
    }}
    </style></head><body>
      <div class="left">
        <div class="brand-row">
          <img src="data:image/png;base64,{logo_b64}" />
          <span class="b-pill">12월 31일 마감 전 필독</span>
        </div>
        <div class="main-h">
          <span class="q">예전 기준인 줄 알고 두셨나요?</span>
          바뀐 제도 딱 3가지로
          <span class="shock">연 283만 원 갈립니다!</span>
        </div>
        <div class="sim-strip">노란우산 600만 · 4.5% 고정대환 역전 · 배달택배 30만</div>
        <div class="cta">과거 vs 현재 5초 비교 ▶ boozathink.com</div>
      </div>
      <div class="right-pad">
        <div class="r-top">과거 방치 vs 현재 개편!</div>
        <img src="data:image/jpeg;base64,{art_b64}" />
        <div class="r-bot">식당도 · 쇼핑몰 셀러도 즉시 확인</div>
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
    print("[1/5] Synthesizing 4 Before-vs-After Scene Voiceovers (Locked to 1.06x Opening Host Reference)...")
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
                intro_lib.sfx_fast_pen_flurry(dur_p, seed=980 + idx_sc * 37 + int(off_t * 10)),
                gain=0.42,
            )

    intro_lib.mix_into(master_st, t0_b1, intro_lib.sfx_mid_brand_flash(d_bump1), gain=0.92)
    intro_lib.mix_into(master_st, t0_mid, intro_lib.sfx_mid_brand_flash(d_mid), gain=0.96)
    intro_lib.mix_into(master_st, t0_b3, intro_lib.sfx_mid_brand_flash(d_bump3), gain=0.92)
    intro_lib.mix_into(master_st, t0_fin - 0.04, intro_lib.sfx_finale_boozathink_chime(d_fin), gain=0.96)

    master_wav = OUT_DIR / "_long06_master_mix.wav"
    intro_lib.write_stereo_wav(master_wav, master_st)

    print("[3/5] Streaming 4 Live-Sketch 16:9 Before-vs-After Scenes + Stingers + Finale to H.264 MP4...")
    mp4_out = OUT_DIR / "BOOZATHINK_Long06_Policy_Radar_16x9_1080p.mp4"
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
        (n_b1, "부자생각  ·  변화 ② 일반자금보다 싼 4.5% 고정대환"),
        (n_mid, "부자생각  ·  변화 ③ 식당·택배셀러 30만 원 지원"),
        (n_b3, "부자생각  ·  내 매장 과거 vs 현재 5초 대조"),
    ]
    for idx, sc in enumerate(SCENES):
        p_out = None
        p_rat = 0.5
        if idx == 0:
            p_out = OUT_DIR / "Preview_Long06_Scene1.png"
            p_rat = 0.88
        elif idx == 1:
            p_out = OUT_DIR / "Preview_Long06_Scene2.png"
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
        OUT_DIR / "BOOZATHINK_Long06_Policy_Radar_Thumbnail_1280x720.jpg",
    )

    shutil.copy2(thumb_jpg, ART_DIR / thumb_jpg.name)
    for pv in ("Preview_Long06_Scene1.png", "Preview_Long06_Scene2.png"):
        pvp = OUT_DIR / pv
        if pvp.exists():
            shutil.copy2(pvp, ART_DIR / pv)

    for w_p in tmp_wavs:
        w_p.unlink(missing_ok=True)
    master_wav.unlink(missing_ok=True)

    print(
        f"[LONG06 DONE] {mp4_out} ({mp4_out.stat().st_size:,} bytes, {total_dur:.2f}s) | "
        f"Thumb ({thumb_jpg.stat().st_size:,} bytes)"
    )


if __name__ == "__main__":
    main()
