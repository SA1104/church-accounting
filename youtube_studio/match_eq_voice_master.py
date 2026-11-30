# -*- coding: utf-8 -*-
"""
BoozaThink Studio — 32-Band Reference Match-EQ Voice Consistency Engine
=======================================================================
Locks every scene's vocal timbre, chest warmth, upper-mid clarity, and brisk 1.06x energy
1:1 to the golden opening reference take (`long05_s01_brochure_charon_raw.wav`), eliminating
scene-to-scene or mid-paragraph voice thinning WITHOUT slowing down or muffling the voice.
"""
from __future__ import annotations

import subprocess
import wave
from pathlib import Path

import imageio_ffmpeg
import numpy as np

FFMPEG_EXE = imageio_ffmpeg.get_ffmpeg_exe()
SR = 44100

STUDIO_DIR = Path(__file__).resolve().parent
DEFAULT_REF_RAW = (
    STUDIO_DIR / "output" / "long05_franchise_factcheck" / "_raw_wavs" / "long05_s01_brochure_charon_raw.wav"
)

# Log-spaced 28 frequency band centers from 80 Hz to 9,000 Hz
BAND_EDGES = np.geomspace(75.0, 9600.0, 29).astype(np.float32)
BAND_CENTERS = np.sqrt(BAND_EDGES[:-1] * BAND_EDGES[1:]).astype(np.float32)

_CACHED_REF_PROFILE: tuple[np.ndarray, float] | None = None


def _decode_lively_106_mono(src_audio: Path, pad_dur: float = 0.26) -> np.ndarray:
    tmp = src_audio.with_suffix(".lively_tmp.wav")
    af = (
        "silenceremove=start_periods=1:start_silence=0.04:start_threshold=-42dB,"
        "areverse,silenceremove=start_periods=1:start_silence=0.07:start_threshold=-42dB,areverse,"
        f"atempo=1.06,equalizer=f=3200:t=q:w=1.2:g=1.6,apad=pad_dur={pad_dur:.2f}"
    )
    subprocess.run(
        [FFMPEG_EXE, "-y", "-i", str(src_audio), "-af", af, "-ar", str(SR), "-ac", "1", "-c:a", "pcm_s16le", str(tmp)],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    with wave.open(str(tmp), "rb") as wf:
        pcm = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    tmp.unlink(missing_ok=True)
    return pcm


def _band_spectrum(mag: np.ndarray, freqs: np.ndarray) -> np.ndarray:
    vals = np.zeros(len(BAND_CENTERS), dtype=np.float32)
    for bi in range(len(BAND_CENTERS)):
        m = (freqs >= BAND_EDGES[bi]) & (freqs < BAND_EDGES[bi + 1])
        vals[bi] = float(np.sqrt(np.mean(mag[m] ** 2) + 1e-12)) if np.any(m) else 1e-6
    # Normalize by total speech energy so EQ curve is pure tonal balance (independent of gain)
    tot = float(np.sqrt(np.mean(vals ** 2) + 1e-12))
    return vals / tot


def get_reference_profile() -> tuple[np.ndarray, float]:
    global _CACHED_REF_PROFILE
    if _CACHED_REF_PROFILE is not None:
        return _CACHED_REF_PROFILE

    ref_path = DEFAULT_REF_RAW
    if not ref_path.exists():
        alt = STUDIO_DIR / "output" / "long02_vat_cliff" / "_raw_wavs" / "long02_s01_paradox_charon_raw.wav"
        ref_path = alt

    pcm = _decode_lively_106_mono(ref_path, pad_dur=0.10)
    # Use the first 28 seconds of Scene 1 (the crisp, punchy opening tone)
    pcm = pcm[: min(len(pcm), int(28.0 * SR))]

    win_n = int(3.0 * SR)
    hop_n = int(1.5 * SR)
    hann = np.hanning(win_n).astype(np.float32)
    freqs = np.fft.rfftfreq(win_n, d=1.0 / SR)

    profiles = []
    for pos in range(0, max(1, len(pcm) - win_n + 1), hop_n):
        seg = pcm[pos : pos + win_n]
        if len(seg) < win_n:
            break
        act = seg[np.abs(seg) > 0.018]
        if len(act) < int(0.4 * SR):
            continue
        mag = np.abs(np.fft.rfft(seg * hann))
        profiles.append(_band_spectrum(mag, freqs))

    ref_curve = np.median(np.stack(profiles, axis=0), axis=0).astype(np.float32)
    voiced = pcm[np.abs(pcm) > 0.018]
    ref_rms = float(np.sqrt(np.mean(voiced ** 2) + 1e-9))
    _CACHED_REF_PROFILE = (ref_curve, max(0.195, min(0.215, ref_rms)))
    return _CACHED_REF_PROFILE


def master_to_opening_reference(in_audio: Path, out_stereo_wav: Path, pad_dur: float = 0.26) -> None:
    ref_curve, ref_rms = get_reference_profile()
    pcm = _decode_lively_106_mono(in_audio, pad_dur=pad_dur)

    win_n = min(len(pcm), int(3.5 * SR))
    hop_n = max(1, win_n // 2)
    hann = np.hanning(win_n).astype(np.float32)
    freqs = np.fft.rfftfreq(win_n, d=1.0 / SR)
    log_f = np.log(np.maximum(freqs, 20.0))
    log_bc = np.log(BAND_CENTERS)

    # First compute scene-wide average curve (prevents phrase-by-phrase warble) + gentle per-window tracking
    scene_profiles = []
    for pos in range(0, max(1, len(pcm) - win_n + 1), hop_n):
        seg = pcm[pos : pos + win_n]
        if len(seg) < win_n:
            break
        if np.sum(np.abs(seg) > 0.015) > int(0.35 * SR):
            scene_profiles.append(_band_spectrum(np.abs(np.fft.rfft(seg * hann)), freqs))
    scene_curve = (
        np.median(np.stack(scene_profiles, axis=0), axis=0).astype(np.float32)
        if scene_profiles
        else ref_curve.copy()
    )

    out_mono = np.zeros_like(pcm)
    wsum = np.zeros_like(pcm)

    pos = 0
    while pos < len(pcm):
        end = min(len(pcm), pos + win_n)
        seg = np.zeros(win_n, dtype=np.float32)
        seg[: end - pos] = pcm[pos:end]
        spec = np.fft.rfft(seg * hann)
        mag = np.abs(spec)

        if np.sum(np.abs(seg) > 0.015) > int(0.30 * SR):
            win_curve = _band_spectrum(mag, freqs)
            cur_curve = 0.35 * scene_curve + 0.65 * win_curve
        else:
            cur_curve = scene_curve

        raw_db = 20.0 * np.log10((ref_curve + 1e-6) / (cur_curve + 1e-6))
        raw_db = np.clip(raw_db, -7.5, 7.5)
        # Smooth across bands (zero resonance peaks, pure broadband tonal match)
        smooth_db = np.convolve(np.pad(raw_db, (1, 1), mode="edge"), np.array([0.25, 0.50, 0.25]), mode="valid")
        smooth_db = np.convolve(np.pad(smooth_db, (1, 1), mode="edge"), np.array([0.25, 0.50, 0.25]), mode="valid")

        interp_db = np.interp(log_f, log_bc, smooth_db, left=float(smooth_db[0]) * 0.5, right=float(smooth_db[-1]) * 0.6)
        # Clean sub-rumble below 60 Hz
        interp_db -= 10.0 * np.exp(-0.5 * (freqs / 48.0) ** 2)
        eq_gain = (10.0 ** (interp_db / 20.0)).astype(np.float32)

        filt = np.fft.irfft(spec * eq_gain, n=win_n).astype(np.float32)

        # Gentle window-level voiced RMS leveling so long scenes never lose punch
        act_w = filt[: end - pos][np.abs(filt[: end - pos]) > 0.016]
        if len(act_w) > int(0.35 * SR):
            w_rms = float(np.sqrt(np.mean(act_w ** 2) + 1e-9))
            w_gain = float(np.clip(ref_rms / max(0.05, w_rms), 0.72, 1.55))
            filt *= w_gain

        out_mono[pos:end] += filt[: end - pos] * hann[: end - pos]
        wsum[pos:end] += (hann[: end - pos] ** 2)
        if end == len(pcm):
            break
        pos += hop_n

    out_mono = out_mono / np.maximum(wsum, 1e-4)

    # Final scene-level active RMS lock to reference
    active = np.abs(out_mono) > 0.018
    if np.any(active):
        cur_rms = float(np.sqrt(np.mean(out_mono[active] ** 2) + 1e-9))
        out_mono *= ref_rms / max(0.05, cur_rms)

    # Transparent soft-knee peak limiter at -1.1 dBFS (0.88)
    lim = 0.88
    over = np.abs(out_mono) > lim
    out_mono[over] = np.sign(out_mono[over]) * (lim + (1.0 - lim) * np.tanh((np.abs(out_mono[over]) - lim) / 0.12))

    clipped = np.clip(np.column_stack([out_mono, out_mono]), -0.98, 0.98)
    pcm16 = (clipped * 32767.0).astype(np.int16)
    with wave.open(str(out_stereo_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm16.tobytes())
