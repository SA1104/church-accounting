# -*- coding: utf-8 -*-
"""
BOOZA THINK (부자생각) — Viral News Hook '16.7개월 폐업 지연' × Safe Exit Order 16:9 Main Episode Builder (`Long08`)
====================================================================================================================
- Unified Topic (`2026-12-07`, paired with 9:16 `EP11` Shorts):
  〈적자 가게 접는데 당장 5,880만 원을 내놓으라고요? — 폐업 전 ‘순서’ 딱 하나 바꿨더니 철거비 600만 원 지원받고 보증대출 5천만 원을 15년 천천히 갚게 된 실제 절차〉
- 100% synced with `hope-return-package-closure.js` & `policy-changes.js` (`koreg-switch-15yr-extension`):
  * 중소기업중앙회 실태조사 화제: 폐업을 결심하고도 실제로 문을 닫기까지 평균 16.7개월 소요!
    월 250만 원 적자 24평 식당이 철거비 880만 원(공급가 800만+VAT 80만)과 보증부 대출 5,000만 원(합계 5,880만 원) 일시상환이 무서워 16.7개월을 버티면 누적 추가 손실만 -4,175만 원!
  * 90%가 당하는 최악의 순서: ① 건물주 재촉에 철거업자 먼저 불러 공사 완료 → ② 홈택스 폐업신고 먼저 완료 → ③ 이자 출금일 넘겨 연체 찍힌 뒤 재단 방문 = 철거비 지원 0원 + 15년 특례 불가(일시상환 독촉)!
  * 살아나는 정석 3단계:
    1) 철거 착공 전 희망리턴패키지 사전 승인 (60일 이상 운영·유상 임차·비교견적서 접수 후 현장 확인 승인 뒤 철거!) → 24평 식당 880만 원 철거비 중 국비 최대 600만 원 지원받아 실자부담 280만 원(월 250만 적자 기준 단 1.1개월 만에 손절 본전 회수 & 임차보증금 보호!)
    2) 단 하루도 연체·세금체납 찍히기 전(만기 30일 전) 지역신보 폐업 특례보증 신청 → 종전 최대 7년(월 약 68.8만 원 + 연 보증료 45만 본인 부담)에서 개편 최대 15년(앞 2년 거치는 원금 유예로 월 이자 약 14.6만 원만 납부 + 이후 13년 월 약 39.9만 원 분납 + 고객 부담 보증료 0원 정부 전액 지원!)
    3) 폐업 직후 노란우산 ‘폐업 사유’ 공제금 청구(기타소득세 16.5%가 아닌 저율 퇴직소득세 + 압류방지 희망통장 수령) + 폐업 다음 달 25일 부가가치세 확정신고 & 전직장려수당 연계!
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
OUT_DIR = STUDIO_DIR / "output" / "long08_closure_order"
RAW_WAV_DIR = OUT_DIR / "_raw_wavs"
ART_DIR = Path(r"C:\Users\new-s\.gemini\antigravity\brain\b2b2a393-7c08-4108-b056-d470e6bacf61")
FFMPEG_EXE = imageio_ffmpeg.get_ffmpeg_exe()
SR = intro_lib.SR
FPS = intro_lib.FPS

LONG08_NAV_LABELS = [
    ("01", "16.7개월 폐업지연"),
    ("02", "철거 전 600만 승인"),
    ("03", "연체 전 15년 분할"),
    ("04", "재기 종잣돈 3단계"),
]

SCENES = [
    {
        "id": "long08_s01_zombie",
        "asset": ASSETS_DIR / "long08_s01_zombie_closure_trap.jpg",
        "kicker": "현장 실화 해부 01 · 매달 250만 원 적자인데 문을 닫기까지 ‘평균 16.7개월’이 걸리는 이유",
        "headline": "철거비 880만 + 보증대출 5,000만 공포 때문에 버티다 4,175만 원 더 잃고 거꾸로 접는 비극",
        "card_a": "16.7개월 ‘폐업 지연’이 부르는 추가 적자",
        "card_b": "90%가 당하는 최악의 ‘거꾸로 폐업’ 순서",
        "cap_first": "원상복구 철거비 880만 원과 보증대출 5,000만 원 상환이 두려워 16.7개월을 버티면 4,175만 원 적자가 더 쌓입니다.",
        "cap_second": "철거업자부터 부르고 폐업신고 후 연체가 찍힌 뒤 재단에 가면 지원금 600만 원과 15년 분할이 전부 막힙니다!",
        "voice": (
            "매달 이백오십만 원씩 적자가 나는데도 사장님들이 실제로 가게 문을 닫기까지 평균 십육점칠 개월이나 걸린다는 조사 결과, 들어보셨나요? "
            "장사가 잘될 것 같아서 버티는 게 아닙니다! 스물네 평 식당 원상복구 철거비 팔백팔십만 원과 신용보증재단 대출 오천만 원, 합쳐서 오천팔백팔십만 원을 당장 한 번에 내놓으라고 할까 봐 무서워서 적자 매장에 갇혀 있는 겁니다. "
            "그렇게 십육점칠 개월을 억지로 버티는 동안 사천백칠십오만 원의 생돈이 추가로 녹아내립니다! "
            "더 안타까운 건 마침내 한계에 몰려 가게를 접을 때 열 명 중 아홉 명이 순서를 거꾸로 밟는다는 사실입니다. "
            "건물주 재촉에 철거업자부터 불러 공사를 끝내고, 홈택스에서 폐업신고를 먼저 누른 뒤, 이자 출금일을 넘겨 연체가 찍히고 나서야 보증재단을 찾아갑니다. "
            "이 순서로 움직이면 받을 수 있었던 철거비 육백만 원은 영 원이 되고, 오천만 원 일시상환 독촉장만 날아오게 됩니다!"
        ),
    },
    {
        "id": "long08_s02_demolition",
        "asset": ASSETS_DIR / "long08_s02_demolition_600_first.jpg",
        "kicker": "현장 실화 해부 02 · 살아나는 정석 1단계 — 망치 한 번 대기 전에 ‘희망리턴 600만 원’ 사전 승인!",
        "headline": "철거 견적서만 먼저 받아 소상공인24 승인 후 착공하면 880만 원 철거비가 280만 원으로!",
        "card_a": "정석 순서 ① 착공 전 희망리턴 사전 승인",
        "card_b": "880만 철거비 → 자부담 280만 (1.1개월 회수!)",
        "cap_first": "60일 이상 운영한 유상 임차 매장은 철거 착공 전에 견적서만 받아 소상공인24에서 먼저 승인을 받아야 합니다.",
        "cap_second": "최대 600만 원 국비 지원을 받으면 자부담은 부가세 포함 280만 원으로 줄고 남은 상가 보증금까지 지킬 수 있습니다!",
        "voice": (
            "그렇다면 내 돈을 지키는 정석 순서는 무엇일까요? 첫 번째 단추는 가게에 망치 한 번 대기 전에 희망리턴패키지 점포철거비부터 사전 승인을 받는 것입니다! "
            "육십 일 이상 실제로 운영한 유상 임차 점포라면 전용 평수당 단가를 적용해 공급가 기준 최대 육백만 원까지 실비를 지원해 줍니다. "
            "핵심은 절대 공사를 먼저 시작하면 안 된다는 겁니다! 철거 업체 두 곳 이상에서 항목별 견적서만 먼저 받아 소상공인 이십사에 접수하고, 담당자가 현장을 확인해 승인 결정을 내린 뒤에 철거에 들어가야 합니다. "
            "스물네 평 식당 철거 견적이 부가세 포함 팔백팔십만 원 나왔을 때 국비 육백만 원을 지원받으면 사장님이 실제로 내는 현금은 부가세를 포함해 이백팔십만 원으로 확 줄어듭니다! "
            "매달 이백오십만 원씩 나던 적자를 멈추는 비용이 이백팔십만 원이니 단 일점일 개월 만에 본전을 건지고, 원상복구를 깔끔히 마쳐 건물주에게 남은 임차보증금도 깎이지 않고 돌려받게 됩니다!"
        ),
    },
    {
        "id": "long08_s03_guarantee",
        "asset": ASSETS_DIR / "long08_s03_15yr_guarantee_relief.jpg",
        "kicker": "현장 실화 해부 03 · 살아나는 정석 2단계 — 연체 단 하루도 찍히기 전 ‘15년 분할 + 보증료 0원’!",
        "headline": "종전 7년(월 69만)에서 개편 최대 15년으로 연장! 앞 2년은 월 이자 약 15만 원만 내고 보증료도 0원",
        "card_a": "과거 기준 (최대 7년 월 69만 + 보증료 부담)",
        "card_b": "정석 순서 ② 개편 15년 특례 (앞 2년 월 15만!)",
        "cap_first": "예전에는 폐업 브릿지보증이 길어야 7년이라 폐업 직후부터 매달 69만 원 가까운 원리금과 보증료를 내야 했습니다.",
        "cap_second": "개편 특례는 최대 15년으로 늘어나 앞 2년 거치 동안 월 15만 원대 이자만 내고 고객 보증료는 정부가 전액 지원합니다!",
        "voice": (
            "두 번째 단추는 사장님들이 가장 두려워하시는 보증재단 대출 오천만 원입니다! "
            "예전에는 폐업 브릿지보증을 신청해도 상환 기간이 최대 칠 년이라 가게 문을 닫자마자 매달 칠십만 원 가까운 원리금에 매년 사십오만 원씩 보증료까지 내야 해서 재기가 정말 막막했습니다. "
            "하지만 새로 대폭 확대된 전국 열일곱 개 지역신용보증재단의 폐업자 특례보증은 분할상환 기간이 최대 십오 년으로 두 배 이상 늘어났습니다! "
            "특히 앞의 이 년은 원금 상환을 미뤄주는 거치기간이라 오천만 원 기준 한 달에 십사만 육천 원 정도의 이자만 내면서 취업이나 재기를 준비할 수 있고, 이후 십삼 년 동안 월 삼십구만 원대로 천천히 나누어 갚으면 됩니다. "
            "게다가 상환 기간 내내 차주가 부담하던 보증료를 정부가 전액 대신 내줍니다! "
            "단 하나의 절대 조건, 단 하루라도 금융 연체나 세금 체납이 찍혀 사고 계좌로 넘어가면 특례 신청이 막히니 반드시 만기 한 달 전, 폐업신고 전에 보증드림 앱이나 재단 창구에 먼저 접수하셔야 합니다!"
        ),
    },
    {
        "id": "long08_s04_comeback",
        "asset": ASSETS_DIR / "long08_s04_comeback_shield_check.jpg",
        "kicker": "현장 실화 해부 04 · 살아나는 정석 3단계 — 노란우산 압류방지 수령 & 더 버틸지 접을지 5초 판독!",
        "headline": "폐업 사유 노란우산 희망통장으로 재기 자금을 지키고, 연체 전 부자생각에서 안전 순서부터 확인하세요",
        "card_a": "정석 순서 ③ 재기 종잣돈 지키는 마감 3가지",
        "card_b": "버틸까 정리할까? 부자생각 5초 숫자 진단",
        "cap_first": "노란우산은 일반 해지가 아닌 폐업 사유로 청구해야 저율 퇴직소득세와 압류방지 희망통장 보호를 받습니다.",
        "cap_second": "검색창에 ‘부자생각’을 쳐서 전환보증·4.5% 대환으로 버틸지, 희망리턴·15년 특례로 정리할지 숫자로 확인하세요!",
        "voice": (
            "마지막 세 번째 단추는 폐업신고 직후 내 재기 종잣돈을 안전하게 지키는 마감 절차입니다. "
            "노란우산공제에 가입해 두셨다면 폐업 전에 그냥 일반 중도해지를 누르지 마시고 반드시 폐업사실증명원을 첨부해 폐업 사유 공제금으로 청구하세요! "
            "그래야 십육점오 퍼센트 기타소득세가 아니라 아주 낮은 퇴직소득세만 내고, 압류가 원천 차단되는 노란우산 희망통장으로 전액 안전하게 수령할 수 있습니다. "
            "또한 폐업일이 속한 달의 다음 달 이십오 일까지 부가가치세 확정신고를 마쳐야 불필요한 가산세를 막을 수 있습니다. "
            "폐업은 실패가 아니라 더 큰 손실을 멈추고 다음 기회를 지키는 용기 있는 경영 판단입니다. "
            "지금 연 사점오 퍼센트 대환과 전환보증으로 적자를 줄여 더 해볼 수 있는 매장인지, 아니면 희망리턴 육백만 원과 십오 년 특례로 깔끔히 출혈을 멈춰야 할 시점인지 고민되신다면 지금 검색창에 부자생각을 검색해 보세요. "
            "정책 금리 변화 레이더와 정책자금 매칭기에서 내 가게 상황에 딱 맞는 가장 안전한 순서를 오 초 만에 확인하실 수 있습니다!"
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
    intro_lib.STEP_NAV_LABELS = LONG08_NAV_LABELS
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
    t_f1 = "희망리턴·15년 특례 5초 매칭"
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
            st_lbl = "안전 폐업 · 재기 황금순서"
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
            t2 = "희망리턴 철거비 600만 · 지역신보 15년 분할상환 · 대환 5초 매칭"
            f2 = intro_lib._font(27, True)
            dr.text((cx - dr.textlength(t2, font=f2) / 2, by0 + 106), t2, font=f2, fill=(5, 150, 105, int(255 * sp2)))

    return canvas.convert("RGB")


def render_hook_thumbnail_1280x720(brush_white_mint: Image.Image, out_jpg: Path) -> Path:
    """High-CTR Safe Closure Order Reversal Thumbnail (1280x720, ZERO spam words)."""
    buf_logo = io.BytesIO()
    brush_white_mint.save(buf_logo, format="PNG")
    logo_b64 = base64.b64encode(buf_logo.getvalue()).decode("ascii")

    s1_img = Image.open(ASSETS_DIR / "ep11_s1_closure_delay_shock.jpg").convert("RGB").crop((68, 210, 956, 725))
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
      font-size: 50px; font-weight: 900; color: #ffffff; line-height: 1.18; letter-spacing: -0.03em;
      text-shadow: 0 6px 20px rgba(0, 0, 0, 0.45); word-break: keep-all;
    }}
    .main-h .q {{ color: #93c5fd; font-size: 39px; display: block; margin-bottom: 6px; }}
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
      border-radius: 16px; padding: 10px 18px; font-size: 20.5px; font-weight: 900;
    }}
    </style></head><body>
      <div class="left">
        <div class="brand-row">
          <img src="data:image/png;base64,{logo_b64}" />
          <span class="b-pill">16.7개월 폐업 지연 탈출법</span>
        </div>
        <div class="main-h">
          <span class="q">“당장 5,880만 원 내놓으라고요?”</span>
          순서 딱 하나 바꿨더니
          <span class="shock">철거 600만 + 15년 분납!</span>
        </div>
        <div class="sim-strip">선철거 시 0원 · 연체 전 신청 시 앞 2년 월 15만 + 보증료 0원</div>
        <div class="cta">내 매장 안전 순서 ▶ boozathink.com</div>
      </div>
      <div class="right-pad">
        <div class="r-top">거꾸로 0원 vs 정석 15년!</div>
        <img src="data:image/jpeg;base64,{art_b64}" />
        <div class="r-bot">노란우산 압류방지 희망통장까지 총정리</div>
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
                intro_lib.sfx_fast_pen_flurry(dur_p, seed=1060 + idx_sc * 37 + int(off_t * 10)),
                gain=0.42,
            )

    intro_lib.mix_into(master_st, t0_b1, intro_lib.sfx_mid_brand_flash(d_bump1), gain=0.92)
    intro_lib.mix_into(master_st, t0_mid, intro_lib.sfx_mid_brand_flash(d_mid), gain=0.96)
    intro_lib.mix_into(master_st, t0_b3, intro_lib.sfx_mid_brand_flash(d_bump3), gain=0.92)
    intro_lib.mix_into(master_st, t0_fin - 0.04, intro_lib.sfx_finale_boozathink_chime(d_fin), gain=0.96)

    master_wav = OUT_DIR / "_long08_master_mix.wav"
    intro_lib.write_stereo_wav(master_wav, master_st)

    print("[3/5] Streaming 4 Live-Sketch 16:9 Scenes + Stingers + Finale to H.264 MP4...")
    mp4_out = OUT_DIR / "BOOZATHINK_Long08_Closure_Order_16x9_1080p.mp4"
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
        (n_b1, "부자생각  ·  정석 ① 망치 대기 전 희망리턴 600만 승인"),
        (n_mid, "부자생각  ·  정석 ② 연체 전 15년 분할 + 보증료 0원"),
        (n_b3, "부자생각  ·  정석 ③ 노란우산 희망통장 & 세무 마감"),
    ]
    for idx, sc in enumerate(SCENES):
        p_out = None
        p_rat = 0.5
        if idx == 0:
            p_out = OUT_DIR / "Preview_Long08_Scene1.png"
            p_rat = 0.88
        elif idx == 2:
            p_out = OUT_DIR / "Preview_Long08_Scene3.png"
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
        OUT_DIR / "BOOZATHINK_Long08_Closure_Order_Thumbnail_1280x720.jpg",
    )

    shutil.copy2(thumb_jpg, ART_DIR / thumb_jpg.name)
    for pv in ("Preview_Long08_Scene1.png", "Preview_Long08_Scene3.png"):
        pvp = OUT_DIR / pv
        if pvp.exists():
            shutil.copy2(pvp, ART_DIR / pv)

    for w_p in tmp_wavs:
        w_p.unlink(missing_ok=True)
    master_wav.unlink(missing_ok=True)

    print(
        f"[LONG08 DONE] {mp4_out} ({mp4_out.stat().st_size:,} bytes, {total_dur:.2f}s) | "
        f"Thumb ({thumb_jpg.stat().st_size:,} bytes)"
    )


if __name__ == "__main__":
    main()
