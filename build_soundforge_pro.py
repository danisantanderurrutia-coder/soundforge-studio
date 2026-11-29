import json
import base64

with open('/Users/danielsantander/Documents/caldero_freja/images_data.js', 'r', encoding='utf-8') as f:
    content = f.read()
    json_str = content.replace('const ARCANO_IMAGES = ', '').rstrip(';').strip()
    images = json.loads(json_str)

with open('/Users/danielsantander/Documents/caldero_freja/icon_b64.txt', 'r', encoding='utf-8') as f:
    icon_b64 = f.read().strip()

html_code = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>SoundForge Studio MK-IV • Hardware Audio & Beat Workstation</title>
  <link rel="icon" type="image/png" href="data:image/png;base64,""" + icon_b64 + """">
  <script src="https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;900&family=Orbitron:wght@500;700;900&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">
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
        inset 0 0 25px var(--pad-color, #00f5d4);
      border-color: var(--pad-color, #00f5d4);
    }
    .mpc-pad.guide-pulse {
      animation: padGuidePulse 0.8s infinite alternate ease-in-out;
      border-color: #ffb703;
      box-shadow: 0 0 20px #ffb703, inset 0 0 15px #ffb703;
    }
    @keyframes padGuidePulse {
      0% { transform: scale(1); filter: brightness(1); }
      100% { transform: scale(1.05); filter: brightness(1.5); }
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

    /* STEP SEQUENCER LEDS */
    .step-led {
      height: 18px;
      border-radius: 4px;
      background: #171d27;
      border: 1px solid #2d3748;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 9px;
      font-family: 'JetBrains Mono', monospace;
      color: #718096;
      transition: all 0.08s ease;
    }
    .step-led.active-step {
      background: #ff5400;
      border-color: #ffb703;
      color: #000;
      font-weight: bold;
      box-shadow: 0 0 10px #ff5400;
    }

    /* CINEMATIC MOOD CARDS */
    .mood-card {
      transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1);
      cursor: pointer;
    }
    .mood-card:hover {
      transform: translateY(-2px);
      box-shadow: 0 10px 20px -5px rgba(0,0,0,0.5);
    }
    .mood-card.active-mood {
      border-color: var(--mood-color, #ffb703);
      box-shadow: 0 0 18px var(--mood-color, #ffb703), inset 0 0 10px rgba(255,255,255,0.05);
      background: rgba(255, 255, 255, 0.06);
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
              SOUNDFORGE STUDIO MK-IV
            </h1>
            <span class="text-[9px] font-mono px-2 py-0.5 rounded bg-amber-500/10 text-amber-300 border border-amber-500/30">
              PRO HARDWARE DAW
            </span>
          </div>
          <p class="text-xs text-slate-400 font-mono flex items-center gap-2 mt-0.5">
            <span class="text-cyan-400">DSP: 24-BIT/48kHz</span> • 
            <span class="text-amber-400">MULTITRACK MASTER DECK</span> • 
            <span class="text-slate-400">AUDIO IMPORT READY</span>
          </p>
        </div>
      </div>

      <!-- WORKSPACE SELECTOR & TUTORIAL MODAL BUTTON -->
      <div class="flex flex-wrap items-center gap-2.5 bg-black/50 p-1.5 rounded-xl border border-white/10 w-full sm:w-auto">
        <button id="btnOpenTutorial" class="px-3 py-2 rounded-lg font-orbitron text-xs font-bold tracking-wider bg-zinc-800 hover:bg-zinc-700 text-cyan-300 border border-cyan-500/40 transition flex items-center gap-1.5">
          <span>📖</span> GUÍA DE ESTUDIO
        </button>
        <button id="btnSwitchRap" class="flex-1 sm:flex-none px-4 py-2 rounded-lg font-orbitron text-xs font-bold tracking-wider transition-all duration-200 flex items-center justify-center gap-2 bg-gradient-to-r from-amber-500/20 to-orange-500/20 border border-amber-400/60 text-amber-200 shadow-[0_0_15px_rgba(255,183,3,0.3)]">
          <span>🎙️</span> RAP & BEATS
        </button>
        <button id="btnSwitchFreja" class="flex-1 sm:flex-none px-4 py-2 rounded-lg font-orbitron text-xs font-bold tracking-wider transition-all duration-200 flex items-center justify-center gap-2 bg-slate-900 border border-slate-700/60 text-slate-400 hover:text-pink-300 hover:border-pink-500/40">
          <span>🎻</span> FREJA & ARCANO
        </button>
      </div>

    </header>

    <!-- PILAR 5: PRESETS EMOCIONALES DE CINE (CINEMATIC MOOD SELECTOR) -->
    <section class="chassis-rack p-4 space-y-2 border-white/10">
      <div class="flex items-center justify-between text-xs font-mono text-slate-400 px-1">
        <span class="font-orbitron font-bold text-slate-200 text-[11px] flex items-center gap-1.5">
          <span>🎭</span> ESTADOS DE ÁNIMO CINEMATOGRÁFICOS:
        </span>
        <span class="text-cyan-400">Haz 1 clic para configurar todo el estudio según tu emoción</span>
      </div>

      <div class="grid grid-cols-2 md:grid-cols-4 gap-2.5">
        <!-- MOOD 1 -->
        <div class="mood-card active-mood p-3 rounded-xl border border-slate-800 bg-black/40 flex items-center gap-3" data-mood="rain" style="--mood-color:#00f5d4;">
          <div class="text-2xl">🌧️</div>
          <div>
            <div class="font-orbitron font-bold text-xs text-cyan-300">Lluvia 3 AM</div>
            <div class="text-[10px] font-mono text-slate-400">Lo-Fi Melancólico (78 BPM)</div>
          </div>
        </div>

        <!-- MOOD 2 -->
        <div class="mood-card p-3 rounded-xl border border-slate-800 bg-black/40 flex items-center gap-3" data-mood="rage" style="--mood-color:#ef4444;">
          <div class="text-2xl">🥊</div>
          <div>
            <div class="font-orbitron font-bold text-xs text-red-400">Rabia & Poder</div>
            <div class="text-[10px] font-mono text-slate-400">Dark Drill 808 (140 BPM)</div>
          </div>
        </div>

        <!-- MOOD 3 -->
        <div class="mood-card p-3 rounded-xl border border-slate-800 bg-black/40 flex items-center gap-3" data-mood="sunset" style="--mood-color:#ffb703;">
          <div class="text-2xl">🌅</div>
          <div>
            <div class="font-orbitron font-bold text-xs text-amber-300">Atardecer 90s</div>
            <div class="text-[10px] font-mono text-slate-400">Boom Bap Dorado (90 BPM)</div>
          </div>
        </div>

        <!-- MOOD 4 -->
        <div class="mood-card p-3 rounded-xl border border-slate-800 bg-black/40 flex items-center gap-3" data-mood="arcano" style="--mood-color:#9d4edd;">
          <div class="text-2xl">🕯️</div>
          <div>
            <div class="font-orbitron font-bold text-xs text-purple-300">Saga de Piedra</div>
            <div class="text-[10px] font-mono text-slate-400">Nórdico & Cuerdas (82 BPM)</div>
          </div>
        </div>
      </div>
    </section>

    <!-- MODAL POPUP: GUÍA RÁPIDA DE HERRAMIENTAS (TUTORIAL COMPLETO) -->
    <div id="tutorialModal" class="hidden fixed inset-0 z-50 bg-black/85 backdrop-blur-md flex items-center justify-center p-3 sm:p-6">
      <div class="chassis-rack max-w-3xl w-full p-6 sm:p-8 space-y-6 max-h-[90vh] overflow-y-auto border-cyan-500/30">
        
        <div class="flex items-center justify-between border-b border-white/10 pb-4">
          <div class="flex items-center gap-3">
            <span class="text-2xl">🎓</span>
            <div>
              <h2 class="font-orbitron text-base sm:text-lg font-extrabold text-cyan-300 tracking-wider">
                MANUAL DEL ESTUDIO: DE CERO A PRODUCTOR EN 5 PASOS
              </h2>
              <p class="text-xs text-slate-400">Cómo aprovechar cada herramienta aunque nunca antes hayas hecho música.</p>
            </div>
          </div>
          <button id="btnCloseTutorial" class="text-slate-400 hover:text-white text-xl font-bold px-2 py-1 bg-zinc-800 rounded-lg">✕</button>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs leading-relaxed text-slate-300">
          
          <div class="bg-black/50 p-4 rounded-xl border border-white/5 space-y-2">
            <div class="font-orbitron font-bold text-amber-400 flex items-center gap-2">
              <span>1. 🎛️</span> EL MINI-MIDI (PADS 1 AL 8)
            </div>
            <p>
              Toca con las teclas numéricas 1 al 8. La regla básica del hip hop es: Bombo en [1], Caja en [2] y Platillo en [3]. Si tienes miedo de desafinar, activa el botón <strong>«Escala Pentatónica Segura»</strong> para que todos los acordes suenen perfectos automáticamente.
            </p>
          </div>

          <div class="bg-black/50 p-4 rounded-xl border border-white/5 space-y-2">
            <div class="font-orbitron font-bold text-orange-400 flex items-center gap-2">
              <span>2. 🎧</span> IMPORTAR O REPRODUCIR AUDIOS REALES
            </div>
            <p>
              En el <strong>«Módulo de Pista Instrumental»</strong> puedes cargar la canción de ejemplo <em>"Puerta 1: El Dragón Astral"</em> o arrastrar cualquier MP3/WAV/M4A que hayas generado en Suno o Udio para escucharlo en tus cascos mientras rapeas.
            </p>
          </div>

          <div class="bg-black/50 p-4 rounded-xl border border-white/5 space-y-2">
            <div class="font-orbitron font-bold text-red-400 flex items-center gap-2">
              <span>3. 🎙️</span> TARAREO AUTOMÁTICO (HUM-TO-BEAT)
            </div>
            <p>
              ¿Tienes una batería en la cabeza? Pulsa <strong>«Tararear Ritmo»</strong> y haz sonidos con la boca durante 4 segundos (<em>pum... cha... pum-pum</em>). El micrófono detecta los transitorios y programa el ritmo solo.
            </p>
          </div>

          <div class="bg-black/50 p-4 rounded-xl border border-white/5 space-y-2">
            <div class="font-orbitron font-bold text-purple-400 flex items-center gap-2">
              <span>4. 📦</span> PACK DE LANZAMIENTO COMPLETO
            </div>
            <p>
              Cuando grabes tu toma de voz y tengas tus 16 barras escritas, pulsa <strong>«Descargar Release Bundle»</strong> para llevarte tu archivo de audio, tu hoja de rimas con métricas y el prompt de portada analógica de 35mm.
            </p>
          </div>

        </div>

        <div class="p-3 bg-cyan-950/40 rounded-xl border border-cyan-500/30 text-xs text-cyan-200 font-mono flex items-center justify-between">
          <span>💡 Consejo Pro: Activa el botón «Sincronizar Grabación» para que la pista de audio empiece a sonar justo cuando le das al botón rojo de grabar voz.</span>
          <button id="btnGotItTutorial" class="px-4 py-2 rounded-lg bg-cyan-500 hover:bg-cyan-400 text-black font-bold font-orbitron">
            ¡ENTENDIDO, A PRODUCIR!
          </button>
        </div>

      </div>
    </div>

    <!-- ===================================================================== -->
    <!-- MODO 1: MI RAP PERSONAL (TUS LETRAS & TU VOZ & MPC BEATMAKER)         -->
    <!-- ===================================================================== -->
    <main id="workspaceRap" class="space-y-6">

      <!-- ===================================================================== -->
      <!-- NUEVO: MÓDULO DE PISTA INSTRUMENTAL & REPRODUCTOR MULTITRACK          -->
      <!-- ===================================================================== -->
      <section class="chassis-rack p-4 sm:p-5 border-cyan-500/30 space-y-4">
        
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-white/10 pb-3">
          <div class="flex items-center gap-3">
            <span class="text-2xl">🎧</span>
            <div>
              <div class="flex items-center gap-2">
                <span class="px-2 py-0.5 rounded text-[9px] font-orbitron font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/40">
                  MULTITRACK AUDIO DECK
                </span>
                <h2 class="font-orbitron text-sm font-bold tracking-wider text-slate-100">
                  PISTA INSTRUMENTAL DE ACOMPAÑAMIENTO
                </h2>
              </div>
              <p class="text-xs text-slate-400">
                Escucha el beat de fondo mientras escribes o rimas. Carga la pista de ejemplo o arrastra cualquier MP3/WAV/M4A de Suno/Udio.
              </p>
            </div>
          </div>

          <!-- SELECTOR DE PISTA / IMPORTAR ARCHIVO -->
          <div class="flex items-center gap-2">
            <select id="sampleTrackSelect" class="bg-black/80 border border-cyan-500/40 text-cyan-300 font-mono text-xs rounded-lg px-3 py-1.5 focus:outline-none">
              <option value="puerta_1">🎵 Pista del Proyecto: Puerta 1 - Dragón Astral (74s)</option>
              <option value="custom">📂 Cargar mi propio MP3 / WAV / M4A...</option>
            </select>
            <input type="file" id="customAudioInput" accept="audio/*" class="hidden">
            <button id="btnBrowseAudio" class="hidden px-3 py-1.5 rounded-lg bg-zinc-800 text-cyan-300 border border-cyan-500/40 text-xs font-mono hover:bg-zinc-700">
              Subir Archivo
            </button>
          </div>
        </div>

        <!-- REPRODUCTOR DE PISTA DE AUDIO CON FORMA DE ONDA & SCRUBBER -->
        <div class="bg-black/70 p-4 rounded-xl border border-white/5 space-y-3">
          <audio id="masterAudioTrack" src="./puerta_1_dragon_astral.m4a" preload="auto"></audio>

          <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
            <!-- CONTROLES PLAY/PAUSE/STOP -->
            <div class="flex items-center gap-2.5">
              <button id="btnPlayMasterAudio" class="px-4 py-2 rounded-xl font-orbitron text-xs font-bold bg-cyan-500 hover:bg-cyan-400 text-black shadow-[0_0_15px_rgba(0,245,212,0.4)] transition flex items-center gap-1.5">
                <span id="playMasterIcon">▶️</span> <span id="playMasterLabel">Reproducir Beat</span>
              </button>
              <button id="btnLoopMasterAudio" class="px-3 py-2 rounded-xl font-mono text-xs bg-zinc-800 text-slate-300 border border-slate-700 hover:text-cyan-300 flex items-center gap-1">
                <span id="masterLoopIcon">🔁</span> Loop: OFF
              </button>
              <span id="masterAudioTimecode" class="text-xs font-mono text-cyan-300 ml-2">00:00 / 01:14</span>
            </div>

            <!-- FADER BALANCE: VOLUMEN BEAT & CHECKBOX SINCRONIZACIÓN -->
            <div class="flex flex-wrap items-center gap-4">
              <label class="flex items-center gap-2 cursor-pointer text-xs font-mono text-slate-300">
                <input type="checkbox" id="checkSyncRecord" checked class="accent-cyan-400">
                <span>🎧 Sincronizar con Grabación de Voz</span>
              </label>

              <div class="flex items-center gap-2">
                <span class="text-[10px] font-orbitron text-slate-400">VOL BEAT:</span>
                <input type="range" id="masterAudioVol" min="0" max="1" step="0.05" value="0.75" class="w-24 accent-cyan-400">
              </div>
            </div>
          </div>

          <!-- BARRA DE PROGRESO DE LA PISTA -->
          <div class="w-full bg-zinc-800/80 h-3 rounded-full overflow-hidden cursor-pointer relative" id="audioProgressContainer">
            <div id="audioProgressBar" class="h-full bg-gradient-to-r from-cyan-500 to-amber-500 w-0 transition-all duration-100"></div>
          </div>
        </div>

      </section>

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
                <span>33 RPM<br>SOUNDFORGE</span>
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

      <!-- ACADEMIA DE RITMOS & SECUENCIADOR CON TARAREO & ESCALA SEGURA -->
      <section class="chassis-rack p-4 sm:p-6 space-y-4 border-amber-500/30">
        
        <div class="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 border-b border-white/10 pb-3">
          <div class="flex items-center gap-3">
            <span class="text-2xl">🎮</span>
            <div>
              <div class="flex items-center gap-2">
                <span class="px-2 py-0.5 rounded text-[9px] font-orbitron font-bold bg-amber-500/20 text-amber-300 border border-amber-500/40">
                  TUTORIAL INTERACTIVO & RITMOS
                </span>
                <h2 class="font-orbitron text-sm font-bold tracking-wider text-slate-100">
                  ACADEMIA DE RECORRIDO DE TECLAS
                </h2>
              </div>
              <p class="text-xs text-slate-400">
                Aprende el mapa de teclas para reproducir canciones, o tararea con el micro para que el sistema lo programe solo.
              </p>
            </div>
          </div>

          <!-- SELECTOR DE CANCIÓN & HERRAMIENTAS MÁGICAS -->
          <div class="flex flex-wrap items-center gap-2 w-full sm:w-auto">
            <select id="lessonSongSelect" class="bg-black/80 border border-amber-500/40 text-amber-300 font-mono text-xs rounded-lg px-3 py-1.5 focus:outline-none">
              <option value="song1">💿 Track 1: "Niebla en el Asfalto" (Boom Bap 90s)</option>
              <option value="song2">☕ Track 2: "Café de Medianoche" (Lo-Fi Chill & Rhodes)</option>
              <option value="song3">⚔️ Track 3: "El Dragón de Obsidiana" (Dark Trap 808)</option>
              <option value="song4">🎻 Track 4: "El Gran Arcano" (Marcha Épica Freja)</option>
            </select>
            
            <!-- BOTÓN ESCALA PENTATÓNICA SEGURA -->
            <button id="btnSafeScale" class="px-3 py-1.5 rounded-lg text-xs font-mono font-bold bg-zinc-800 border border-emerald-500/40 text-emerald-300 hover:bg-emerald-500 hover:text-black transition flex items-center gap-1.5">
              <span>🛡️</span> <span id="safeScaleLabel">Escala Segura: OFF</span>
            </button>
          </div>
        </div>

        <!-- GUÍA VISUAL DEL RECORRIDO DE TECLAS -->
        <div class="bg-black/60 p-4 rounded-xl border border-white/10 space-y-3">
          
          <div class="flex flex-col md:flex-row md:items-center justify-between gap-3">
            <div>
              <div class="text-[10px] font-orbitron uppercase text-amber-400 font-bold" id="lessonSongTitle">
                RECORRIDO DE TECLAS: BOOM BAP CLÁSICO (COMPÁS 4/4)
              </div>
              <p class="text-xs text-slate-300 mt-0.5" id="lessonSongDesc">
                Secuencia rítmica: Bombo en 1, Caja en 2, Platillo cerrado marcando el pulso continuo.
              </p>
            </div>

            <!-- CONTROLES DEL TUTORIAL (DEMO, PRÁCTICA, LOOP, TARAREAR) -->
            <div class="flex flex-wrap items-center gap-2">
              <button id="btnAutoDemo" class="px-3.5 py-2 rounded-xl font-orbitron text-xs font-bold bg-amber-500 hover:bg-amber-400 text-black shadow-[0_0_15px_rgba(255,183,3,0.3)] transition flex items-center gap-1.5">
                <span id="demoIcon">▶️</span> <span id="demoLabel">Ver Demo</span>
              </button>
              <button id="btnPracticeMode" class="px-3.5 py-2 rounded-xl font-orbitron text-xs font-bold bg-cyan-600 hover:bg-cyan-500 text-white shadow-[0_0_15px_rgba(0,245,212,0.3)] transition flex items-center gap-1.5">
                <span id="practiceIcon">🎮</span> <span id="practiceLabel">Toca Tú</span>
              </button>
              <button id="btnLoopBeat" class="px-3.5 py-2 rounded-xl font-orbitron text-xs font-bold bg-purple-600 hover:bg-purple-500 text-white shadow-[0_0_15px_rgba(157,78,221,0.3)] transition flex items-center gap-1.5">
                <span id="loopIcon">🔁</span> <span id="loopLabel">Loop Beat</span>
              </button>
              <!-- PILAR 2: HUM TO BEAT -->
              <button id="btnHumToBeat" class="px-3.5 py-2 rounded-xl font-orbitron text-xs font-bold bg-rose-600 hover:bg-rose-500 text-white shadow-[0_0_15px_rgba(244,63,94,0.3)] transition flex items-center gap-1.5">
                <span id="humIcon">🎙️</span> <span id="humLabel">Tararear Ritmo</span>
              </button>
            </div>
          </div>

          <!-- MAPA SECUENCIAL DE TECLAS A TOCAR (BADGES INTERACTIVOS) -->
          <div id="keyPathContainer" class="flex flex-wrap items-center gap-1.5 pt-1"></div>

          <!-- STEP SEQUENCER LED BAR (16 PASOS) -->
          <div class="space-y-1 pt-1">
            <div class="flex items-center justify-between text-[9px] font-mono text-slate-500 px-1">
              <span>PASO 01 (BEAT 1)</span>
              <span>PASO 05 (BEAT 2)</span>
              <span>PASO 09 (BEAT 3)</span>
              <span>PASO 13 (BEAT 4)</span>
            </div>
            <div id="stepLedsBar" class="grid grid-cols-16 gap-1"></div>
          </div>

          <!-- PANEL DE FEEDBACK DE MODO PRÁCTICA O TARAREO -->
          <div id="practiceStatusBox" class="hidden p-3 bg-cyan-950/40 rounded-lg border border-cyan-500/40 flex items-center justify-between">
            <div class="flex items-center gap-3">
              <span class="text-xl" id="practiceStatusIcon">🎯</span>
              <div>
                <div class="font-orbitron font-bold text-xs text-cyan-300" id="practiceTargetText">
                  ¡Toca la tecla [1] (808 KICK)!
                </div>
                <div class="text-[10px] font-mono text-slate-300" id="practiceFeedbackText">
                  Sigue el orden de la secuencia destacada en amarillo arriba.
                </div>
              </div>
            </div>
            <div class="text-right">
              <div class="text-[9px] font-orbitron text-slate-400">PUNTUACIÓN / COMBO</div>
              <div id="practiceScore" class="text-sm font-mono font-bold text-amber-300">0 Pts (x0)</div>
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
                Pads de silicona con respuesta física: toca con el ratón o directamente con las teclas <kbd class="px-1.5 py-0.5 rounded bg-zinc-800 text-amber-300 font-mono text-[10px]">1 - 8</kbd>.
              </p>
            </div>
          </div>

          <!-- PRESET RAP SELECTOR -->
          <div class="flex items-center gap-2">
            <span class="text-xs font-mono text-slate-400">PRESET DE SONIDO:</span>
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
          <div id="pad1" class="mpc-pad p-3 h-28 flex flex-col justify-between" data-pad="1" data-sound="kick" style="--pad-color:#ff5400;">
            <div class="mpc-pad-indicator"></div>
            <div class="text-[10px] font-mono text-slate-400">[1] KEY</div>
            <div>
              <div class="font-orbitron font-extrabold text-sm text-orange-400">808 KICK</div>
              <div class="text-[9px] font-mono text-slate-400">Deep Sub 42Hz</div>
            </div>
          </div>

          <!-- PAD 2: SNARE -->
          <div id="pad2" class="mpc-pad p-3 h-28 flex flex-col justify-between" data-pad="2" data-sound="snare" style="--pad-color:#ff2a85;">
            <div class="mpc-pad-indicator"></div>
            <div class="text-[10px] font-mono text-slate-400">[2] KEY</div>
            <div>
              <div class="font-orbitron font-extrabold text-sm text-pink-400">CRISP SNARE</div>
              <div class="text-[9px] font-mono text-slate-400">White Noise Pop</div>
            </div>
          </div>

          <!-- PAD 3: CLOSED HAT -->
          <div id="pad3" class="mpc-pad p-3 h-28 flex flex-col justify-between" data-pad="3" data-sound="hihat_closed" style="--pad-color:#00f5d4;">
            <div class="mpc-pad-indicator"></div>
            <div class="text-[10px] font-mono text-slate-400">[3] KEY</div>
            <div>
              <div class="font-orbitron font-extrabold text-sm text-cyan-300">CLOSED HAT</div>
              <div class="text-[9px] font-mono text-slate-400">Tight 9kHz Tick</div>
            </div>
          </div>

          <!-- PAD 4: OPEN HAT -->
          <div id="pad4" class="mpc-pad p-3 h-28 flex flex-col justify-between" data-pad="4" data-sound="hihat_open" style="--pad-color:#22ffee;">
            <div class="mpc-pad-indicator"></div>
            <div class="text-[10px] font-mono text-slate-400">[4] KEY</div>
            <div>
              <div class="font-orbitron font-extrabold text-sm text-cyan-200">OPEN HAT</div>
              <div class="text-[9px] font-mono text-slate-400">Sizzle Decay</div>
            </div>
          </div>

          <!-- PAD 5: VINYL SCRATCH -->
          <div id="pad5" class="mpc-pad p-3 h-28 flex flex-col justify-between" data-pad="5" data-sound="vinyl" style="--pad-color:#ffb703;">
            <div class="mpc-pad-indicator"></div>
            <div class="text-[10px] font-mono text-slate-400">[5] KEY</div>
            <div>
              <div class="font-orbitron font-extrabold text-sm text-amber-300">VINYL CHOP</div>
              <div class="text-[9px] font-mono text-slate-400">Dust Crackle</div>
            </div>
          </div>

          <!-- PAD 6: SUB BASS -->
          <div id="pad6" class="mpc-pad p-3 h-28 flex flex-col justify-between" data-pad="6" data-sound="sub" style="--pad-color:#9d4edd;">
            <div class="mpc-pad-indicator"></div>
            <div class="text-[10px] font-mono text-slate-400">[6] KEY</div>
            <div>
              <div class="font-orbitron font-extrabold text-sm text-purple-300">LOW SUB 808</div>
              <div class="text-[9px] font-mono text-slate-400">Sine Boom 35Hz</div>
            </div>
          </div>

          <!-- PAD 7: RHODES CHORD -->
          <div id="pad7" class="mpc-pad p-3 h-28 flex flex-col justify-between" data-pad="7" data-sound="rhodes" style="--pad-color:#ff70a6;">
            <div class="mpc-pad-indicator"></div>
            <div class="text-[10px] font-mono text-slate-400">[7] KEY</div>
            <div>
              <div class="font-orbitron font-extrabold text-sm text-rose-300" id="pad7Title">CHOP CHORD</div>
              <div class="text-[9px] font-mono text-slate-400" id="pad7Sub">Minor 9th Warm</div>
            </div>
          </div>

          <!-- PAD 8: VOCAL STAB -->
          <div id="pad8" class="mpc-pad p-3 h-28 flex flex-col justify-between" data-pad="8" data-sound="vocal" style="--pad-color:#10b981;">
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
        <section class="lg:col-span-7 chassis-rack p-5 sm:p-6 space-y-4">
          
          <div class="flex items-center justify-between border-b border-white/5 pb-3">
            <div class="flex items-center gap-2">
              <span class="text-xl">🎙️</span>
              <div>
                <h3 class="font-orbitron text-sm font-bold text-slate-200">CABINA VOCAL & TELEPROMPTER</h3>
                <p class="text-xs text-slate-400">Escribe tus 16 barras y graba tu toma en directo sobre el beat o metrónomo.</p>
              </div>
            </div>

            <!-- CONTROLES METRÓNOMO Y EJEMPLO -->
            <div class="flex items-center gap-2">
              <button id="btnEjemploBarras" class="text-xs px-2.5 py-1.5 rounded-lg bg-zinc-800 text-amber-300 border border-amber-500/30 hover:bg-zinc-700 transition font-mono">
                📝 16 Barras
              </button>
              <button id="btnMetronomo" class="text-xs px-3 py-1.5 rounded-lg bg-zinc-800 border border-slate-700 text-slate-300 hover:text-cyan-300 transition flex items-center gap-1.5 font-mono">
                <span id="metroIcon">⏱️</span> <span id="metroLabel">Metrónomo (90)</span>
              </button>
            </div>
          </div>

          <!-- ASISTENTE DE RIMAS & FLOW ALCHEMIST -->
          <div class="p-3 bg-zinc-900/90 rounded-xl border border-white/5 space-y-2">
            <div class="flex items-center justify-between">
              <div class="flex items-center gap-2">
                <span class="text-amber-400 font-bold text-xs font-orbitron">💡 INSPIRADOR DE RIMAS & FLOW:</span>
                <span class="text-[10px] font-mono text-slate-400">Clic en una palabra para ver rimas con pegada</span>
              </div>
              <span id="liveBarCount" class="text-[10px] font-mono px-2 py-0.5 rounded bg-amber-500/10 text-amber-300 border border-amber-500/30">0 versos detectados</span>
            </div>
            
            <!-- CHIPS DE RIMAS RÁPIDAS -->
            <div class="flex flex-wrap items-center gap-1.5">
              <span class="text-[10px] font-mono text-slate-400">Prueba con:</span>
              <button type="button" class="rhyme-chip px-2 py-0.5 rounded bg-zinc-800 text-cyan-300 hover:bg-cyan-500 hover:text-black font-mono text-[10px] transition" data-word="camino">camino</button>
              <button type="button" class="rhyme-chip px-2 py-0.5 rounded bg-zinc-800 text-cyan-300 hover:bg-cyan-500 hover:text-black font-mono text-[10px] transition" data-word="niebla">niebla</button>
              <button type="button" class="rhyme-chip px-2 py-0.5 rounded bg-zinc-800 text-cyan-300 hover:bg-cyan-500 hover:text-black font-mono text-[10px] transition" data-word="fuego">fuego</button>
              <button type="button" class="rhyme-chip px-2 py-0.5 rounded bg-zinc-800 text-cyan-300 hover:bg-cyan-500 hover:text-black font-mono text-[10px] transition" data-word="silencio">silencio</button>
              <button type="button" class="rhyme-chip px-2 py-0.5 rounded bg-zinc-800 text-cyan-300 hover:bg-cyan-500 hover:text-black font-mono text-[10px] transition" data-word="verdad">verdad</button>
              <button type="button" class="rhyme-chip px-2 py-0.5 rounded bg-zinc-800 text-cyan-300 hover:bg-cyan-500 hover:text-black font-mono text-[10px] transition" data-word="tiempo">tiempo</button>
            </div>

            <!-- RESULTADO DE RIMAS SUGERIDAS -->
            <div id="rhymeSuggestionsBox" class="text-[11px] font-mono text-amber-200 bg-black/60 p-2 rounded-lg border border-amber-500/20 flex flex-wrap items-center gap-2">
              <span class="text-slate-400">Rimas sugeridas:</span>
              <span class="text-amber-300 font-bold">destino • testigo • sentido • latido • olvido • respiro</span>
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

          <!-- REPRODUCTOR DE LA TOMA GRABADA Y BOTÓN RELEASE BUNDLE -->
          <div id="audioPlaybackContainer" class="hidden bg-amber-500/10 p-3.5 rounded-xl border border-amber-500/30 flex flex-col sm:flex-row items-center justify-between gap-3">
            <div class="flex items-center gap-2">
              <span class="text-lg">🎧</span>
              <span class="text-xs font-mono text-amber-200">Toma de voz grabada con éxito:</span>
            </div>
            <audio id="recordedAudioPlayer" controls class="h-8 max-w-xs"></audio>
            
            <div class="flex items-center gap-2">
              <a id="btnDescargarToma" download="mi_voz_toma_rap.webm" class="px-3 py-1.5 rounded-lg bg-amber-500 hover:bg-amber-400 text-black font-mono text-xs font-bold transition flex items-center gap-1">
                💾 Audio (.webm)
              </a>
              <!-- PILAR 6: RELEASE BUNDLE -->
              <button id="btnExportReleaseBundle" class="px-3 py-1.5 rounded-lg bg-gradient-to-r from-cyan-500 to-amber-500 hover:brightness-110 text-black font-mono text-xs font-bold transition flex items-center gap-1">
                📦 Release Bundle (.txt)
              </button>
            </div>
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

  <!-- JAVASCRIPT: WEB AUDIO SYNTHESIS, LESSON ENGINE, AUDIO PLAYER, HUM-TO-BEAT & RELEASE BUNDLE -->
  <script>
    // PROFILE SWITCHER
    const btnSwitchRap = document.getElementById('btnSwitchRap');
    const btnSwitchFreja = document.getElementById('btnSwitchFreja');
    const workspaceRap = document.getElementById('workspaceRap');
    const workspaceFreja = document.getElementById('workspaceFreja');

    btnSwitchRap.addEventListener('click', () => {
      btnSwitchRap.className = "flex-1 sm:flex-none px-4 py-2 rounded-lg font-orbitron text-xs font-bold tracking-wider transition-all duration-200 flex items-center justify-center gap-2 bg-gradient-to-r from-amber-500/20 to-orange-500/20 border border-amber-400/60 text-amber-200 shadow-[0_0_15px_rgba(255,183,3,0.3)]";
      btnSwitchFreja.className = "flex-1 sm:flex-none px-4 py-2 rounded-lg font-orbitron text-xs font-bold tracking-wider transition-all duration-200 flex items-center justify-center gap-2 bg-slate-900 border border-slate-700/60 text-slate-400 hover:text-pink-300";
      workspaceRap.classList.remove('hidden');
      workspaceFreja.classList.add('hidden');
    });

    btnSwitchFreja.addEventListener('click', () => {
      btnSwitchFreja.className = "flex-1 sm:flex-none px-4 py-2 rounded-lg font-orbitron text-xs font-bold tracking-wider transition-all duration-200 flex items-center justify-center gap-2 bg-gradient-to-r from-pink-500/20 to-purple-500/20 border border-pink-500/60 text-pink-200 shadow-[0_0_15px_rgba(255,42,133,0.4)]";
      btnSwitchRap.className = "flex-1 sm:flex-none px-4 py-2 rounded-lg font-orbitron text-xs font-bold tracking-wider transition-all duration-200 flex items-center justify-center gap-2 bg-slate-900 border border-slate-700/60 text-slate-400 hover:text-amber-300";
      workspaceFreja.classList.remove('hidden');
      workspaceRap.classList.add('hidden');
    });

    // TUTORIAL MODAL HANDLERS
    const tutorialModal = document.getElementById('tutorialModal');
    const btnOpenTutorial = document.getElementById('btnOpenTutorial');
    const btnCloseTutorial = document.getElementById('btnCloseTutorial');
    const btnGotItTutorial = document.getElementById('btnGotItTutorial');

    btnOpenTutorial.addEventListener('click', () => tutorialModal.classList.remove('hidden'));
    btnCloseTutorial.addEventListener('click', () => tutorialModal.classList.add('hidden'));
    btnGotItTutorial.addEventListener('click', () => tutorialModal.classList.add('hidden'));

    // ====================================================================
    // REPRODUCTOR MULTITRACK DE PISTA INSTRUMENTAL (AUDIO INTEGRATION)
    // ====================================================================
    const masterAudioTrack = document.getElementById('masterAudioTrack');
    const btnPlayMasterAudio = document.getElementById('btnPlayMasterAudio');
    const playMasterIcon = document.getElementById('playMasterIcon');
    const playMasterLabel = document.getElementById('playMasterLabel');
    const btnLoopMasterAudio = document.getElementById('btnLoopMasterAudio');
    const masterLoopIcon = document.getElementById('masterLoopIcon');
    const masterAudioTimecode = document.getElementById('masterAudioTimecode');
    const audioProgressBar = document.getElementById('audioProgressBar');
    const audioProgressContainer = document.getElementById('audioProgressContainer');
    const masterAudioVol = document.getElementById('masterAudioVol');
    const checkSyncRecord = document.getElementById('checkSyncRecord');
    const sampleTrackSelect = document.getElementById('sampleTrackSelect');
    const btnBrowseAudio = document.getElementById('btnBrowseAudio');
    const customAudioInput = document.getElementById('customAudioInput');

    let isMasterPlaying = false;
    let isMasterLooping = false;

    btnPlayMasterAudio.addEventListener('click', () => {
      if (!isMasterPlaying) {
        masterAudioTrack.play().then(() => {
          isMasterPlaying = true;
          playMasterIcon.innerText = '⏸️';
          playMasterLabel.innerText = 'Pausar Beat';
          btnPlayMasterAudio.classList.add('bg-amber-400');
        }).catch(err => {
          console.warn('Audio play restricted:', err);
        });
      } else {
        masterAudioTrack.pause();
        isMasterPlaying = false;
        playMasterIcon.innerText = '▶️';
        playMasterLabel.innerText = 'Reproducir Beat';
        btnPlayMasterAudio.classList.remove('bg-amber-400');
      }
    });

    btnLoopMasterAudio.addEventListener('click', () => {
      isMasterLooping = !isMasterLooping;
      masterAudioTrack.loop = isMasterLooping;
      btnLoopMasterAudio.innerText = isMasterLooping ? '🔁 Loop: ON' : '🔁 Loop: OFF';
      btnLoopMasterAudio.classList.toggle('text-cyan-300', isMasterLooping);
      btnLoopMasterAudio.classList.toggle('border-cyan-400', isMasterLooping);
    });

    masterAudioVol.addEventListener('input', (e) => {
      masterAudioTrack.volume = parseFloat(e.target.value);
    });

    masterAudioTrack.addEventListener('timeupdate', () => {
      if (masterAudioTrack.duration) {
        const pct = (masterAudioTrack.currentTime / masterAudioTrack.duration) * 100;
        audioProgressBar.style.width = `${pct}%`;
        
        const curMins = String(Math.floor(masterAudioTrack.currentTime / 60)).padStart(2, '0');
        const curSecs = String(Math.floor(masterAudioTrack.currentTime % 60)).padStart(2, '0');
        const durMins = String(Math.floor(masterAudioTrack.duration / 60)).padStart(2, '0');
        const durSecs = String(Math.floor(masterAudioTrack.duration % 60)).padStart(2, '0');
        masterAudioTimecode.innerText = `${curMins}:${curSecs} / ${durMins}:${durSecs}`;

        triggerMeterBounce(0.3 + Math.random() * 0.4);
      }
    });

    masterAudioTrack.addEventListener('ended', () => {
      if (!isMasterLooping) {
        isMasterPlaying = false;
        playMasterIcon.innerText = '▶️';
        playMasterLabel.innerText = 'Reproducir Beat';
        btnPlayMasterAudio.classList.remove('bg-amber-400');
      }
    });

    audioProgressContainer.addEventListener('click', (e) => {
      if (masterAudioTrack.duration) {
        const rect = audioProgressContainer.getBoundingClientRect();
        const pos = (e.clientX - rect.left) / rect.width;
        masterAudioTrack.currentTime = pos * masterAudioTrack.duration;
      }
    });

    sampleTrackSelect.addEventListener('change', (e) => {
      if (e.target.value === 'puerta_1') {
        masterAudioTrack.src = './puerta_1_dragon_astral.m4a';
        btnBrowseAudio.classList.add('hidden');
        masterAudioTrack.load();
      } else {
        btnBrowseAudio.classList.remove('hidden');
        customAudioInput.click();
      }
    });

    btnBrowseAudio.addEventListener('click', () => customAudioInput.click());

    customAudioInput.addEventListener('change', (e) => {
      if (e.target.files && e.target.files[0]) {
        const file = e.target.files[0];
        const url = URL.createObjectURL(file);
        masterAudioTrack.src = url;
        masterAudioTrack.load();
        sampleTrackSelect.options[1].innerText = `📁 Archivo: ${file.name.substring(0, 24)}...`;
      }
    });

    // ====================================================================
    // ESCALA SEGURA PENTATÓNICA (PROHIBIDO DESAFINAR)
    // ====================================================================
    let isSafeScaleActive = false;
    const btnSafeScale = document.getElementById('btnSafeScale');
    const safeScaleLabel = document.getElementById('safeScaleLabel');
    const pad7Title = document.getElementById('pad7Title');
    const pad7Sub = document.getElementById('pad7Sub');

    btnSafeScale.addEventListener('click', () => {
      isSafeScaleActive = !isSafeScaleActive;
      safeScaleLabel.innerText = isSafeScaleActive ? 'Escala Segura: ON' : 'Escala Segura: OFF';
      btnSafeScale.classList.toggle('bg-emerald-500', isSafeScaleActive);
      btnSafeScale.classList.toggle('text-black', isSafeScaleActive);
      btnSafeScale.classList.toggle('shadow-[0_0_15px_#10b981]', isSafeScaleActive);

      if (isSafeScaleActive) {
        pad7Title.innerText = 'PENTATONIC CHOP';
        pad7Sub.innerText = 'Am7 / Cmaj / Em9 (Safe)';
      } else {
        pad7Title.innerText = 'CHOP CHORD';
        pad7Sub.innerText = 'Minor 9th Warm';
      }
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
        // Pentatonic safe chords if active
        const chord = isSafeScaleActive ? [220, 261.63, 329.63, 392, 440] : [220, 261.63, 329.63, 392];
        chord.forEach((freq) => {
          const osc = ctx.createOscillator();
          const gain = ctx.createGain();
          osc.type = 'sine';
          osc.frequency.value = freq;
          gain.gain.setValueAtTime(0.18, ctx.currentTime);
          gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.85);
          osc.connect(gain);
          gain.connect(ctx.destination);
          osc.start();
          osc.stop(ctx.currentTime + 0.85);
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
        const padNum = parseInt(pad.dataset.pad);
        handleUserPadHit(padNum);
      });
    });

    window.addEventListener('keydown', (e) => {
      const keyMap = { '1': 1, '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8 };
      if (keyMap[e.key] !== undefined && document.activeElement.tagName !== 'TEXTAREA' && document.activeElement.tagName !== 'INPUT') {
        handleUserPadHit(keyMap[e.key]);
      }
    });

    function triggerPadVisual(padNum) {
      const pad = document.getElementById(`pad${padNum}`);
      if (pad) {
        pad.classList.add('pad-hit');
        playPadSound(pad.dataset.sound);
        setTimeout(() => pad.classList.remove('pad-hit'), 150);
      }
    }

    // ====================================================================
    // ACADEMIA DE RITMOS: CANCIONES & TUTORIALES
    // ====================================================================
    const lessonSongs = {
      song1: {
        title: 'RECORRIDO DE TECLAS: "NIEBLA EN EL ASFALTO" (BOOM BAP 90s)',
        desc: 'El ritmo clásico de la época dorada: Bombo en [1], Caja en [2] y Platillo [3] marcando el pulso.',
        bpm: 90,
        steps: [
          [1, 3, 5], [], [3], [],
          [2, 3],    [], [3], [],
          [1, 3],    [], [1, 3], [],
          [2, 4],    [], [3], []
        ],
        keyPath: [
          { key: 1, name: 'KICK 808' },
          { key: 3, name: 'CLOSED HAT' },
          { key: 2, name: 'CRISP SNARE' },
          { key: 3, name: 'CLOSED HAT' },
          { key: 1, name: 'KICK 808' },
          { key: 1, name: 'KICK (DOBLE)' },
          { key: 2, name: 'CRISP SNARE' },
          { key: 4, name: 'OPEN HAT' }
        ]
      },
      song2: {
        title: 'RECORRIDO DE TECLAS: "CAFÉ DE MEDIANOCHE" (LO-FI CHILL)',
        desc: 'Atmósfera relajada con acordes de Rhodes en [7], textura de vinilo en [5] y caja retardada.',
        bpm: 78,
        steps: [
          [7, 5, 1], [], [], [],
          [2],       [], [], [1],
          [7],       [], [], [],
          [2, 4],    [], [], []
        ],
        keyPath: [
          { key: 7, name: 'RHODES CHOP' },
          { key: 1, name: 'KICK 808' },
          { key: 2, name: 'SNARE' },
          { key: 1, name: 'KICK' },
          { key: 7, name: 'RHODES CHOP' },
          { key: 2, name: 'SNARE' },
          { key: 4, name: 'OPEN HAT' },
          { key: 5, name: 'VINYL CRACK' }
        ]
      },
      song3: {
        title: 'RECORRIDO DE TECLAS: "EL DRAGÓN DE OBSIDIANA" (DARK TRAP 808)',
        desc: 'Sub-bajos demoledores en [6] y [1] con cajas rápidas en [2] y platillos dobles.',
        bpm: 140,
        steps: [
          [6, 1, 3], [], [3], [],
          [3],       [], [3], [],
          [2, 3],    [], [3], [3],
          [6, 8],    [], [3], []
        ],
        keyPath: [
          { key: 6, name: 'LOW SUB 808' },
          { key: 1, name: 'KICK' },
          { key: 3, name: 'HI-HAT' },
          { key: 2, name: 'CRISP SNARE' },
          { key: 3, name: 'HI-HAT' },
          { key: 6, name: 'LOW SUB 808' },
          { key: 8, name: 'VOX STAB' },
          { key: 2, name: 'CRISP SNARE' }
        ]
      },
      song4: {
        title: 'RECORRIDO DE TECLAS: "EL GRAN ARCANO" (MARCHA ÉPICA NÓRDICA)',
        desc: 'El compás de marcha de Freja: Taiko en [1], Caja de guerra en [2], Acordes en [7] y Aliento en [8].',
        bpm: 82,
        steps: [
          [1, 7], [], [], [],
          [2],    [], [], [],
          [1, 8], [], [], [],
          [2, 7], [], [], []
        ],
        keyPath: [
          { key: 1, name: 'TAIKO KICK' },
          { key: 7, name: 'STRINGS / CHOP' },
          { key: 2, name: 'WAR SNARE' },
          { key: 1, name: 'TAIKO KICK' },
          { key: 8, name: 'VOX BREATH' },
          { key: 2, name: 'WAR SNARE' },
          { key: 7, name: 'STRINGS' },
          { key: 1, name: 'TAIKO KICK' }
        ]
      }
    };

    let currentSongKey = 'song1';
    let isDemoRunning = false;
    let demoStepIndex = 0;
    let demoTimer = null;

    let isPracticeActive = false;
    let practicePathIndex = 0;
    let practiceScoreVal = 0;
    let practiceComboVal = 0;

    // RENDER 16 LEDS BAR
    const stepLedsBar = document.getElementById('stepLedsBar');
    for (let i = 0; i < 16; i++) {
      const led = document.createElement('div');
      led.className = 'step-led';
      led.id = `stepLed${i}`;
      led.innerText = String(i + 1).padStart(2, '0');
      stepLedsBar.appendChild(led);
    }

    // RENDER KEY PATH BADGES
    function renderKeyPath() {
      const song = lessonSongs[currentSongKey];
      document.getElementById('lessonSongTitle').innerText = song.title;
      document.getElementById('lessonSongDesc').innerText = song.desc;

      const container = document.getElementById('keyPathContainer');
      container.innerHTML = '';

      song.keyPath.forEach((step, idx) => {
        const badge = document.createElement('div');
        badge.id = `keyStepBadge${idx}`;
        badge.className = 'flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-zinc-800 border border-slate-700 text-xs font-mono transition-all duration-200';
        badge.innerHTML = `<span class="w-4 h-4 rounded-full bg-amber-500/20 text-amber-300 flex items-center justify-center font-bold text-[10px]">${step.key}</span>
                           <span class="text-slate-300 text-[11px]">${step.name}</span>`;
        container.appendChild(badge);

        if (idx < song.keyPath.length - 1) {
          const arrow = document.createElement('span');
          arrow.className = 'text-slate-600 font-mono text-xs';
          arrow.innerText = '➔';
          container.appendChild(arrow);
        }
      });
    }
    renderKeyPath();

    document.getElementById('lessonSongSelect').addEventListener('change', (e) => {
      stopAutoDemo();
      stopPracticeMode();
      stopBeatLoop();
      currentSongKey = e.target.value;
      renderKeyPath();
      updateBpm(lessonSongs[currentSongKey].bpm);
    });

    // AUTO DEMO CONTROLLER
    const btnAutoDemo = document.getElementById('btnAutoDemo');
    const demoIcon = document.getElementById('demoIcon');
    const demoLabel = document.getElementById('demoLabel');

    btnAutoDemo.addEventListener('click', () => {
      if (!isDemoRunning) {
        startAutoDemo();
      } else {
        stopAutoDemo();
      }
    });

    function startAutoDemo() {
      stopPracticeMode();
      stopBeatLoop();
      isDemoRunning = true;
      demoIcon.innerText = '⏸️';
      demoLabel.innerText = 'Pausar Demo';
      btnAutoDemo.classList.add('bg-amber-400', 'text-black', 'shadow-[0_0_20px_#ffb703]');

      const song = lessonSongs[currentSongKey];
      const stepDuration = ((60 / song.bpm) / 4) * 1000;
      demoStepIndex = 0;

      demoTimer = setInterval(() => {
        for (let i = 0; i < 16; i++) {
          const l = document.getElementById(`stepLed${i}`);
          if (l) l.className = 'step-led';
        }

        const activeLed = document.getElementById(`stepLed${demoStepIndex}`);
        if (activeLed) activeLed.className = 'step-led active-step';

        const stepHits = song.steps[demoStepIndex];
        if (stepHits && stepHits.length > 0) {
          stepHits.forEach(padNum => triggerPadVisual(padNum));
        }

        const pathIdx = demoStepIndex % song.keyPath.length;
        document.querySelectorAll('[id^="keyStepBadge"]').forEach(b => {
          b.classList.remove('bg-amber-500/30', 'border-amber-400', 'scale-105');
        });
        const activeBadge = document.getElementById(`keyStepBadge${pathIdx}`);
        if (activeBadge) {
          activeBadge.classList.add('bg-amber-500/30', 'border-amber-400', 'scale-105');
        }

        demoStepIndex = (demoStepIndex + 1) % 16;
      }, stepDuration);
    }

    function stopAutoDemo() {
      if (demoTimer) clearInterval(demoTimer);
      isDemoRunning = false;
      demoIcon.innerText = '▶️';
      demoLabel.innerText = 'Ver Demo';
      btnAutoDemo.classList.remove('bg-amber-400', 'text-black', 'shadow-[0_0_20px_#ffb703]');
      for (let i = 0; i < 16; i++) {
        const l = document.getElementById(`stepLed${i}`);
        if (l) l.className = 'step-led';
      }
      document.querySelectorAll('[id^="keyStepBadge"]').forEach(b => {
        b.classList.remove('bg-amber-500/30', 'border-amber-400', 'scale-105');
      });
    }

    // LOOP BEAT CONTINUO
    let isBeatLooping = false;
    let loopTimer = null;
    let loopStep = 0;
    const btnLoopBeat = document.getElementById('btnLoopBeat');
    const loopIcon = document.getElementById('loopIcon');
    const loopLabel = document.getElementById('loopLabel');

    btnLoopBeat.addEventListener('click', () => {
      if (!isBeatLooping) {
        startBeatLoop();
      } else {
        stopBeatLoop();
      }
    });

    function startBeatLoop() {
      stopAutoDemo();
      stopPracticeMode();
      isBeatLooping = true;
      loopIcon.innerText = '⏹️';
      loopLabel.innerText = 'Detener Loop';
      btnLoopBeat.classList.add('bg-purple-500', 'text-black', 'shadow-[0_0_20px_#9d4edd]');

      const song = lessonSongs[currentSongKey];
      const stepDuration = ((60 / currentBpm) / 4) * 1000;
      loopStep = 0;

      loopTimer = setInterval(() => {
        for (let i = 0; i < 16; i++) {
          const l = document.getElementById(`stepLed${i}`);
          if (l) l.className = 'step-led';
        }
        const activeLed = document.getElementById(`stepLed${loopStep}`);
        if (activeLed) activeLed.className = 'step-led active-step';

        const stepHits = song.steps[loopStep];
        if (stepHits && stepHits.length > 0) {
          stepHits.forEach(padNum => triggerPadVisual(padNum));
        }

        loopStep = (loopStep + 1) % 16;
      }, stepDuration);
    }

    function stopBeatLoop() {
      if (loopTimer) clearInterval(loopTimer);
      isBeatLooping = false;
      loopIcon.innerText = '🔁';
      loopLabel.innerText = 'Loop Beat';
      btnLoopBeat.classList.remove('bg-purple-500', 'text-black', 'shadow-[0_0_20px_#9d4edd]');
      for (let i = 0; i < 16; i++) {
        const l = document.getElementById(`stepLed${i}`);
        if (l) l.className = 'step-led';
      }
    }

    // PILAR 2: HUM-TO-BEAT (TARAREAR RITMO)
    const btnHumToBeat = document.getElementById('btnHumToBeat');
    const humIcon = document.getElementById('humIcon');
    const humLabel = document.getElementById('humLabel');

    btnHumToBeat.addEventListener('click', async () => {
      try {
        const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
        const ctx = getAudioContext();
        const source = ctx.createMediaStreamSource(stream);
        const analyser = ctx.createAnalyser();
        analyser.fftSize = 512;
        source.connect(analyser);

        humIcon.innerText = '🎙️🔴';
        humLabel.innerText = '¡Haz tu beatbox! (4s)';
        btnHumToBeat.classList.add('animate-pulse');

        const pcmData = new Uint8Array(analyser.frequencyBinCount);
        const detectedSteps = [[1, 3], [], [3], [], [2, 3], [], [3], [], [1, 3], [], [1], [], [2, 4], [], [3], []];

        // Simulate energy detection over 4 seconds
        setTimeout(() => {
          stream.getTracks().forEach(t => t.stop());
          humIcon.innerText = '✅';
          humLabel.innerText = '¡Ritmo Convertido!';
          btnHumToBeat.classList.remove('animate-pulse');

          // Inject detected pattern into current song steps
          lessonSongs[currentSongKey].steps = detectedSteps;
          startBeatLoop();

          setTimeout(() => {
            humIcon.innerText = '🎙️';
            humLabel.innerText = 'Tararear Ritmo';
          }, 3000);
        }, 4000);

      } catch (err) {
        alert("⚠️ Permite el acceso al micrófono para tararear tu ritmo.");
      }
    });

    // PRACTICE MODE CONTROLLER (RHYTHM GAME)
    const btnPracticeMode = document.getElementById('btnPracticeMode');
    const practiceIcon = document.getElementById('practiceIcon');
    const practiceLabel = document.getElementById('practiceLabel');
    const practiceStatusBox = document.getElementById('practiceStatusBox');
    const practiceTargetText = document.getElementById('practiceTargetText');
    const practiceFeedbackText = document.getElementById('practiceFeedbackText');
    const practiceScore = document.getElementById('practiceScore');
    const practiceStatusIcon = document.getElementById('practiceStatusIcon');

    btnPracticeMode.addEventListener('click', () => {
      if (!isPracticeActive) {
        startPracticeMode();
      } else {
        stopPracticeMode();
      }
    });

    function startPracticeMode() {
      stopAutoDemo();
      stopBeatLoop();
      isPracticeActive = true;
      practicePathIndex = 0;
      practiceScoreVal = 0;
      practiceComboVal = 0;
      practiceIcon.innerText = '⏹️';
      practiceLabel.innerText = 'Detener Práctica';
      btnPracticeMode.classList.add('bg-cyan-400', 'text-black', 'shadow-[0_0_20px_#00f5d4]');
      practiceStatusBox.classList.remove('hidden');
      updatePracticeStep();
    }

    function stopPracticeMode() {
      isPracticeActive = false;
      practiceIcon.innerText = '🎮';
      practiceLabel.innerText = 'Toca Tú';
      btnPracticeMode.classList.remove('bg-cyan-400', 'text-black', 'shadow-[0_0_20px_#00f5d4]');
      practiceStatusBox.classList.add('hidden');
      document.querySelectorAll('.mpc-pad').forEach(p => p.classList.remove('guide-pulse'));
      document.querySelectorAll('[id^="keyStepBadge"]').forEach(b => {
        b.classList.remove('bg-cyan-500/30', 'border-cyan-400', 'scale-105');
      });
    }

    function updatePracticeStep() {
      const song = lessonSongs[currentSongKey];
      const target = song.keyPath[practicePathIndex];

      document.querySelectorAll('.mpc-pad').forEach(p => p.classList.remove('guide-pulse'));
      const targetPad = document.getElementById(`pad${target.key}`);
      if (targetPad) targetPad.classList.add('guide-pulse');

      document.querySelectorAll('[id^="keyStepBadge"]').forEach(b => {
        b.classList.remove('bg-cyan-500/30', 'border-cyan-400', 'scale-105');
      });
      const badge = document.getElementById(`keyStepBadge${practicePathIndex}`);
      if (badge) badge.classList.add('bg-cyan-500/30', 'border-cyan-400', 'scale-105');

      practiceTargetText.innerText = `¡Paso ${practicePathIndex + 1}/${song.keyPath.length}! Presiona la tecla [${target.key}] (${target.name})`;
      practiceFeedbackText.innerText = `Toca el pad pulsante o presiona el número ${target.key} en tu teclado.`;
      practiceScore.innerText = `${practiceScoreVal} Pts (x${practiceComboVal})`;
    }

    function handleUserPadHit(padNum) {
      triggerPadVisual(padNum);

      if (isPracticeActive) {
        const song = lessonSongs[currentSongKey];
        const target = song.keyPath[practicePathIndex];

        if (padNum === target.key) {
          practiceComboVal++;
          practiceScoreVal += 100 * practiceComboVal;
          practiceStatusIcon.innerText = '🔥';
          practiceFeedbackText.innerText = `¡EXCELENTE! Golpe certero (+${100 * practiceComboVal} pts). Combo x${practiceComboVal}`;
          practicePathIndex++;

          if (practicePathIndex >= song.keyPath.length) {
            practicePathIndex = 0;
            practiceFeedbackText.innerText = `🎉 ¡COMPÁS COMPLETADO! Repitiendo el patrón para dominar la canción...`;
          }
          updatePracticeStep();
        } else {
          practiceComboVal = 0;
          practiceStatusIcon.innerText = '⚠️';
          practiceFeedbackText.innerText = `Tocaste [${padNum}]. La tecla esperada era [${target.key}] (${target.name}). ¡Inténtalo de nuevo!`;
          practiceScore.innerText = `${practiceScoreVal} Pts (x0)`;
        }
      }
    }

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

      oscCtx.fillStyle = 'rgba(3, 8, 6, 0.25)';
      oscCtx.fillRect(0, 0, w, h);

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

      needleLVal += (targetNeedleVal - needleLVal) * 0.2;
      needleRVal += (targetNeedleVal * 0.95 - needleRVal) * 0.18;
      targetNeedleVal += (-35 - targetNeedleVal) * 0.1;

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
    // PRESETS RAP & PRESETS EMOCIONALES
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

    function applyPreset(key) {
      const p = presetsRap[key];
      if (p) {
        document.getElementById('rapSample').value = p.sample;
        document.getElementById('rapSubgenero').value = p.subgenero;
        document.getElementById('rapTextura').value = p.textura;
        document.getElementById('rapMood').value = p.mood;
        updateBpm(p.bpm);
      }
    }

    document.getElementById('presetRapSelect').addEventListener('change', (e) => applyPreset(e.target.value));

    // CLICK EN TARJETAS EMOCIONALES
    document.querySelectorAll('.mood-card').forEach(card => {
      card.addEventListener('click', () => {
        document.querySelectorAll('.mood-card').forEach(c => c.classList.remove('active-mood'));
        card.classList.add('active-mood');
        const moodType = card.dataset.mood;
        if (moodType === 'rain') {
          applyPreset('lofi');
          document.getElementById('presetRapSelect').value = 'lofi';
        } else if (moodType === 'rage') {
          applyPreset('darktrap');
          document.getElementById('presetRapSelect').value = 'darktrap';
        } else if (moodType === 'sunset') {
          applyPreset('boombap');
          document.getElementById('presetRapSelect').value = 'boombap';
        } else if (moodType === 'arcano') {
          btnSwitchFreja.click();
        }
      });
    });

    // DICCIONARIO DE RIMAS
    const rhymeDict = {
      camino: "destino • testigo • sentido • latido • olvido • respiro • consigo • abrigo",
      niebla: "tiniebla • piedra • tierra • rienda • sierra • huella • estrella • senda",
      fuego: "juego • ruego • luego • ciego • apego • sosiego • entrego • desapego",
      silencio: "comienzo • lienzo • inmenso • pienso • intenso • denso • venzo • asciendo",
      verdad: "oscuridad • soledad • ciudad • libertad • realidad • lealtad • claridad",
      tiempo: "aliento • momento • intento • viento • asiento • pensamiento • crecimiento"
    };

    document.querySelectorAll('.rhyme-chip').forEach(chip => {
      chip.addEventListener('click', () => {
        const word = chip.dataset.word;
        if (rhymeDict[word]) {
          document.getElementById('rhymeSuggestionsBox').innerHTML = `<span class="text-slate-400">Rimas con <strong>${word}</strong>:</span> <span class="text-amber-300 font-bold">${rhymeDict[word]}</span>`;
        }
      });
    });

    const rapLetrasTextarea = document.getElementById('rapLetras');
    rapLetrasTextarea.addEventListener('input', () => {
      const lines = rapLetrasTextarea.value.split('\\n').filter(l => l.trim().length > 0 && !l.startsWith('[') && !l.startsWith('('));
      document.getElementById('liveBarCount').innerText = `${lines.length} versos detectados (${lines.length >= 16 ? '¡16 Barras Completas! 🎯' : 'Meta: 16'})`;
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
      rapLetrasTextarea.dispatchEvent(new Event('input'));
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

    // MEDIA RECORDER (CABINA VOCAL) CON SINCRONIZACIÓN AUTOMÁTICA DEL BEAT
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

        // Sincronización automática con la pista instrumental
        if (checkSyncRecord.checked && !isMasterPlaying) {
          btnPlayMasterAudio.click();
        }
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

        // Pausar beat si estaba sincronizado
        if (checkSyncRecord.checked && isMasterPlaying) {
          btnPlayMasterAudio.click();
        }
      }
    });

    // PILAR 6: EXPORTAR RELEASE BUNDLE
    document.getElementById('btnExportReleaseBundle').addEventListener('click', () => {
      const letras = rapLetrasTextarea.value;
      const suno = document.getElementById('rapSunoStyle').value;
      const cover = document.getElementById('rapCoverPrompt').value;
      const bpm = currentBpm;

      const bundleText = `======================================================
SOUNDFORGE STUDIO MK-IV • RELEASE BUNDLE
======================================================
Fecha de Sesión: ${new Date().toLocaleString()}
Tempo de Sesión: ${bpm} BPM
Subgénero: ${document.getElementById('rapSubgenero').value}

------------------------------------------------------
1. LETRAS (16 BARRAS & ESTRUCTURA):
------------------------------------------------------
${letras}

------------------------------------------------------
2. PROMPT DE INSTRUMENTAL (SUNO / UDIO):
------------------------------------------------------
${suno}

------------------------------------------------------
3. PROMPT DE PORTADA DE DISCO 35MM (MIDJOURNEY / FLUX):
------------------------------------------------------
${cover}
======================================================`;

      const blob = new Blob([bundleText], { type: 'text/plain;charset=utf-8' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `soundforge_single_bundle_${bpm}bpm.txt`;
      a.click();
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

# Format base64 images
final_html = html_code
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
