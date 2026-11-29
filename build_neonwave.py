import json

# Leer imágenes en base64
with open('/Users/danielsantander/Documents/caldero_freja/images_data.js', 'r', encoding='utf-8') as f:
    content = f.read()
    json_str = content.replace('const ARCANO_IMAGES = ', '').rstrip(';').strip()
    images = json.loads(json_str)

html_content = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>El Caldero de Freja • Neonwave & Chillwave Arcane Studio</title>
  <script src="https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;900&family=Orbitron:wght@500;700;900&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
  <style>
    :root {{
      --neon-cyan: #00f5d4;
      --neon-pink: #ff2a85;
      --neon-purple: #9d4edd;
      --neon-amber: #ffb703;
      --bg-synth: #080412;
      --card-glass: rgba(18, 10, 36, 0.78);
    }}

    * {{ box-sizing: border-box; margin: 0; padding: 0; }}

    body {{
      background-color: var(--bg-synth);
      font-family: 'Plus Jakarta Sans', sans-serif;
      color: #f1f5f9;
      min-height: 100vh;
      overflow-x: hidden;
      background-image: 
        radial-gradient(circle at 15% 10%, rgba(255, 42, 133, 0.22) 0%, transparent 45%),
        radial-gradient(circle at 85% 15%, rgba(0, 245, 212, 0.18) 0%, transparent 45%),
        radial-gradient(circle at 50% 60%, rgba(157, 78, 221, 0.18) 0%, transparent 50%),
        linear-gradient(to bottom, #080412 0%, #0d0620 50%, #04020a 100%);
      background-attachment: fixed;
    }}

    .font-cinzel {{ font-family: 'Cinzel', serif; }}
    .font-orbitron {{ font-family: 'Orbitron', sans-serif; }}
    .font-mono {{ font-family: 'JetBrains Mono', monospace; }}

    /* Neonwave Grid Horizon in background */
    .synth-grid {{
      position: fixed;
      bottom: 0;
      left: 0;
      width: 100vw;
      height: 38vh;
      background-image: 
        linear-gradient(rgba(255, 42, 133, 0.18) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0, 245, 212, 0.18) 1px, transparent 1px);
      background-size: 44px 44px;
      transform: perspective(300px) rotateX(60deg);
      transform-origin: bottom center;
      pointer-events: none;
      z-index: -1;
      opacity: 0.75;
      mask-image: linear-gradient(to top, rgba(0,0,0,1) 0%, transparent 100%);
      -webkit-mask-image: linear-gradient(to top, rgba(0,0,0,1) 0%, transparent 100%);
    }}

    /* Glass Panels with Neon Edge */
    .neon-panel {{
      background: var(--card-glass);
      backdrop-filter: blur(20px);
      -webkit-backdrop-filter: blur(20px);
      border: 1px solid rgba(255, 255, 255, 0.09);
      border-radius: 20px;
      box-shadow: 0 15px 35px -5px rgba(0, 0, 0, 0.7), 0 0 1px 1px rgba(255, 42, 133, 0.15);
      transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
    }}

    .neon-panel:hover {{
      border-color: rgba(0, 245, 212, 0.4);
      box-shadow: 0 20px 45px -5px rgba(0, 0, 0, 0.8), 0 0 22px rgba(0, 245, 212, 0.18);
    }}

    /* Neon Text Gradients */
    .text-neon-sunset {{
      background: linear-gradient(135deg, #ff2a85 0%, #ff70a6 30%, #ffb703 70%, #00f5d4 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }}

    .neon-glow-pink {{
      text-shadow: 0 0 15px rgba(255, 42, 133, 0.6), 0 0 35px rgba(255, 42, 133, 0.3);
    }}

    /* Inputs */
    .input-neon {{
      background: rgba(8, 4, 20, 0.88);
      border: 1px solid rgba(157, 78, 221, 0.3);
      color: #f8fafc;
      transition: all 0.25s ease;
    }}
    .input-neon:focus {{
      outline: none;
      background: rgba(14, 8, 32, 0.96);
      border-color: var(--neon-cyan);
      box-shadow: 0 0 15px rgba(0, 245, 212, 0.35);
    }}

    /* Badges */
    .badge-pink {{
      background: rgba(255, 42, 133, 0.16);
      border: 1px solid rgba(255, 42, 133, 0.45);
      color: #ff70a6;
    }}
    .badge-cyan {{
      background: rgba(0, 245, 212, 0.16);
      border: 1px solid rgba(0, 245, 212, 0.45);
      color: #00f5d4;
    }}
    .badge-purple {{
      background: rgba(157, 78, 221, 0.16);
      border: 1px solid rgba(157, 78, 221, 0.45);
      color: #c77dff;
    }}

    /* Avatar & Thumbnails with Neon Cyber Borders */
    .neon-avatar {{
      position: relative;
      border-radius: 18px;
      overflow: hidden;
      border: 2px solid #ff2a85;
      box-shadow: 0 0 25px rgba(255, 42, 133, 0.45), 0 0 12px rgba(0, 245, 212, 0.35);
    }}

    .preset-card {{
      transition: all 0.35s ease;
      cursor: pointer;
    }}
    .preset-card:hover {{
      transform: translateY(-4px) scale(1.02);
      border-color: var(--neon-cyan);
      box-shadow: 0 0 22px rgba(0, 245, 212, 0.4);
    }}
    .preset-card.active {{
      border-color: var(--neon-pink);
      box-shadow: 0 0 25px rgba(255, 42, 133, 0.5), inset 0 0 12px rgba(255, 42, 133, 0.25);
    }}

    /* Custom Chillwave Scrollbar */
    ::-webkit-scrollbar {{ width: 7px; height: 7px; }}
    ::-webkit-scrollbar-track {{ background: #080412; }}
    ::-webkit-scrollbar-thumb {{
      background: linear-gradient(to bottom, #ff2a85, #9d4edd);
      border-radius: 4px;
    }}
  </style>
</head>
<body class="p-3 sm:p-6 lg:p-8">

  <!-- CHILLWAVE GRID HORIZON -->
  <div class="synth-grid"></div>

  <div class="max-w-7xl mx-auto space-y-6 relative z-10">

    <!-- HEADER / HERO BRANDING -->
    <header class="neon-panel p-5 sm:p-7 flex flex-col md:flex-row items-center justify-between gap-6 relative overflow-hidden border border-pink-500/30">
      
      <div class="flex items-center gap-5">
        <div class="neon-avatar w-20 h-20 sm:w-24 sm:h-24 shrink-0">
          <img id="imgFrejaAvatar" src="{images['freja_avatar']}" alt="Freja Lindholm" class="w-full h-full object-cover">
        </div>
        <div class="space-y-1.5">
          <div class="flex flex-wrap items-center gap-2">
            <span class="badge-pink px-2.5 py-0.5 rounded-full text-[10px] font-orbitron font-bold uppercase tracking-wider">
              ✦ NEON VALKYRIE • FREJA
            </span>
            <span class="badge-cyan px-2.5 py-0.5 rounded-full text-[10px] font-mono">
              CHILLWAVE & DARK FANTASY
            </span>
            <span class="badge-purple px-2.5 py-0.5 rounded-full text-[10px] font-mono">
              EL GRAN ARCANO CANON
            </span>
          </div>
          <h1 class="text-2xl sm:text-4xl font-cinzel font-black tracking-wider text-neon-sunset neon-glow-pink">
            EL CALDERO DE FREJA
          </h1>
          <p class="text-xs sm:text-sm text-slate-300 font-light">
            Alquimia Musical Asistida por IA • Fusión de <span class="text-cyan-300 font-semibold">Música Clásica, Mitología Nórdica & Chillwave Noir</span>.
          </p>
        </div>
      </div>

      <!-- BOTONES DE ACCIÓN RÁPIDA & AUDIO SINTETIZADO -->
      <div class="flex flex-wrap items-center gap-3 w-full md:w-auto justify-end">
        <button id="btnRandom" class="px-4 py-2.5 rounded-xl bg-gradient-to-r from-pink-600/35 via-purple-600/35 to-cyan-600/35 border border-pink-500/50 hover:border-cyan-400 text-pink-200 hover:text-cyan-200 text-xs font-orbitron font-bold tracking-wider flex items-center gap-2 transition-all hover:scale-105 shadow-lg shadow-pink-950/40">
          <span>🎲 Revolver Caldero Mítico</span>
        </button>
        <button id="btnDroneAudio" class="px-4 py-2.5 rounded-xl bg-purple-950/50 border border-purple-500/50 hover:border-cyan-400 text-cyan-300 text-xs font-mono flex items-center gap-2 transition-all hover:scale-105 shadow-md">
          <span id="droneIcon">✨</span> <span id="droneLabel">Chillwave Pad 432Hz</span>
        </button>
      </div>

    </header>

    <!-- GALERÍA VISUAL INTERACTIVA DEL GRAN ARCANO (IMÁGENES EN BASE64 EMBEBIDAS) -->
    <section class="neon-panel p-5 space-y-3 border border-cyan-500/25">
      <div class="flex items-center justify-between">
        <h2 class="text-xs font-orbitron font-bold tracking-widest uppercase text-cyan-300 flex items-center gap-2">
          <span>⚡</span> Portales & Crónicas del Mago (Imágenes Activas • Clic para Cargar)
        </h2>
        <span class="text-[11px] text-pink-400 font-mono font-medium">5 Escenas Canónicas</span>
      </div>

      <div class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-5 gap-3.5">
        
        <!-- 1. Dragon -->
        <div class="preset-card active neon-panel p-2.5 rounded-xl border border-pink-500/50 relative group" data-preset="dragon">
          <div class="h-24 sm:h-28 rounded-lg overflow-hidden relative mb-2 border border-pink-500/30">
            <img src="{images['arcano_dragon']}" alt="El Dragón Astral" class="w-full h-full object-cover group-hover:scale-110 transition-transform duration-500">
            <div class="absolute inset-0 bg-gradient-to-t from-black/80 via-transparent to-transparent"></div>
            <span class="absolute bottom-1.5 left-2 text-[10px] font-orbitron text-pink-300 font-bold">CAP. I</span>
          </div>
          <p class="text-xs font-cinzel font-bold text-slate-100 group-hover:text-pink-300 truncate">El Dragón Astral</p>
          <p class="text-[10px] text-slate-400 truncate">Danse Macabre + Latín</p>
        </div>

        <!-- 2. Reading/Biblioteca -->
        <div class="preset-card neon-panel p-2.5 rounded-xl border border-slate-800 relative group" data-preset="biblioteca">
          <div class="h-24 sm:h-28 rounded-lg overflow-hidden relative mb-2 border border-slate-700">
            <img src="{images['arcano_reading']}" alt="Biblioteca en Llamas" class="w-full h-full object-cover group-hover:scale-110 transition-transform duration-500">
            <div class="absolute inset-0 bg-gradient-to-t from-black/80 via-transparent to-transparent"></div>
            <span class="absolute bottom-1.5 left-2 text-[10px] font-orbitron text-amber-300 font-bold">CAP. II</span>
          </div>
          <p class="text-xs font-cinzel font-bold text-slate-100 group-hover:text-amber-300 truncate">Biblioteca en Llamas</p>
          <p class="text-[10px] text-slate-400 truncate">Réquiem de Mozart</p>
        </div>

        <!-- 3. Sigilo -->
        <div class="preset-card neon-panel p-2.5 rounded-xl border border-slate-800 relative group" data-preset="portal">
          <div class="h-24 sm:h-28 rounded-lg overflow-hidden relative mb-2 border border-slate-700">
            <img src="{images['arcano_sigil']}" alt="El Sigilo Prohibido" class="w-full h-full object-cover group-hover:scale-110 transition-transform duration-500">
            <div class="absolute inset-0 bg-gradient-to-t from-black/80 via-transparent to-transparent"></div>
            <span class="absolute bottom-1.5 left-2 text-[10px] font-orbitron text-cyan-300 font-bold">CAP. III</span>
          </div>
          <p class="text-xs font-cinzel font-bold text-slate-100 group-hover:text-cyan-300 truncate">Sigilo del Portal</p>
          <p class="text-[10px] text-slate-400 truncate">Stravinsky + Wardruna</p>
        </div>

        <!-- 4. Torre -->
        <div class="preset-card neon-panel p-2.5 rounded-xl border border-slate-800 relative group" data-preset="astrologo">
          <div class="h-24 sm:h-28 rounded-lg overflow-hidden relative mb-2 border border-slate-700">
            <img src="{images['arcano_tower_window']}" alt="Torre del Astrólogo" class="w-full h-full object-cover group-hover:scale-110 transition-transform duration-500">
            <div class="absolute inset-0 bg-gradient-to-t from-black/80 via-transparent to-transparent"></div>
            <span class="absolute bottom-1.5 left-2 text-[10px] font-orbitron text-purple-300 font-bold">CAP. IV</span>
          </div>
          <p class="text-xs font-cinzel font-bold text-slate-100 group-hover:text-purple-300 truncate">Torre del Astrólogo</p>
          <p class="text-[10px] text-slate-400 truncate">Gymnopédie + Satie</p>
        </div>

        <!-- 5. Valquiria Freja -->
        <div class="preset-card neon-panel p-2.5 rounded-xl border border-slate-800 relative group" data-preset="valquiria">
          <div class="h-24 sm:h-28 rounded-lg overflow-hidden relative mb-2 border border-slate-700">
            <img src="{images['freja_avatar']}" alt="Lamento de la Valquiria" class="w-full h-full object-cover group-hover:scale-110 transition-transform duration-500">
            <div class="absolute inset-0 bg-gradient-to-t from-black/80 via-transparent to-transparent"></div>
            <span class="absolute bottom-1.5 left-2 text-[10px] font-orbitron text-emerald-300 font-bold">HIMNO</span>
          </div>
          <p class="text-xs font-cinzel font-bold text-slate-100 group-hover:text-emerald-300 truncate">Lamento de Valquiria</p>
          <p class="text-[10px] text-slate-400 truncate">Wagner + Canto Nórdico</p>
        </div>

      </div>
    </section>

    <!-- CUERPO PRINCIPAL: FORMULARIO Y RESULTADOS -->
    <main class="grid grid-cols-1 lg:grid-cols-12 gap-6">
      
      <!-- FORMULARIO DEL CALDERO (7 COLS) -->
      <section class="lg:col-span-7 space-y-5">
        <div class="neon-panel p-6 space-y-5 border border-purple-500/30 relative">
          
          <div class="flex flex-wrap items-center justify-between pb-3.5 border-b border-purple-500/25 gap-2">
            <div class="flex items-center gap-2.5">
              <span class="text-xl">🏺</span>
              <h2 class="text-base font-cinzel font-bold text-neon-sunset">
                Los 9 Ingredientes del Caldero
              </h2>
            </div>
            <span id="activePresetBadge" class="badge-pink px-3 py-0.5 rounded-full text-xs font-mono">
              Capítulo I • Invocación del Dragón Astral
            </span>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            
            <div class="space-y-1.5 md:col-span-2">
              <label class="text-xs font-cinzel font-bold text-pink-300 flex items-center justify-between">
                <span>1. Obra Clásica o Tradición de Inspiración</span>
                <span class="text-[10px] text-slate-400 font-mono">Matriz Armónica</span>
              </label>
              <input type="text" id="ingClasica" class="w-full input-neon p-2.5 rounded-xl text-sm font-medium" value="Danse Macabre (Camille Saint-Saëns) + Chillwave Dark Synth Arps">
            </div>

            <div class="space-y-1.5 md:col-span-2">
              <label class="text-xs font-cinzel font-bold text-amber-300 flex items-center justify-between">
                <span>2. Emoción y Pasaje del Mago</span>
                <span class="text-[10px] text-slate-400 font-mono">Arco Dramático</span>
              </label>
              <input type="text" id="ingHistoria" class="w-full input-neon p-2.5 rounded-xl text-sm font-medium" value="El sacrificio de un recuerdo mortal a cambio de abrir las fauces del tiempo astral">
            </div>

            <div class="space-y-1.5">
              <label class="text-xs font-cinzel font-bold text-cyan-300 flex items-center justify-between">
                <span>3. Conceptos Místicos</span>
                <span class="text-[10px] text-slate-400 font-mono">Símbolos</span>
              </label>
              <input type="text" id="ingConceptos" class="w-full input-neon p-2.5 rounded-xl text-sm font-medium" value="Sigilos de plata fundida, entropía rúnica, astrolabio infinito">
            </div>

            <div class="space-y-1.5">
              <label class="text-xs font-cinzel font-bold text-purple-300 flex items-center justify-between">
                <span>4. Frases Clave / Lírica</span>
                <span class="text-[10px] text-slate-400 font-mono">Invocación</span>
              </label>
              <input type="text" id="ingFrases" class="w-full input-neon p-2.5 rounded-xl text-sm font-medium" value="«Quod scripsi cinis est, sed astra manent»">
            </div>

            <div class="space-y-1.5">
              <label class="text-xs font-cinzel font-bold text-emerald-300 flex items-center justify-between">
                <span>5. Bestiario & Botánica</span>
                <span class="text-[10px] text-slate-400 font-mono">Bio-texturas</span>
              </label>
              <input type="text" id="ingBestiario" class="w-full input-neon p-2.5 rounded-xl text-sm font-medium" value="Cuervo albino de tres ojos, raíces de tejo carbonizado">
            </div>

            <div class="space-y-1.5">
              <label class="text-xs font-cinzel font-bold text-cyan-200 flex items-center justify-between">
                <span>6. Fenómeno Atmosférico</span>
                <span class="text-[10px] text-slate-400 font-mono">Chillwave Foley</span>
              </label>
              <input type="text" id="ingClima" class="w-full input-neon p-2.5 rounded-xl text-sm font-medium" value="Nevada glacial cayendo sobre piedra volcánica aún incandescente">
            </div>

            <div class="space-y-1.5">
              <label class="text-xs font-cinzel font-bold text-pink-200 flex items-center justify-between">
                <span>7. Textura & Material Físico</span>
                <span class="text-[10px] text-slate-400 font-mono">Grit Acústico</span>
              </label>
              <input type="text" id="ingMaterial" class="w-full input-neon p-2.5 rounded-xl text-sm font-medium" value="Hierro frío de campana gótica, astillas de obsidiana y cera ardiente">
            </div>

            <div class="space-y-1.5">
              <label class="text-xs font-cinzel font-bold text-purple-200 flex items-center justify-between">
                <span>8. Espacio Acústico</span>
                <span class="text-[10px] text-slate-400 font-mono">Espacio & Reverb</span>
              </label>
              <input type="text" id="ingEspacio" class="w-full input-neon p-2.5 rounded-xl text-sm font-medium" value="Cripta inundada de piedra húmeda con reverberación de 7 segundos">
            </div>

            <div class="space-y-1.5 md:col-span-2">
              <label class="text-xs font-cinzel font-bold text-rose-300 flex items-center justify-between">
                <span>9. Punto de Quiebre / Sacrificio</span>
                <span class="text-[10px] text-rose-400 font-mono">Disonancia & Drop</span>
              </label>
              <input type="text" id="ingQuiebre" class="w-full input-neon p-2.5 rounded-xl text-sm font-medium" value="Corte súbito de toda la orquesta hacia un silencio absoluto con eco de campana disonante">
            </div>

          </div>

          <!-- CONTROLES EXTRA -->
          <div class="pt-4 border-t border-purple-500/25 flex flex-wrap items-center justify-between gap-4">
            <div class="flex flex-wrap items-center gap-4">
              <label class="flex items-center gap-2 cursor-pointer text-xs font-mono text-slate-300">
                <input type="checkbox" id="chkInstrumental" class="rounded bg-black border-pink-500/50 text-pink-500 focus:ring-0">
                <span>Solo Instrumental</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer text-xs font-mono text-slate-300">
                <input type="checkbox" id="chkLirico" class="rounded bg-black border-cyan-500/50 text-cyan-400 focus:ring-0" checked>
                <span>Voz Lírica de Freja + Coro</span>
              </label>
            </div>

            <button id="btnGenerar" class="w-full sm:w-auto px-7 py-3 rounded-xl bg-gradient-to-r from-pink-500 via-purple-600 to-cyan-500 text-white font-orbitron font-black text-xs sm:text-sm tracking-wider hover:brightness-125 shadow-lg shadow-pink-500/35 transition-all hover:scale-105">
              ⚡ TRANSMUTAR PROMPTS
            </button>
          </div>

        </div>

        <!-- PROFILE CARD FREJA -->
        <div class="neon-panel p-5 flex flex-col sm:flex-row items-center gap-4 border border-pink-500/35">
          <div class="w-20 h-20 rounded-xl overflow-hidden shrink-0 border border-pink-400 shadow-md shadow-pink-500/30">
            <img src="{images['freja_avatar']}" alt="Freja" class="w-full h-full object-cover">
          </div>
          <div class="space-y-1 text-center sm:text-left">
            <div class="flex items-center justify-center sm:justify-start gap-2">
              <h3 class="text-sm font-orbitron font-bold text-slate-100">Freja Lindholm (Gotemburgo)</h3>
              <span class="badge-pink px-2 py-0.2 rounded text-[10px] font-mono">PRODUCER</span>
            </div>
            <p class="text-xs text-slate-300 leading-relaxed font-light">
              «El sintetizador analógico calienta la máquina; la historia del mago invoca el alma. No creamos ruido sintético: transmutamos recuerdos en himnos inmortales.»
            </p>
          </div>
        </div>
      </section>

      <!-- SALIDA DE PROMPTS MULTI-MODELO (5 COLS) -->
      <section class="lg:col-span-5 space-y-4">
        
        <!-- TABS -->
        <div class="flex items-center border-b border-purple-500/25 gap-2 pb-2 overflow-x-auto">
          <button class="tab-btn px-4 py-1.5 text-xs font-orbitron font-bold rounded-lg bg-pink-500/25 text-pink-300 border border-pink-500/50 shadow-sm" data-target="boxSuno">
            Suno v3.5/v4
          </button>
          <button class="tab-btn px-4 py-1.5 text-xs font-orbitron font-semibold rounded-lg text-slate-400 hover:text-cyan-300" data-target="boxUdio">
            Udio v1.5
          </button>
          <button class="tab-btn px-4 py-1.5 text-xs font-orbitron font-semibold rounded-lg text-slate-400 hover:text-cyan-300" data-target="boxMusicGen">
            MusicGen
          </button>
          <button class="tab-btn px-4 py-1.5 text-xs font-orbitron font-semibold rounded-lg text-slate-400 hover:text-cyan-300" data-target="boxLore">
            Copy Lore
          </button>
        </div>

        <!-- SUNO -->
        <div id="boxSuno" class="tab-content space-y-4">
          <div class="neon-panel p-4.5 rounded-xl space-y-2 border border-pink-500/35">
            <div class="flex items-center justify-between">
              <span class="text-xs font-orbitron font-bold text-pink-300 flex items-center gap-1.5">
                <span>🎵</span> Style of Music (Prompt Principal)
              </span>
              <button class="copy-btn text-xs text-slate-400 hover:text-pink-300 font-mono transition-colors" data-copy="sunoStyle">📋 Copiar</button>
            </div>
            <textarea id="sunoStyle" rows="4" class="w-full input-neon p-3 rounded-lg text-xs font-mono text-cyan-300" readonly></textarea>
          </div>

          <div class="neon-panel p-4.5 rounded-xl space-y-2 border border-purple-500/35">
            <div class="flex items-center justify-between">
              <span class="text-xs font-orbitron font-bold text-purple-300 flex items-center gap-1.5">
                <span>📜</span> Lyrics & Metatags de Estructura
              </span>
              <button class="copy-btn text-xs text-slate-400 hover:text-purple-300 font-mono transition-colors" data-copy="sunoLyrics">📋 Copiar</button>
            </div>
            <textarea id="sunoLyrics" rows="9" class="w-full input-neon p-3 rounded-lg text-xs font-mono text-slate-200" readonly></textarea>
          </div>

          <div class="neon-panel p-3.5 rounded-xl space-y-1.5 border border-rose-500/35">
            <div class="flex items-center justify-between">
              <span class="text-xs font-orbitron font-bold text-rose-400">Exclude Styles (Negative Prompt)</span>
              <button class="copy-btn text-xs text-slate-400 hover:text-rose-300 font-mono" data-copy="sunoNeg">📋 Copiar</button>
            </div>
            <p id="sunoNeg" class="text-[11px] font-mono text-rose-300/90 bg-black/60 p-2 rounded-lg border border-rose-950">pop, happy bright chords, modern autotune, dance trap beat, generic synth-pop, muddy plastic mix, cheerful radio commercial</p>
          </div>
        </div>

        <!-- UDIO -->
        <div id="boxUdio" class="tab-content hidden space-y-3">
          <div class="neon-panel p-4.5 rounded-xl space-y-2 border border-cyan-500/35">
            <div class="flex items-center justify-between">
              <span class="text-xs font-orbitron font-bold text-cyan-300">Prompt Modular Udio v1.5</span>
              <button class="copy-btn text-xs text-slate-400 hover:text-cyan-300 font-mono" data-copy="udioPrompt">📋 Copiar</button>
            </div>
            <textarea id="udioPrompt" rows="9" class="w-full input-neon p-3 rounded-lg text-xs font-mono text-cyan-200" readonly></textarea>
            <p class="text-[11px] text-slate-400 font-light italic">Etiquetas enriquecidas con descriptores chillwave y orquestales oscuros.</p>
          </div>
        </div>

        <!-- MUSICGEN -->
        <div id="boxMusicGen" class="tab-content hidden space-y-3">
          <div class="neon-panel p-4.5 rounded-xl space-y-2 border border-amber-500/35">
            <div class="flex items-center justify-between">
              <span class="text-xs font-orbitron font-bold text-amber-300">Prompt Descriptivo Continuo (MusicGen / AudioCraft)</span>
              <button class="copy-btn text-xs text-slate-400 hover:text-amber-300 font-mono" data-copy="musicgenPrompt">📋 Copiar</button>
            </div>
            <textarea id="musicgenPrompt" rows="9" class="w-full input-neon p-3 rounded-lg text-xs font-mono text-amber-200" readonly></textarea>
          </div>
        </div>

        <!-- LORE COPY -->
        <div id="boxLore" class="tab-content hidden space-y-3">
          <div class="neon-panel p-4.5 rounded-xl space-y-2 border border-purple-500/35">
            <div class="flex items-center justify-between">
              <span class="text-xs font-orbitron font-bold text-purple-300">Copy para YouTube & Redes de Freja</span>
              <button class="copy-btn text-xs text-slate-400 hover:text-purple-300 font-mono" data-copy="lorePost">📋 Copiar</button>
            </div>
            <textarea id="lorePost" rows="13" class="w-full input-neon p-3 rounded-lg text-xs font-mono text-slate-300" readonly></textarea>
          </div>
        </div>

      </section>

    </main>

    <footer class="pt-6 border-t border-purple-500/20 text-center text-xs text-slate-400 font-cinzel space-y-1">
      <p>«La música no la inventa la máquina; la despierta el sacrificio del mago.» — Freja Lindholm & El Gran Arcano</p>
      <p class="text-slate-500 font-mono text-[11px]">Chillwave & Neon Dark Fantasy Studio • Multi-Prompt Generator (Suno, Udio & MusicGen)</p>
    </footer>

  </div>

  <!-- SINTETIZADOR CHILLWAVE WEB AUDIO (MAJOR 7TH / MINOR 9TH RETRO PAD CHORD) -->
  <script>
    let audioCtx = null;
    let synthNodes = [];
    let isSynthPlaying = false;

    document.getElementById('btnDroneAudio').addEventListener('click', () => {{
      if (!isSynthPlaying) {{
        audioCtx = new (window.AudioContext || window.webkitAudioContext)();
        
        // Acorde Chillwave / Neonwave: Dm9 (D2, A2, C3, F3, E4)
        const freqs = [73.42, 110.0, 130.81, 174.61, 329.63];
        const masterGain = audioCtx.createGain();
        masterGain.gain.setValueAtTime(0.04, audioCtx.currentTime);

        const filter = audioCtx.createBiquadFilter();
        filter.type = 'lowpass';
        filter.frequency.setValueAtTime(420, audioCtx.currentTime);
        filter.Q.setValueAtTime(2.5, audioCtx.currentTime);

        const lfo = audioCtx.createOscillator();
        const lfoGain = audioCtx.createGain();
        lfo.frequency.setValueAtTime(0.35, audioCtx.currentTime);
        lfoGain.gain.setValueAtTime(60, audioCtx.currentTime);
        lfo.connect(lfoGain);
        lfoGain.connect(filter.frequency);
        lfo.start();

        synthNodes = [masterGain, filter, lfo];

        freqs.forEach((f, idx) => {{
          const osc = audioCtx.createOscillator();
          osc.type = (idx % 2 === 0) ? 'sawtooth' : 'triangle';
          osc.frequency.setValueAtTime(f, audioCtx.currentTime);
          osc.detune.setValueAtTime((Math.random() - 0.5) * 12, audioCtx.currentTime);
          osc.connect(filter);
          osc.start();
          synthNodes.push(osc);
        }});

        filter.connect(masterGain);
        masterGain.connect(audioCtx.destination);

        isSynthPlaying = true;
        document.getElementById('droneIcon').innerText = '⏸️';
        document.getElementById('droneLabel').innerText = 'Pausar Synthwave Pad';
        document.getElementById('btnDroneAudio').classList.add('border-pink-500', 'text-pink-300', 'shadow-lg', 'shadow-pink-500/30');
      }} else {{
        if (synthNodes.length > 0) {{
          const master = synthNodes[0];
          master.gain.setTargetAtTime(0, audioCtx.currentTime, 0.05);
          setTimeout(() => {{
            synthNodes.forEach(node => {{
              if (node.stop) node.stop();
            }});
            synthNodes = [];
            isSynthPlaying = false;
            document.getElementById('droneIcon').innerText = '✨';
            document.getElementById('droneLabel').innerText = 'Chillwave Pad 432Hz';
            document.getElementById('btnDroneAudio').classList.remove('border-pink-500', 'text-pink-300', 'shadow-lg', 'shadow-pink-500/30');
          }}, 60);
        }}
      }}
    }});

    const presets = {{
      dragon: {{
        badge: "Capítulo I • Invocación del Dragón Astral",
        clasica: "Danse Macabre (Camille Saint-Saëns) + Chillwave Dark Synth Arps",
        historia: "El sacrificio de un recuerdo mortal a cambio de abrir las fauces del tiempo astral",
        conceptos: "Sigilos de plata fundida, entropía rúnica, astrolabio infinito",
        frases: "«Quod scripsi cinis est, sed astra manent»",
        bestiario: "Cuervo albino de tres ojos, raíces de tejo carbonizado",
        clima: "Nevada glacial cayendo sobre piedra volcánica aún incandescente",
        material: "Hierro frío de campana gótica, astillas de obsidiana y cera ardiente",
        espacio: "Cripta inundada de piedra húmeda con reverberación de 7 segundos",
        quiebre: "Corte súbito de toda la orquesta hacia un silencio absoluto con eco de campana disonante"
      }},
      biblioteca: {{
        badge: "Capítulo II • Nieve sobre la Biblioteca en Llamas",
        clasica: "Lacrimosa del Réquiem de Mozart + Lofi Chillwave Tape Warmth",
        historia: "El arrepentimiento del mago mientras el conocimiento prohibido arde para salvar una aldea",
        conceptos: "Ceniza de códices milenarios, runas en descomposición, geometría fractal",
        frases: "«Ignis vorat veritatem, nox accipit animam»",
        bestiario: "Polillas de obsidiana, hojas de belladona marchita",
        clima: "Ventisca polar silenciosa con copos negros de hollín",
        material: "Pergamino reseco crujiendo al fuego, cuero curtido y brasa violeta",
        espacio: "Gran biblioteca abovedada con techos de 20 metros colapsando en eco",
        quiebre: "Un suspiro de soprano solitario tras el estruendo de un pilar de piedra cayendo"
      }},
      portal: {{
        badge: "Capítulo III • El Sigilo Prohibido",
        clasica: "La Consagración de la Primavera (Stravinsky) + Tambores Chamánicos & Modular Synth",
        historia: "La apertura violenta de la grieta dimensional que desgarra la mente del invocador",
        conceptos: "Umbrales no euclidianos, resonancia tectónica, sangre vertida en plata",
        frases: "«Porta patet, sed pretium sanguis est»",
        bestiario: "Lobo de escarcha con cuernos de ciervo, liquen carmesí",
        clima: "Tormenta de viento electromagnético con relámpagos sin trueno",
        material: "Roca basáltica agrietada, mercurio líquido y cuerdas tensadas al límite",
        espacio: "Páramo abierto sin límites bajo un cielo combado con eco disperso",
        quiebre: "Aceleración rítmica insana interrumpida por un acorde modal suspendido en el vacío"
      }},
      astrologo: {{
        badge: "Capítulo IV • La Torre del Astrólogo",
        clasica: "Gymnopédie No. 1 (Erik Satie) en Re menor + Ambient Drone Cósmico",
        historia: "La infinita soledad del sabio que cuenta estrellas sabiendo que ninguna regresará su juventud",
        conceptos: "Tiempo circular, engranajes cósmicos, constelaciones olvidadas",
        frases: "«Nox longa, stellae mutae, solus in turre»",
        bestiario: "Lechuza de nieve ciega, musgo pálido sobre piedra",
        clima: "Niebla densa e inmóvil que congela las ventanas de la torre a medianoche",
        material: "Lente de telescopio empañada, latón envejecido y madera de roble centenario",
        espacio: "Cámara circular en la cúspide de una torre de piedra con eco íntimo",
        quiebre: "Una sola nota de campana de cristal que vibra hasta extinguirse en susurro"
      }},
      valquiria: {{
        badge: "Himno Oficial • El Lamento de la Valquiria",
        clasica: "La Cabalgata de las Valquirias (Wagner) en Lamento Fúnebre + Canto Eivør Nórdico",
        historia: "Freja recolectando los ecos de los guerreros caídos frente a la fortaleza del Arcano",
        conceptos: "Destino ineludible, hilos de sangre dorada, descanso eterno",
        frases: "«Deyr fé, deyja frændr, orðstírr deyr aldregi»",
        bestiario: "Águila marina de plumaje de hierro, flores de acónito azul",
        clima: "Mar embravecido con llovizna helada y bruma marina al amanecer",
        material: "Acero de espada mellada, cuero mojado y lana rústica",
        espacio: "Fiordo escarpado con reverberación natural rebotando en acantilados",
        quiebre: "Vocalise solista de Freja subiendo a registro sobreagudo sin ningún acompañamiento"
      }}
    }};

    const pools = {{
      clasica: [
        "Danse Macabre (Saint-Saëns) + Dark Synthwave Arps", "Dies Irae del siglo XIII + Chillwave Pad", "Spiegel im Spiegel (Arvo Pärt) + Ambient Drone",
        "Invierno de Vivaldi en menor + Retrowave Bassline", "Stabat Mater (Pergolesi) + Lofi Chorus", "Sinfonía No. 7 de Beethoven + Sub-Bass Profundo",
        "Polifonía sacra de Hildegard von Bingen + Modular Reverb", "Kullervo (Sibelius) + Canto Nórdico con Saturación Analógica"
      ],
      historia: [
        "El mago contempla cómo su propia sombra cobra conciencia y le pide un pacto de sangre",
        "El despertar de un titán atrapado en un sigilo rúnico bajo el lago helado",
        "La transmutación de la última lágrima humana en una joya de poder astral",
        "La llegada de un cometa oscuro que apaga todas las antorchas del reino",
        "El descenso al laberinto de espejos de la torre sin fin"
      ],
      conceptos: [
        "Alquimia estelar, vórtice de plata, runas ciegas",
        "Geometría hiperbólica, memoria petrificada, vacío resonante",
        "Horizontes de sucesos míticos, sangre de dragón fosilizada",
        "Relojes de arena con ceniza de héroes, conjuros prohibidos"
      ],
      frases: [
        "«Terra tremit, mare flectitur»", "«Sól tér sortna, sígr fold í mar»", "«In umbra veritas latet»",
        "«Oculis clausis astra videre possum»", "«Nihil permanet nisi cantus»"
      ],
      bestiario: [
        "Ciervo de plata con cornamenta de cristal, ramas de sauce llorón",
        "Serpiente de escamas de bronce, cardos negros y mandrágora",
        "Cuervos de escarcha, bayas de tejo venenoso y orquídeas nocturnas",
        "Lobo estepario blanco, líquenes fluorescentes sobre roca"
      ],
      clima: [
        "Eclipse anular que congela el viento instantáneamente",
        "Tormenta de nieve silenciosa con visibilidad nula y cielo púrpura neón",
        "Niebla marina espesa con relámpagos que no emiten sonido",
        "Granizada fina que suena como cuentas de vidrio cayendo sobre piedra"
      ],
      material: [
        "Hierro forjado con runas, pergamino con tintura de calamar y ámbar",
        "Hielo milenario crujiente, plata empañada y madera de fresno",
        "Mármol agrietado por raíces, plomo pesado y sal cristalizada",
        "Obsidiana pura, huesos secos y terciopelo húmedo"
      ],
      espacio: [
        "Abadía gótica en ruinas a cielo abierto con 9 segundos de cola de reverb",
        "Caverna de estalactitas minerales que amplifica los agudos como cristal",
        "Santuario subterráneo sellado con muros de 3 metros de granito",
        "Torre de guardia azotada por el viento en lo alto de un acantilado"
      ],
      quiebre: [
        "Silencio sepulcral repentino de 3 segundos roto por un suspiro de chelo frotado",
        "Una modulación cromática disonante que resuelve en un acorde majestuoso",
        "El colapso de toda la percusión dejando una sola campana afinada en microtono",
        "Grito coral desgarrado que se transmuta en el aullido del viento ártico"
      ]
    }};

    document.querySelectorAll('.preset-card').forEach(card => {{
      card.addEventListener('click', () => {{
        document.querySelectorAll('.preset-card').forEach(c => {{
          c.classList.remove('active', 'border-pink-500/50');
          c.classList.add('border-slate-800');
        }});
        card.classList.add('active', 'border-pink-500/50');
        card.classList.remove('border-slate-800');

        const key = card.dataset.preset;
        if (presets[key]) {{
          const p = presets[key];
          document.getElementById('activePresetBadge').innerText = p.badge;
          document.getElementById('ingClasica').value = p.clasica;
          document.getElementById('ingHistoria').value = p.historia;
          document.getElementById('ingConceptos').value = p.conceptos;
          document.getElementById('ingFrases').value = p.frases;
          document.getElementById('ingBestiario').value = p.bestiario;
          document.getElementById('ingClima').value = p.clima;
          document.getElementById('ingMaterial').value = p.material;
          document.getElementById('ingEspacio').value = p.espacio;
          document.getElementById('ingQuiebre').value = p.quiebre;
          generarPrompts();
        }}
      }});
    }});

    document.getElementById('btnRandom').addEventListener('click', () => {{
      const pick = arr => arr[Math.floor(Math.random() * arr.length)];
      document.getElementById('activePresetBadge').innerText = "🔮 Revelación Rúnica Aleatoria";
      document.getElementById('ingClasica').value = pick(pools.clasica);
      document.getElementById('ingHistoria').value = pick(pools.historia);
      document.getElementById('ingConceptos').value = pick(pools.conceptos);
      document.getElementById('ingFrases').value = pick(pools.frases);
      document.getElementById('ingBestiario').value = pick(pools.bestiario);
      document.getElementById('ingClima').value = pick(pools.clima);
      document.getElementById('ingMaterial').value = pick(pools.material);
      document.getElementById('ingEspacio').value = pick(pools.espacio);
      document.getElementById('ingQuiebre').value = pick(pools.quiebre);
      generarPrompts();
    }});

    document.querySelectorAll('.tab-btn').forEach(btn => {{
      btn.addEventListener('click', () => {{
        document.querySelectorAll('.tab-btn').forEach(b => {{
          b.classList.remove('bg-pink-500/25', 'text-pink-300', 'border', 'border-pink-500/50', 'shadow-sm');
          b.classList.add('text-slate-400');
        }});
        btn.classList.add('bg-pink-500/25', 'text-pink-300', 'border', 'border-pink-500/50', 'shadow-sm');
        btn.classList.remove('text-slate-400');

        document.querySelectorAll('.tab-content').forEach(c => c.classList.add('hidden'));
        document.getElementById(btn.dataset.target).classList.remove('hidden');
      }});
    }});

    document.querySelectorAll('.copy-btn').forEach(btn => {{
      btn.addEventListener('click', () => {{
        const targetId = btn.dataset.copy;
        const target = document.getElementById(targetId);
        const text = target.value || target.innerText;
        navigator.clipboard.writeText(text).then(() => {{
          const original = btn.innerText;
          btn.innerText = '✅ ¡Copiado!';
          btn.classList.add('text-cyan-300');
          setTimeout(() => {{
            btn.innerText = original;
            btn.classList.remove('text-cyan-300');
          }}, 2000);
        }});
      }});
    }});

    function generarPrompts() {{
      const clasica = document.getElementById('ingClasica').value;
      const historia = document.getElementById('ingHistoria').value;
      const conceptos = document.getElementById('ingConceptos').value;
      const frases = document.getElementById('ingFrases').value;
      const bestiario = document.getElementById('ingBestiario').value;
      const clima = document.getElementById('ingClima').value;
      const material = document.getElementById('ingMaterial').value;
      const espacio = document.getElementById('ingEspacio').value;
      const quiebre = document.getElementById('ingQuiebre').value;

      const isInstrumental = document.getElementById('chkInstrumental').checked;
      const isLirico = document.getElementById('chkLirico').checked;

      let vocalStyle = isInstrumental ? "Instrumental only, no vocals" : (isLirico ? "Ethereal dramatic soprano vocalise, ancient choir chants, Nordic sacred resonance" : "Mystic choir murmurs");
      let sunoStylePrompt = `Dark fantasy epic orchestration, neonwave chillwave synth pads, inspired by ${{clasica}}, modal dorian harmony, cinematic ritual drone, raw acoustic textures (${{material}}), cavernous hall reverb (${{espacio}}), ${{vocalStyle}}, dynamic contrast, solemn and sorrowful arcane atmosphere.`;
      document.getElementById('sunoStyle').value = sunoStylePrompt;

      let lyricsStructure = "";
      if (isInstrumental) {{
        lyricsStructure = `[Instrumental Opening: ${{clima}}]
[Solo Rustic Cello - Slow Dorian Motif inspired by ${{clasica}}]
[Layered Textures: ${{material}} and ritual room ambience]
[Tension Swell: Brass, heavy taiko drums and war horns]
[Arcane Drop: ${{quiebre}}]
[Climax: Full Gothic Orchestra with massive hall decay]
[Fading Outro: Solitary cold wind and lingering bell chime]`;
      }} else {{
        lyricsStructure = `[Intro: Atmospheric drone, cold wind, room sound of ${{espacio}}]
[Verse 1 - Freja Soprano Solo: Gentle and wounded]
${{frases}}
(Ecos de ${{bestiario}} entre las sombras)

[Build-up: Dark Celli and ancient choir swell]
Per tenebras ad astra,
Sanguis et cinis manent...

[Ritual Break: ${{quiebre}}]

[Climax: Powerful Gothic Choir and Valkyrie High Notes]
${{frases}}
(Invocación de ${{conceptos}})

[Outro: Whispered Latin prayer fading into ${{clima}}]
[End]`;
      }}
      document.getElementById('sunoLyrics').value = lyricsStructure;

      let udioTags = [
        "dark fantasy neoclassical",
        "neonwave chillwave aesthetic",
        `inspired by ${{clasica}}`,
        isInstrumental ? "instrumental" : "nordic soprano, gothic latin choir",
        "dramatic slow tempo",
        "historical dark folk instrumentation",
        "heavy room impulse response",
        `soundscape of ${{clima}}`,
        "organic friction, bowing artifacts",
        "mystic lore cinematic score"
      ].join(", ");
      document.getElementById('udioPrompt').value = udioTags;

      let musicgenPrompt = `A profound dark cinematic fantasy soundtrack with subtle neonwave and chillwave textures, in the signature style of Freja Lindholm and the chronicles of The Grand Arcane. Harmonic foundation rooted in ${{clasica}}. The piece narrates ${{historia}}. Instrumentation features visceral bowed cellos, ancient Nordic horn drones, warm analog synths, and tangible acoustics of ${{material}} in a ${{espacio}}. At the dramatic midpoint: ${{quiebre}}. Atmosphere mirrors ${{clima}}, with symbolic presence of ${{bestiario}}. Rich, uncompressed dynamic range, eerie yet sacred beauty.`;
      document.getElementById('musicgenPrompt').value = musicgenPrompt;

      let loreText = `⚔️ NUEVA COMPOSICIÓN • CRÓNICAS DE EL GRAN ARCANO
Compositora & Productora: Freja Lindholm

📜 LORE DEL CAPÍTULO:
${{historia}}

🏺 EL CALDERO DE ESTE TEMA:
• Matriz Armónica: ${{clasica}}
• Raíz Alquímica: ${{conceptos}}
• Vínculo Físico: ${{material}}
• Fenómeno Climático: ${{clima}}
• Guardianes & Fauna: ${{bestiario}}
• Espacio del Ritual: ${{espacio}}
• El Quiebre: ${{quiebre}}
• Frase Rúnica: ${{frases}}

🎧 Producido en el Vault Secreto de Freja. Banda sonora oficial de El Gran Arcano.`;
      document.getElementById('lorePost').value = loreText;
    }}

    document.getElementById('btnGenerar').addEventListener('click', generarPrompts);
    document.getElementById('chkInstrumental').addEventListener('change', () => {{
      if(document.getElementById('chkInstrumental').checked) {{
        document.getElementById('chkLirico').checked = false;
      }}
      generarPrompts();
    }});
    document.getElementById('chkLirico').addEventListener('change', () => {{
      if(document.getElementById('chkLirico').checked) {{
        document.getElementById('chkInstrumental').checked = false;
      }}
      generarPrompts();
    }});

    generarPrompts();
  </script>
</body>
</html>"""

with open('/Users/danielsantander/Documents/caldero_freja/index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

with open('/Users/danielsantander/.gemini/antigravity/brain/eecbb917-aa35-4739-8c47-8c896496d32e/caldero_freja.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("SUCCESS: Written both index.html and caldero_freja.html with base64 embedded images!")
