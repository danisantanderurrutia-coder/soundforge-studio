#!/usr/bin/env python3
"""
EL CALDERO DE FREJA • GENERADOR DSP & MOTOR DE SÍNTESIS — VERSIÓN 1.0 (v1)
Obra: Puerta I: Invocación del Dragón Astral
Autor: Freja Lindholm & Gemini / Antigravity
Parámetros: 74 BPM | D Dorian (Re Dórico) | Afinación A=432Hz
"""

import numpy as np
import wave, math, os, subprocess

# 1. PARÁMETROS GLOBALES
sr = 44100
bpm = 74.0
beat_len = 60.0 / bpm    # ~0.8108s
bar_len = beat_len * 4   # ~3.243s
total_bars = 23
total_dur = total_bars * bar_len  # ~74.6s
total_samples = int(sr * total_dur)

print(f"=== INICIANDO RENDERIZADO VERSIÓN 1.0 ===")
print(f"Duración: {total_dur:.2f}s ({total_samples} samples) | Fs: {sr}Hz | BPM: {bpm}")

t = np.linspace(0, total_dur, total_samples, endpoint=False)
L = np.zeros(total_samples, dtype=np.float32)
R = np.zeros(total_samples, dtype=np.float32)

# 2. FUNCIONES DE PROCESAMIENTO Y SÍNTESIS (DSP)

def simple_reverb(sig, delay_ms=80, decay=0.45):
    """Red de reverberación por retraso y retroalimentación (Catedral / Cripta)."""
    delay_samples = int(sr * delay_ms / 1000.0)
    out = np.copy(sig)
    for i in range(delay_samples, len(sig)):
        out[i] += out[i - delay_samples] * decay
    return out

def make_stereo_pad(freq, start_t, dur_t, wave_type='saw', amp=0.15):
    """Sintetizador de pads modulares estéreo desafinados a 432Hz."""
    s_idx = int(start_t * sr)
    e_idx = min(total_samples, int((start_t + dur_t) * sr))
    n_samp = e_idx - s_idx
    if n_samp <= 0: return
    local_t = np.linspace(0, dur_t, n_samp, endpoint=False)
    
    # Envolvente ADSR suave
    att = min(int(0.8 * sr), n_samp // 4)
    rel = min(int(1.2 * sr), n_samp // 4)
    env = np.ones(n_samp, dtype=np.float32)
    if att > 0: env[:att] = np.linspace(0, 1, att)
    if rel > 0: env[-rel:] = np.linspace(1, 0, rel)
    
    # Osciladores estéreo micro-desafinados (±4 cents)
    f_l = freq * (2 ** (-4 / 1200))
    f_r = freq * (2 ** (4 / 1200))
    
    if wave_type == 'saw':
        sig_l = (2.0 * (local_t * f_l - np.floor(local_t * f_l + 0.5)))
        sig_r = (2.0 * (local_t * f_r - np.floor(local_t * f_r + 0.5)))
        sig_l = np.sin(2 * np.pi * f_l * local_t) * 0.7 + sig_l * 0.3
        sig_r = np.sin(2 * np.pi * f_r * local_t) * 0.7 + sig_r * 0.3
    else:
        sig_l = np.sin(2 * np.pi * f_l * local_t)
        sig_r = np.sin(2 * np.pi * f_r * local_t)
        
    L[s_idx:e_idx] += sig_l * env * amp
    R[s_idx:e_idx] += sig_r * env * amp

def add_bell(pitch_hz, start_t, amp=0.25):
    """Campana gótica / tañido de hierro con parciales inarmónicos y cola de 7s."""
    dur = 7.0
    s_idx = int(start_t * sr)
    e_idx = min(total_samples, int((start_t + dur) * sr))
    n_samp = e_idx - s_idx
    if n_samp <= 0: return
    local_t = np.linspace(0, dur, n_samp, endpoint=False)
    
    partials = [1.0, 1.5, 2.0, 2.75, 4.07, 5.43]
    weights  = [0.4, 0.25, 0.18, 0.12, 0.08, 0.05]
    decays   = [1.2, 1.8, 2.5, 3.2, 4.0, 5.0]
    
    bell = np.zeros(n_samp, dtype=np.float32)
    for p, w, d in zip(partials, weights, decays):
        bell += w * np.sin(2 * np.pi * pitch_hz * p * local_t) * np.exp(-d * local_t)
        
    L[s_idx:e_idx] += bell * amp * 0.9
    R[s_idx:e_idx] += bell * amp * 1.1

def add_cello_note(pitch_hz, start_t, dur_t, amp=0.22):
    """Violonchelo acústico modelado: fundamental + formantes + vibrato a 5.5Hz."""
    s_idx = int(start_t * sr)
    e_idx = min(total_samples, int((start_t + dur_t) * sr))
    n_samp = e_idx - s_idx
    if n_samp <= 0: return
    local_t = np.linspace(0, dur_t, n_samp, endpoint=False)
    
    vib = 1.0 + 0.012 * np.sin(2 * np.pi * 5.5 * local_t)
    phase = 2 * np.pi * pitch_hz * np.cumsum(vib) / sr
    
    cello = (
        0.55 * np.sin(phase) +
        0.30 * np.sin(2 * phase) +
        0.18 * np.sin(3 * phase) +
        0.10 * np.sin(4 * phase) +
        0.05 * np.sin(5 * phase)
    )
    att = min(int(0.25 * sr), n_samp // 3)
    rel = min(int(0.35 * sr), n_samp // 3)
    env = np.ones(n_samp, dtype=np.float32)
    if att > 0: env[:att] = np.linspace(0, 1, att)
    if rel > 0: env[-rel:] = np.linspace(1, 0, rel)
    
    L[s_idx:e_idx] += cello * env * amp * 0.95
    R[s_idx:e_idx] += cello * env * amp * 1.05

# 3. CONSTRUCCIÓN DE LA PISTA MUSICAL

# A. Foley Atmosférico: Viento Glacial
np.random.seed(42)
wind_noise = np.random.randn(total_samples).astype(np.float32) * 0.03
mod_sweep = 0.5 + 0.5 * np.sin(2 * np.pi * 0.1 * t)
wind_filtered = np.convolve(wind_noise, np.ones(120)/120, mode='same') * mod_sweep
L += wind_filtered
R += wind_filtered * 0.9

# B. Intro (0.0s - 13.0s): Dm / C, Campanas & Pads 432Hz
make_stereo_pad(72.8,  0.0, bar_len * 2, wave_type='saw', amp=0.18)
make_stereo_pad(109.2, 0.0, bar_len * 2, wave_type='saw', amp=0.14)
make_stereo_pad(173.3, 0.0, bar_len * 2, wave_type='saw', amp=0.12)
make_stereo_pad(64.9,  bar_len * 2, bar_len * 2, wave_type='saw', amp=0.18)
make_stereo_pad(129.7, bar_len * 2, bar_len * 2, wave_type='saw', amp=0.14)
make_stereo_pad(194.6, bar_len * 2, bar_len * 2, wave_type='saw', amp=0.12)

add_bell(291.4, 0.5, amp=0.35)
add_bell(218.4, bar_len * 2 + 0.5, amp=0.3)

# C. Verso 1 (13.0s - 26.0s): Melodía de Chelo en D Dórico
make_stereo_pad(72.8,  bar_len * 4, bar_len * 2, amp=0.16)
make_stereo_pad(145.7, bar_len * 4, bar_len * 2, amp=0.12)
make_stereo_pad(58.0,  bar_len * 6, bar_len * 1, amp=0.16) # Bb
make_stereo_pad(64.9,  bar_len * 7, bar_len * 1, amp=0.16) # C

add_cello_note(145.7, bar_len * 4 + 0.2, beat_len * 1.8)
add_cello_note(173.3, bar_len * 4 + beat_len * 2, beat_len * 1.0)
add_cello_note(163.5, bar_len * 4 + beat_len * 3, beat_len * 1.0)
add_cello_note(145.7, bar_len * 5 + 0.0, beat_len * 2.0)
add_cello_note(129.7, bar_len * 5 + beat_len * 2, beat_len * 1.8)
add_cello_note(116.0, bar_len * 6 + 0.0, beat_len * 2.0)
add_cello_note(129.7, bar_len * 6 + beat_len * 2, beat_len * 1.8)
add_cello_note(145.7, bar_len * 7 + 0.0, beat_len * 3.5)

# D. Pre-Coro (26.0s - 39.0s): Pulso Modular & Coro Sacro
for bar in range(8, 12):
    b_t = bar * bar_len
    for b in [0, 2]:
        kick_t = b_t + b * beat_len
        s_k = int(kick_t * sr)
        e_k = min(total_samples, s_k + int(0.4 * sr))
        if e_k > s_k:
            k_len = e_k - s_k
            k_t = np.linspace(0, 0.4, k_len)
            k_freq = 90 * np.exp(-12 * k_t) + 38
            kick = np.sin(2 * np.pi * k_freq * k_t) * np.exp(-7 * k_t) * 0.35
            L[s_k:e_k] += kick
            R[s_k:e_k] += kick

make_stereo_pad(173.3, bar_len * 8,  bar_len * 2, amp=0.18)
make_stereo_pad(194.6, bar_len * 10, bar_len * 2, amp=0.20)
make_stereo_pad(97.3,  bar_len * 8,  bar_len * 4, amp=0.22)

# E. Coro Clímax (39.0s - 52.0s): Orquestación Épica Híbrida & Timbales
make_stereo_pad(72.8,  bar_len * 12, bar_len * 1, amp=0.28)
make_stereo_pad(145.7, bar_len * 12, bar_len * 1, amp=0.22)
make_stereo_pad(218.4, bar_len * 12, bar_len * 1, amp=0.18)
make_stereo_pad(86.7,  bar_len * 13, bar_len * 1, amp=0.28)
make_stereo_pad(173.3, bar_len * 13, bar_len * 1, amp=0.22)
make_stereo_pad(64.9,  bar_len * 14, bar_len * 1, amp=0.28)
make_stereo_pad(129.7, bar_len * 14, bar_len * 1, amp=0.22)
make_stereo_pad(72.8,  bar_len * 15, bar_len * 1, amp=0.32)
make_stereo_pad(218.4, bar_len * 15, bar_len * 1, amp=0.25)
make_stereo_pad(291.4, bar_len * 15, bar_len * 1, amp=0.18)

for bar in range(12, 16):
    b_t = bar * bar_len
    for b in [0, 1.5, 2, 3]:
        t_hit = b_t + b * beat_len
        s_h = int(t_hit * sr)
        e_h = min(total_samples, s_h + int(0.6 * sr))
        if e_h > s_h:
            h_len = e_h - s_h
            h_t = np.linspace(0, 0.6, h_len)
            timp = np.sin(2 * np.pi * 55 * h_t) * np.exp(-5 * h_t) * 0.32
            L[s_h:e_h] += timp * 0.95
            R[s_h:e_h] += timp * 1.05

add_bell(291.4, bar_len * 12, amp=0.4)
add_bell(346.6, bar_len * 14, amp=0.35)

# F. Ritual Break / El Quiebre (52.0s - 58.0s): Silencio súbito & campana solitaria
drop_start = int(bar_len * 16 * sr)
drop_end = int((bar_len * 16 + 5.5) * sr)
L[drop_start:drop_end] *= 0.01
R[drop_start:drop_end] *= 0.01
add_bell(436.8, bar_len * 16 + 0.3, amp=0.38)

# G. Retorno & Outro (58.0s - 74.6s): Subgrave & desvanecimiento
make_stereo_pad(72.8,  bar_len * 18, bar_len * 3, amp=0.25)
make_stereo_pad(109.2, bar_len * 18, bar_len * 3, amp=0.18)
add_bell(218.4, bar_len * 18 + 0.2, amp=0.3)

fade_s = int(bar_len * 20 * sr)
fade_len = total_samples - fade_s
if fade_len > 0:
    fade_env = np.linspace(1, 0, fade_len)
    L[fade_s:] *= fade_env
    R[fade_s:] *= fade_env

# 4. SÍNTESIS Y MEZCLA DE PISTAS VOCALES (TTS MULTILINGÜE)

def mix_vocal(voice, rate, text, start_sec, vol=0.6, pan=0.0):
    aiff_path = f"/tmp/vocal_{start_sec}.aiff"
    wav_path = f"/tmp/vocal_{start_sec}.wav"
    cmd = f'say -v "{voice}" -r {rate} -o {aiff_path} "{text}"'
    subprocess.run(cmd, shell=True, check=True)
    subprocess.run(f"afconvert -f WAVE -d LEI16 {aiff_path} {wav_path}", shell=True, check=True)
    if os.path.exists(aiff_path): os.remove(aiff_path)
    
    with wave.open(wav_path, 'r') as wf:
        n_ch = wf.getnchannels()
        s_rate = wf.getframerate()
        n_fr = wf.getnframes()
        raw = wf.readframes(n_fr)
        v_data = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
        if n_ch == 2:
            v_data = v_data.reshape(-1, 2).mean(axis=1)
    if os.path.exists(wav_path): os.remove(wav_path)
    
    if s_rate != sr:
        new_len = int(len(v_data) * (sr / s_rate))
        v_data = np.interp(np.linspace(0, len(v_data), new_len), np.arange(len(v_data)), v_data)
        
    v_rev = simple_reverb(v_data, delay_ms=120, decay=0.45)
    s_idx = int(start_sec * sr)
    e_idx = min(total_samples, s_idx + len(v_rev))
    v_chunk = v_rev[:e_idx - s_idx] * vol
    
    l_gain = math.cos((pan + 1) * math.pi / 4)
    r_gain = math.sin((pan + 1) * math.pi / 4)
    
    L[s_idx:e_idx] += v_chunk * l_gain
    R[s_idx:e_idx] += v_chunk * r_gain
    print(f"  + Stem vocal mezclado [{voice}]: '{text[:32]}...' @ {start_sec:.1f}s")

mix_vocal("Mónica", 135, "En la cúspide del mundo el fuego se apagó, el astrolabio gira donde el tiempo tropezó.", bar_len * 4 + 0.8, vol=0.65, pan=-0.1)
mix_vocal("Mónica", 135, "Sostengo la ceniza del ayer, la última palabra que juré no devolver.", bar_len * 6 + 0.8, vol=0.65, pan=0.1)
mix_vocal("Eddy (Español (España))", 120, "Silentium magnum in turre vetusta. Audi vocem antiquorum.", bar_len * 8 + 0.5, vol=0.7, pan=0.0)
mix_vocal("Mónica", 130, "Per tenebras astra peto, cinis manet in secreto! Abre las fauces del cielo estelar.", bar_len * 12 + 0.5, vol=0.75, pan=0.0)
mix_vocal("Mónica", 110, "In secreto...", bar_len * 16 + 2.0, vol=0.5, pan=0.0)
mix_vocal("Alva", 115, "Valkyrja bíðr í skugga... Sól tér sortna...", bar_len * 19 + 0.2, vol=0.6, pan=-0.2)

# 5. MASTERIZACIÓN & NORMALIZACIÓN A -0.5 dBFS

max_val = max(np.max(np.abs(L)), np.max(np.abs(R)))
if max_val > 0.95:
    norm_factor = 0.92 / max_val
    L *= norm_factor
    R *= norm_factor

stereo_data = np.empty((total_samples * 2,), dtype=np.int16)
stereo_data[0::2] = (np.clip(L, -1.0, 1.0) * 32767).astype(np.int16)
stereo_data[1::2] = (np.clip(R, -1.0, 1.0) * 32767).astype(np.int16)

out_wav = "/Users/danielsantander/Documents/INCEL/caldero_freja/puerta_1_dragon_astral_v1.wav"
out_m4a = "/Users/danielsantander/Documents/INCEL/caldero_freja/puerta_1_dragon_astral_v1.m4a"

with wave.open(out_wav, 'w') as wf:
    wf.setnchannels(2)
    wf.setsampwidth(2)
    wf.setframerate(sr)
    wf.writeframes(stereo_data.tobytes())

subprocess.run(f"afconvert -f m4af -d aac '{out_wav}' '{out_m4a}'", shell=True, check=True)
print(f"=== VERSIÓN 1.0 GENERADA EXITOSAMENTE ===")
print(f"WAV: {out_wav} ({os.path.getsize(out_wav)/1024/1024:.2f} MB)")
print(f"M4A: {out_m4a} ({os.path.getsize(out_m4a)/1024:.1f} KB)")
