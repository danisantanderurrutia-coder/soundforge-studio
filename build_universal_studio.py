import json

with open('/Users/danielsantander/Documents/caldero_freja/images_data.js', 'r', encoding='utf-8') as f:
    content = f.read()
    json_str = content.replace('const ARCANO_IMAGES = ', '').rstrip(';').strip()
    images = json.loads(json_str)

html_code = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Antigravity Sound Forge • Estudio de Música & Rap Personalizado</title>
  <script src="https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;900&family=Orbitron:wght@500;700;900&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
  <style>
    :root {
      --neon-cyan: #00f5d4;
      --neon-pink: #ff2a85;
      --neon-purple: #9d4edd;
      --neon-amber: #ffb703;
      --neon-red: #ef4444;
      --bg-synth: #080312;
      --card-glass: rgba(16, 9, 32, 0.88);
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }

    body {
      background-color: var(--bg-synth);
      font-family: 'Plus Jakarta Sans', sans-serif;
      color: #f1f5f9;
      min-height: 100vh;
      overflow-x: hidden;
      background-image: 
        radial-gradient(circle at 12% 10%, rgba(255, 42, 133, 0.22) 0%, transparent 45%),
        radial-gradient(circle at 88% 15%, rgba(0, 245, 212, 0.2) 0%, transparent 45%),
        radial-gradient(circle at 50% 70%, rgba(157, 78, 221, 0.22) 0%, transparent 55%),
        linear-gradient(to bottom, #080312 0%, #0d051f 50%, #030107 100%);
      background-attachment: fixed;
    }

    .font-cinzel { font-family: 'Cinzel', serif; }
    .font-orbitron { font-family: 'Orbitron', sans-serif; }
    .font-mono { font-family: 'JetBrains Mono', monospace; }

    .synth-grid {
      position: fixed;
      bottom: 0;
      left: 0;
      width: 100vw;
      height: 40vh;
      background-image: 
        linear-gradient(rgba(255, 42, 133, 0.16) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0, 245, 212, 0.16) 1px, transparent 1px);
      background-size: 46px 46px;
      transform: perspective(300px) rotateX(60deg);
      transform-origin: bottom center;
      pointer-events: none;
      z-index: -1;
      opacity: 0.7;
      mask-image: linear-gradient(to top, rgba(0,0,0,1) 0%, transparent 100%);
      -webkit-mask-image: linear-gradient(to top, rgba(0,0,0,1) 0%, transparent 100%);
    }

    .neon-panel {
      background: var(--card-glass);
      backdrop-filter: blur(24px);
      -webkit-backdrop-filter: blur(24px);
      border: 1px solid rgba(255, 255, 255, 0.1);
      border-radius: 22px;
      box-shadow: 0 18px 45px -5px rgba(0, 0, 0, 0.75), 0 0 1px 1px rgba(255, 42, 133, 0.15);
      transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
    }

    .text-neon-gradient {
      background: linear-gradient(135deg, #ff2a85 0%, #ff70a6 25%, #ffb703 60%, #00f5d4 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }

    .text-rap-gradient {
      background: linear-gradient(135deg, #fbbf24 0%, #f59e0b 40%, #ef4444 80%, #00f5d4 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }

    .input-neon {
      background: rgba(9, 4, 22, 0.9);
      border: 1px solid rgba(157, 78, 221, 0.35);
      color: #f8fafc;
      transition: all 0.25s ease;
    }
    .input-neon:focus {
      outline: none;
      background: rgba(15, 7, 34, 0.98);
      border-color: var(--neon-cyan);
      box-shadow: 0 0 16px rgba(0, 245, 212, 0.35);
    }

    .badge-pink {
      background: rgba(255, 42, 133, 0.16);
      border: 1px solid rgba(255, 42, 133, 0.45);
      color: #ff70a6;
    }
    .badge-cyan {
      background: rgba(0, 245, 212, 0.16);
      border: 1px solid rgba(0, 245, 212, 0.45);
      color: #00f5d4;
    }
    .badge-amber {
      background: rgba(255, 183, 3, 0.16);
      border: 1px solid rgba(255, 183, 3, 0.45);
      color: #ffb703;
    }

    .profile-pill {
      transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
      cursor: pointer;
    }
    .profile-pill.active {
      box-shadow: 0 0 25px rgba(255, 42, 133, 0.5), inset 0 0 10px rgba(255, 42, 133, 0.2);
    }

    .step-pill {
      transition: all 0.3s ease;
      cursor: pointer;
    }
    .step-pill.active {
      background: linear-gradient(135deg, rgba(255, 42, 133, 0.3), rgba(157, 78, 221, 0.4));
      border-color: #ff2a85;
      color: #ffffff;
      box-shadow: 0 0 20px rgba(255, 42, 133, 0.4);
    }

    input[type=range] { accent-color: #ff2a85; }

    ::-webkit-scrollbar { width: 7px; height: 7px; }
    ::-webkit-scrollbar-track { background: #070310; }
    ::-webkit-scrollbar-thumb {
      background: linear-gradient(to bottom, #ff2a85, #9d4edd);
      border-radius: 4px;
    }

    /* Pulse recording animation */
    @keyframes pulse-red {
      0%, 100% { opacity: 1; transform: scale(1); }
      50% { opacity: 0.6; transform: scale(1.08); }
    }
    .recording-active {
      animation: pulse-red 1.2s infinite ease-in-out;
    }
  </style>
</head>
<body class="p-3 sm:p-6 lg:p-8">

  <div class="synth-grid"></div>

  <div class="max-w-6xl mx-auto space-y-6 relative z-10">

    <!-- SELECTOR SUPERIOR DE PERFILES (UNIVERSAL SWITCHER) -->
    <div class="neon-panel p-3 sm:p-4 flex flex-col sm:flex-row items-center justify-between gap-4 border border-cyan-500/30">
      
      <div class="flex items-center gap-3">
        <span class="text-xl">🎛️</span>
        <div>
          <span class="text-[10px] font-orbitron uppercase text-cyan-300 font-bold tracking-widest">ESTUDIO MODULAR UNIVERSAL</span>
          <p class="text-xs text-slate-300">Selecciona tu espacio de trabajo y propósito sonoro:</p>
        </div>
      </div>

      <!-- SWITCHER BUTTONS -->
      <div class="flex items-center gap-2 w-full sm:w-auto">
        <button id="btnSwitchRap" class="profile-pill active flex-1 sm:flex-none px-4 py-2 rounded-xl bg-gradient-to-r from-amber-600/40 via-red-600/40 to-pink-600/40 border-2 border-amber-400 text-amber-200 text-xs font-orbitron font-bold tracking-wider flex items-center justify-center gap-2">
          <span>🎤</span> Mi Rap Personal (Tus Letras & Voz)
        </button>
        <button id="btnSwitchFreja" class="profile-pill flex-1 sm:flex-none px-4 py-2 rounded-xl bg-slate-900/80 border border-slate-700 text-slate-400 hover:text-pink-300 text-xs font-orbitron font-bold tracking-wider flex items-center justify-center gap-2">
          <span>🎻</span> Freja & El Gran Arcano
        </button>
      </div>

    </div>

    <!-- =================================================================== -->
    <!-- MODO 1: MI RAP PERSONAL (TUS LETRAS & TU VOZ)                       -->
    <!-- =================================================================== -->
    <section id="workspaceRap" class="space-y-6">

      <!-- HEADER HERO RAP -->
      <header class="neon-panel p-5 sm:p-7 flex flex-col md:flex-row items-center justify-between gap-6 border border-amber-500/30 relative overflow-hidden">
        <div class="flex items-center gap-5">
          <div class="w-20 h-20 sm:w-24 sm:h-24 rounded-2xl bg-gradient-to-br from-amber-500/20 via-red-500/20 to-purple-900/40 border-2 border-amber-400 flex items-center justify-center text-4xl shadow-lg shadow-amber-500/20 shrink-0">
            🎙️
          </div>
          <div class="space-y-1.5">
            <div class="flex flex-wrap items-center gap-2">
              <span class="badge-amber px-2.5 py-0.5 rounded-full text-[10px] font-orbitron font-bold uppercase tracking-wider">
                ✦ TUS LETRAS & TU VOZ
              </span>
              <span class="badge-cyan px-2.5 py-0.5 rounded-full text-[10px] font-mono">
                BOOM BAP • LO-FI • TRAP CINEMÁTICO
              </span>
              <span class="badge-pink px-2.5 py-0.5 rounded-full text-[10px] font-mono">
                SAMPLE ALCHEMY ENGINE
              </span>
            </div>
            <h1 class="text-2xl sm:text-4xl font-orbitron font-black tracking-wider text-rap-gradient">
              ESTUDIO PERSONAL DE RAP
            </h1>
            <p class="text-xs sm:text-sm text-slate-300 font-light max-w-xl">
              Diseña beats exclusivos con IA dejando el espectro limpio para grabar tus barras reales con micrófono propio.
            </p>
          </div>
        </div>

        <div class="flex flex-wrap items-center gap-2.5 w-full md:w-auto justify-end">
          <select id="presetRapSelect" class="input-neon px-3.5 py-2.5 rounded-xl text-xs font-orbitron text-amber-300 cursor-pointer">
            <option value="">🎧 Cargar Preset de Rap...</option>
            <option value="boombap">1. 90s Golden Era (Chopin + MPC Swing)</option>
            <option value="lofi">2. Lo-Fi Nocturno (Satie + Vinilo 70s)</option>
            <option value="darktrap">3. Dark Trap / Drill (Vivaldi Invierno + 808s)</option>
            <option value="jazzrap">4. Jazz Rap Reflexivo (Rhodes + Contrabajo)</option>
            <option value="horror">5. Underground Oscuro (Bach + Coro Monacal)</option>
          </select>
          <button id="btnMetronomo" class="px-3.5 py-2.5 rounded-xl bg-amber-950/50 border border-amber-500/50 hover:border-cyan-400 text-amber-300 text-xs font-mono flex items-center gap-2 transition-all shadow-md">
            <span id="metroIcon">⏱️</span> <span id="metroLabel">Metrónomo (90 BPM)</span>
          </button>
        </div>
      </header>

      <!-- CUERPO PRINCIPAL DEL MODO RAP (4 PANELES ORGANIZADOS) -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
        
        <!-- COLUMNA IZQUIERDA: BEATMAKER & LYRIC PAD (7 COLS) -->
        <div class="lg:col-span-7 space-y-6">

          <!-- 1. ALQUIMIA DEL SAMPLE & SUBGÉNERO -->
          <div class="neon-panel p-6 space-y-5 border border-amber-500/30">
            <div class="flex items-center justify-between pb-3 border-b border-amber-500/20">
              <h2 class="text-sm font-orbitron font-bold text-amber-300 flex items-center gap-2">
                <span>🎹</span> 1. El Caldero del Beat (Sample & Ritmo)
              </h2>
              <span class="text-[11px] font-mono text-cyan-300">Espacio para MC</span>
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <!-- Sample Clásico / Vintage -->
              <div class="space-y-1.5 sm:col-span-2">
                <label class="text-xs font-orbitron font-bold text-slate-200 flex items-center justify-between">
                  <span>Sample de Inspiración (Clásico, Soul o Cine)</span>
                  <span class="text-[10px] text-slate-400 font-mono">El gancho melódico</span>
                </label>
                <input type="text" id="rapSample" class="w-full input-neon p-2.5 rounded-xl text-sm" value="Chopin Nocturno Op. 9 No. 1 re-sampleado en MPC3000 con polvo de vinilo">
              </div>

              <!-- Subgénero de Rap -->
              <div class="space-y-1.5">
                <label class="text-xs font-orbitron font-bold text-amber-300">Estilo & Golpe de Batería</label>
                <select id="rapSubgenero" class="w-full input-neon p-2.5 rounded-xl text-xs font-mono text-amber-200">
                  <option value="Boom Bap Clásico 90s (MPC3000, bombo gordo y caja crujiente)">Boom Bap 90s (Nas, Wu-Tang, Canserbero)</option>
                  <option value="Lo-Fi Hip Hop Melancólico (SP-404 vinyl sim, caja relajada)">Lo-Fi Hip Hop (MF DOOM, Nujabes)</option>
                  <option value="Dark Cinematic Trap / Drill (808s deslizantes, campanas oscuras)">Dark Trap / Drill (Travis Scott, Pop Smoke)</option>
                  <option value="Jazz Rap Consciente (Contrabajo acústico, trompeta)">Jazz Rap (Kendrick Lamar, A Tribe Called Quest)</option>
                  <option value="Underground Grimy (Bajo distorsionado, coros fantasmales)">Underground Grimy (Denzel Curry, Griselda)</option>
                </select>
              </div>

              <!-- BPM & Swing -->
              <div class="space-y-1.5">
                <label class="text-xs font-orbitron font-bold text-cyan-300 flex items-center justify-between">
                  <span>Tempo del Beat</span>
                  <span id="rapBpmLabel" class="text-xs font-mono text-cyan-400">90 BPM</span>
                </label>
                <input type="range" id="rapBpm" min="70" max="145" value="90" class="w-full cursor-pointer mt-2">
              </div>

              <!-- Textura y Fricción -->
              <div class="space-y-1.5">
                <label class="text-xs font-orbitron font-bold text-slate-300">Textura Acústica</label>
                <input type="text" id="rapTextura" class="w-full input-neon p-2.5 rounded-xl text-xs" value="Crujido de aguja de vinilo, saturación de cinta de casete y bajo analógico gordo">
              </div>

              <!-- Mensaje / Mood -->
              <div class="space-y-1.5">
                <label class="text-xs font-orbitron font-bold text-slate-300">Mensaje & Mood del Tema</label>
                <input type="text" id="rapMood" class="w-full input-neon p-2.5 rounded-xl text-xs" value="Introspección nocturna, superación personal y filosofía de vida">
              </div>
            </div>
          </div>

          <!-- 2. LA LIBRETA DE BARRAS (LYRIC SCRATCHPAD & FLOW ASSISTANT) -->
          <div class="neon-panel p-6 space-y-4 border border-cyan-500/30">
            <div class="flex flex-wrap items-center justify-between pb-3 border-b border-cyan-500/20 gap-2">
              <div class="flex items-center gap-2">
                <span class="text-base">📝</span>
                <h2 class="text-sm font-orbitron font-bold text-cyan-300">
                  2. La Libreta de Barras (Tus Letras)
                </h2>
              </div>
              <div class="flex items-center gap-2">
                <button id="btnEjemploBarras" class="px-3 py-1 rounded-lg bg-cyan-500/20 border border-cyan-500/40 hover:border-pink-400 text-cyan-200 text-xs font-mono transition-all">
                  ✨ Cargar Estructura & Barras de Ejemplo
                </button>
              </div>
            </div>

            <!-- ESTRUCTURA DE COMPASES -->
            <div class="space-y-2">
              <div class="flex items-center justify-between text-xs text-slate-400 font-mono">
                <span>Estructura Recomendada: Verso 1 (16 barras) ➔ Hook (8 barras) ➔ Verso 2 (16 barras)</span>
                <span id="barrasCount" class="text-cyan-300 font-bold">16 Barras</span>
              </div>
              <textarea id="rapLetras" rows="12" class="w-full input-neon p-3.5 rounded-xl text-xs font-mono text-slate-100 leading-relaxed" placeholder="Escribe tus rimas aquí compás por compás...

[Verso 1: 16 Barras]
1. Camino entre la niebla sin buscar aprobación,
2. guardé cada caída como parte del guion.
3. El tiempo no perdona pero enseña la lección:
4. forjar con disciplina lo que pide el corazón.
5. Dejé atrás las promesas que no tenían valor,
6. cambié las dudas falsas por un pulso creador.
..."></textarea>
            </div>

            <!-- AYUDA DE RIMAS AL VUELO -->
            <div class="p-3 rounded-xl bg-purple-950/30 border border-purple-500/30 flex flex-wrap items-center justify-between gap-3 text-xs">
              <div class="flex items-center gap-2">
                <span class="text-pink-400 font-bold">🎯 Rimas Sugeridas:</span>
                <span id="rhymeSuggestions" class="text-slate-300 font-mono">lección / guion / corazón / valor / creador</span>
              </div>
              <button id="btnSugerirRimas" class="text-[11px] font-mono text-cyan-300 hover:underline">
                Generar Rimas para la última palabra
              </button>
            </div>
          </div>

        </div>

        <!-- COLUMNA DERECHA: VOCAL BOOTH & PROMPTS DE BEATS (5 COLS) -->
        <div class="lg:col-span-5 space-y-6">

          <!-- 3. VOCAL BOOTH (GRABADORA DE VOZ EN VIVO EN EL NAVEGADOR) -->
          <div class="neon-panel p-6 space-y-4 border border-red-500/30 relative">
            <div class="flex items-center justify-between pb-3 border-b border-red-500/20">
              <div class="flex items-center gap-2">
                <span class="w-3 h-3 rounded-full bg-red-500 animate-pulse"></span>
                <h2 class="text-sm font-orbitron font-bold text-red-400">
                  3. Cabina Vocal (Graba tu Voz)
                </h2>
              </div>
              <span id="recordTimer" class="text-xs font-mono text-slate-400">00:00</span>
            </div>

            <p class="text-xs text-slate-300 leading-relaxed">
              Prueba tus rimas directamente en el micro de tu Mac. Puedes grabar una toma a capella, escucharla y descargarla en audio de alta calidad:
            </p>

            <div class="flex flex-wrap items-center gap-3">
              <button id="btnGrabarVoz" class="px-5 py-2.5 rounded-xl bg-gradient-to-r from-red-600 to-pink-600 text-white font-orbitron font-bold text-xs tracking-wider flex items-center gap-2 hover:brightness-125 shadow-lg shadow-red-500/30 transition-all">
                <span id="recordIcon">🎙️</span> <span id="recordBtnText">Iniciar Grabación</span>
              </button>
              <button id="btnDetenerVoz" class="hidden px-4 py-2.5 rounded-xl bg-slate-800 border border-slate-600 text-slate-300 text-xs font-mono hover:border-red-400 transition-all">
                ⏹️ Detener
              </button>
            </div>

            <!-- AUDIO PLAYER DE LA TOMA GRABADA -->
            <div id="audioPlaybackContainer" class="hidden space-y-2 pt-2 border-t border-slate-800">
              <span class="text-[11px] font-mono text-cyan-300">🎧 Tu Toma Grabada:</span>
              <audio id="recordedAudioPlayer" controls class="w-full h-9 rounded-lg"></audio>
              <div class="flex justify-end">
                <a id="btnDescargarToma" download="Mi_Toma_Vocal_Rap.webm" class="px-3 py-1.5 rounded-lg bg-emerald-600/30 border border-emerald-500/40 text-emerald-200 text-xs font-mono hover:scale-105 transition-all">
                  💾 Descargar Toma de Voz
                </a>
              </div>
            </div>
          </div>

          <!-- 4. GENERADOR DE PROMPTS DE BEATS PARA SUNO / UDIO / MUSICGEN -->
          <div class="neon-panel p-6 space-y-4 border border-amber-500/30">
            <div class="flex items-center justify-between pb-3 border-b border-amber-500/20">
              <h2 class="text-sm font-orbitron font-bold text-amber-300 flex items-center gap-2">
                <span>⚡</span> 4. Prompts de Beat Limpio
              </h2>
              <button id="btnGenerarBeatPrompts" class="px-3 py-1 rounded-lg bg-amber-500/20 border border-amber-500/40 text-amber-200 text-xs font-mono hover:scale-105 transition-all">
                🔄 Actualizar Beat
              </button>
            </div>

            <!-- TABS DE BEATS -->
            <div class="flex items-center border-b border-purple-500/25 gap-2 pb-2 overflow-x-auto text-xs font-orbitron">
              <button class="tab-beat active px-3 py-1.5 rounded-lg bg-amber-500/20 text-amber-300 border border-amber-500/40" data-target="boxBeatSuno">
                Suno v3.5/v4
              </button>
              <button class="tab-beat px-3 py-1.5 rounded-lg text-slate-400 hover:text-cyan-300" data-target="boxBeatUdio">
                Udio v1.5
              </button>
              <button class="tab-beat px-3 py-1.5 rounded-lg text-slate-400 hover:text-cyan-300" data-target="boxBeatCover">
                🖼️ Portada Single
              </button>
            </div>

            <!-- SUNO BEAT -->
            <div id="boxBeatSuno" class="tab-beat-content space-y-3">
              <div class="space-y-1.5">
                <div class="flex items-center justify-between text-xs">
                  <span class="font-orbitron font-bold text-amber-300">Style Prompt (Instrucción Instrumental Limpia)</span>
                  <button class="copy-btn text-slate-400 hover:text-amber-300 font-mono" data-copy="rapSunoStyle">📋 Copiar</button>
                </div>
                <textarea id="rapSunoStyle" rows="4" class="w-full input-neon p-2.5 rounded-xl text-xs font-mono text-cyan-300" readonly></textarea>
              </div>

              <div class="space-y-1.5">
                <div class="flex items-center justify-between text-xs">
                  <span class="font-orbitron font-bold text-purple-300">Structure / Metatags para MC</span>
                  <button class="copy-btn text-slate-400 hover:text-purple-300 font-mono" data-copy="rapSunoStruct">📋 Copiar</button>
                </div>
                <textarea id="rapSunoStruct" rows="5" class="w-full input-neon p-2.5 rounded-xl text-xs font-mono text-slate-200" readonly></textarea>
              </div>

              <div class="p-2.5 rounded-xl bg-black/50 border border-rose-950 text-[11px] font-mono text-rose-300">
                <div class="flex items-center justify-between mb-1">
                  <span class="font-bold text-rose-400">Negative Prompt (Evitar voces de IA):</span>
                  <button class="copy-btn text-slate-400 hover:text-rose-300" data-copy="rapSunoNeg">📋 Copiar</button>
                </div>
                <p id="rapSunoNeg">vocals, singing, mumble rap, autotune, male vocals, female vocals, speech, pop chorus, edm drop</p>
              </div>
            </div>

            <!-- UDIO BEAT -->
            <div id="boxBeatUdio" class="tab-beat-content hidden space-y-3">
              <div class="flex items-center justify-between text-xs">
                <span class="font-orbitron font-bold text-cyan-300">Prompt Modular Udio (Beat Focus)</span>
                <button class="copy-btn text-slate-400 hover:text-cyan-300 font-mono" data-copy="rapUdioPrompt">📋 Copiar</button>
              </div>
              <textarea id="rapUdioPrompt" rows="6" class="w-full input-neon p-2.5 rounded-xl text-xs font-mono text-cyan-200" readonly></textarea>
            </div>

            <!-- PORTADA SINGLE (MIDJOURNEY) -->
            <div id="boxBeatCover" class="tab-beat-content hidden space-y-3">
              <div class="flex items-center justify-between text-xs">
                <span class="font-orbitron font-bold text-pink-300">Prompt de Portada de Single (Midjourney/Flux)</span>
                <button class="copy-btn text-slate-400 hover:text-pink-300 font-mono" data-copy="rapCoverPrompt">📋 Copiar</button>
              </div>
              <textarea id="rapCoverPrompt" rows="6" class="w-full input-neon p-2.5 rounded-xl text-xs font-mono text-pink-200" readonly></textarea>
              <p class="text-[11px] text-slate-400">Estética urbana de vinilo, fotografía 35mm cinematográfica con grano analógico.</p>
            </div>

          </div>

        </div>

      </div>

    </section>

    <!-- =================================================================== -->
    <!-- MODO 2: FREJA LINDHOLM & EL GRAN ARCANO (MODALIDAD FANTASÍA)         -->
    <!-- =================================================================== -->
    <section id="workspaceFreja" class="hidden space-y-6">

      <!-- HEADER HERO FREJA -->
      <header class="neon-panel p-5 sm:p-7 flex flex-col md:flex-row items-center justify-between gap-6 border border-pink-500/30">
        <div class="flex items-center gap-5">
          <div class="relative w-20 h-20 sm:w-24 sm:h-24 rounded-2xl overflow-hidden border-2 border-pink-500 shadow-lg shadow-pink-500/40 shrink-0">
            <img src="__IMG_FREJA__" alt="Freja Lindholm" class="w-full h-full object-cover">
          </div>
          <div class="space-y-1.5">
            <div class="flex flex-wrap items-center gap-2">
              <span class="badge-pink px-2.5 py-0.5 rounded-full text-[10px] font-orbitron font-bold uppercase tracking-wider">
                ✦ ESTUDIO DE ÁLBUM CANON
              </span>
              <span class="badge-cyan px-2.5 py-0.5 rounded-full text-[10px] font-mono">
                7 A 12 CAPÍTULOS • 30 MIN AMBIENT
              </span>
              <span class="badge-amber px-2.5 py-0.5 rounded-full text-[10px] font-mono">
                EL GRAN ARCANO VAULT
              </span>
            </div>
            <h1 class="text-2xl sm:text-4xl font-cinzel font-black tracking-wider text-neon-gradient">
              EL CALDERO DE FREJA
            </h1>
            <p class="text-xs sm:text-sm text-slate-300 font-light max-w-xl">
              Pipeline de fantasía oscura para componer himnos sinfónicos y sesiones de 30 minutos de meditación/lore.
            </p>
          </div>
        </div>

        <div class="flex flex-wrap items-center gap-2.5 w-full md:w-auto justify-end">
          <select id="headerPresetSelect" class="input-neon px-3.5 py-2.5 rounded-xl text-xs font-orbitron text-amber-300 cursor-pointer">
            <option value="">📜 Cargar Capítulo del Álbum...</option>
            <option value="dragon">Puerta I: El Dragón Astral (Danse Macabre)</option>
            <option value="biblioteca">Puerta II: La Biblioteca en Llamas (Réquiem)</option>
            <option value="portal">Puerta III: El Sigilo Prohibido (Stravinsky)</option>
            <option value="astrologo">Puerta IV: La Torre del Astrólogo (Satie)</option>
            <option value="valquiria">Puerta V: Lamento de la Valquiria (Wagner)</option>
          </select>
          <button id="btnDroneAudio" class="px-3.5 py-2.5 rounded-xl bg-purple-950/50 border border-purple-500/50 hover:border-cyan-400 text-cyan-300 text-xs font-mono flex items-center gap-2 transition-all shadow-md">
            <span id="droneIcon">✨</span> <span id="droneLabel">Chillwave Pad (432Hz)</span>
          </button>
        </div>
      </header>

      <!-- STEPPER FREJA -->
      <nav class="neon-panel p-3 border border-purple-500/25">
        <div class="grid grid-cols-2 sm:grid-cols-5 gap-2 text-center text-xs font-orbitron font-semibold">
          <button class="step-pill active p-2.5 rounded-xl border border-pink-500/40 text-slate-300 flex items-center justify-center gap-2" data-step="1">
            <span class="w-5 h-5 rounded-full bg-pink-500/20 text-pink-300 flex items-center justify-center text-[10px] font-mono">1</span>
            <span class="truncate">Armonía & Tempo</span>
          </button>
          <button class="step-pill p-2.5 rounded-xl border border-slate-800 text-slate-400 flex items-center justify-center gap-2" data-step="2">
            <span class="w-5 h-5 rounded-full bg-slate-800 text-slate-400 flex items-center justify-center text-[10px] font-mono">2</span>
            <span class="truncate">Letra Sacra & Voz</span>
          </button>
          <button class="step-pill p-2.5 rounded-xl border border-slate-800 text-slate-400 flex items-center justify-center gap-2" data-step="3">
            <span class="w-5 h-5 rounded-full bg-slate-800 text-slate-400 flex items-center justify-center text-[10px] font-mono">3</span>
            <span class="truncate">Fauna & Fusión</span>
          </button>
          <button class="step-pill p-2.5 rounded-xl border border-slate-800 text-slate-400 flex items-center justify-center gap-2" data-step="4">
            <span class="w-5 h-5 rounded-full bg-slate-800 text-slate-400 flex items-center justify-center text-[10px] font-mono">4</span>
            <span class="truncate">Espacio & Vacío</span>
          </button>
          <button class="step-pill p-2.5 rounded-xl border border-slate-800 text-slate-400 flex items-center justify-center gap-2" data-step="5">
            <span class="w-5 h-5 rounded-full bg-slate-800 text-slate-400 flex items-center justify-center text-[10px] font-mono">5</span>
            <span class="truncate">⚡ Crisol Final</span>
          </button>
        </div>
      </nav>

      <!-- ETAPAS FREJA (1 A 5) -->
      <div id="frejaStagesContainer" class="space-y-6">

        <!-- ETAPA 1 -->
        <div id="stage1" class="stage-card neon-panel p-6 sm:p-8 space-y-6 border border-pink-500/30">
          <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 pb-4 border-b border-pink-500/20">
            <div>
              <span class="badge-pink px-2 py-0.5 rounded text-[10px] font-orbitron">ETAPA 1 DE 5</span>
              <h2 class="text-xl sm:text-2xl font-cinzel font-bold text-pink-300">1. Matriz Clásica, Tempo & Modo Modal</h2>
            </div>
            <button class="btn-skip px-3 py-1.5 rounded-lg border border-slate-700 hover:border-cyan-400 text-slate-400 hover:text-cyan-300 text-xs font-mono" data-jump="5">
              ⏩ Saltar al Crisol
            </button>
          </div>
          <div class="grid grid-cols-1 md:grid-cols-12 gap-6 items-center">
            <div class="md:col-span-4 rounded-2xl overflow-hidden border border-pink-500/40 shadow-xl relative group h-56">
              <img src="__IMG_READING__" alt="Biblioteca" class="w-full h-full object-cover">
              <div class="absolute inset-0 bg-gradient-to-t from-black/90 via-black/30 to-transparent"></div>
              <div class="absolute bottom-3 left-3 text-xs text-slate-200">
                <p class="font-cinzel font-bold text-pink-300">El Códice del Mago</p>
              </div>
            </div>
            <div class="md:col-span-8 space-y-3">
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
                <div>
                  <label class="text-xs font-cinzel font-bold text-cyan-300">Modo Armónico</label>
                  <select id="selModo" class="w-full input-neon p-2.5 rounded-xl text-xs font-mono text-cyan-200">
                    <option value="D Dorian (Místico y Noble)">Re Dórico (Místico, medieval noble)</option>
                    <option value="E Phrygian (Tensión de Batalla)">Mi Frigio (Tensión esotérica, batalla)</option>
                    <option value="A Aeolian (Melancolía y Lamento)">La Eolio (Lamento puro, invierno)</option>
                    <option value="C Harmonic Minor (Gótico Dramático)">Do Menor Armónica (Catedral gótica)</option>
                  </select>
                </div>
                <div>
                  <label class="text-xs font-cinzel font-bold text-pink-300 flex justify-between">
                    <span>Tempo (BPM)</span>
                    <span id="bpmDisplay" class="text-xs font-mono text-pink-400">74 BPM</span>
                  </label>
                  <input type="range" id="rngBPM" min="55" max="135" value="74" class="w-full cursor-pointer mt-2">
                </div>
              </div>
              <div>
                <label class="text-xs font-cinzel font-bold text-pink-200">Obra Clásica de Inspiración</label>
                <input type="text" id="ingClasica" class="w-full input-neon p-2.5 rounded-xl text-sm" value="Danse Macabre (Camille Saint-Saëns) + Canto Gregoriano Tintinnabuli">
              </div>
              <div>
                <label class="text-xs font-cinzel font-bold text-amber-200">Lore y Pasaje del Mago</label>
                <input type="text" id="ingHistoria" class="w-full input-neon p-2.5 rounded-xl text-sm" value="El sacrificio de un recuerdo mortal a cambio de abrir las fauces del tiempo astral">
              </div>
            </div>
          </div>
          <div class="pt-4 border-t border-pink-500/20 flex justify-end">
            <button class="btn-next px-6 py-2.5 rounded-xl bg-gradient-to-r from-pink-500 to-purple-600 text-white font-orbitron font-bold text-xs tracking-wider" data-next="2">
              Siguiente: Letra Sacra ➔
            </button>
          </div>
        </div>

        <!-- ETAPA 2 -->
        <div id="stage2" class="stage-card hidden neon-panel p-6 sm:p-8 space-y-6 border border-cyan-500/30">
          <div class="flex items-center justify-between pb-4 border-b border-cyan-500/20">
            <h2 class="text-xl font-cinzel font-bold text-cyan-300">2. Sigilos, Canto & Voz de Freja</h2>
            <button class="btn-skip px-3 py-1.5 rounded-lg border border-slate-700 text-slate-400 text-xs font-mono" data-jump="5">⏩ Saltar</button>
          </div>
          <div class="grid grid-cols-1 md:grid-cols-12 gap-6 items-center">
            <div class="md:col-span-4 rounded-2xl overflow-hidden border border-cyan-500/40 h-56">
              <img src="__IMG_SIGIL__" alt="Sigilo" class="w-full h-full object-cover">
            </div>
            <div class="md:col-span-8 space-y-3">
              <div>
                <label class="text-xs font-cinzel font-bold text-cyan-200">Conceptos Alquímicos</label>
                <input type="text" id="ingConceptos" class="w-full input-neon p-2.5 rounded-xl text-sm" value="Sigilos de plata fundida, entropía rúnica, astrolabio infinito">
              </div>
              <div>
                <label class="text-xs font-cinzel font-bold text-purple-200">Versos Sacros (Latín / Nórdico)</label>
                <textarea id="ingFrases" rows="3" class="w-full input-neon p-2.5 rounded-xl text-xs font-mono text-cyan-200">«Quod scripsi cinis est, sed astra manent»
(Traducción: Lo que he escrito es ceniza, pero las estrellas permanecen)</textarea>
              </div>
              <div class="flex gap-4 text-xs font-mono">
                <label><input type="checkbox" id="chkInstrumental" class="rounded bg-black text-cyan-400"> Pista Instrumental</label>
                <label><input type="checkbox" id="chkLirico" class="rounded bg-black text-pink-400" checked> Voz Lírica de Freja</label>
              </div>
            </div>
          </div>
          <div class="pt-4 border-t border-cyan-500/20 flex justify-between">
            <button class="btn-prev px-4 py-2 rounded-xl border border-slate-700 text-slate-400 text-xs font-mono" data-prev="1">⬅ Anterior</button>
            <button class="btn-next px-6 py-2.5 rounded-xl bg-gradient-to-r from-cyan-500 to-purple-600 text-slate-950 font-orbitron font-bold text-xs" data-next="3">Siguiente ➔</button>
          </div>
        </div>

        <!-- ETAPA 3 -->
        <div id="stage3" class="stage-card hidden neon-panel p-6 sm:p-8 space-y-6 border border-purple-500/30">
          <div class="flex items-center justify-between pb-4 border-b border-purple-500/20">
            <h2 class="text-xl font-cinzel font-bold text-purple-300">3. Fauna, Flora & Fusión Chillwave</h2>
            <button class="btn-skip px-3 py-1.5 rounded-lg border border-slate-700 text-slate-400 text-xs font-mono" data-jump="5">⏩ Saltar</button>
          </div>
          <div class="grid grid-cols-1 md:grid-cols-12 gap-6 items-center">
            <div class="md:col-span-4 rounded-2xl overflow-hidden border border-purple-500/40 h-56">
              <img src="__IMG_DRAGON__" alt="Dragon" class="w-full h-full object-cover">
            </div>
            <div class="md:col-span-8 space-y-3">
              <div class="p-3 rounded-xl bg-purple-950/30 border border-purple-500/30 space-y-1">
                <div class="flex justify-between text-xs font-orbitron text-pink-300">
                  <span>Balance Gótico vs. Chillwave</span>
                  <span id="fusionLabel" class="text-cyan-300 font-mono">50% Híbrido</span>
                </div>
                <input type="range" id="rngFusion" min="0" max="100" value="50" class="w-full cursor-pointer">
              </div>
              <div>
                <label class="text-xs font-cinzel font-bold text-emerald-200">Bestiario</label>
                <input type="text" id="ingBestiario" class="w-full input-neon p-2.5 rounded-xl text-sm" value="Cuervo albino de tres ojos, raíces de tejo carbonizado">
              </div>
              <div>
                <label class="text-xs font-cinzel font-bold text-cyan-200">Clima Sensorial</label>
                <input type="text" id="ingClima" class="w-full input-neon p-2.5 rounded-xl text-sm" value="Nevada glacial cayendo sobre piedra volcánica aún incandescente">
              </div>
            </div>
          </div>
          <div class="pt-4 border-t border-purple-500/20 flex justify-between">
            <button class="btn-prev px-4 py-2 rounded-xl border border-slate-700 text-slate-400 text-xs font-mono" data-prev="2">⬅ Anterior</button>
            <button class="btn-next px-6 py-2.5 rounded-xl bg-gradient-to-r from-purple-600 to-pink-500 text-white font-orbitron font-bold text-xs" data-next="4">Siguiente ➔</button>
          </div>
        </div>

        <!-- ETAPA 4 -->
        <div id="stage4" class="stage-card hidden neon-panel p-6 sm:p-8 space-y-6 border border-amber-500/30">
          <div class="flex items-center justify-between pb-4 border-b border-amber-500/20">
            <h2 class="text-xl font-cinzel font-bold text-amber-300">4. Espacio Acústico & Modo 30 Minutos</h2>
            <button class="btn-skip px-3 py-1.5 rounded-lg border border-slate-700 text-slate-400 text-xs font-mono" data-jump="5">⏩ Saltar</button>
          </div>
          <div class="grid grid-cols-1 md:grid-cols-12 gap-6 items-center">
            <div class="md:col-span-4 rounded-2xl overflow-hidden border border-amber-500/40 h-56">
              <img src="__IMG_TOWER__" alt="Tower" class="w-full h-full object-cover">
            </div>
            <div class="md:col-span-8 space-y-3">
              <div class="p-3 rounded-xl bg-amber-950/30 border border-amber-500/30 flex justify-between items-center text-xs">
                <span>Modo «30 Minutos de Vacío / Extended Focus»</span>
                <input type="checkbox" id="chkExtended30m" class="w-5 h-5 rounded bg-black text-amber-400" checked>
              </div>
              <div>
                <label class="text-xs font-cinzel font-bold text-pink-200">Textura de Material</label>
                <input type="text" id="ingMaterial" class="w-full input-neon p-2.5 rounded-xl text-sm" value="Hierro frío de campana gótica, astillas de obsidiana y cera ardiente">
              </div>
              <div>
                <label class="text-xs font-cinzel font-bold text-purple-200">Espacio de Reverberación</label>
                <input type="text" id="ingEspacio" class="w-full input-neon p-2.5 rounded-xl text-sm" value="Cripta inundada de piedra húmeda con reverberación de 7 segundos">
              </div>
              <div>
                <label class="text-xs font-cinzel font-bold text-rose-300">Punto de Quiebre (Drop)</label>
                <input type="text" id="ingQuiebre" class="w-full input-neon p-2.5 rounded-xl text-sm" value="Corte súbito de toda la orquesta hacia un silencio absoluto con eco de campana disonante">
              </div>
            </div>
          </div>
          <div class="pt-4 border-t border-amber-500/20 flex justify-between">
            <button class="btn-prev px-4 py-2 rounded-xl border border-slate-700 text-slate-400 text-xs font-mono" data-prev="3">⬅ Anterior</button>
            <button class="btn-next px-6 py-2.5 rounded-xl bg-gradient-to-r from-amber-500 via-pink-500 to-cyan-400 text-slate-950 font-orbitron font-bold text-xs" data-next="5">Transmutar al Crisol ➔</button>
          </div>
        </div>

        <!-- ETAPA 5: CRISOL FINAL FREJA -->
        <div id="stage5" class="stage-card hidden space-y-6">
          <div class="neon-panel p-6 border border-pink-500/40 flex flex-col md:flex-row items-center justify-between gap-6">
            <div class="flex items-center gap-4">
              <div class="w-16 h-16 rounded-xl overflow-hidden border-2 border-cyan-400 shrink-0">
                <img id="summaryArtwork" src="__IMG_DRAGON__" class="w-full h-full object-cover">
              </div>
              <div>
                <span class="badge-pink px-2 py-0.5 rounded text-[10px] font-orbitron uppercase">PÓCIMA COMPLETA</span>
                <h3 id="summaryTitle" class="text-base font-cinzel font-bold text-slate-100">Puerta I: El Dragón Astral</h3>
                <p class="text-xs text-slate-400">74 BPM • Re Dórico • Modo 30 Minutos Activo</p>
              </div>
            </div>
            <button id="btnRegenerarFreja" class="px-5 py-2.5 rounded-xl bg-gradient-to-r from-pink-500 to-cyan-500 text-slate-950 font-orbitron font-bold text-xs">
              🔄 Recalcular Prompts
            </button>
          </div>

          <div class="neon-panel p-6 border border-cyan-500/30 space-y-4">
            <div class="space-y-1.5">
              <div class="flex justify-between text-xs font-orbitron text-pink-300">
                <span>Prompt Suno v3.5/v4 (Style)</span>
                <button class="copy-btn text-slate-400 hover:text-pink-300 font-mono" data-copy="sunoStyle">📋 Copiar</button>
              </div>
              <textarea id="sunoStyle" rows="3" class="w-full input-neon p-2.5 rounded-lg text-xs font-mono text-cyan-300" readonly></textarea>
            </div>
            <div class="space-y-1.5">
              <div class="flex justify-between text-xs font-orbitron text-purple-300">
                <span>Estructura & Metatags</span>
                <button class="copy-btn text-slate-400 hover:text-purple-300 font-mono" data-copy="sunoLyrics">📋 Copiar</button>
              </div>
              <textarea id="sunoLyrics" rows="6" class="w-full input-neon p-2.5 rounded-lg text-xs font-mono text-slate-200" readonly></textarea>
            </div>
          </div>
        </div>

      </div>

    </section>

    <!-- FOOTER -->
    <footer class="pt-6 border-t border-purple-500/20 text-center text-xs text-slate-400 font-cinzel space-y-1">
      <p>«La máquina provee el beat y la textura; tu voz y tu mensaje le dan el alma.» — Antigravity Sound Forge</p>
      <p class="text-slate-500 font-mono text-[11px]">Plataforma Universal de Creación Musical Asistida por IA</p>
    </footer>

  </div>

  <script>
    // GESTIÓN DE PERFILES (SWITCHER)
    const btnSwitchRap = document.getElementById('btnSwitchRap');
    const btnSwitchFreja = document.getElementById('btnSwitchFreja');
    const workspaceRap = document.getElementById('workspaceRap');
    const workspaceFreja = document.getElementById('workspaceFreja');

    btnSwitchRap.addEventListener('click', () => {
      btnSwitchRap.classList.add('active', 'border-amber-400', 'text-amber-200');
      btnSwitchRap.classList.remove('border-slate-700', 'text-slate-400');
      btnSwitchFreja.classList.remove('active', 'border-pink-500', 'text-pink-200');
      btnSwitchFreja.classList.add('border-slate-700', 'text-slate-400');
      workspaceRap.classList.remove('hidden');
      workspaceFreja.classList.add('hidden');
    });

    btnSwitchFreja.addEventListener('click', () => {
      btnSwitchFreja.classList.add('active', 'border-pink-500', 'text-pink-200');
      btnSwitchFreja.classList.remove('border-slate-700', 'text-slate-400');
      btnSwitchRap.classList.remove('active', 'border-amber-400', 'text-amber-200');
      btnSwitchRap.classList.add('border-slate-700', 'text-slate-400');
      workspaceFreja.classList.remove('hidden');
      workspaceRap.classList.add('hidden');
    });

    // ====================================================================
    // LÓGICA DEL MODO RAP PERSONAL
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

    document.getElementById('rapBpm').addEventListener('input', (e) => {
      document.getElementById('rapBpmLabel').innerText = `${e.target.value} BPM`;
      generarPromptsRap();
    });

    document.getElementById('presetRapSelect').addEventListener('change', (e) => {
      const key = e.target.value;
      if (presetsRap[key]) {
        const p = presetsRap[key];
        document.getElementById('rapSample').value = p.sample;
        document.getElementById('rapSubgenero').value = p.subgenero;
        document.getElementById('rapBpm').value = p.bpm;
        document.getElementById('rapBpmLabel').innerText = `${p.bpm} BPM`;
        document.getElementById('rapTextura').value = p.textura;
        document.getElementById('rapMood').value = p.mood;
        generarPromptsRap();
      }
    });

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
la piedra que sostiene no es la piedra que se cae.

[Verso 2: 16 Barras - Espacio libre para tu voz]`;
      document.getElementById('barrasCount').innerText = "16 Barras + Hook";
    });

    // GENERAR PROMPTS DEL MODO RAP
    function generarPromptsRap() {
      const sample = document.getElementById('rapSample').value;
      const subgenero = document.getElementById('rapSubgenero').value;
      const bpm = document.getElementById('rapBpm').value;
      const textura = document.getElementById('rapTextura').value;
      const mood = document.getElementById('rapMood').value;

      // 1. Suno Style
      const sunoStyle = `Pure instrumental hip hop beat, ${subgenero}, sampled from ${sample}, ${bpm} BPM, raw unquantized drum swing, heavy bassline, open acoustic mix in 1kHz-4kHz for live MC lead vocals, ${textura}, mood of ${mood}, atmospheric vinyl chop, zero vocal elements.`;
      document.getElementById('rapSunoStyle').value = sunoStyle;

      // 2. Suno Structure
      const sunoStruct = `[Instrumental Intro: Vinyl scratch, isolated ${sample.split(' ')[0]} loop]
[Beat Drop: Heavy kick and snare, bassline enters, open mic space for MC]
[Verse 1: Steady pocket groove, minimalist instrumentation, no singing, no hooks]
[Hook: Vocal chops in background, elevated bass resonance]
[Verse 2: Stripped beat, punchy drums, open frequency spectrum]
[Outro: Fading loop with needle crackle]
[End]`;
      document.getElementById('rapSunoStruct').value = sunoStruct;

      // 3. Udio
      const udioPrompt = `instrumental hip hop beat, ${subgenero}, inspired by ${sample}, ${bpm} bpm, boom bap drums, vinyl warmth, ${textura}, room for MC rapping, no vocals, golden era aesthetic, raw mix.`;
      document.getElementById('rapUdioPrompt').value = udioPrompt;

      // 4. Portada Midjourney
      const coverPrompt = `Vintage 35mm film photograph, urban hip hop vinyl album cover, dark alleyway at midnight, analog grain, rain reflections on asphalt, SP-404 sampler and cassette tape, warm amber streetlights, cinematic color grade, Kodak Portra 400 style --ar 1:1 --style raw`;
      document.getElementById('rapCoverPrompt').value = coverPrompt;
    }

    document.getElementById('btnGenerarBeatPrompts').addEventListener('click', generarPromptsRap);

    // TABS DE BEATS
    document.querySelectorAll('.tab-beat').forEach(btn => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('.tab-beat').forEach(b => {
          b.classList.remove('active', 'bg-amber-500/20', 'text-amber-300', 'border-amber-500/40');
          b.classList.add('text-slate-400');
        });
        btn.classList.add('active', 'bg-amber-500/20', 'text-amber-300', 'border-amber-500/40');
        btn.classList.remove('text-slate-400');

        document.querySelectorAll('.tab-beat-content').forEach(c => c.classList.add('hidden'));
        document.getElementById(btn.dataset.target).classList.remove('hidden');
      });
    });

    // CABINA VOCAL (MEDIA RECORDER)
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
        }, 1000);

        btnGrabarVoz.classList.add('hidden');
        btnDetenerVoz.classList.remove('hidden');
        document.getElementById('recordIcon').classList.add('recording-active');
      } catch (err) {
        alert("⚠️ No se pudo acceder al micrófono. Por favor permite el acceso al micro en tu navegador.");
      }
    });

    btnDetenerVoz.addEventListener('click', () => {
      if (mediaRecorder && mediaRecorder.state !== 'inactive') {
        mediaRecorder.stop();
        clearInterval(recordInterval);
        btnDetenerVoz.classList.add('hidden');
        btnGrabarVoz.classList.remove('hidden');
        document.getElementById('recordIcon').classList.remove('recording-active');
      }
    });

    // METRÓNOMO SONORO WEB AUDIO
    let metroAudioCtx = null;
    let metroInterval = null;
    let isMetroPlaying = false;

    document.getElementById('btnMetronomo').addEventListener('click', () => {
      const bpm = parseInt(document.getElementById('rapBpm').value);
      if (!isMetroPlaying) {
        metroAudioCtx = new (window.AudioContext || window.webkitAudioContext)();
        const intervalMs = (60 / bpm) * 1000;
        let beatCount = 0;

        metroInterval = setInterval(() => {
          const osc = metroAudioCtx.createOscillator();
          const gain = metroAudioCtx.createGain();
          const isDownbeat = (beatCount % 4 === 0);
          osc.frequency.setValueAtTime(isDownbeat ? 1000 : 750, metroAudioCtx.currentTime);
          gain.gain.setValueAtTime(0.08, metroAudioCtx.currentTime);
          gain.gain.exponentialRampToValueAtTime(0.001, metroAudioCtx.currentTime + 0.05);

          osc.connect(gain);
          gain.connect(metroAudioCtx.destination);
          osc.start();
          osc.stop(metroAudioCtx.currentTime + 0.05);
          beatCount++;
        }, intervalMs);

        isMetroPlaying = true;
        document.getElementById('metroIcon').innerText = '⏸️';
        document.getElementById('metroLabel').innerText = `Pausar (${bpm} BPM)`;
        document.getElementById('btnMetronomo').classList.add('border-cyan-400', 'text-cyan-300');
      } else {
        clearInterval(metroInterval);
        isMetroPlaying = false;
        document.getElementById('metroIcon').innerText = '⏱️';
        document.getElementById('metroLabel').innerText = `Metrónomo (${bpm} BPM)`;
        document.getElementById('btnMetronomo').classList.remove('border-cyan-400', 'text-cyan-300');
      }
    });

    // ====================================================================
    // LÓGICA DEL MODO FREJA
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
        pill.classList.remove('active');
        if (pStep === stepNum) pill.classList.add('active');
      });
      window.scrollTo({ top: 120, behavior: 'smooth' });
    }

    document.querySelectorAll('.btn-next').forEach(b => b.addEventListener('click', () => goToStage(parseInt(b.dataset.next))));
    document.querySelectorAll('.btn-prev').forEach(b => b.addEventListener('click', () => goToStage(parseInt(b.dataset.prev))));
    document.querySelectorAll('.btn-skip').forEach(b => b.addEventListener('click', () => goToStage(parseInt(b.dataset.jump))));
    document.querySelectorAll('.step-pill').forEach(p => p.addEventListener('click', () => goToStage(parseInt(p.dataset.step))));

    // COPIAR PORTAPAPELES UNIVERSAL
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

    // INICIALIZACIÓN
    generarPromptsRap();
  </script>
</body>
</html>
"""

html_code = html_code.replace("__IMG_FREJA__", images['freja_avatar'])
html_code = html_code.replace("__IMG_DRAGON__", images['arcano_dragon'])
html_code = html_code.replace("__IMG_READING__", images['arcano_reading'])
html_code = html_code.replace("__IMG_SIGIL__", images['arcano_sigil'])
html_code = html_code.replace("__IMG_TOWER__", images['arcano_tower_window'])

with open('/Users/danielsantander/Documents/caldero_freja/index.html', 'w', encoding='utf-8') as f:
    f.write(html_code)

with open('/Users/danielsantander/.gemini/antigravity/brain/eecbb917-aa35-4739-8c47-8c896496d32e/caldero_freja.html', 'w', encoding='utf-8') as f:
    f.write(html_code)

with open('/Users/danielsantander/Documents/INCEL/caldero_freja/index.html', 'w', encoding='utf-8') as f:
    f.write(html_code)

print("SUCCESS: Built Universal Music Studio in all 3 locations!")
