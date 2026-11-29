import json
import os

images_path = '/Users/danielsantander/Documents/caldero_freja/images_data.js'
with open(images_path, 'r', encoding='utf-8') as f:
    content = f.read()
    json_str = content.replace('const ARCANO_IMAGES = ', '').rstrip(';').strip()
    images = json.loads(json_str)

html_template = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Sound Forge • Custom Music & Rap Hardware Workstation</title>
  <script src="https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;900&family=Orbitron:wght@500;700;900&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600;700&family=VT323&display=swap" rel="stylesheet">
  <style>
    :root {
      --neon-cyan: #00f5d4;
      --neon-pink: #ff2a85;
      --neon-purple: #9d4edd;
      --neon-amber: #ffb703;
      --neon-orange: #ff5400;
      --neon-red: #ef4444;
      --chassis-dark: #0a0c10;
      --rack-panel: #11141c;
      --metal-border: #222938;
      --lcd-green: #39ff14;
      --vfd-cyan: #22ffee;
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }

    body {
      background-color: var(--chassis-dark);
      font-family: 'Plus Jakarta Sans', sans-serif;
      color: #e2e8f0;
      min-height: 100vh;
      overflow-x: hidden;
      background-image: 
        radial-gradient(circle at 10% 8%, rgba(255, 84, 0, 0.12) 0%, transparent 40%),
        radial-gradient(circle at 90% 12%, rgba(0, 245, 212, 0.12) 0%, transparent 40%),
        radial-gradient(circle at 50% 60%, rgba(157, 78, 221, 0.10) 0%, transparent 50%),
        radial-gradient(ellipse at 50% 100%, #0d1117 0%, #05070a 100%);
      background-attachment: fixed;
    }

    .font-cinzel { font-family: 'Cinzel', serif; }
    .font-orbitron { font-family: 'Orbitron', sans-serif; }
    .font-mono { font-family: 'JetBrains Mono', monospace; }
    .font-vfd { font-family: 'VT323', monospace; }

    /* RACKMOUNT CHASSIS SKEUOMORPHISM */
    .chassis-rack {
      background: linear-gradient(180deg, #161b24 0%, #0f131a 50%, #0a0d13 100%);
      border: 1px solid rgba(255, 255, 255, 0.08);
      border-radius: 20px;
      box-shadow: 
        0 30px 60px -12px rgba(0, 0, 0, 0.9),
        0 0 0 1px rgba(0, 0, 0, 0.8),
        inset 0 1px 1px rgba(255, 255, 255, 0.15),
        inset 0 -1px 2px rgba(0, 0, 0, 0.8);
      position: relative;
    }

    .rack-screw {
      width: 14px;
      height: 14px;
      border-radius: 50%;
      background: radial-gradient(circle, #3a4252 0%, #171b22 100%);
      border: 1px solid #4a5568;
      box-shadow: inset 0 1px 2px rgba(0,0,0,0.8), 0 1px 1px rgba(255,255,255,0.1);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 8px;
      color: #718096;
      user-select: none;
    }

    /* VACUUM TUBE SIMULATION */
    .vacuum-tube {
      position: relative;
      width: 32px;
      height: 64px;
      background: linear-gradient(180deg, rgba(255,255,255,0.2) 0%, rgba(20,25,35,0.8) 40%, rgba(255,140,0,0.15) 80%);
      border: 1px solid rgba(255,255,255,0.25);
      border-radius: 16px 16px 4px 4px;
      box-shadow: inset 0 0 10px rgba(255, 120, 0, 0.3), 0 0 15px rgba(255, 84, 0, 0.2);
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: flex-end;
      padding-bottom: 6px;
    }
    .tube-filament {
      width: 8px;
      height: 28px;
      border-left: 2px solid #ff7700;
      border-right: 2px solid #ffaa00;
      border-radius: 3px;
      background: rgba(255, 120, 0, 0.4);
      box-shadow: 0 0 12px #ff6600, 0 0 20px #ff3300;
      animation: tubeFlicker 3s infinite alternate ease-in-out;
    }
    @keyframes tubeFlicker {
      0%, 100% { opacity: 0.95; filter: drop-shadow(0 0 6px #ff6600); }
      50% { opacity: 0.8; filter: drop-shadow(0 0 4px #ff4400); }
      75% { opacity: 1; filter: drop-shadow(0 0 10px #ffaa00); }
    }

    /* DUAL ANALOG VU METER */
    .vu-meter-housing {
      background: #090b10;
      border: 2px solid #1a202c;
      border-radius: 12px;
      box-shadow: inset 0 4px 10px rgba(0,0,0,0.9), 0 2px 4px rgba(0,0,0,0.5);
      position: relative;
      overflow: hidden;
    }
    .vu-dial {
      background: radial-gradient(ellipse at 50% 120%, rgba(255, 183, 3, 0.25) 0%, rgba(13, 17, 23, 0.9) 75%);
      position: relative;
    }
    .vu-needle {
      position: absolute;
      bottom: 4px;
      left: 50%;
      width: 2px;
      height: 38px;
      background: linear-gradient(to top, #ff2a85 0%, #ff5400 60%, #ffcc00 100%);
      transform-origin: bottom center;
      transform: rotate(-35deg);
      transition: transform 0.08s cubic-bezier(0.1, 0.9, 0.2, 1);
      box-shadow: 0 0 6px #ff5400;
    }

    /* CRT OSCILLOSCOPE */
    .crt-screen {
      background: #030806;
      border: 2px solid #172a20;
      border-radius: 14px;
      box-shadow: 
        inset 0 0 25px rgba(0, 245, 212, 0.2),
        inset 0 0 8px rgba(0, 0, 0, 0.9),
        0 4px 15px rgba(0, 0, 0, 0.6);
      position: relative;
      overflow: hidden;
    }
    .crt-screen::after {
      content: " ";
      position: absolute;
      top: 0; left: 0; bottom: 0; right: 0;
      background: linear-gradient(rgba(18, 16, 16, 0) 50%, rgba(0, 0, 0, 0.4) 50%);
      background-size: 100% 3px;
      pointer-events: none;
      opacity: 0.65;
    }

    /* MPC / SP-404 DRUM PADS */
    .mpc-pad {
      background: linear-gradient(145deg, #1f2633 0%, #121620 100%);
      border: 2px solid #2d3748;
      border-radius: 14px;
      box-shadow: 
        0 6px 0 #0d1017,
        0 10px 15px rgba(0,0,0,0.6),
        inset 0 1px 1px rgba(255,255,255,0.15);
      transition: all 0.06s ease;
      cursor: pointer;
      user-select: none;
      position: relative;
      overflow: hidden;
    }
    .mpc-pad:hover {
      border-color: #4a5568;
      box-shadow: 
        0 6px 0 #0d1017,
        0 12px 20px rgba(0, 245, 212, 0.15),
        inset 0 1px 2px rgba(255,255,255,0.25);
    }
    .mpc-pad:active, .mpc-pad.pad-hit {
      transform: translateY(4px);
      box-shadow: 
        0 2px 0 #0d1017,
        0 4px 8px rgba(0,0,0,0.8),
        inset 0 0 20px var(--pad-color, #00f5d4);
      border-color: var(--pad-color, #00f5d4);
    }
    .mpc-pad-indicator {
      position: absolute;
      top: 6px;
      right: 6px;
      width: 7px;
      height: 7px;
      border-radius: 50%;
      background: #4a5568;
      transition: background 0.08s ease;
    }
    .mpc-pad.pad-hit .mpc-pad-indicator {
      background: var(--pad-color, #00f5d4);
      box-shadow: 0 0 8px var(--pad-color, #00f5d4);
    }

    /* ROTARY DIAL / KNOB */
    .rotary-knob {
      width: 54px;
      height: 54px;
      border-radius: 50%;
      background: radial-gradient(circle, #2d3545 0%, #151a24 100%);
      border: 2px solid #3e4a5e;
      box-shadow: 
        0 6px 12px rgba(0,0,0,0.7),
        inset 0 2px 3px rgba(255,255,255,0.2),
        inset 0 -2px 4px rgba(0,0,0,0.8);
      position: relative;
      cursor: pointer;
    }
    .knob-pointer {
      position: absolute;
      top: 5px;
      left: 50%;
      width: 3px;
      height: 14px;
      background: #00f5d4;
      border-radius: 2px;
      transform: translateX(-50%);
      box-shadow: 0 0 6px #00f5d4;
    }

    /* VINYL DECK & ASTROLABE */
    .vinyl-turntable {
      width: 170px;
      height: 170px;
      border-radius: 50%;
      background: 
        repeating-radial-gradient(
          circle at center,
          #0b0d12 0px,
          #161a22 1.5px,
          #0b0d12 3px
        );
      border: 3px solid #2a3342;
      box-shadow: 
        0 10px 25px rgba(0, 0, 0, 0.8),
        inset 0 0 15px rgba(0,0,0,0.9);
      position: relative;
      animation: vinylSpin 3.5s linear infinite;
      cursor: pointer;
    }
    .vinyl-turntable.paused {
      animation-play-state: paused;
    }
    @keyframes vinylSpin {
      100% { transform: rotate(360deg); }
    }

    .vinyl-label {
      width: 62px;
      height: 62px;
      border-radius: 50%;
      background: radial-gradient(circle, #ff2a85 0%, #ff5400 60%, #b5179e 100%);
      border: 2px solid #fff;
      display: flex;
      align-items: center;
      justify-content: center;
      color: #fff;
      font-size: 8px;
      font-weight: 900;
      box-shadow: inset 0 0 6px rgba(0,0,0,0.6);
    }

    .astrolabe-disc {
      width: 170px;
      height: 170px;
      border-radius: 50%;
      background: radial-gradient(circle, rgba(157, 78, 221, 0.25) 0%, rgba(13, 11, 26, 0.95) 70%);
      border: 2px dashed #9d4edd;
      box-shadow: 0 0 30px rgba(157, 78, 221, 0.35), inset 0 0 20px rgba(255, 42, 133, 0.25);
      position: relative;
      animation: astrolabeSpin 18s linear infinite;
    }
    @keyframes astrolabeSpin {
      100% { transform: rotate(360deg); }
    }

    /* TELEPROMPTER & LYRIC FLOW */
    .teleprompter-line {
      transition: all 0.2s ease;
      padding: 6px 12px;
      border-radius: 8px;
    }
    .teleprompter-line.active-bar {
      background: linear-gradient(90deg, rgba(255, 84, 0, 0.35) 0%, rgba(255, 183, 3, 0.15) 100%);
      border-left: 3px solid #ff5400;
      color: #ffffff;
      font-weight: 600;
      box-shadow: 0 0 15px rgba(255, 84, 0, 0.25);
    }

    /* VFD SCREEN READOUT */
    .vfd-panel {
      background: #020b08;
      border: 1px solid #005f4b;
      box-shadow: inset 0 0 10px rgba(0, 245, 212, 0.2);
      color: var(--vfd-cyan);
      letter-spacing: 1px;
    }

    /* CUSTOM SCROLLBAR */
    ::-webkit-scrollbar { width: 6px; height: 6px; }
    ::-webkit-scrollbar-track { background: #080a0e; }
    ::-webkit-scrollbar-thumb {
      background: #2d3748;
      border-radius: 3px;
    }
    ::-webkit-scrollbar-thumb:hover { background: #ff5400; }
  </style>
</head>
<body class="p-2 sm:p-5 lg:p-7">

  <!-- MAIN HARDWARE RACK CONTAINER -->
  <div class="max-w-6xl mx-auto space-y-6">

    <!-- TOP HARDWARE MODULE: STATUS BAR & PROFILE SWITCHER -->
    <header class="chassis-rack p-4 sm:p-5 flex flex-col md:flex-row items-center justify-between gap-4">
      
      <!-- SCREWS TOP CORNERS -->
      <div class="absolute top-2 left-2 rack-screw">✜</div>
      <div class="absolute top-2 right-2 rack-screw">✜</div>
      <div class="absolute bottom-2 left-2 rack-screw">✜</div>
      <div class="absolute bottom-2 right-2 rack-screw">✜</div>

      <!-- BRAND & VFD READOUT -->
      <div class="flex items-center gap-4">
        <!-- VINTAGE VACUUM PREAMP TUBES -->
        <div class="flex items-center gap-1.5 p-1.5 bg-black/40 rounded-lg border border-white/5">
          <div class="vacuum-tube">
            <div class="tube-filament"></div>
          </div>
          <div class="vacuum-tube">
            <div class="tube-filament"></div>
          </div>
        </div>

        <div>
          <div class="flex items-center gap-2">
            <span class="inline-block w-2.5 h-2.5 rounded-full bg-emerald-400 shadow-[0_0_8px_#34d399] animate-pulse"></span>
            <h1 class="text-lg sm:text-xl font-orbitron font-extrabold tracking-wider bg-gradient-to-r from-amber-400 via-orange-400 to-cyan-400 bg-clip-text text-transparent">
              ANTIGRAVITY SOUND FORGE MK-IV
            </h1>
            <span class="text-[9px] font-mono px-2 py-0.5 rounded bg-amber-500/10 text-amber-300 border border-amber-500/30">
              ANALOG HYBRID HARDWARE
            </span>
          </div>
          <p class="text-xs text-slate-400 font-mono flex items-center gap-2 mt-0.5">
            <span class="text-cyan-400">DSP: 24-BIT/48kHz</span> • 
            <span class="text-amber-400">TUBE SAT: WARM</span> • 
            <span class="text-slate-400">STUDIO MASTER BUS</span>
          </p>
        </div>
      </div>

      <!-- WORKSPACE SELECTOR SWITCHES (MPC STYLE BUTTONS) -->
      <div class="flex items-center gap-3 bg-black/50 p-1.5 rounded-xl border border-white/10 w-full sm:w-auto">
        <button id="btnSwitchRap" class="flex-1 sm:flex-none px-4 py-2.5 rounded-lg font-orbitron text-xs font-bold tracking-wider transition-all duration-200 flex items-center justify-center gap-2 bg-gradient-to-r from-amber-500/20 to-orange-500/20 border border-amber-400/60 text-amber-200 shadow-[0_0_15px_rgba(255,183,3,0.3)]">
          <span class="text-base">🎙️</span> MI RAP PERSONAL (LETRAS & BEATS)
        </button>
        <button id="btnSwitchFreja" class="flex-1 sm:flex-none px-4 py-2.5 rounded-lg font-orbitron text-xs font-bold tracking-wider transition-all duration-200 flex items-center justify-center gap-2 bg-slate-900 border border-slate-700/60 text-slate-400 hover:text-pink-300 hover:border-pink-500/40">
          <span class="text-base">🎻</span> FREJA & EL GRAN ARCANO
        </button>
      </div>

    </header>

    <!-- ===================================================================== -->
    <!-- MODO 1: MI RAP PERSONAL (TUS LETRAS & TU VOZ & MPC BEATMAKER)         -->
    <!-- ===================================================================== -->
    <main id="workspaceRap" class="space-y-6">

      <!-- TOP HARDWARE CONSOLE: OSCILLOSCOPE + DUAL VU METERS + TURNTABLE -->
      <section class="chassis-rack p-4 sm:p-6 grid grid-cols-1 lg:grid-cols-12 gap-5 items-center">
        
        <!-- MODULE A: CRT REALTIME OSCILLOSCOPE (5 COLS) -->
        <div class="lg:col-span-5 space-y-2">
          <div class="flex items-center justify-between">
            <div class="flex items-center gap-2">
              <span class="w-2 h-2 rounded-full bg-cyan-400 shadow-[0_0_6px_#22ffee]"></span>
              <span class="font-orbitron text-[11px] font-bold text-cyan-300 tracking-wider">SPECTRUM OSCILLOSCOPE</span>
            </div>
            <span class="text-[10px] font-mono text-slate-400">SWEEP: 40Hz - 16kHz</span>
          </div>

          <div class="crt-screen h-36 flex items-center justify-center relative">
            <canvas id="studioOscilloscope" class="w-full h-full"></canvas>
            <div class="absolute bottom-2 left-3 font-mono text-[9px] text-cyan-400/70 tracking-widest pointer-events-none">
              CH-1 IN // MONO SUM // LIVE PULSE
            </div>
          </div>
        </div>

        <!-- MODULE B: DUAL ANALOG STEREO VU METERS (3 COLS) -->
        <div class="lg:col-span-3 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-orbitron text-[11px] font-bold text-amber-300 tracking-wider">STEREO VU METERS</span>
            <span class="text-[10px] font-mono text-red-400">CLIP +3dB</span>
          </div>

          <div class="grid grid-cols-2 gap-2">
            <!-- LEFT CHANNEL METER -->
            <div class="vu-meter-housing p-2 text-center">
              <div class="text-[8px] font-mono text-slate-400 mb-1">CH-L MASTER</div>
              <div class="vu-dial h-20 rounded-md flex flex-col justify-between p-1 relative">
                <div class="flex justify-between text-[7px] font-mono text-slate-300 px-1">
                  <span>-20</span><span>-10</span><span>0</span><span class="text-red-400">+3</span>
                </div>
                <div id="needleL" class="vu-needle"></div>
              </div>
            </div>

            <!-- RIGHT CHANNEL METER -->
            <div class="vu-meter-housing p-2 text-center">
              <div class="text-[8px] font-mono text-slate-400 mb-1">CH-R MASTER</div>
              <div class="vu-dial h-20 rounded-md flex flex-col justify-between p-1 relative">
                <div class="flex justify-between text-[7px] font-mono text-slate-300 px-1">
                  <span>-20</span><span>-10</span><span>0</span><span class="text-red-400">+3</span>
                </div>
                <div id="needleR" class="vu-needle"></div>
              </div>
            </div>
          </div>
        </div>

        <!-- MODULE C: VINYL TURNTABLE DECK & MASTER CONTROLS (4 COLS) -->
        <div class="lg:col-span-4 flex items-center justify-around bg-black/40 p-3 rounded-2xl border border-white/5">
          <!-- VINYL DISC -->
          <div class="flex flex-col items-center gap-1.5">
            <div id="vinylDeck" class="vinyl-turntable flex items-center justify-center shadow-2xl" title="Click para Scratch / Pausar">
              <div class="vinyl-label font-mono">
                <span>33 RPM<br>HIP HOP</span>
              </div>
            </div>
            <span class="text-[10px] font-mono text-slate-400">VINYL GROOVE REC</span>
          </div>

          <!-- ROTARY DIAL CONTROLS -->
          <div class="flex flex-col gap-3">
            <!-- BPM KNOB -->
            <div class="flex items-center gap-2.5">
              <div id="knobBpm" class="rotary-knob" title="Ajustar Tempo">
                <div id="knobPointerBpm" class="knob-pointer"></div>
              </div>
              <div>
                <div class="text-[9px] font-orbitron text-slate-400 uppercase">TEMPO</div>
                <div id="dispBpmVal" class="text-sm font-mono font-bold text-amber-300">90 BPM</div>
              </div>
            </div>

            <!-- VINYL WARMTH KNOB -->
            <div class="flex items-center gap-2.5">
              <div id="knobVinyl" class="rotary-knob" title="Saturación de Vinilo">
                <div id="knobPointerVinyl" class="knob-pointer" style="background:#ff5400; box-shadow:0 0 6px #ff5400;"></div>
              </div>
              <div>
                <div class="text-[9px] font-orbitron text-slate-400 uppercase">TUBE WARMTH</div>
                <div id="dispVinylVal" class="text-sm font-mono font-bold text-orange-400">+8.5 dB</div>
              </div>
            </div>
          </div>
        </div>

      </section>

      <!-- TACTILE MPC DRUM PAD SAMPLER: 8 REAL AUDIO TRIGGER PADS -->
      <section class="chassis-rack p-4 sm:p-6 space-y-4">
        
        <div class="flex flex-wrap items-center justify-between gap-3 border-b border-white/5 pb-3">
          <div class="flex items-center gap-2.5">
            <span class="text-lg">🎛️</span>
            <div>
              <h2 class="font-orbitron text-sm font-bold tracking-wider text-slate-200">
                AKAI/SP-404 TACTILE DRUM PADS
              </h2>
              <p class="text-xs text-slate-400">
                Toca con el ratón o usa las teclas numéricas del teclado <kbd class="px-1.5 py-0.5 rounded bg-zinc-800 text-amber-300 font-mono text-[10px]">1 - 8</kbd> para disparar percusiones reales sintetizadas en tu navegador.
              </p>
            </div>
          </div>

          <!-- PRESET RAP SELECTOR -->
          <div class="flex items-center gap-2">
            <span class="text-xs font-mono text-slate-400">PRESET:</span>
            <select id="presetRapSelect" class="bg-black/80 border border-slate-700 text-amber-300 font-mono text-xs rounded-lg px-3 py-1.5 focus:outline-none focus:border-amber-400">
              <option value="boombap">💿 90s Boom Bap (Chopin MPC3000)</option>
              <option value="lofi">☕ Lo-Fi Chill (Erik Satie SP-404)</option>
              <option value="darktrap">⚔️ Dark Trap (Vivaldi 808 Drill)</option>
              <option value="jazzrap">🎷 Jazz Rap Consciente (Blue Note 60s)</option>
              <option value="horror">🏰 Underground Grimy (Gothic Organ)</option>
            </select>
          </div>
        </div>

        <!-- 8 SILICONE PADS GRID -->
        <div class="grid grid-cols-2 sm:grid-cols-4 lg:grid-cols-8 gap-3">
          
          <!-- PAD 1: KICK -->
          <div class="mpc-pad p-3 h-28 flex flex-col justify-between" data-pad="1" data-sound="kick" style="--pad-color:#ff5400;">
            <div class="mpc-pad-indicator"></div>
            <div class="text-[10px] font-mono text-slate-400">[1] KEY</div>
            <div>
              <div class="font-orbitron font-extrabold text-sm text-orange-400">808 KICK</div>
              <div class="text-[9px] font-mono text-slate-400">Deep Sub 42Hz</div>
            </div>
          </div>

          <!-- PAD 2: SNARE -->
          <div class="mpc-pad p-3 h-28 flex flex-col justify-between" data-pad="2" data-sound="snare" style="--pad-color:#ff2a85;">
            <div class="mpc-pad-indicator"></div>
            <div class="text-[10px] font-mono text-slate-400">[2] KEY</div>
            <div>
              <div class="font-orbitron font-extrabold text-sm text-pink-400">CRISP SNARE</div>
              <div class="text-[9px] font-mono text-slate-400">White Noise Pop</div>
            </div>
          </div>

          <!-- PAD 3: CLOSED HAT -->
          <div class="mpc-pad p-3 h-28 flex flex-col justify-between" data-pad="3" data-sound="hihat_closed" style="--pad-color:#00f5d4;">
            <div class="mpc-pad-indicator"></div>
            <div class="text-[10px] font-mono text-slate-400">[3] KEY</div>
            <div>
              <div class="font-orbitron font-extrabold text-sm text-cyan-300">CLOSED HAT</div>
              <div class="text-[9px] font-mono text-slate-400">Tight 9kHz Tick</div>
            </div>
          </div>

          <!-- PAD 4: OPEN HAT -->
          <div class="mpc-pad p-3 h-28 flex flex-col justify-between" data-pad="4" data-sound="hihat_open" style="--pad-color:#22ffee;">
            <div class="mpc-pad-indicator"></div>
            <div class="text-[10px] font-mono text-slate-400">[4] KEY</div>
            <div>
              <div class="font-orbitron font-extrabold text-sm text-cyan-200">OPEN HAT</div>
              <div class="text-[9px] font-mono text-slate-400">Sizzle Decay</div>
            </div>
          </div>

          <!-- PAD 5: VINYL SCRATCH -->
          <div class="mpc-pad p-3 h-28 flex flex-col justify-between" data-pad="5" data-sound="vinyl" style="--pad-color:#ffb703;">
            <div class="mpc-pad-indicator"></div>
            <div class="text-[10px] font-mono text-slate-400">[5] KEY</div>
            <div>
              <div class="font-orbitron font-extrabold text-sm text-amber-300">VINYL CHOP</div>
              <div class="text-[9px] font-mono text-slate-400">Dust Crackle</div>
            </div>
          </div>

          <!-- PAD 6: SUB BASS -->
          <div class="mpc-pad p-3 h-28 flex flex-col justify-between" data-pad="6" data-sound="sub" style="--pad-color:#9d4edd;">
            <div class="mpc-pad-indicator"></div>
            <div class="text-[10px] font-mono text-slate-400">[6] KEY</div>
            <div>
              <div class="font-orbitron font-extrabold text-sm text-purple-300">LOW SUB 808</div>
              <div class="text-[9px] font-mono text-slate-400">Sine Boom 35Hz</div>
            </div>
          </div>

          <!-- PAD 7: RHODES CHORD -->
          <div class="mpc-pad p-3 h-28 flex flex-col justify-between" data-pad="7" data-sound="rhodes" style="--pad-color:#ff70a6;">
            <div class="mpc-pad-indicator"></div>
            <div class="text-[10px] font-mono text-slate-400">[7] KEY</div>
            <div>
              <div class="font-orbitron font-extrabold text-sm text-rose-300">CHOP CHORD</div>
              <div class="text-[9px] font-mono text-slate-400">Minor 9th Warm</div>
            </div>
          </div>

          <!-- PAD 8: VOCAL STAB -->
          <div class="mpc-pad p-3 h-28 flex flex-col justify-between" data-pad="8" data-sound="vocal" style="--pad-color:#10b981;">
            <div class="mpc-pad-indicator"></div>
            <div class="text-[10px] font-mono text-slate-400">[8] KEY</div>
            <div>
              <div class="font-orbitron font-extrabold text-sm text-emerald-300">BREATH/VOX</div>
              <div class="text-[9px] font-mono text-slate-400">Acoustic Air</div>
            </div>
          </div>

        </div>

      </section>

      <!-- TWO COLUMNS: VOCAL BOOTH / TELEPROMPTER & BEAT PROMPT GENERATOR -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">

        <!-- COLUMN 1: CABINA VOCAL & TELEPROMPTER DE BARRAS (7 COLS) -->
        <section class="lg:col-span-7 chassis-rack p-5 sm:p-6 space-y-5">
          
          <div class="flex items-center justify-between border-b border-white/5 pb-3">
            <div class="flex items-center gap-2">
              <span class="text-xl">🎙️</span>
              <div>
                <h3 class="font-orbitron text-sm font-bold text-slate-200">CABINA VOCAL & TELEPROMPTER</h3>
                <p class="text-xs text-slate-400">Escribe tus 16 barras y graba tu toma en directo sobre el metrónomo.</p>
              </div>
            </div>

            <!-- CONTROLES METRÓNOMO Y EJEMPLO -->
            <div class="flex items-center gap-2">
              <button id="btnEjemploBarras" class="text-xs px-2.5 py-1.5 rounded-lg bg-zinc-800 text-amber-300 border border-amber-500/30 hover:bg-zinc-700 transition font-mono">
                📝 Cargar 16 Barras
              </button>
              <button id="btnMetronomo" class="text-xs px-3 py-1.5 rounded-lg bg-zinc-800 border border-slate-700 text-slate-300 hover:text-cyan-300 transition flex items-center gap-1.5 font-mono">
                <span id="metroIcon">⏱️</span> <span id="metroLabel">Metrónomo (90)</span>
              </button>
            </div>
          </div>

          <!-- CUADRO DE ESCRITURA & TELEPROMPTER -->
          <div class="space-y-2">
            <div class="flex items-center justify-between text-xs font-mono text-slate-400">
              <span id="barrasCount">16 Barras recomendadas (Compases de 4 tiempos)</span>
              <span class="text-cyan-400">MICROPHONE INPUT READY</span>
            </div>
            <textarea id="rapLetras" rows="9" class="w-full bg-black/90 border border-slate-700/80 rounded-xl p-3.5 text-slate-200 font-mono text-xs leading-relaxed focus:outline-none focus:border-amber-400 focus:shadow-[0_0_15px_rgba(255,183,3,0.25)]" placeholder="Escribe aquí tus rimas barra por barra...
1. Camino entre la niebla sin buscar aprobación...
2. Guardé cada caída como parte del guion..."></textarea>
          </div>

          <!-- MÓDULO DE GRABACIÓN DE AUDIO (MEDIA RECORDER) -->
          <div class="bg-black/60 p-4 rounded-xl border border-white/10 flex flex-col sm:flex-row items-center justify-between gap-4">
            
            <div class="flex items-center gap-3">
              <div id="recordStatusDot" class="w-4 h-4 rounded-full bg-red-600 shadow-[0_0_10px_#ef4444]"></div>
              <div>
                <div class="text-[10px] font-orbitron text-slate-400 uppercase">TIEMPO DE TOMA</div>
                <div id="recordTimer" class="text-xl font-mono font-bold text-red-400">00:00</div>
              </div>
            </div>

            <div class="flex items-center gap-3 w-full sm:w-auto">
              <button id="btnGrabarVoz" class="flex-1 sm:flex-none px-5 py-2.5 rounded-xl font-orbitron text-xs font-bold tracking-wider bg-red-600 hover:bg-red-500 text-white shadow-[0_0_20px_rgba(239,68,68,0.5)] transition flex items-center justify-center gap-2">
                <span id="recordIcon">🔴</span> GRABAR TOMA VOCAL
              </button>
              <button id="btnDetenerVoz" class="hidden flex-1 sm:flex-none px-5 py-2.5 rounded-xl font-orbitron text-xs font-bold tracking-wider bg-amber-500 hover:bg-amber-400 text-black shadow-[0_0_20px_rgba(255,183,3,0.5)] transition flex items-center justify-center gap-2">
                ⏹️ DETENER & GUARDAR
              </button>
            </div>

          </div>

          <!-- REPRODUCTOR DE LA TOMA GRABADA -->
          <div id="audioPlaybackContainer" class="hidden bg-amber-500/10 p-3.5 rounded-xl border border-amber-500/30 flex flex-col sm:flex-row items-center justify-between gap-3">
            <div class="flex items-center gap-2">
              <span class="text-lg">🎧</span>
              <span class="text-xs font-mono text-amber-200">Toma de voz grabada con éxito:</span>
            </div>
            <audio id="recordedAudioPlayer" controls class="h-8 max-w-xs"></audio>
            <a id="btnDescargarToma" download="mi_voz_toma_rap.webm" class="px-3 py-1.5 rounded-lg bg-amber-500 hover:bg-amber-400 text-black font-mono text-xs font-bold transition flex items-center gap-1.5">
              💾 Descargar Audio (.webm)
            </a>
          </div>

        </section>

        <!-- COLUMN 2: GENERADOR DE BEATS INSTRUMENTALES PUROS (5 COLS) -->
        <section class="lg:col-span-5 chassis-rack p-5 sm:p-6 space-y-4">
          
          <div class="border-b border-white/5 pb-3">
            <h3 class="font-orbitron text-sm font-bold text-slate-200">ALQUIMIA DE BEAT (AI PROMPTS)</h3>
            <p class="text-xs text-slate-400">Genera instrumentales limpios sin voces falsas para montar tu voz encima.</p>
          </div>

          <!-- CONFIGURACIÓN RÁPIDA -->
          <div class="space-y-3">
            <div>
              <label class="text-[10px] font-orbitron uppercase text-amber-400 font-bold">1. Sample / Base Sonora</label>
              <input id="rapSample" type="text" class="w-full mt-1 bg-black/80 border border-slate-700 rounded-lg px-3 py-2 text-xs font-mono text-slate-200 focus:outline-none focus:border-amber-400" value="Chopin Nocturno Op. 9 No. 1 re-sampleado en MPC3000 con polvo de vinilo">
            </div>

            <div>
              <label class="text-[10px] font-orbitron uppercase text-amber-400 font-bold">2. Estilo de Batería & Subgénero</label>
              <input id="rapSubgenero" type="text" class="w-full mt-1 bg-black/80 border border-slate-700 rounded-lg px-3 py-2 text-xs font-mono text-slate-200 focus:outline-none focus:border-amber-400" value="Boom Bap Clásico 90s (MPC3000, bombo gordo y caja crujiente)">
            </div>

            <div class="grid grid-cols-2 gap-3">
              <div>
                <label class="text-[10px] font-orbitron uppercase text-amber-400 font-bold">3. Tempo (BPM)</label>
                <input id="rapBpmInput" type="number" min="60" max="180" value="90" class="w-full mt-1 bg-black/80 border border-slate-700 rounded-lg px-3 py-2 text-xs font-mono text-slate-200 focus:outline-none focus:border-amber-400">
              </div>
              <div>
                <label class="text-[10px] font-orbitron uppercase text-amber-400 font-bold">4. Textura Analógica</label>
                <input id="rapTextura" type="text" class="w-full mt-1 bg-black/80 border border-slate-700 rounded-lg px-3 py-2 text-xs font-mono text-slate-200 focus:outline-none focus:border-amber-400" value="Crujido de aguja de vinilo y bajo analógico gordo">
              </div>
            </div>

            <div>
              <label class="text-[10px] font-orbitron uppercase text-amber-400 font-bold">5. Mood / Emoción</label>
              <input id="rapMood" type="text" class="w-full mt-1 bg-black/80 border border-slate-700 rounded-lg px-3 py-2 text-xs font-mono text-slate-200 focus:outline-none focus:border-amber-400" value="Introspección nocturna, superación personal y filosofía de vida">
            </div>

            <button id="btnGenerarBeatPrompts" class="w-full py-2.5 rounded-xl font-orbitron text-xs font-bold tracking-wider bg-gradient-to-r from-amber-500 to-orange-500 hover:from-amber-400 hover:to-orange-400 text-black shadow-[0_0_15px_rgba(255,183,3,0.4)] transition">
              ⚡ ACTUALIZAR PROMPTS DE BEAT
            </button>
          </div>

          <!-- TABS DE PROMPT SUNO / UDIO / PORTADA -->
          <div class="pt-2">
            <div class="flex items-center gap-1.5 border-b border-white/10 pb-2">
              <button class="tab-beat active px-3 py-1.5 rounded-lg text-xs font-mono font-bold bg-amber-500/20 text-amber-300 border border-amber-500/40" data-target="boxBeatSuno">Suno v3.5/v4</button>
              <button class="tab-beat px-3 py-1.5 rounded-lg text-xs font-mono font-bold text-slate-400 hover:text-amber-300" data-target="boxBeatUdio">Udio v1.5</button>
              <button class="tab-beat px-3 py-1.5 rounded-lg text-xs font-mono font-bold text-slate-400 hover:text-amber-300" data-target="boxBeatCover">Portada 35mm</button>
            </div>

            <!-- TAB CONTENT 1: SUNO -->
            <div id="boxBeatSuno" class="tab-beat-content space-y-3 pt-3">
              <div>
                <div class="flex items-center justify-between text-[10px] font-mono text-slate-400 mb-1">
                  <span>STYLE / GENRE BOX (Sin voces)</span>
                  <button class="copy-btn text-cyan-400 hover:underline" data-copy="rapSunoStyle">Copiar</button>
                </div>
                <textarea id="rapSunoStyle" rows="3" readonly class="w-full bg-black/90 border border-slate-800 rounded-lg p-2.5 font-mono text-[11px] text-amber-200 select-all focus:outline-none"></textarea>
              </div>

              <div>
                <div class="flex items-center justify-between text-[10px] font-mono text-slate-400 mb-1">
                  <span>LYRICS / STRUCTURE BOX (Instrumental Tags)</span>
                  <button class="copy-btn text-cyan-400 hover:underline" data-copy="rapSunoStruct">Copiar</button>
                </div>
                <textarea id="rapSunoStruct" rows="4" readonly class="w-full bg-black/90 border border-slate-800 rounded-lg p-2.5 font-mono text-[11px] text-slate-300 select-all focus:outline-none"></textarea>
              </div>
            </div>

            <!-- TAB CONTENT 2: UDIO -->
            <div id="boxBeatUdio" class="tab-beat-content hidden space-y-3 pt-3">
              <div>
                <div class="flex items-center justify-between text-[10px] font-mono text-slate-400 mb-1">
                  <span>PROMPT PARA UDIO (Manual Mode / Instrumental)</span>
                  <button class="copy-btn text-cyan-400 hover:underline" data-copy="rapUdioPrompt">Copiar</button>
                </div>
                <textarea id="rapUdioPrompt" rows="5" readonly class="w-full bg-black/90 border border-slate-800 rounded-lg p-2.5 font-mono text-[11px] text-amber-200 select-all focus:outline-none"></textarea>
              </div>
            </div>

            <!-- TAB CONTENT 3: PORTADA -->
            <div id="boxBeatCover" class="tab-beat-content hidden space-y-3 pt-3">
              <div>
                <div class="flex items-center justify-between text-[10px] font-mono text-slate-400 mb-1">
                  <span>MIDJOURNEY / FLUX (Portada de Álbum Rap 35mm)</span>
                  <button class="copy-btn text-cyan-400 hover:underline" data-copy="rapCoverPrompt">Copiar</button>
                </div>
                <textarea id="rapCoverPrompt" rows="5" readonly class="w-full bg-black/90 border border-slate-800 rounded-lg p-2.5 font-mono text-[11px] text-orange-200 select-all focus:outline-none"></textarea>
              </div>
            </div>

          </div>

        </section>

      </div>

    </main>

    <!-- ===================================================================== -->
    <!-- MODO 2: FREJA LINDHOLM & EL GRAN ARCANO (PIPELINE SINFÓNICO FANTASY) -->
    <!-- ===================================================================== -->
    <main id="workspaceFreja" class="hidden space-y-6">

      <!-- HERO BANNER FREJA -->
      <section class="chassis-rack p-5 sm:p-7 flex flex-col md:flex-row items-center justify-between gap-6 border-pink-500/20">
        
        <div class="flex items-center gap-5">
          <div class="relative">
            <img src="{freja_avatar}" alt="Freja Lindholm" class="w-20 h-20 sm:w-24 sm:h-24 rounded-2xl object-cover border-2 border-pink-500/50 shadow-[0_0_25px_rgba(255,42,133,0.4)]">
            <span class="absolute -bottom-1 -right-1 px-2 py-0.5 rounded-full text-[9px] font-cinzel font-bold bg-pink-900 text-pink-200 border border-pink-500">
              MEZZO
            </span>
          </div>

          <div class="space-y-1">
            <div class="flex items-center gap-2">
              <span class="px-2.5 py-0.5 rounded-full text-[10px] font-orbitron font-bold bg-pink-500/20 border border-pink-500/40 text-pink-300">
                ✦ SINFONÍA NÓRDICA & DARK FANTASY
              </span>
            </div>
            <h2 class="text-xl sm:text-2xl font-cinzel font-black tracking-wider text-white">
              EL CALDERO DE FREJA & EL GRAN ARCANO
            </h2>
            <p class="text-xs text-slate-300 max-w-xl leading-relaxed">
              Pipeline de 5 etapas para componer sagas orquestales, coros en nórdico antiguo, cuerdas góticas y paisajes sonoros inmersivos de 30 minutos.
            </p>
          </div>
        </div>

        <!-- ASTROLABE SPINNING DISC -->
        <div class="flex flex-col items-center gap-1.5">
          <div class="astrolabe-disc flex items-center justify-center">
            <div class="w-16 h-16 rounded-full border border-purple-400/50 flex items-center justify-center text-xs font-cinzel text-purple-200 font-bold bg-black/60 shadow-inner">
              ARCANO
            </div>
          </div>
          <span class="text-[10px] font-cinzel text-purple-300">ASTROLABE RUNIC CLOCK</span>
        </div>

      </section>

      <!-- STEPPER NAVIGATION (5 ETAPAS) -->
      <nav class="chassis-rack p-3 grid grid-cols-2 sm:grid-cols-5 gap-2">
        <button class="step-pill active p-2.5 rounded-xl border border-pink-500/30 text-center transition bg-pink-500/20" data-step="1">
          <div class="text-[9px] font-orbitron text-pink-300">ETAPA 01</div>
          <div class="text-xs font-cinzel font-bold text-white">Concepto & Lore</div>
        </button>
        <button class="step-pill p-2.5 rounded-xl border border-slate-800 text-center transition hover:border-pink-500/30" data-step="2">
          <div class="text-[9px] font-orbitron text-slate-400">ETAPA 02</div>
          <div class="text-xs font-cinzel font-bold text-slate-300">Tonalidad & Escala</div>
        </button>
        <button class="step-pill p-2.5 rounded-xl border border-slate-800 text-center transition hover:border-pink-500/30" data-step="3">
          <div class="text-[9px] font-orbitron text-slate-400">ETAPA 03</div>
          <div class="text-xs font-cinzel font-bold text-slate-300">Instrumentación</div>
        </button>
        <button class="step-pill p-2.5 rounded-xl border border-slate-800 text-center transition hover:border-pink-500/30" data-step="4">
          <div class="text-[9px] font-orbitron text-slate-400">ETAPA 04</div>
          <div class="text-xs font-cinzel font-bold text-slate-300">Estructura & 30 Min</div>
        </button>
        <button class="step-pill p-2.5 rounded-xl border border-slate-800 text-center transition hover:border-pink-500/30" data-step="5">
          <div class="text-[9px] font-orbitron text-slate-400">ETAPA 05</div>
          <div class="text-xs font-cinzel font-bold text-slate-300">Prompts Suno/Udio</div>
        </button>
      </nav>

      <!-- STAGES CONTAINER -->
      <div id="frejaStagesContainer">

        <!-- ETAPA 1 -->
        <article id="stage1" class="stage-section chassis-rack p-6 space-y-6">
          <div class="grid grid-cols-1 md:grid-cols-12 gap-6 items-center">
            <div class="md:col-span-8 space-y-3">
              <div class="text-[10px] font-orbitron text-pink-400 font-bold uppercase">✦ ETAPA 01: EL ORIGEN DEL VIAJE</div>
              <h3 class="text-xl font-cinzel font-bold text-white">El Gran Arcano & La Cámara de Piedra</h3>
              <p class="text-xs text-slate-300 leading-relaxed">
                Define el propósito místico de la obra. En esta etapa configuras si el oyente experimentará la lectura solitaria de grimorios, el vuelo sobre las cordilleras nórdicas o la introspección antes de la batalla.
              </p>
              
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 pt-2">
                <div>
                  <label class="text-[10px] font-orbitron text-slate-400 uppercase">Capítulo de la Saga</label>
                  <select id="frejaCapitulo" class="w-full mt-1 bg-black/80 border border-slate-700 rounded-lg px-3 py-2 text-xs font-mono text-pink-200">
                    <option>Capítulo I: El Despertar en la Torre Boreal</option>
                    <option>Capítulo II: La Invocación de la Niebla</option>
                    <option>Capítulo III: El Vuelo del Dragón de Obsidiana</option>
                    <option>Capítulo IV: Silencio en la Cámara del Trono</option>
                  </select>
                </div>
                <div>
                  <label class="text-[10px] font-orbitron text-slate-400 uppercase">Atmósfera Central</label>
                  <input type="text" value="Cuerdas frotadas, lluvia sobre vidrio gótico y coros etéreos" class="w-full mt-1 bg-black/80 border border-slate-700 rounded-lg px-3 py-2 text-xs font-mono text-slate-200">
                </div>
              </div>
            </div>

            <div class="md:col-span-4 flex justify-center">
              <img src="{arcano_reading}" alt="Lectura Arcano" class="w-full h-44 object-cover rounded-xl border border-pink-500/30 shadow-lg">
            </div>
          </div>

          <div class="flex justify-end pt-4 border-t border-white/5">
            <button class="btn-next px-5 py-2.5 rounded-xl font-orbitron text-xs font-bold bg-pink-600 hover:bg-pink-500 text-white transition flex items-center gap-2" data-next="2">
              CONTINUAR A TONALIDAD ➔
            </button>
          </div>
        </article>

        <!-- ETAPA 2 -->
        <article id="stage2" class="stage-section hidden chassis-rack p-6 space-y-6">
          <div class="grid grid-cols-1 md:grid-cols-12 gap-6 items-center">
            <div class="md:col-span-8 space-y-3">
              <div class="text-[10px] font-orbitron text-cyan-400 font-bold uppercase">✦ ETAPA 02: ARMONÍA & MISTICISMO</div>
              <h3 class="text-xl font-cinzel font-bold text-white">Escalas Modales & Frecuencias Antiguas</h3>
              <p class="text-xs text-slate-300 leading-relaxed">
                La música de Freja se fundamenta en modos dórico, eólico y frigio con afinación de cuerdas a 432Hz para resonancia contemplativa.
              </p>
              
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 pt-2">
                <div>
                  <label class="text-[10px] font-orbitron text-slate-400 uppercase">Modo / Escala Principal</label>
                  <select class="w-full mt-1 bg-black/80 border border-slate-700 rounded-lg px-3 py-2 text-xs font-mono text-cyan-200">
                    <option>Re Dórico (Melancolía Nórdica Heroica)</option>
                    <option>La Menor Natural / Eólico (Introspección Pura)</option>
                    <option>Mi Frigio (Misterio Arcano & Tensión)</option>
                    <option>Lidio Boreal (Éxtasis Celestial)</option>
                  </select>
                </div>
                <div>
                  <label class="text-[10px] font-orbitron text-slate-400 uppercase">Afinación & Dinámica</label>
                  <input type="text" value="A=432Hz, Pianissimo a Mezzoforte, Gran Reverberación" class="w-full mt-1 bg-black/80 border border-slate-700 rounded-lg px-3 py-2 text-xs font-mono text-slate-200">
                </div>
              </div>
            </div>

            <div class="md:col-span-4 flex justify-center">
              <img src="{arcano_sigil}" alt="Sigilo Arcano" class="w-full h-44 object-cover rounded-xl border border-cyan-500/30 shadow-lg">
            </div>
          </div>

          <div class="flex justify-between pt-4 border-t border-white/5">
            <button class="btn-prev px-4 py-2 rounded-xl font-orbitron text-xs font-bold bg-zinc-800 text-slate-300 hover:text-white" data-prev="1">
              ⬅ ANTERIOR
            </button>
            <button class="btn-next px-5 py-2.5 rounded-xl font-orbitron text-xs font-bold bg-pink-600 hover:bg-pink-500 text-white transition flex items-center gap-2" data-next="3">
              CONTINUAR A INSTRUMENTACIÓN ➔
            </button>
          </div>
        </article>

        <!-- ETAPA 3 -->
        <article id="stage3" class="stage-section hidden chassis-rack p-6 space-y-6">
          <div class="grid grid-cols-1 md:grid-cols-12 gap-6 items-center">
            <div class="md:col-span-8 space-y-3">
              <div class="text-[10px] font-orbitron text-amber-400 font-bold uppercase">✦ ETAPA 03: EL ENSAMBLE ORQUESTAL</div>
              <h3 class="text-xl font-cinzel font-bold text-white">Instrumentos Tradicionales & Solistas</h3>
              <p class="text-xs text-slate-300 leading-relaxed">
                Selecciona la dotación tímbrica: Nyckelharpa sueca, Hardanger fiddle, flautas de hueso, coros sacros y chelos profundos.
              </p>
              
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 pt-2">
                <div>
                  <label class="text-[10px] font-orbitron text-slate-400 uppercase">Solista Protagonista</label>
                  <select class="w-full mt-1 bg-black/80 border border-slate-700 rounded-lg px-3 py-2 text-xs font-mono text-amber-200">
                    <option>Cello Solo Sollozante & Voz Mezzosoprano</option>
                    <option>Nyckelharpa Nórdica & Coro de Voces Blancas</option>
                    <option>Piano de Cola con Sordina de Fieltro</option>
                    <option>Cuernos de Guerra & Gran Ensamble de Cuerdas</option>
                  </select>
                </div>
                <div>
                  <label class="text-[10px] font-orbitron text-slate-400 uppercase">Textura Secundaria</label>
                  <input type="text" value="Taiko ceremonial lejano, arpa celta y susurros de runas" class="w-full mt-1 bg-black/80 border border-slate-700 rounded-lg px-3 py-2 text-xs font-mono text-slate-200">
                </div>
              </div>
            </div>

            <div class="md:col-span-4 flex justify-center">
              <img src="{arcano_dragon}" alt="Dragón Arcano" class="w-full h-44 object-cover rounded-xl border border-amber-500/30 shadow-lg">
            </div>
          </div>

          <div class="flex justify-between pt-4 border-t border-white/5">
            <button class="btn-prev px-4 py-2 rounded-xl font-orbitron text-xs font-bold bg-zinc-800 text-slate-300 hover:text-white" data-prev="2">
              ⬅ ANTERIOR
            </button>
            <button class="btn-next px-5 py-2.5 rounded-xl font-orbitron text-xs font-bold bg-pink-600 hover:bg-pink-500 text-white transition flex items-center gap-2" data-next="4">
              CONTINUAR A ESTRUCTURA ➔
            </button>
          </div>
        </article>

        <!-- ETAPA 4 -->
        <article id="stage4" class="stage-section hidden chassis-rack p-6 space-y-6">
          <div class="grid grid-cols-1 md:grid-cols-12 gap-6 items-center">
            <div class="md:col-span-8 space-y-3">
              <div class="text-[10px] font-orbitron text-purple-400 font-bold uppercase">✦ ETAPA 04: ARQUITECTURA DE 30 MINUTOS</div>
              <h3 class="text-xl font-cinzel font-bold text-white">Respiración Sonora & Formato YouTube</h3>
              <p class="text-xs text-slate-300 leading-relaxed">
                Diseñado para retener la atención sin saturar el oído: 80% paisajes instrumentales contemplativos para trabajar o leer, con interludios vocales de Freja cada 7-10 minutos.
              </p>
              
              <div class="p-3 bg-black/60 rounded-xl border border-purple-500/30 font-mono text-xs text-purple-200 space-y-1">
                <div>• [00:00 - 07:30] Obertura Instrumental Silenciosa (Atmósfera de Estudio)</div>
                <div>• [07:30 - 10:15] Aparición Coral de Freja (Lírica en Nórdico Antiguo)</div>
                <div>• [10:15 - 22:00] Expansión Sinfónica Profunda (Enfoque Total)</div>
                <div>• [22:00 - 25:30] Clímax Polifónico & Gran Arcano</div>
                <div>• [25:30 - 30:00] Desvanecimiento en Niebla & Resonancia</div>
              </div>
            </div>

            <div class="md:col-span-4 flex justify-center">
              <img src="{arcano_tower_window}" alt="Ventana de la Torre" class="w-full h-44 object-cover rounded-xl border border-purple-500/30 shadow-lg">
            </div>
          </div>

          <div class="flex justify-between pt-4 border-t border-white/5">
            <button class="btn-prev px-4 py-2 rounded-xl font-orbitron text-xs font-bold bg-zinc-800 text-slate-300 hover:text-white" data-prev="3">
              ⬅ ANTERIOR
            </button>
            <button class="btn-next px-5 py-2.5 rounded-xl font-orbitron text-xs font-bold bg-pink-600 hover:bg-pink-500 text-white transition flex items-center gap-2" data-next="5">
              GENERAR PROMPTS FINALES ➔
            </button>
          </div>
        </article>

        <!-- ETAPA 5 -->
        <article id="stage5" class="stage-section hidden chassis-rack p-6 space-y-6">
          <div class="border-b border-white/5 pb-3">
            <div class="text-[10px] font-orbitron text-emerald-400 font-bold uppercase">✦ ETAPA 05: GENERACIÓN FINAL</div>
            <h3 class="text-xl font-cinzel font-bold text-white">Prompts Listos para Suno v3.5/v4 & Udio</h3>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            
            <div class="space-y-2">
              <div class="flex items-center justify-between text-xs font-mono text-slate-400">
                <span>SUNO: ESTILO & ORQUESTA</span>
                <button class="copy-btn text-cyan-400 hover:underline" data-copy="frejaSunoPrompt">Copiar</button>
              </div>
              <textarea id="frejaSunoPrompt" rows="6" readonly class="w-full bg-black/90 border border-slate-800 rounded-lg p-3 font-mono text-xs text-pink-200 select-all focus:outline-none">Nordic dark fantasy orchestral suite, Freja Lindholm Mezzo-soprano solo, ancient Old Norse lyrical chants, Re Dorian mode, weeping solo cello, authentic nyckelharpa, deep reverberant hall, 62 BPM, cinematic pacing, ambient focus, seamless extended loop for 30 min focus, zero modern synths.</textarea>
            </div>

            <div class="space-y-2">
              <div class="flex items-center justify-between text-xs font-mono text-slate-400">
                <span>UDIO: PROMPT CINEMATOGRÁFICO</span>
                <button class="copy-btn text-cyan-400 hover:underline" data-copy="frejaUdioPrompt">Copiar</button>
              </div>
              <textarea id="frejaUdioPrompt" rows="6" readonly class="w-full bg-black/90 border border-slate-800 rounded-lg p-3 font-mono text-xs text-purple-200 select-all focus:outline-none">dark fantasy orchestral soundtrack, Mezzo soprano vocalise, Scandinavian folk strings, somber atmosphere, solemn stone cathedral acoustics, cinematic fantasy score, slow tempo, contemplative mood, epic emotional buildup.</textarea>
            </div>

          </div>

          <div class="flex justify-between pt-4 border-t border-white/5">
            <button class="btn-prev px-4 py-2 rounded-xl font-orbitron text-xs font-bold bg-zinc-800 text-slate-300 hover:text-white" data-prev="4">
              ⬅ VOLVER A ESTRUCTURA
            </button>
            <button class="btn-skip px-5 py-2 rounded-xl font-orbitron text-xs font-bold bg-gradient-to-r from-pink-600 to-purple-600 text-white" data-jump="1">
              🔄 REINICIAR VIAJE
            </button>
          </div>
        </article>

      </div>

    </main>

  </div>

  <!-- JAVASCRIPT: WEB AUDIO SYNTHESIS, VISUALIZER, VU METERS & LOGIC -->
  <script>
    // PROFILE SWITCHER
    const btnSwitchRap = document.getElementById('btnSwitchRap');
    const btnSwitchFreja = document.getElementById('btnSwitchFreja');
    const workspaceRap = document.getElementById('workspaceRap');
    const workspaceFreja = document.getElementById('workspaceFreja');

    btnSwitchRap.addEventListener('click', () => {
      btnSwitchRap.className = "flex-1 sm:flex-none px-4 py-2.5 rounded-lg font-orbitron text-xs font-bold tracking-wider transition-all duration-200 flex items-center justify-center gap-2 bg-gradient-to-r from-amber-500/20 to-orange-500/20 border border-amber-400/60 text-amber-200 shadow-[0_0_15px_rgba(255,183,3,0.3)]";
      btnSwitchFreja.className = "flex-1 sm:flex-none px-4 py-2.5 rounded-lg font-orbitron text-xs font-bold tracking-wider transition-all duration-200 flex items-center justify-center gap-2 bg-slate-900 border border-slate-700/60 text-slate-400 hover:text-pink-300";
      workspaceRap.classList.remove('hidden');
      workspaceFreja.classList.add('hidden');
    });

    btnSwitchFreja.addEventListener('click', () => {
      btnSwitchFreja.className = "flex-1 sm:flex-none px-4 py-2.5 rounded-lg font-orbitron text-xs font-bold tracking-wider transition-all duration-200 flex items-center justify-center gap-2 bg-gradient-to-r from-pink-500/20 to-purple-500/20 border border-pink-500/60 text-pink-200 shadow-[0_0_15px_rgba(255,42,133,0.4)]";
      btnSwitchRap.className = "flex-1 sm:flex-none px-4 py-2.5 rounded-lg font-orbitron text-xs font-bold tracking-wider transition-all duration-200 flex items-center justify-center gap-2 bg-slate-900 border border-slate-700/60 text-slate-400 hover:text-amber-300";
      workspaceFreja.classList.remove('hidden');
      workspaceRap.classList.add('hidden');
    });

    // ====================================================================
    // WEB AUDIO SYNTHESIZER ENGINE (FOR TACTILE PADS)
    // ====================================================================
    let audioCtx = null;
    function getAudioContext() {
      if (!audioCtx) {
        audioCtx = new (window.AudioContext || window.webkitAudioContext)();
      }
      if (audioCtx.state === 'suspended') {
        audioCtx.resume();
      }
      return audioCtx;
    }

    // TRIGGER SOUND FOR PADS
    function playPadSound(soundType) {
      const ctx = getAudioContext();
      triggerMeterBounce(0.6 + Math.random() * 0.4);

      if (soundType === 'kick') {
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.frequency.setValueAtTime(140, ctx.currentTime);
        osc.frequency.exponentialRampToValueAtTime(38, ctx.currentTime + 0.12);
        gain.gain.setValueAtTime(1, ctx.currentTime);
        gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.35);
        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start();
        osc.stop(ctx.currentTime + 0.35);
      } else if (soundType === 'snare') {
        // Noise burst + pop
        const bufferSize = ctx.sampleRate * 0.2;
        const buffer = ctx.createBuffer(1, bufferSize, ctx.sampleRate);
        const data = buffer.getChannelData(0);
        for (let i = 0; i < bufferSize; i++) {
          data[i] = (Math.random() * 2 - 1) * Math.exp(-i / (ctx.sampleRate * 0.05));
        }
        const noise = ctx.createBufferSource();
        noise.buffer = buffer;
        const filter = ctx.createBiquadFilter();
        filter.type = 'highpass';
        filter.frequency.value = 1000;
        const gain = ctx.createGain();
        gain.gain.value = 0.8;
        noise.connect(filter);
        filter.connect(gain);
        gain.connect(ctx.destination);
        noise.start();

        const osc = ctx.createOscillator();
        const oscGain = ctx.createGain();
        osc.type = 'triangle';
        osc.frequency.setValueAtTime(180, ctx.currentTime);
        osc.frequency.exponentialRampToValueAtTime(60, ctx.currentTime + 0.1);
        oscGain.gain.setValueAtTime(0.7, ctx.currentTime);
        oscGain.gain.exponentialRampToValueAtTime(0.01, ctx.currentTime + 0.12);
        osc.connect(oscGain);
        oscGain.connect(ctx.destination);
        osc.start();
        osc.stop(ctx.currentTime + 0.12);
      } else if (soundType === 'hihat_closed') {
        const bufferSize = ctx.sampleRate * 0.05;
        const buffer = ctx.createBuffer(1, bufferSize, ctx.sampleRate);
        const data = buffer.getChannelData(0);
        for (let i = 0; i < bufferSize; i++) {
          data[i] = (Math.random() * 2 - 1) * Math.exp(-i / (ctx.sampleRate * 0.015));
        }
        const noise = ctx.createBufferSource();
        noise.buffer = buffer;
        const filter = ctx.createBiquadFilter();
        filter.type = 'highpass';
        filter.frequency.value = 7000;
        const gain = ctx.createGain();
        gain.gain.value = 0.5;
        noise.connect(filter);
        filter.connect(gain);
        gain.connect(ctx.destination);
        noise.start();
      } else if (soundType === 'hihat_open') {
        const bufferSize = ctx.sampleRate * 0.3;
        const buffer = ctx.createBuffer(1, bufferSize, ctx.sampleRate);
        const data = buffer.getChannelData(0);
        for (let i = 0; i < bufferSize; i++) {
          data[i] = (Math.random() * 2 - 1) * Math.exp(-i / (ctx.sampleRate * 0.08));
        }
        const noise = ctx.createBufferSource();
        noise.buffer = buffer;
        const filter = ctx.createBiquadFilter();
        filter.type = 'highpass';
        filter.frequency.value = 6000;
        const gain = ctx.createGain();
        gain.gain.value = 0.6;
        noise.connect(filter);
        filter.connect(gain);
        gain.connect(ctx.destination);
        noise.start();
      } else if (soundType === 'vinyl') {
        const bufferSize = ctx.sampleRate * 0.15;
        const buffer = ctx.createBuffer(1, bufferSize, ctx.sampleRate);
        const data = buffer.getChannelData(0);
        for (let i = 0; i < bufferSize; i++) {
          data[i] = (Math.random() > 0.96 ? (Math.random() * 2 - 1) : 0);
        }
        const noise = ctx.createBufferSource();
        noise.buffer = buffer;
        const gain = ctx.createGain();
        gain.gain.value = 1.2;
        noise.connect(gain);
        gain.connect(ctx.destination);
        noise.start();
      } else if (soundType === 'sub') {
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = 'sine';
        osc.frequency.setValueAtTime(45, ctx.currentTime);
        gain.gain.setValueAtTime(0.9, ctx.currentTime);
        gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.6);
        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start();
        osc.stop(ctx.currentTime + 0.6);
      } else if (soundType === 'rhodes') {
        [220, 261.63, 329.63, 392].forEach((freq) => {
          const osc = ctx.createOscillator();
          const gain = ctx.createGain();
          osc.type = 'sine';
          osc.frequency.value = freq;
          gain.gain.setValueAtTime(0.18, ctx.currentTime);
          gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.8);
          osc.connect(gain);
          gain.connect(ctx.destination);
          osc.start();
          osc.stop(ctx.currentTime + 0.8);
        });
      } else if (soundType === 'vocal') {
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = 'sawtooth';
        osc.frequency.setValueAtTime(160, ctx.currentTime);
        const filter = ctx.createBiquadFilter();
        filter.type = 'bandpass';
        filter.frequency.value = 750;
        filter.Q.value = 5;
        gain.gain.setValueAtTime(0.4, ctx.currentTime);
        gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.4);
        osc.connect(filter);
        filter.connect(gain);
        gain.connect(ctx.destination);
        osc.start();
        osc.stop(ctx.currentTime + 0.4);
      }
    }

    // ATTACH PAD CLICKS & KEYS
    const pads = document.querySelectorAll('.mpc-pad');
    pads.forEach(pad => {
      pad.addEventListener('mousedown', () => {
        const sound = pad.dataset.sound;
        pad.classList.add('pad-hit');
        playPadSound(sound);
        setTimeout(() => pad.classList.remove('pad-hit'), 150);
      });
    });

    window.addEventListener('keydown', (e) => {
      const keyMap = { '1': 0, '2': 1, '3': 2, '4': 3, '5': 4, '6': 5, '7': 6, '8': 7 };
      if (keyMap[e.key] !== undefined && document.activeElement.tagName !== 'TEXTAREA' && document.activeElement.tagName !== 'INPUT') {
        const padIndex = keyMap[e.key];
        const pad = pads[padIndex];
        if (pad) {
          pad.classList.add('pad-hit');
          playPadSound(pad.dataset.sound);
          setTimeout(() => pad.classList.remove('pad-hit'), 150);
        }
      }
    });

    // ====================================================================
    // REALTIME OSCILLOSCOPE CANVAS & VU NEEDLE ANIMATION
    // ====================================================================
    const oscCanvas = document.getElementById('studioOscilloscope');
    const oscCtx = oscCanvas.getContext('2d');
    let needleLVal = -35;
    let needleRVal = -35;
    let targetNeedleVal = -35;

    function resizeCanvas() {
      oscCanvas.width = oscCanvas.parentElement.clientWidth;
      oscCanvas.height = oscCanvas.parentElement.clientHeight;
    }
    window.addEventListener('resize', resizeCanvas);
    resizeCanvas();

    function triggerMeterBounce(intensity) {
      targetNeedleVal = -35 + intensity * 60;
    }

    let phase = 0;
    function renderOscilloscope() {
      requestAnimationFrame(renderOscilloscope);
      const w = oscCanvas.width;
      const h = oscCanvas.height;
      if (!w || !h) return;

      // Dark background with slight trail
      oscCtx.fillStyle = 'rgba(3, 8, 6, 0.25)';
      oscCtx.fillRect(0, 0, w, h);

      // Grid lines
      oscCtx.strokeStyle = 'rgba(0, 245, 212, 0.08)';
      oscCtx.lineWidth = 1;
      for (let x = 0; x < w; x += 30) {
        oscCtx.beginPath();
        oscCtx.moveTo(x, 0);
        oscCtx.lineTo(x, h);
        oscCtx.stroke();
      }
      for (let y = 0; y < h; y += 20) {
        oscCtx.beginPath();
        oscCtx.moveTo(0, y);
        oscCtx.lineTo(w, y);
        oscCtx.stroke();
      }

      // Sine Waveform
      oscCtx.beginPath();
      oscCtx.lineWidth = 2.5;
      oscCtx.strokeStyle = '#00f5d4';
      oscCtx.shadowColor = '#00f5d4';
      oscCtx.shadowBlur = 10;

      phase += 0.06;
      const centerY = h / 2;
      const amp = 24 + Math.sin(phase * 0.5) * 8;

      for (let x = 0; x < w; x++) {
        const y = centerY + Math.sin(x * 0.035 + phase) * amp * Math.cos(x * 0.01 + phase * 0.3) + (Math.sin(x * 0.08 - phase * 1.5) * 6);
        if (x === 0) oscCtx.moveTo(x, y);
        else oscCtx.lineTo(x, y);
      }
      oscCtx.stroke();
      oscCtx.shadowBlur = 0;

      // Smooth VU Needle physics
      needleLVal += (targetNeedleVal - needleLVal) * 0.2;
      needleRVal += (targetNeedleVal * 0.95 - needleRVal) * 0.18;
      targetNeedleVal += (-35 - targetNeedleVal) * 0.1; // decay back to zero

      document.getElementById('needleL').style.transform = `rotate(${needleLVal}deg)`;
      document.getElementById('needleR').style.transform = `rotate(${needleRVal}deg)`;
    }
    renderOscilloscope();

    // VINYL SCRATCH / PAUSE INTERACTION
    const vinylDeck = document.getElementById('vinylDeck');
    vinylDeck.addEventListener('click', () => {
      vinylDeck.classList.toggle('paused');
      playPadSound('vinyl');
    });

    // ROTARY KNOB TEMPO
    let currentBpm = 90;
    const knobBpm = document.getElementById('knobBpm');
    const knobPointerBpm = document.getElementById('knobPointerBpm');
    const dispBpmVal = document.getElementById('dispBpmVal');
    const rapBpmInput = document.getElementById('rapBpmInput');

    function updateBpm(val) {
      currentBpm = Math.max(60, Math.min(180, val));
      dispBpmVal.innerText = `${currentBpm} BPM`;
      rapBpmInput.value = currentBpm;
      const deg = ((currentBpm - 60) / 120) * 260 - 130;
      knobPointerBpm.style.transform = `translateX(-50%) rotate(${deg}deg)`;
      generarPromptsRap();
    }
    updateBpm(90);

    knobBpm.addEventListener('click', () => {
      const nextBpm = (currentBpm >= 140) ? 78 : (currentBpm === 78 ? 90 : (currentBpm === 90 ? 140 : 90));
      updateBpm(nextBpm);
    });

    rapBpmInput.addEventListener('input', (e) => updateBpm(parseInt(e.target.value) || 90));

    // ====================================================================
    // PRESETS RAP PERSONAL
    // ====================================================================
    const presetsRap = {
      boombap: {
        sample: "Chopin Nocturno Op. 9 No. 1 re-sampleado en MPC3000 con polvo de vinilo",
        subgenero: "Boom Bap Clásico 90s (MPC3000, bombo gordo y caja crujiente)",
        bpm: 90,
        textura: "Crujido de aguja de vinilo, saturación de cinta de casete y bajo analógico gordo",
        mood: "Introspección nocturna, superación personal y filosofía de vida"
      },
      lofi: {
        sample: "Erik Satie Gymnopédie No. 1 con piano Rhodes desafinado y lluvia",
        subgenero: "Lo-Fi Hip Hop Melancólico (SP-404 vinyl sim, caja relajada)",
        bpm: 78,
        textura: "Efecto wow & flutter de cinta vieja, ruido de sala y siseo de vinilo",
        mood: "Nostalgia de infancia, recuerdos olvidados y calma reflexiva"
      },
      darktrap: {
        sample: "Las Cuatro Estaciones: Invierno de Vivaldi deconstruido con campana gótica",
        subgenero: "Dark Cinematic Trap / Drill (808s deslizantes, campanas oscuras)",
        bpm: 140,
        textura: "Sub-bajo 808 distorsionado, platillos rápidos en tresillos y atmósfera gélida",
        mood: "Energía implacable, ambición de conquista y superación de la adversidad"
      },
      jazzrap: {
        sample: "Frase de trompeta con sordina y acordes de piano de jazz de los años 60",
        subgenero: "Jazz Rap Consciente (Contrabajo acústico, trompeta)",
        bpm: 86,
        textura: "Contrabajo frotado cálido, escobillas en la caja y calidez analógica",
        mood: "Crítica social, búsqueda de verdad y sabiduría en la ciudad"
      },
      horror: {
        sample: "Canto gregoriano y órgano de iglesia barroco frotado con crudeza",
        subgenero: "Underground Grimy (Bajo distorsionado, coros fantasmales)",
        bpm: 92,
        textura: "Textura cavernosa de sótano de piedra, eco oscuro y distorsión armónica",
        mood: "Batalla interna con los propios demonios, rabia contenida y catarsis"
      }
    };

    document.getElementById('presetRapSelect').addEventListener('change', (e) => {
      const p = presetsRap[e.target.value];
      if (p) {
        document.getElementById('rapSample').value = p.sample;
        document.getElementById('rapSubgenero').value = p.subgenero;
        document.getElementById('rapTextura').value = p.textura;
        document.getElementById('rapMood').value = p.mood;
        updateBpm(p.bpm);
      }
    });

    // GENERAR PROMPTS DEL MODO RAP
    function generarPromptsRap() {
      const sample = document.getElementById('rapSample').value;
      const subgenero = document.getElementById('rapSubgenero').value;
      const bpm = currentBpm;
      const textura = document.getElementById('rapTextura').value;
      const mood = document.getElementById('rapMood').value;

      const sunoStyle = `Pure instrumental hip hop beat, ${subgenero}, sampled from ${sample}, ${bpm} BPM, raw unquantized drum swing, heavy bassline, open acoustic mix in 1kHz-4kHz for live MC lead vocals, ${textura}, mood of ${mood}, atmospheric vinyl chop, zero vocal elements.`;
      document.getElementById('rapSunoStyle').value = sunoStyle;

      const sunoStruct = `[Instrumental Intro: Vinyl scratch, isolated ${sample.split(' ')[0]} loop]
[Beat Drop: Heavy kick and snare, bassline enters, open mic space for MC]
[Verse 1: Steady pocket groove, minimalist instrumentation, no singing, no hooks]
[Hook: Vocal chops in background, elevated bass resonance]
[Verse 2: Stripped beat, punchy drums, open frequency spectrum]
[Outro: Fading loop with needle crackle]
[End]`;
      document.getElementById('rapSunoStruct').value = sunoStruct;

      const udioPrompt = `instrumental hip hop beat, ${subgenero}, inspired by ${sample}, ${bpm} bpm, boom bap drums, vinyl warmth, ${textura}, room for MC rapping, no vocals, golden era aesthetic, raw mix.`;
      document.getElementById('rapUdioPrompt').value = udioPrompt;

      const coverPrompt = `Vintage 35mm film photograph, urban hip hop vinyl album cover, dark alleyway at midnight, analog grain, rain reflections on asphalt, SP-404 sampler and cassette tape, warm amber streetlights, cinematic color grade, Kodak Portra 400 style --ar 1:1 --style raw`;
      document.getElementById('rapCoverPrompt').value = coverPrompt;
    }

    document.getElementById('btnGenerarBeatPrompts').addEventListener('click', generarPromptsRap);

    // TABS DE BEATS
    document.querySelectorAll('.tab-beat').forEach(btn => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('.tab-beat').forEach(b => {
          b.className = "tab-beat px-3 py-1.5 rounded-lg text-xs font-mono font-bold text-slate-400 hover:text-amber-300";
        });
        btn.className = "tab-beat active px-3 py-1.5 rounded-lg text-xs font-mono font-bold bg-amber-500/20 text-amber-300 border border-amber-500/40";
        document.querySelectorAll('.tab-beat-content').forEach(c => c.classList.add('hidden'));
        document.getElementById(btn.dataset.target).classList.remove('hidden');
      });
    });

    // EJEMPLO DE 16 BARRAS
    document.getElementById('btnEjemploBarras').addEventListener('click', () => {
      document.getElementById('rapLetras').value = `[Intro: 4 Compases - Suena el sample de vinilo con siseo de aguja]
(Entra el bombo seco y la caja)

[Verso 1: 16 Barras - Conciencia & Enfoque]
1. Camino entre la niebla sin buscar aprobación,
2. guardé cada caída como parte del guion.
3. El tiempo no perdona pero enseña la lección:
4. forjar con disciplina lo que pide el corazón.
5. Dejé atrás las promesas que no tenían valor,
6. cambié las dudas falsas por un pulso creador.
7. Si el mundo va de prisa yo prefiero la quietud,
8. medir cada palabra con serena exactitud.
9. No vine a competir con quien presume de apariencia,
10. mi única batalla es contra la complacencia.
11. Sé bien de dónde vengo y la factura que pagué,
12. por cada madrugada que despierto me quedé.
13. Ahora el ritmo respira y la libreta es un escudo,
14. traduzco en poesía lo que antes era mudo.
15. Que suene el bajo gordo y que retumbe la madera,
16. esto no es moda efímera, esto es la vida entera.

[Hook / Estribillo: 8 Barras]
Subo la mirada, no me frena la tormenta,
el peso de la firma es lo que al final cuenta.
Cierro la ventana cuando el ruido me distrae,
la piedra que sostiene no es la piedra que se cae.`;
      document.getElementById('barrasCount').innerText = "16 Barras + Hook cargadas";
    });

    // METRÓNOMO CON WEB AUDIO
    let metroInterval = null;
    let isMetroPlaying = false;
    document.getElementById('btnMetronomo').addEventListener('click', () => {
      if (!isMetroPlaying) {
        const ctx = getAudioContext();
        const intervalMs = (60 / currentBpm) * 1000;
        let count = 0;
        metroInterval = setInterval(() => {
          const osc = ctx.createOscillator();
          const gain = ctx.createGain();
          const isDownbeat = (count % 4 === 0);
          osc.frequency.setValueAtTime(isDownbeat ? 1000 : 700, ctx.currentTime);
          gain.gain.setValueAtTime(0.08, ctx.currentTime);
          gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.05);
          osc.connect(gain);
          gain.connect(ctx.destination);
          osc.start();
          osc.stop(ctx.currentTime + 0.05);
          triggerMeterBounce(isDownbeat ? 0.7 : 0.4);
          count++;
        }, intervalMs);

        isMetroPlaying = true;
        document.getElementById('metroIcon').innerText = '⏸️';
        document.getElementById('metroLabel').innerText = `Pausar (${currentBpm})`;
        document.getElementById('btnMetronomo').classList.add('border-cyan-400', 'text-cyan-300');
      } else {
        clearInterval(metroInterval);
        isMetroPlaying = false;
        document.getElementById('metroIcon').innerText = '⏱️';
        document.getElementById('metroLabel').innerText = `Metrónomo (${currentBpm})`;
        document.getElementById('btnMetronomo').classList.remove('border-cyan-400', 'text-cyan-300');
      }
    });

    // MEDIA RECORDER (CABINA VOCAL)
    let mediaRecorder = null;
    let audioChunks = [];
    let recordInterval = null;
    let recordSeconds = 0;

    const btnGrabarVoz = document.getElementById('btnGrabarVoz');
    const btnDetenerVoz = document.getElementById('btnDetenerVoz');
    const recordTimer = document.getElementById('recordTimer');
    const audioPlaybackContainer = document.getElementById('audioPlaybackContainer');
    const recordedAudioPlayer = document.getElementById('recordedAudioPlayer');
    const btnDescargarToma = document.getElementById('btnDescargarToma');

    btnGrabarVoz.addEventListener('click', async () => {
      try {
        const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
        mediaRecorder = new MediaRecorder(stream);
        audioChunks = [];

        mediaRecorder.ondataavailable = e => {
          if (e.data.size > 0) audioChunks.push(e.data);
        };

        mediaRecorder.onstop = () => {
          const audioBlob = new Blob(audioChunks, { type: 'audio/webm' });
          const audioUrl = URL.createObjectURL(audioBlob);
          recordedAudioPlayer.src = audioUrl;
          btnDescargarToma.href = audioUrl;
          audioPlaybackContainer.classList.remove('hidden');
          stream.getTracks().forEach(t => t.stop());
        };

        mediaRecorder.start();
        recordSeconds = 0;
        recordTimer.innerText = "00:00";
        recordInterval = setInterval(() => {
          recordSeconds++;
          const mins = String(Math.floor(recordSeconds / 60)).padStart(2, '0');
          const secs = String(recordSeconds % 60).padStart(2, '0');
          recordTimer.innerText = `${mins}:${secs}`;
          triggerMeterBounce(0.5 + Math.random() * 0.4);
        }, 1000);

        btnGrabarVoz.classList.add('hidden');
        btnDetenerVoz.classList.remove('hidden');
        document.getElementById('recordStatusDot').classList.add('animate-ping');
      } catch (err) {
        alert("⚠️ No se pudo acceder al micrófono. Por favor permite el acceso en tu navegador.");
      }
    });

    btnDetenerVoz.addEventListener('click', () => {
      if (mediaRecorder && mediaRecorder.state !== 'inactive') {
        mediaRecorder.stop();
        clearInterval(recordInterval);
        btnDetenerVoz.classList.add('hidden');
        btnGrabarVoz.classList.remove('hidden');
        document.getElementById('recordStatusDot').classList.remove('animate-ping');
      }
    });

    // ====================================================================
    // FREJA PIPELINE NAVIGATION
    // ====================================================================
    function goToStage(stepNum) {
      for (let i = 1; i <= 5; i++) {
        const el = document.getElementById(`stage${i}`);
        if (el) el.classList.add('hidden');
      }
      const activeEl = document.getElementById(`stage${stepNum}`);
      if (activeEl) activeEl.classList.remove('hidden');

      document.querySelectorAll('.step-pill').forEach(pill => {
        const pStep = parseInt(pill.dataset.step);
        pill.classList.remove('active', 'bg-pink-500/20', 'border-pink-500/30');
        if (pStep === stepNum) {
          pill.classList.add('active', 'bg-pink-500/20', 'border-pink-500/30');
        }
      });
      window.scrollTo({ top: 100, behavior: 'smooth' });
    }

    document.querySelectorAll('.btn-next').forEach(b => b.addEventListener('click', () => goToStage(parseInt(b.dataset.next))));
    document.querySelectorAll('.btn-prev').forEach(b => b.addEventListener('click', () => goToStage(parseInt(b.dataset.prev))));
    document.querySelectorAll('.btn-skip').forEach(b => b.addEventListener('click', () => goToStage(parseInt(b.dataset.jump))));
    document.querySelectorAll('.step-pill').forEach(p => p.addEventListener('click', () => goToStage(parseInt(p.dataset.step))));

    // UNIVERSAL CLIPBOARD COPY
    document.querySelectorAll('.copy-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        const targetId = btn.dataset.copy;
        const target = document.getElementById(targetId);
        const text = target.value || target.innerText;
        navigator.clipboard.writeText(text).then(() => {
          const original = btn.innerText;
          btn.innerText = '✅ ¡Copiado!';
          setTimeout(() => { btn.innerText = original; }, 2000);
        });
      });
    });

    // INITIAL CALL
    generarPromptsRap();
  </script>
</body>
</html>
"""

# Format with base64 images via replace
final_html = html_template
for k, v in images.items():
    final_html = final_html.replace("{" + k + "}", v)


# Output locations
paths = [
    "/Users/danielsantander/Documents/caldero_freja/index.html",
    "/Users/danielsantander/Documents/INCEL/caldero_freja/index.html",
    "/Users/danielsantander/.gemini/antigravity/brain/eecbb917-aa35-4739-8c47-8c896496d32e/caldero_freja.html"
]

for p in paths:
    with open(p, "w", encoding="utf-8") as f:
        f.write(final_html)
    print(f"Generated {p} successfully! Size: {len(final_html)} bytes")
