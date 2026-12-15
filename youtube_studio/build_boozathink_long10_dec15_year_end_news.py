# -*- coding: utf-8 -*-
"""
BOOZA THINK (부자생각) — Mid-December 2026 Hot News Tie-In 16:9 Main Episode Builder (`Long10`)
===============================================================================================
- Unified Topic (`2026-12-15`, paired with 9:16 `EP13` Shorts):
  〈12월 국회에서 막 뒤집혔습니다! — 12월 31일 놓치면 소멸하는 ‘바우처 25만 원’부터 반토막 위기 넘긴 ‘부가세 1,000만 원 공제’, 무산된 ‘배달 15% 상한제’ 새해 생존 공식까지〉
- 100% synced with `https://boozathink.com/policy-radar` (`2026-12-15`, 11 items), `E.vatIncome`, and `E.delivery`:
  * 이슈 1 (중기부 수정공고 제2026-673호 · 12월 31일 마감 연장 & 올해 종료):
    당초 12월 18일 마감이던 〈소상공인 경영안정 바우처 25만 원〉(2025 연매출 1억 400만 미만)이 12월 31일 신청 마감 · 2027년 2월 26일 사용기한으로 긴급 연장!
    전기·도시가스·수도·4대보험료·사업용 차량 주유비 카드 결제 시 자동 차감. 미신청 영세 배달·택배비 30만 원까지 챙기면 연말 보름 안에 현금 55만 원(순마진 10% 매장 매출 550만 원 효과) 방어!
  * 이슈 2 (12월 국회 본회의 극적 통과 · 1월 25일 부가세 확정신고 직결):
    정부 원안에서 반토막(1.2% · 500만 원) 나려던 〈신용카드 매출 세액공제〉가 현행 1.3% · 연 1,000만 원 한도 그대로 2027년 말까지 극적 연장(연매출 8.5억 매장 매년 최대 500만 원 방어, 4억 매장 494만 원 차감)!
    일몰 위기였던 〈음식점 의제매입세액공제 우대율〉도 연매출 4억 이하 9/109 그대로 2028년 말까지 2년 연장(면세 식자재 연 1.2억 계산서 매입 시 991만 원 공제 vs 무증빙 현금 거래 시 0원 경고)!
  * 이슈 3 (12월 정기국회 ‘배달 수수료 15% 상한제’ 최종 무산 & 반기 폐업 62.4만 건 한파 속 자력 생존):
    정무위 계류 15% 상한제 법안 3건 연내 입법 무산 → 새해 1월 1일 실질 시급 14,271원과 상생요금제(1구간 7.8%+배달비 3,400원) 동시 직면!
    16,000원 단품 주문 시 앱 공제만 5,128원(32.1%) 빠져 건당 3,817원 → 사이드 결합 25,000원 세트로 개편 시 배달비 비중이 21.3%→13.6%로 급감해 건당 남는 돈 7,877원(2배↑)!
  * 실천 가이드 (Scene 4): 12월 31일 전 사장님 3단계 체크리스트 & `boozathink.com/policy-radar` 과거 vs 12월 확정 기준 5초 대조!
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
OUT_DIR = STUDIO_DIR / "output" / "long10_dec15_year_end_news"
RAW_WAV_DIR = OUT_DIR / "_raw_wavs"
ART_DIR = Path(r"C:\Users\new-s\.gemini\antigravity\brain\b2b2a393-7c08-4108-b056-d470e6bacf61")
FFMPEG_EXE = imageio_ffmpeg.get_ffmpeg_exe()
SR = intro_lib.SR
FPS = intro_lib.FPS

LONG10_NAV_LABELS = [
    ("01", "바우처 25만 연말마감"),
    ("02", "국회 부가세 1천만사수"),
    ("03", "배달상한 무산 생존법"),
    ("04", "12.31 전 3대 점검표"),
]

SCENES = [
    {
        "id": "long10_s01_voucher",
        "asset": ASSETS_DIR / "long10_s01_voucher_250k_dec31.jpg",
        "kicker": "12월 긴급 이슈 01 · 중기부 수정공고(제2026-673호) 소상공인 경영안정 바우처 25만 원 12월 31일 마감 연장!",
        "headline": "올해를 끝으로 완전히 사라집니다! 연매출 1억 400만 원 미만 사장님이 보름 안에 챙겨야 할 55만 원",
        "card_a": "놓치면 0원 소멸 (올해로 단기 바우처 종료!)",
        "card_b": "12월 수정공고 확정 (12.31 신청 · 내년 2월 사용!)",
        "cap_first": "내년도 예산 개편으로 전기·가스·4대보험을 덜어주던 경영안정 바우처 25만 원은 올해를 끝으로 종료됩니다.",
        "cap_second": "신청 마감이 12월 31일로, 사용 기한이 내년 2월 26일로 연장됐으니 배달·택배 30만 원과 함께 꼭 챙기세요!",
        "voice": (
            "장사하시느라 연말 뉴스 놓치신 사장님들, 십이 월 삼십일 일까지 이제 딱 보름 남았습니다! "
            "이번 십이 월에 중소벤처기업부 수정 공고와 국회 본회의를 통과하면서 사장님 통장에 수십만 원에서 최대 오백만 원까지 직접 갈리는 중대한 결정 세 가지가 한꺼번에 확정됐습니다! "
            "첫 번째는 십이 월 삼십일 일을 넘기면 영영 사라지는 소상공인 경영안정 바우처 이십오만 원입니다. "
            "원래 십이 월 열여덟 일에 조기 마감될 예정이었지만 중기부 수정 공고로 십이 월 삼십일 일까지 신청 기한이 늘어났고, 포인트 사용 기한도 내년 이 월 이십육 일까지 대폭 연장됐습니다! "
            "이천이십오 년 연 매출이 일억 사백만 원 미만인 영업 중 소상공인이면 다가오는 일 월 부가세 신고를 기다릴 필요 없이 소상공인 이십사에서 서류 한 장 안 내고 본인 카드 포인트로 즉시 등록됩니다. "
            "겨울철 무서운 전기요금, 도시가스, 사대 보험료, 사업용 차 기름값까지 카드로 결제하면 이십오만 원이 알아서 차감되고, 아직 안 챙기신 영세 배달 택배비 삼십만 원까지 더하면 합계 오십오만 원, 순마진 십 퍼센트 매장에서 매출 오백오십만 원을 더 판 것과 똑같은 현금을 건지실 수 있습니다!"
        ),
    },
    {
        "id": "long10_s02_vat",
        "asset": ASSETS_DIR / "long10_s02_parliament_vat_survival.jpg",
        "kicker": "12월 긴급 이슈 02 · 국회 본회의 극적 통과! 반토막 위기 넘긴 ‘부가세 카드공제 1,000만 원’ & 식당 ‘9/109’ 연장",
        "headline": "정부 원안대로 500만 원으로 깎였으면 세금 폭탄 맞을 뻔! 단, 1월 신고 때 무증빙 현금 식자재는 공제 0원입니다",
        "card_a": "신용카드 매출 세액공제 1.3% · 1,000만 원 사수!",
        "card_b": "음식점 의제매입 9/109 2년 연장 & 현금매입 경고",
        "cap_first": "한도가 500만 원으로 반토막 날 뻔했던 신용카드 매출 세액공제가 국회에서 1.3% · 연 1,000만 원 그대로 연장됐습니다.",
        "cap_second": "음식점 면세 식자재 9/109 우대도 2028년까지 연장됐지만, 계산서 없는 현금 매입분은 공제가 0원이니 주의하세요!",
        "voice": (
            "두 번째는 다가오는 일 월 이십오 일 부가가치세 확정신고와 내년 세금을 결정지은 십이 월 국회 본회의 세법 통과 소식입니다! "
            "당초 정부가 제출한 세법 개정안에서는 개인사업자 신용카드 매출 세액공제율을 일점이 퍼센트로 낮추고 연간 한도를 천만 원에서 오백만 원으로 반토막 내려고 했는데요, "
            "다행히 십이 월 국회 본회의에서 현행 공제율 일점삼 퍼센트와 연간 천만 원 한도를 이천이십칠 년 말까지 그대로 유지하기로 최종 의결했습니다! "
            "연 매출 사억 원 매장은 사백구십사만 원 부가세 차감을 그대로 받고, 연 매출 팔억 원대 외식과 베이커리 매장은 앉은 자리에서 매년 오백만 원 세금 폭탄을 피하게 됐습니다. "
            "여기에 올해 말 끝날 뻔했던 음식점 면세 농축수산물 의제매입세액공제 우대율 역시 연 매출 사억 원 이하 백구 분의 구 그대로 이천이십팔 년까지 이 년 연장됐습니다! "
            "연 일억 이천만 원어치 쌀과 고기, 채소를 사 오면 부가세 구백구십일만 원을 빼주는데요, 단 한 가지! 도매시장에서 현금으로 사 오면서 계산서나 사업자 카드 영수증을 안 챙기면 이 구백구십일만 원 공제가 단 일 원도 안 나오니 일 월 신고 전에 누락된 계산서부터 반드시 챙기셔야 합니다!"
        ),
    },
    {
        "id": "long10_s03_delivery",
        "asset": ASSETS_DIR / "long10_s03_delivery_cap_failed_defense.jpg",
        "kicker": "12월 긴급 이슈 03 · ‘배달 수수료 15% 상한제’ 정기국회 입법 무산 & 반기 폐업 62.4만 건 한파 속 새해 생존 공식!",
        "headline": "새해에도 법이 수수료를 안 막아줍니다! 16,000원 단품을 ‘25,000원 세트’로 바꾸면 건당 남는 돈이 2배로 뜁니다",
        "card_a": "15% 상한제 입법 무산 (16,000원 주문 시 32% 공제)",
        "card_b": "새해 시급 인상 전 ‘25,000원 세트’ 마진 2배 공식!",
        "cap_first": "정기국회에서 배달 수수료 15% 상한제가 무산돼 1구간 매장 16,000원 주문은 앱 공제만 5,128원(32.1%)이 빠집니다.",
        "cap_second": "사이드 결합으로 평균 결제액을 25,000원으로 올리면 고정 배달비 비중이 13.6%로 줄어 건당 순익이 2배로 뜁니다!",
        "voice": (
            "세 번째는 냉정하게 직시해야 할 소식입니다. 많은 자영업자분들이 기대하셨던 배달앱 총수수료 십오 퍼센트 상한제 법안이 십이 월 정기국회에서 합의 불발로 끝내 연내 입법이 무산됐습니다! "
            "올해 상반기 폐업만 육십이만 사천 건으로 역대 최고치를 찍고 연말 송년회 특수마저 사라진 상황에서, 당장 보름 뒤 일 월 일 일부터는 주휴수당과 국민연금을 합친 실질 시급이 일만 사천이백칠십일 원으로 뛰어오릅니다. "
            "법이 수수료를 막아주지 않는 새해에 상위 구간 매장이 만 육천 원짜리 단품 주문을 그대로 받으면, 중개수수료 칠점팔 퍼센트와 결제수수료, 배달비 삼천사백 원까지 앱에서만 오천백이십팔 원, 무려 매출의 삼십이점일 퍼센트가 빠져나갑니다! "
            "식자재와 부가세, 광고비, 오른 인건비까지 빼면 팔수록 통장이 마르는 구조입니다. "
            "해법은 십이 월 안에 메뉴판을 재설계하는 것입니다! 일 인 메뉴에 고마진 사이드를 묶어 평균 결제 객단가를 이만 오천 원으로 올리면, 고정 배달비 삼천사백 원의 비중이 이십일 퍼센트에서 십삼 퍼센트대로 뚝 떨어지면서 주문 한 건당 남는 공헌이익이 삼천팔백십칠 원에서 칠천팔백칠십칠 원으로 두 배 넘게 살아납니다!"
        ),
    },
    {
        "id": "long10_s04_action",
        "asset": ASSETS_DIR / "long10_s04_dec31_3step_radar.jpg",
        "kicker": "12월 긴급 이슈 04 · 12월 31일 해 넘기기 전 사장님 3단계 점검 순서 & 내 매장 기준 5초 전후 대조!",
        "headline": "바우처 55만 원 수령 · 1월 부가세 계산서 점검 · 새해 메뉴 생존가 역산까지 부자생각에서 한 번에 끝내세요",
        "card_a": "12월 31일 전 사장님 필수 행동 순서 3단계",
        "card_b": "부자생각 12월 정책 레이더 & 9대 정밀 계산기",
        "cap_first": "① 소상공인24 바우처·배달비 55만 신청 → ② 1월 부가세 계산서·노란우산 점검 → ③ 새해 배달 객단가 개편 순서입니다.",
        "cap_second": "검색창에 ‘부자생각’을 쳐서 12월 국회 확정 기준 전후 비교표와 내 매장 부가세·배달 순이익을 5초 만에 찍어보세요!",
        "voice": (
            "올해가 끝나기 전 사장님이 꼭 밟으셔야 할 순서를 딱 세 단계로 정리해 드립니다! "
            "첫째, 연 매출 일억 사백만 원 미만 매장과 쇼핑몰 셀러분들은 오늘 밤 바로 소상공인 이십사에 접속해 경영안정 바우처 이십오만 원과 배달 택배비 삼십만 원 신청이 빠지지 않았는지부터 확인하세요. "
            "둘째, 일 월 부가세 신고를 앞두고 누락된 면세 식자재 계산서와 사업자 카드를 점검하고, 여유 현금이 있다면 상향된 노란우산공제 한도를 십이 월 말 전에 채워 내년 오 월 세금 환급을 극대화하세요. "
            "셋째, 배달 비중이 높은 매장은 새해 시급이 오르기 전에 객단가 이만 오천 원 세트 구성을 마치고, 만약 누적 적자로 정리를 고민 중이라면 무작정 버티지 말고 권리금 양도와 철거비 육백만 원 안전폐업 중 어느 쪽이 유리한지 숫자로 먼저 따져보셔야 합니다! "
            "지금 검색창에 부자생각을 검색하거나 고정댓글 링크를 누르시면, 방금 십이 월 국회에서 확정된 열한 가지 정책 변화의 과거 대 현재 비교표부터 일 월 부가세 계산기, 배달 생존 메뉴가 역산기까지 회원가입 없이 오 초 만에 바로 확인하실 수 있습니다!"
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
    intro_lib.STEP_NAV_LABELS = LONG10_NAV_LABELS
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
    t_f1 = "12월 확정 세법·정책 5초 대조"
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
            st_lbl = "2026.12 국회·중기부 확정 반영"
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
            t2 = "12월 확정 정책·세법 변화 레이더 & 9대 실수익 시뮬레이터"
            f2 = intro_lib._font(27, True)
            dr.text((cx - dr.textlength(t2, font=f2) / 2, by0 + 106), t2, font=f2, fill=(5, 150, 105, int(255 * sp2)))

    return canvas.convert("RGB")


def render_hook_thumbnail_1280x720(brush_white_mint: Image.Image, out_jpg: Path) -> Path:
    """High-CTR Dec 15 Year-End News & Parliament Tax Survival Thumbnail (1280x720, ZERO spam keywords)."""
    buf_logo = io.BytesIO()
    brush_white_mint.save(buf_logo, format="PNG")
    logo_b64 = base64.b64encode(buf_logo.getvalue()).decode("ascii")

    s1_img = Image.open(ASSETS_DIR / "ep13_s1_dec_news_3shock.jpg").convert("RGB").crop((68, 204, 956, 708))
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
    .main-h .q {{ color: #93c5fd; font-size: 36px; display: block; margin-bottom: 6px; }}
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
          <span class="b-pill">12월 국회 확정 · 마감 D-16</span>
        </div>
        <div class="main-h">
          <span class="q">“12월 31일 넘기면 영영 소멸!”</span>
          바우처 25만 마감 연장
          <span class="shock">부가세 1,000만 공제 사수!</span>
        </div>
        <div class="sim-strip">식당 식자재 9/109 연장 vs 배달 15% 상한제 무산 대응법</div>
        <div class="cta">내 매장 전후 비교 ▶ boozathink.com</div>
      </div>
      <div class="right-pad">
        <div class="r-top">연말 마감 55만 + 국회 통과 세법</div>
        <img src="data:image/jpeg;base64,{art_b64}" />
        <div class="r-bot">배달 25,000원 세트 전환 시 이익 2배!</div>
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
                intro_lib.sfx_fast_pen_flurry(dur_p, seed=1215 + idx_sc * 37 + int(off_t * 10)),
                gain=0.42,
            )

    intro_lib.mix_into(master_st, t0_b1, intro_lib.sfx_mid_brand_flash(d_bump1), gain=0.92)
    intro_lib.mix_into(master_st, t0_mid, intro_lib.sfx_mid_brand_flash(d_mid), gain=0.96)
    intro_lib.mix_into(master_st, t0_b3, intro_lib.sfx_mid_brand_flash(d_bump3), gain=0.92)
    intro_lib.mix_into(master_st, t0_fin - 0.04, intro_lib.sfx_finale_boozathink_chime(d_fin), gain=0.96)

    master_wav = OUT_DIR / "_long10_master_mix.wav"
    intro_lib.write_stereo_wav(master_wav, master_st)

    print("[3/5] Streaming 4 Live-Sketch 16:9 Scenes + Stingers + Finale to H.264 MP4...")
    mp4_out = OUT_DIR / "BOOZATHINK_Long10_Dec15_YearEnd_News_16x9_1080p.mp4"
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
        (n_b1, "부자생각  ·  핵심 ① 12월 국회 부가세 1,000만 사수"),
        (n_mid, "부자생각  ·  핵심 ② 배달 상한제 무산 새해 생존법"),
        (n_b3, "부자생각  ·  핵심 ③ 12월 31일 전 필수 체크 3"),
    ]
    for idx, sc in enumerate(SCENES):
        p_out = None
        p_rat = 0.5
        if idx == 0:
            p_out = OUT_DIR / "Preview_Long10_Scene1.png"
            p_rat = 0.88
        elif idx == 2:
            p_out = OUT_DIR / "Preview_Long10_Scene3.png"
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
        OUT_DIR / "BOOZATHINK_Long10_Dec15_YearEnd_News_Thumbnail_1280x720.jpg",
    )

    shutil.copy2(thumb_jpg, ART_DIR / thumb_jpg.name)
    for pv in ("Preview_Long10_Scene1.png", "Preview_Long10_Scene3.png"):
        pvp = OUT_DIR / pv
        if pvp.exists():
            shutil.copy2(pvp, ART_DIR / pv)

    for w_p in tmp_wavs:
        w_p.unlink(missing_ok=True)
    master_wav.unlink(missing_ok=True)

    print(
        f"[LONG10 DONE] {mp4_out} ({mp4_out.stat().st_size:,} bytes, {total_dur:.2f}s) | "
        f"Thumb ({thumb_jpg.stat().st_size:,} bytes)"
    )


if __name__ == "__main__":
    main()
