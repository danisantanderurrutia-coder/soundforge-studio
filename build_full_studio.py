import json

with open('/Users/danielsantander/Documents/caldero_freja/images_data.js', 'r', encoding='utf-8') as f:
    content = f.read()
    json_str = content.replace('const ARCANO_IMAGES = ', '').rstrip(';').strip()
    images = json.loads(json_str)

html_content = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>El Caldero de Freja • Estudio de Producción de Álbum & El Gran Arcano</title>
  <script src="https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;900&family=Orbitron:wght@500;700;900&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
  <style>
    :root {{
      --neon-cyan: #00f5d4;
      --neon-pink: #ff2a85;
      --neon-purple: #9d4edd;
      --neon-amber: #ffb703;
      --bg-synth: #070310;
      --card-glass: rgba(16, 9, 32, 0.85);
    }}

    * {{ box-sizing: border-box; margin: 0; padding: 0; }}

    body {{
      background-color: var(--bg-synth);
      font-family: 'Plus Jakarta Sans', sans-serif;
      color: #f1f5f9;
      min-height: 100vh;
      overflow-x: hidden;
      background-image: 
        radial-gradient(circle at 12% 10%, rgba(255, 42, 133, 0.22) 0%, transparent 45%),
        radial-gradient(circle at 88% 15%, rgba(0, 245, 212, 0.2) 0%, transparent 45%),
        radial-gradient(circle at 50% 70%, rgba(157, 78, 221, 0.22) 0%, transparent 55%),
        linear-gradient(to bottom, #070310 0%, #0d051f 50%, #030107 100%);
      background-attachment: fixed;
    }}

    .font-cinzel {{ font-family: 'Cinzel', serif; }}
    .font-orbitron {{ font-family: 'Orbitron', sans-serif; }}
    .font-mono {{ font-family: 'JetBrains Mono', monospace; }}

    .synth-grid {{
      position: fixed;
      bottom: 0;
      left: 0;
      width: 100vw;
      height: 40vh;
      background-image: 
        linear-gradient(rgba(255, 42, 133, 0.18) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0, 245, 212, 0.18) 1px, transparent 1px);
      background-size: 46px 46px;
      transform: perspective(300px) rotateX(60deg);
      transform-origin: bottom center;
      pointer-events: none;
      z-index: -1;
      opacity: 0.75;
      mask-image: linear-gradient(to top, rgba(0,0,0,1) 0%, transparent 100%);
      -webkit-mask-image: linear-gradient(to top, rgba(0,0,0,1) 0%, transparent 100%);
    }}

    .neon-panel {{
      background: var(--card-glass);
      backdrop-filter: blur(24px);
      -webkit-backdrop-filter: blur(24px);
      border: 1px solid rgba(255, 255, 255, 0.1);
      border-radius: 22px;
      box-shadow: 0 18px 45px -5px rgba(0, 0, 0, 0.75), 0 0 1px 1px rgba(255, 42, 133, 0.15);
      transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
    }}

    .text-neon-gradient {{
      background: linear-gradient(135deg, #ff2a85 0%, #ff70a6 25%, #ffb703 60%, #00f5d4 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }}

    .neon-glow-pink {{
      text-shadow: 0 0 15px rgba(255, 42, 133, 0.6), 0 0 35px rgba(255, 42, 133, 0.3);
    }}

    .input-neon {{
      background: rgba(9, 4, 22, 0.9);
      border: 1px solid rgba(157, 78, 221, 0.35);
      color: #f8fafc;
      transition: all 0.25s ease;
    }}
    .input-neon:focus {{
      outline: none;
      background: rgba(15, 7, 34, 0.98);
      border-color: var(--neon-cyan);
      box-shadow: 0 0 16px rgba(0, 245, 212, 0.35);
    }}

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
    .badge-amber {{
      background: rgba(255, 183, 3, 0.16);
      border: 1px solid rgba(255, 183, 3, 0.45);
      color: #ffb703;
    }}

    /* Stepper pills */
    .step-pill {{
      transition: all 0.3s ease;
      cursor: pointer;
    }}
    .step-pill.active {{
      background: linear-gradient(135deg, rgba(255, 42, 133, 0.3), rgba(157, 78, 221, 0.4));
      border-color: #ff2a85;
      color: #ffffff;
      box-shadow: 0 0 20px rgba(255, 42, 133, 0.4);
    }}

    /* Range slider custom */
    input[type=range] {{
      accent-color: #ff2a85;
    }}

    ::-webkit-scrollbar {{ width: 7px; height: 7px; }}
    ::-webkit-scrollbar-track {{ background: #070310; }}
    ::-webkit-scrollbar-thumb {{
      background: linear-gradient(to bottom, #ff2a85, #9d4edd);
      border-radius: 4px;
    }}
  </style>
</head>
<body class="p-3 sm:p-6 lg:p-8">

  <div class="synth-grid"></div>

  <div class="max-w-6xl mx-auto space-y-6 relative z-10">

    <!-- HEADER / HERO -->
    <header class="neon-panel p-5 sm:p-7 flex flex-col md:flex-row items-center justify-between gap-6 border border-pink-500/30">
      
      <div class="flex items-center gap-5">
        <div class="relative w-20 h-20 sm:w-24 sm:h-24 rounded-2xl overflow-hidden border-2 border-pink-500 shadow-lg shadow-pink-500/40 shrink-0">
          <img src="{images['freja_avatar']}" alt="Freja Lindholm" class="w-full h-full object-cover">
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
          <h1 class="text-2xl sm:text-4xl font-cinzel font-black tracking-wider text-neon-gradient neon-glow-pink">
            EL CALDERO DE FREJA
          </h1>
          <p class="text-xs sm:text-sm text-slate-300 font-light max-w-xl">
            Pipeline integral para componer álbumes conceptuales de 7 o 12 temas, paisajes instrumentales extendidos de 30 minutos e himnos líricos de fantasía oscura.
          </p>
        </div>
      </div>

      <!-- BOTONES DE CABECERA & AUDIO PAD -->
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

    <!-- STEPPER BAR INTERACTIVO -->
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
          <span class="truncate">Fauna, Clima & Fusión</span>
        </button>

        <button class="step-pill p-2.5 rounded-xl border border-slate-800 text-slate-400 flex items-center justify-center gap-2" data-step="4">
          <span class="w-5 h-5 rounded-full bg-slate-800 text-slate-400 flex items-center justify-center text-[10px] font-mono">4</span>
          <span class="truncate">Espacio & Vacío 30m</span>
        </button>

        <button class="step-pill p-2.5 rounded-xl border border-slate-800 text-slate-400 flex items-center justify-center gap-2" data-step="5">
          <span class="w-5 h-5 rounded-full bg-slate-800 text-slate-400 flex items-center justify-center text-[10px] font-mono">5</span>
          <span class="truncate">⚡ Crisol & Portadas</span>
        </button>

      </div>
    </nav>

    <!-- CONTENEDOR DINÁMICO DE ETAPAS -->
    <section id="pipelineStageContainer" class="space-y-6">

      <!-- ================= ETAPA 1 ================= -->
      <div id="stage1" class="stage-card neon-panel p-6 sm:p-8 space-y-6 border border-pink-500/30">
        
        <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 pb-4 border-b border-pink-500/20">
          <div>
            <div class="flex items-center gap-2 mb-1">
              <span class="badge-pink px-2 py-0.5 rounded text-[10px] font-orbitron">ETAPA 1 DE 5</span>
              <span class="text-xs font-mono text-cyan-300">CALIBRACIÓN ARMÓNICA & LORE</span>
            </div>
            <h2 class="text-xl sm:text-2xl font-cinzel font-bold text-pink-300">
              1. Matriz Clásica, Tempo & Modo Modal
            </h2>
          </div>
          <div class="flex items-center gap-2">
            <button class="btn-skip px-3 py-1.5 rounded-lg border border-slate-700 hover:border-cyan-400 text-slate-400 hover:text-cyan-300 text-xs font-mono" data-jump="5">
              ⏩ Saltar al Crisol
            </button>
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-12 gap-6 items-center">
          <div class="md:col-span-4 rounded-2xl overflow-hidden border border-pink-500/40 shadow-xl relative group h-64">
            <img src="{images['arcano_reading']}" alt="Biblioteca del Mago" class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500">
            <div class="absolute inset-0 bg-gradient-to-t from-black/90 via-black/30 to-transparent"></div>
            <div class="absolute bottom-3 left-3 right-3 text-xs text-slate-200">
              <p class="font-cinzel font-bold text-pink-300">El Códice del Mago</p>
              <p class="text-[11px] text-slate-400">El modo armónico y el tempo dictan la seriedad ritual de la IA.</p>
            </div>
          </div>

          <div class="md:col-span-8 space-y-4">
            
            <div class="p-3.5 rounded-xl bg-purple-950/30 border border-purple-500/30 text-xs text-slate-300 space-y-1">
              <p class="font-orbitron font-bold text-cyan-300 text-[11px]">¿Por qué fijar BPM y Modo?</p>
              <p class="leading-relaxed">
                Sin tempo explícito, la IA a menudo crea ritmos estándar de pop. Al especificar <em>72 BPM</em> y <em>Re Dórico</em> o <em>Frigio</em>, forzamos acordes de iglesia gótica y respiración lenta cinemática.
              </p>
            </div>

            <!-- CONTROLES DE TEMPO & MODO -->
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div class="space-y-1.5">
                <label class="text-xs font-cinzel font-bold text-cyan-300 flex items-center justify-between">
                  <span>Modo Armónico / Escala</span>
                </label>
                <select id="selModo" class="w-full input-neon p-2.5 rounded-xl text-xs font-mono text-cyan-200">
                  <option value="D Dorian (Místico y Noble)">Re Dórico (Místico, medieval noble)</option>
                  <option value="E Phrygian (Tensión de Batalla y Hechizo)">Mi Frigio (Tensión esotérica, batalla)</option>
                  <option value="A Aeolian (Melancolía y Lamento)">La Eolio (Lamento puro, invierno)</option>
                  <option value="C Harmonic Minor (Gótico Dramático)">Do Menor Armónica (Catedral gótica, drama)</option>
                  <option value="B Locrian (Pesadilla y Abismo)">Si Locrio (El vacío prohibido, disonancia)</option>
                </select>
              </div>

              <div class="space-y-1.5">
                <label class="text-xs font-cinzel font-bold text-pink-300 flex items-center justify-between">
                  <span>Tempo Sugerido (BPM)</span>
                  <span id="bpmDisplay" class="text-xs font-mono text-pink-400">74 BPM</span>
                </label>
                <input type="range" id="rngBPM" min="55" max="135" value="74" class="w-full cursor-pointer">
              </div>
            </div>

            <!-- INPUT 1 -->
            <div class="space-y-1.5">
              <label class="text-xs font-cinzel font-bold text-pink-200 flex items-center justify-between">
                <span>Obra Clásica o Género de Inspiración</span>
              </label>
              <input type="text" id="ingClasica" class="w-full input-neon p-3 rounded-xl text-sm" value="Danse Macabre (Camille Saint-Saëns) + Chillwave Dark Synth Arps">
            </div>

            <!-- INPUT 2 -->
            <div class="space-y-1.5">
              <label class="text-xs font-cinzel font-bold text-amber-200 flex items-center justify-between">
                <span>Emoción & Pasaje del Mago (Lore de la Canción)</span>
              </label>
              <input type="text" id="ingHistoria" class="w-full input-neon p-3 rounded-xl text-sm" value="El sacrificio de un recuerdo mortal a cambio de abrir las fauces del tiempo astral">
            </div>

          </div>
        </div>

        <div class="pt-4 border-t border-pink-500/20 flex items-center justify-between">
          <span class="text-xs font-mono text-slate-500">Paso 1 de 5 • Cimiento Sonoro</span>
          <button class="btn-next px-6 py-2.5 rounded-xl bg-gradient-to-r from-pink-500 to-purple-600 text-white font-orbitron font-bold text-xs tracking-wider hover:brightness-125 shadow-lg shadow-pink-500/30 transition-all" data-next="2">
            Siguiente: Letra Sacra & Voz ➔
          </button>
        </div>

      </div>

      <!-- ================= ETAPA 2 ================= -->
      <div id="stage2" class="stage-card hidden neon-panel p-6 sm:p-8 space-y-6 border border-cyan-500/30">
        
        <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 pb-4 border-b border-cyan-500/20">
          <div>
            <div class="flex items-center gap-2 mb-1">
              <span class="badge-cyan px-2 py-0.5 rounded text-[10px] font-orbitron">ETAPA 2 DE 5</span>
              <span class="text-xs font-mono text-pink-300">ESTRUCTURA LÍRICA & CANTO</span>
            </div>
            <h2 class="text-xl sm:text-2xl font-cinzel font-bold text-cyan-300">
              2. Sigilos, Letras Sacras en Latín/Nórdico & Voz
            </h2>
          </div>
          <div class="flex items-center gap-2">
            <button class="btn-skip px-3 py-1.5 rounded-lg border border-slate-700 hover:border-cyan-400 text-slate-400 hover:text-cyan-300 text-xs font-mono" data-jump="5">
              ⏩ Saltar al Crisol
            </button>
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-12 gap-6 items-center">
          <div class="md:col-span-4 rounded-2xl overflow-hidden border border-cyan-500/40 shadow-xl relative group h-64">
            <img src="{images['arcano_sigil']}" alt="Sigilo del Portal" class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500">
            <div class="absolute inset-0 bg-gradient-to-t from-black/90 via-black/30 to-transparent"></div>
            <div class="absolute bottom-3 left-3 right-3 text-xs text-slate-200">
              <p class="font-cinzel font-bold text-cyan-300">El Verbo Arcano</p>
              <p class="text-[11px] text-slate-400">Estrofas estructuradas en lenguas muertas con traducción en español.</p>
            </div>
          </div>

          <div class="md:col-span-8 space-y-4">
            
            <div class="flex items-center justify-between">
              <span class="text-xs font-orbitron font-bold text-pink-300">Generador de Cánticos Litúrgicos</span>
              <button id="btnGenerarLetraSacra" class="px-3 py-1.5 rounded-lg bg-pink-500/20 border border-pink-500/40 hover:border-cyan-400 text-pink-200 hover:text-cyan-200 text-xs font-mono transition-all">
                ✨ Generar Letra Sacra Completa (Latín + Traducción)
              </button>
            </div>

            <!-- INPUT 3 -->
            <div class="space-y-1.5">
              <label class="text-xs font-cinzel font-bold text-cyan-200 flex items-center justify-between">
                <span>Conceptos Místicos & Alquímicos</span>
              </label>
              <input type="text" id="ingConceptos" class="w-full input-neon p-3 rounded-xl text-sm" value="Sigilos de plata fundida, entropía rúnica, astrolabio infinito">
            </div>

            <!-- INPUT 4: TEXTAREA PARA VERSOS SACROS -->
            <div class="space-y-1.5">
              <label class="text-xs font-cinzel font-bold text-purple-200 flex items-center justify-between">
                <span>Versos Sacros Estructurados (Latín / Nórdico con traducción)</span>
                <span class="text-[10px] text-slate-400 font-mono">Para el coro y Freja</span>
              </label>
              <textarea id="ingFrases" rows="3" class="w-full input-neon p-3 rounded-xl text-xs font-mono text-cyan-200">«Quod scripsi cinis est, sed astra manent»
(Traducción: Lo que he escrito es ceniza, pero las estrellas permanecen)</textarea>
            </div>

            <!-- TOGGLES DE VOZ Y VERSIÓN EXTENDIDA -->
            <div class="pt-2 flex flex-wrap items-center gap-4">
              <label class="flex items-center gap-2 cursor-pointer text-xs font-mono text-slate-300">
                <input type="checkbox" id="chkInstrumental" class="rounded bg-black border-cyan-500/50 text-cyan-400 focus:ring-0">
                <span>Pista Instrumental (Ideal para BSO de YouTube)</span>
              </label>
              <label class="flex items-center gap-2 cursor-pointer text-xs font-mono text-slate-300">
                <input type="checkbox" id="chkLirico" class="rounded bg-black border-pink-500/50 text-pink-400 focus:ring-0" checked>
                <span>Voz Lírica de Freja + Coro Sacro</span>
              </label>
            </div>

          </div>
        </div>

        <div class="pt-4 border-t border-cyan-500/20 flex items-center justify-between">
          <button class="btn-prev px-4 py-2 rounded-xl border border-slate-700 hover:border-slate-500 text-slate-400 text-xs font-mono" data-prev="1">
            ⬅ Anterior
          </button>
          <button class="btn-next px-6 py-2.5 rounded-xl bg-gradient-to-r from-cyan-500 to-purple-600 text-slate-950 font-orbitron font-bold text-xs tracking-wider hover:brightness-125 shadow-lg shadow-cyan-500/30 transition-all" data-next="3">
            Siguiente: Fauna, Clima & Fusión ➔
          </button>
        </div>

      </div>

      <!-- ================= ETAPA 3 ================= -->
      <div id="stage3" class="stage-card hidden neon-panel p-6 sm:p-8 space-y-6 border border-purple-500/30">
        
        <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 pb-4 border-b border-purple-500/20">
          <div>
            <div class="flex items-center gap-2 mb-1">
              <span class="badge-purple px-2 py-0.5 rounded text-[10px] font-orbitron">ETAPA 3 DE 5</span>
              <span class="text-xs font-mono text-amber-300">BIO-TEXTURAS & BALANCES</span>
            </div>
            <h2 class="text-xl sm:text-2xl font-cinzel font-bold text-purple-300">
              3. Fauna, Flora & Slider de Fusión (Gótico vs. Chillwave)
            </h2>
          </div>
          <div class="flex items-center gap-2">
            <button class="btn-skip px-3 py-1.5 rounded-lg border border-slate-700 hover:border-cyan-400 text-slate-400 hover:text-cyan-300 text-xs font-mono" data-jump="5">
              ⏩ Saltar al Crisol
            </button>
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-12 gap-6 items-center">
          <div class="md:col-span-4 rounded-2xl overflow-hidden border border-purple-500/40 shadow-xl relative group h-64">
            <img src="{images['arcano_dragon']}" alt="Dragón Astral" class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500">
            <div class="absolute inset-0 bg-gradient-to-t from-black/90 via-black/30 to-transparent"></div>
            <div class="absolute bottom-3 left-3 right-3 text-xs text-slate-200">
              <p class="font-cinzel font-bold text-purple-300">El Bestiario Astral</p>
              <p class="text-[11px] text-slate-400">Balancea el peso orquestal con la calidez de sintetizadores analógicos.</p>
            </div>
          </div>

          <div class="md:col-span-8 space-y-4">
            
            <!-- SLIDER DE BALANCE HÍBRIDO -->
            <div class="p-4 rounded-xl bg-purple-950/30 border border-purple-500/40 space-y-2">
              <div class="flex items-center justify-between">
                <span class="text-xs font-orbitron font-bold text-pink-300">Balance Estético de Fusión</span>
                <span id="fusionLabel" class="text-xs font-mono text-cyan-300">50% Híbrido Dark Fantasy</span>
              </div>
              <input type="range" id="rngFusion" min="0" max="100" value="50" class="w-full cursor-pointer">
              <div class="flex justify-between text-[10px] font-mono text-slate-400">
                <span>0% Gótico Puro (Acústico)</span>
                <span>50% Orquesta + Synth Modular</span>
                <span>100% Chillwave Synth Pad</span>
              </div>
            </div>

            <!-- INPUT 5 -->
            <div class="space-y-1.5">
              <label class="text-xs font-cinzel font-bold text-emerald-200 flex items-center justify-between">
                <span>Bestiario & Botánica Simbólica</span>
              </label>
              <input type="text" id="ingBestiario" class="w-full input-neon p-3 rounded-xl text-sm" value="Cuervo albino de tres ojos, raíces de tejo carbonizado">
            </div>

            <!-- INPUT 6 -->
            <div class="space-y-1.5">
              <label class="text-xs font-cinzel font-bold text-cyan-200 flex items-center justify-between">
                <span>Fenómeno Atmosférico (Chillwave Foley)</span>
              </label>
              <input type="text" id="ingClima" class="w-full input-neon p-3 rounded-xl text-sm" value="Nevada glacial cayendo sobre piedra volcánica aún incandescente">
            </div>

          </div>
        </div>

        <div class="pt-4 border-t border-purple-500/20 flex items-center justify-between">
          <button class="btn-prev px-4 py-2 rounded-xl border border-slate-700 hover:border-slate-500 text-slate-400 text-xs font-mono" data-prev="2">
            ⬅ Anterior
          </button>
          <button class="btn-next px-6 py-2.5 rounded-xl bg-gradient-to-r from-purple-600 to-pink-500 text-white font-orbitron font-bold text-xs tracking-wider hover:brightness-125 shadow-lg shadow-purple-500/30 transition-all" data-next="4">
            Siguiente: Espacio & Vacío 30m ➔
          </button>
        </div>

      </div>

      <!-- ================= ETAPA 4 ================= -->
      <div id="stage4" class="stage-card hidden neon-panel p-6 sm:p-8 space-y-6 border border-amber-500/30">
        
        <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 pb-4 border-b border-amber-500/20">
          <div>
            <div class="flex items-center gap-2 mb-1">
              <span class="badge-pink px-2 py-0.5 rounded text-[10px] font-orbitron">ETAPA 4 DE 5</span>
              <span class="text-xs font-mono text-cyan-300">ESPACIO & EL VACÍO INMERSIVO</span>
            </div>
            <h2 class="text-xl sm:text-2xl font-cinzel font-bold text-amber-300">
              4. Espacio Acústico, El Drop & Modo 30 Minutos de Vacío
            </h2>
          </div>
          <div class="flex items-center gap-2">
            <button class="btn-skip px-3 py-1.5 rounded-lg border border-slate-700 hover:border-cyan-400 text-slate-400 hover:text-cyan-300 text-xs font-mono" data-jump="5">
              ⏩ Saltar al Crisol
            </button>
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-12 gap-6 items-center">
          <div class="md:col-span-4 rounded-2xl overflow-hidden border border-amber-500/40 shadow-xl relative group h-64">
            <img src="{images['arcano_tower_window']}" alt="Ventana de la Torre" class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500">
            <div class="absolute inset-0 bg-gradient-to-t from-black/90 via-black/30 to-transparent"></div>
            <div class="absolute bottom-3 left-3 right-3 text-xs text-slate-200">
              <p class="font-cinzel font-bold text-amber-300">La Torre y el Vacío</p>
              <p class="text-[11px] text-slate-400">El silencio y los pasajes extendidos que atrapan al oyente por media hora.</p>
            </div>
          </div>

          <div class="md:col-span-8 space-y-4">
            
            <!-- TOGGLE MODO 30 MINUTOS AMBIENT -->
            <div class="p-3.5 rounded-xl bg-amber-950/30 border border-amber-500/40 flex items-center justify-between gap-3">
              <div>
                <p class="font-orbitron font-bold text-amber-300 text-xs">Modo «30 Minutos de Vacío / Extended Focus»</p>
                <p class="text-[11px] text-slate-400">Inyecta metatags de cadencia ultra-lenta, silencios ceremoniales y drones espaciados para YouTube.</p>
              </div>
              <input type="checkbox" id="chkExtended30m" class="w-5 h-5 rounded bg-black border-amber-500 text-amber-400 cursor-pointer" checked>
            </div>

            <!-- INPUT 7 -->
            <div class="space-y-1.5">
              <label class="text-xs font-cinzel font-bold text-pink-200 flex items-center justify-between">
                <span>Textura & Material Físico</span>
              </label>
              <input type="text" id="ingMaterial" class="w-full input-neon p-3 rounded-xl text-sm" value="Hierro frío de campana gótica, astillas de obsidiana y cera ardiente">
            </div>

            <!-- INPUT 8 -->
            <div class="space-y-1.5">
              <label class="text-xs font-cinzel font-bold text-purple-200 flex items-center justify-between">
                <span>Espacio Acústico del Ritual (Reverberación)</span>
              </label>
              <input type="text" id="ingEspacio" class="w-full input-neon p-3 rounded-xl text-sm" value="Cripta inundada de piedra húmeda con reverberación de 7 segundos">
            </div>

            <!-- INPUT 9 -->
            <div class="space-y-1.5">
              <label class="text-xs font-cinzel font-bold text-rose-300 flex items-center justify-between">
                <span>Punto de Quiebre / Sacrificio (El Drop Místico)</span>
              </label>
              <input type="text" id="ingQuiebre" class="w-full input-neon p-3 rounded-xl text-sm" value="Corte súbito de toda la orquesta hacia un silencio absoluto con eco de campana disonante">
            </div>

          </div>
        </div>

        <div class="pt-4 border-t border-amber-500/20 flex items-center justify-between">
          <button class="btn-prev px-4 py-2 rounded-xl border border-slate-700 hover:border-slate-500 text-slate-400 text-xs font-mono" data-prev="3">
            ⬅ Anterior
          </button>
          <button class="btn-next px-7 py-3 rounded-xl bg-gradient-to-r from-amber-500 via-pink-500 to-cyan-400 text-slate-950 font-orbitron font-black text-xs tracking-wider hover:brightness-125 shadow-lg shadow-pink-500/40 transition-all hover:scale-105" data-next="5">
            ⚡ TRANSMUTAR AL CRISOL FINAL ➔
          </button>
        </div>

      </div>

      <!-- ================= ETAPA 5: CRISOL FINAL ================= -->
      <div id="stage5" class="stage-card hidden space-y-6">
        
        <!-- RESUMEN DE LA PÓCIMA & GRIMORIO DE GUARDADO -->
        <div class="neon-panel p-6 border border-pink-500/40 flex flex-col md:flex-row items-center justify-between gap-6">
          <div class="flex items-center gap-4">
            <div class="w-20 h-20 rounded-2xl overflow-hidden border-2 border-cyan-400 shadow-lg shadow-cyan-500/30 shrink-0">
              <img id="summaryArtwork" src="{images['arcano_dragon']}" alt="Artwork" class="w-full h-full object-cover">
            </div>
            <div class="space-y-1">
              <div class="flex items-center gap-2">
                <span class="badge-pink px-2 py-0.5 rounded text-[10px] font-orbitron uppercase">PÓCIMA COMPLETA</span>
                <span id="summaryBadgeBpm" class="badge-cyan px-2 py-0.5 rounded text-[10px] font-mono">74 BPM • Re Dórico</span>
              </div>
              <h3 id="summaryTitle" class="text-lg font-cinzel font-bold text-slate-100">Capítulo I • El Dragón Astral</h3>
              <p class="text-xs text-slate-400 max-w-md">Lista para Suno v3.5/v4, Udio, versión extendida de YouTube y generación de portada.</p>
            </div>
          </div>
          <div class="flex flex-wrap items-center gap-2.5">
            <button id="btnGuardarPocima" class="px-4 py-2.5 rounded-xl bg-emerald-600/30 border border-emerald-500/50 hover:border-emerald-400 text-emerald-200 text-xs font-orbitron font-bold tracking-wider hover:scale-105 transition-all shadow-md">
              💾 Guardar en Grimorio
            </button>
            <button id="btnRegenerar" class="px-4 py-2.5 rounded-xl bg-gradient-to-r from-pink-500 to-cyan-500 text-slate-950 font-orbitron font-bold text-xs tracking-wider hover:brightness-125 transition-all shadow-md">
              🔄 Recalcular Prompts
            </button>
          </div>
        </div>

        <!-- GENERADOR MULTI-MODELO -->
        <div class="neon-panel p-6 border border-cyan-500/30 space-y-5">
          
          <div class="flex items-center border-b border-purple-500/25 gap-2 pb-2 overflow-x-auto">
            <button class="tab-btn px-4 py-2 text-xs font-orbitron font-bold rounded-lg bg-pink-500/25 text-pink-300 border border-pink-500/50 shadow-sm" data-target="boxSuno">
              Suno v3.5 / v4
            </button>
            <button class="tab-btn px-4 py-2 text-xs font-orbitron font-semibold rounded-lg text-slate-400 hover:text-cyan-300" data-target="boxUdio">
              Udio v1.5
            </button>
            <button class="tab-btn px-4 py-2 text-xs font-orbitron font-semibold rounded-lg text-slate-400 hover:text-cyan-300" data-target="boxMusicGen">
              MusicGen / Meta
            </button>
            <button class="tab-btn px-4 py-2 text-xs font-orbitron font-semibold rounded-lg text-slate-400 hover:text-cyan-300" data-target="boxMidjourney">
              🖼️ Portada (Midjourney/Flux)
            </button>
            <button class="tab-btn px-4 py-2 text-xs font-orbitron font-semibold rounded-lg text-slate-400 hover:text-cyan-300" data-target="boxLore">
              Copy YouTube (30 Min)
            </button>
          </div>

          <!-- SUNO -->
          <div id="boxSuno" class="tab-content space-y-4">
            <div class="p-4 rounded-xl bg-purple-950/20 border border-pink-500/30 space-y-2">
              <div class="flex items-center justify-between">
                <span class="text-xs font-orbitron font-bold text-pink-300 flex items-center gap-1.5">
                  <span>🎵</span> Style of Music (Prompt Principal)
                </span>
                <button class="copy-btn text-xs text-slate-400 hover:text-pink-300 font-mono transition-colors" data-copy="sunoStyle">📋 Copiar</button>
              </div>
              <textarea id="sunoStyle" rows="4" class="w-full input-neon p-3 rounded-lg text-xs font-mono text-cyan-300" readonly></textarea>
            </div>

            <div class="p-4 rounded-xl bg-purple-950/20 border border-purple-500/30 space-y-2">
              <div class="flex items-center justify-between">
                <span class="text-xs font-orbitron font-bold text-purple-300 flex items-center gap-1.5">
                  <span>📜</span> Lyrics & Metatags de Estructura (con pausas de vacío)
                </span>
                <button class="copy-btn text-xs text-slate-400 hover:text-purple-300 font-mono transition-colors" data-copy="sunoLyrics">📋 Copiar</button>
              </div>
              <textarea id="sunoLyrics" rows="10" class="w-full input-neon p-3 rounded-lg text-xs font-mono text-slate-200" readonly></textarea>
            </div>

            <div class="p-3.5 rounded-xl bg-purple-950/20 border border-rose-500/30 space-y-1.5">
              <div class="flex items-center justify-between">
                <span class="text-xs font-orbitron font-bold text-rose-400">Exclude Styles (Negative Prompt)</span>
                <button class="copy-btn text-xs text-slate-400 hover:text-rose-300 font-mono" data-copy="sunoNeg">📋 Copiar</button>
              </div>
              <p id="sunoNeg" class="text-[11px] font-mono text-rose-300/90 bg-black/60 p-2 rounded-lg border border-rose-950">pop, happy bright chords, modern autotune, dance trap beat, generic synth-pop, muddy plastic mix, cheerful radio commercial</p>
            </div>
          </div>

          <!-- UDIO -->
          <div id="boxUdio" class="tab-content hidden space-y-3">
            <div class="p-4 rounded-xl bg-purple-950/20 border border-cyan-500/30 space-y-2">
              <div class="flex items-center justify-between">
                <span class="text-xs font-orbitron font-bold text-cyan-300">Prompt Modular Udio v1.5</span>
                <button class="copy-btn text-xs text-slate-400 hover:text-cyan-300 font-mono" data-copy="udioPrompt">📋 Copiar</button>
              </div>
              <textarea id="udioPrompt" rows="9" class="w-full input-neon p-3 rounded-lg text-xs font-mono text-cyan-200" readonly></textarea>
            </div>
          </div>

          <!-- MUSICGEN -->
          <div id="boxMusicGen" class="tab-content hidden space-y-3">
            <div class="p-4 rounded-xl bg-purple-950/20 border border-amber-500/30 space-y-2">
              <div class="flex items-center justify-between">
                <span class="text-xs font-orbitron font-bold text-amber-300">Prompt Descriptivo Continuo (MusicGen / AudioCraft)</span>
                <button class="copy-btn text-xs text-slate-400 hover:text-amber-300 font-mono" data-copy="musicgenPrompt">📋 Copiar</button>
              </div>
              <textarea id="musicgenPrompt" rows="9" class="w-full input-neon p-3 rounded-lg text-xs font-mono text-amber-200" readonly></textarea>
            </div>
          </div>

          <!-- MIDJOURNEY / FLUX PROMPT -->
          <div id="boxMidjourney" class="tab-content hidden space-y-3">
            <div class="p-4 rounded-xl bg-purple-950/20 border border-pink-500/30 space-y-2">
              <div class="flex items-center justify-between">
                <span class="text-xs font-orbitron font-bold text-pink-300">Prompt para Portada (Midjourney v6 / Flux Pro / Hailuo)</span>
                <button class="copy-btn text-xs text-slate-400 hover:text-pink-300 font-mono" data-copy="mjPrompt">📋 Copiar</button>
              </div>
              <textarea id="mjPrompt" rows="6" class="w-full input-neon p-3 rounded-lg text-xs font-mono text-pink-200" readonly></textarea>
              <p class="text-[11px] text-slate-400">Genera la miniatura de YouTube 16:9 con Freja y la criatura mística del capítulo.</p>
            </div>
          </div>

          <!-- LORE COPY -->
          <div id="boxLore" class="tab-content hidden space-y-3">
            <div class="p-4 rounded-xl bg-purple-950/20 border border-purple-500/30 space-y-2">
              <div class="flex items-center justify-between">
                <span class="text-xs font-orbitron font-bold text-purple-300">Copy Oficial para YouTube (Sesión de 30 Minutos)</span>
                <button class="copy-btn text-xs text-slate-400 hover:text-purple-300 font-mono" data-copy="lorePost">📋 Copiar</button>
              </div>
              <textarea id="lorePost" rows="14" class="w-full input-neon p-3 rounded-lg text-xs font-mono text-slate-300" readonly></textarea>
            </div>
          </div>

        </div>

        <!-- SECCIÓN: GRIMORIO DE RECETAS GUARDADAS (LOCALSTORAGE) -->
        <div class="neon-panel p-5 border border-emerald-500/30 space-y-3">
          <div class="flex items-center justify-between">
            <h4 class="text-xs font-orbitron font-bold text-emerald-300 flex items-center gap-2">
              <span>📚</span> El Grimorio de Pócimas Guardadas (Tu Álbum)
            </h4>
            <button id="btnExportarGrimorio" class="text-xs font-mono text-slate-400 hover:text-emerald-300">
              📥 Exportar Álbum (.TXT)
            </button>
          </div>
          <div id="grimorioList" class="space-y-2 text-xs font-mono text-slate-300">
            <p class="text-slate-500 italic">No hay recetas guardadas en esta sesión aún. Haz clic en "Guardar en Grimorio" para acumular los temas de tu álbum.</p>
          </div>
        </div>

      </div>

    </section>

    <!-- FOOTER -->
    <footer class="pt-6 border-t border-purple-500/20 text-center text-xs text-slate-400 font-cinzel space-y-1">
      <p>«La máquina provee la materia prima; la alquimia de Freja y el dolor del mago convocan el alma.»</p>
      <p class="text-slate-500 font-mono text-[11px]">Suite de Producción Conceptual • El Gran Arcano Canon</p>
    </footer>

  </div>

  <script>
    const imagesMap = {{
      dragon: "{images['arcano_dragon']}",
      biblioteca: "{images['arcano_reading']}",
      portal: "{images['arcano_sigil']}",
      astrologo: "{images['arcano_tower_window']}",
      valquiria: "{images['freja_avatar']}"
    }};

    const presets = {{
      dragon: {{
        title: "Puerta I: Invocación del Dragón Astral",
        artKey: "dragon",
        bpm: 74,
        modo: "D Dorian (Místico y Noble)",
        clasica: "Danse Macabre (Camille Saint-Saëns) + Chillwave Dark Synth Arps",
        historia: "El sacrificio de un recuerdo mortal a cambio de abrir las fauces del tiempo astral",
        conceptos: "Sigilos de plata fundida, entropía rúnica, astrolabio infinito",
        frases: "«Quod scripsi cinis est, sed astra manent»\\n(Lo que he escrito ceniza es, pero los astros permanecen)",
        bestiario: "Cuervo albino de tres ojos, raíces de tejo carbonizado",
        clima: "Nevada glacial cayendo sobre piedra volcánica aún incandescente",
        material: "Hierro frío de campana gótica, astillas de obsidiana y cera ardiente",
        espacio: "Cripta inundada de piedra húmeda con reverberación de 7 segundos",
        quiebre: "Corte súbito de toda la orquesta hacia un silencio absoluto con eco de campana disonante"
      }},
      biblioteca: {{
        title: "Puerta II: Nieve sobre la Biblioteca en Llamas",
        artKey: "biblioteca",
        bpm: 68,
        modo: "A Aeolian (Melancolía y Lamento)",
        clasica: "Lacrimosa del Réquiem de Mozart + Lofi Chillwave Tape Warmth",
        historia: "El arrepentimiento del mago mientras el conocimiento prohibido arde para salvar una aldea",
        conceptos: "Ceniza de códices milenarios, runas en descomposición, geometría fractal",
        frases: "«Ignis vorat veritatem, nox accipit animam»\\n(El fuego devora la verdad, la noche acoge el alma)",
        bestiario: "Polillas de obsidiana, hojas de belladona marchita",
        clima: "Ventisca polar silenciosa con copos negros de hollín",
        material: "Pergamino reseco crujiendo al fuego, cuero curtido y brasa violeta",
        espacio: "Gran biblioteca abovedada con techos de 20 metros colapsando en eco",
        quiebre: "Un suspiro de soprano solitario tras el estruendo de un pilar de piedra cayendo"
      }},
      portal: {{
        title: "Puerta III: El Sigilo Prohibido",
        artKey: "portal",
        bpm: 110,
        modo: "E Phrygian (Tensión de Batalla y Hechizo)",
        clasica: "La Consagración de la Primavera (Stravinsky) + Tambores Chamánicos & Modular Synth",
        historia: "La apertura violenta de la grieta dimensional que desgarra la mente del invocador",
        conceptos: "Umbrales no euclidianos, resonancia tectónica, sangre vertida en plata",
        frases: "«Porta patet, sed pretium sanguis est»\\n(El umbral se abre, mas el precio es sangre)",
        bestiario: "Lobo de escarcha con cuernos de ciervo, liquen carmesí",
        clima: "Tormenta de viento electromagnético con relámpagos sin trueno",
        material: "Roca basáltica agrietada, mercurio líquido y cuerdas tensadas al límite",
        espacio: "Páramo abierto sin límites bajo un cielo combado con eco disperso",
        quiebre: "Aceleración rítmica insana interrumpida por un acorde modal suspendido en el vacío"
      }},
      astrologo: {{
        title: "Puerta IV: La Torre del Astrólogo",
        artKey: "astrologo",
        bpm: 62,
        modo: "D Dorian (Místico y Noble)",
        clasica: "Gymnopédie No. 1 (Erik Satie) en Re menor + Ambient Drone Cósmico",
        historia: "La infinita soledad del sabio que cuenta estrellas sabiendo que ninguna regresará su juventud",
        conceptos: "Tiempo circular, engranajes cósmicos, constelaciones olvidadas",
        frases: "«Nox longa, stellae mutae, solus in turre»\\n(Larga es la noche, mudas las estrellas, solo en la torre)",
        bestiario: "Lechuza de nieve ciega, musgo pálido sobre piedra",
        clima: "Niebla densa e inmóvil que congela las ventanas de la torre a medianoche",
        material: "Lente de telescopio empañada, latón envejecido y madera de roble centenario",
        espacio: "Cámara circular en la cúspide de una torre de piedra con eco íntimo",
        quiebre: "Una sola nota de campana de cristal que vibra hasta extinguirse en susurro"
      }},
      valquiria: {{
        title: "Puerta V: El Lamento de la Valquiria",
        artKey: "valquiria",
        bpm: 78,
        modo: "C Harmonic Minor (Gótico Dramático)",
        clasica: "La Cabalgata de las Valquirias (Wagner) en Lamento Fúnebre + Canto Eivør Nórdico",
        historia: "Freja recolectando los ecos de los guerreros caídos frente a la fortaleza del Arcano",
        conceptos: "Destino ineludible, hilos de sangre dorada, descanso eterno",
        frases: "«Deyr fé, deyja frændr, orðstírr deyr aldregi»\\n(Mueren los bienes, mueren los amigos, pero el honor de las canciones jamás muere)",
        bestiario: "Águila marina de plumaje de hierro, flores de acónito azul",
        clima: "Mar embravecido con llovizna helada y bruma marina al amanecer",
        material: "Acero de espada mellada, cuero mojado y lana rústica",
        espacio: "Fiordo escarpado con reverberación natural rebotando en acantilados",
        quiebre: "Vocalise solista de Freja subiendo a registro sobreagudo sin ningún acompañamiento"
      }}
    }};

    // SLIDER BPM & FUSION
    document.getElementById('rngBPM').addEventListener('input', (e) => {{
      document.getElementById('bpmDisplay').innerText = `${{e.target.value}} BPM`;
    }});

    document.getElementById('rngFusion').addEventListener('input', (e) => {{
      const val = parseInt(e.target.value);
      let label = "";
      if (val < 30) label = `${{val}}% Gótico Sinfónico Puro`;
      else if (val <= 70) label = `${{val}}% Híbrido Dark Fantasy & Modular`;
      else label = `${{val}}% Chillwave Noir Synth Ambient`;
      document.getElementById('fusionLabel').innerText = label;
    }});

    // GENERADOR DE LETRAS SACRAS RIMADAS
    document.getElementById('btnGenerarLetraSacra').addEventListener('click', () => {{
      const canticos = [
        "«Per tenebras astra peto,\\nCinis manet in secreto.\\nOculis clausis deum video,\\nSanguine portas aperio.»\\n(Traducción: A través de las tinieblas busco las estrellas, la ceniza permanece en secreto. Con ojos cerrados contemplo al dios, con sangre abro las puertas.)",
        "«Silentium magnum in turre,\\nTempus fugit sicut flumen.\\nAudi vocem antiquorum,\\nRegnum cadit sub sideribus.»\\n(Traducción: Gran silencio en la torre, el tiempo huye cual río. Escucha la voz de los antiguos, el reino cae bajo las estrellas.)",
        "«Valkyrja bíðr í skugga,\\nSól tér sortna yfir foldu.\\nEldur brennr, hjarta kólnar,\\nMinning deyr í þögn.»\\n(Traducción: La valquiria aguarda en la sombra, el sol se oscurece sobre la tierra. El fuego arde, el corazón se enfría, la memoria muere en silencio.)"
      ];
      const pick = canticos[Math.floor(Math.random() * canticos.length)];
      document.getElementById('ingFrases').value = pick;
      alert("✨ ¡Letra sacra generada en latín/nórdico con traducción mística!");
    }});

    // NAVEGACIÓN POR ETAPAS
    function goToStage(stepNum) {{
      for (let i = 1; i <= 5; i++) {{
        const el = document.getElementById(`stage${{i}}`);
        if (el) el.classList.add('hidden');
      }}
      const activeEl = document.getElementById(`stage${{stepNum}}`);
      if (activeEl) activeEl.classList.remove('hidden');

      document.querySelectorAll('.step-pill').forEach(pill => {{
        const pStep = parseInt(pill.dataset.step);
        pill.classList.remove('active');
        if (pStep === stepNum) pill.classList.add('active');
      }});

      if (stepNum === 5) {{
        generarPrompts();
      }}

      window.scrollTo({{ top: 120, behavior: 'smooth' }});
    }}

    document.querySelectorAll('.btn-next').forEach(btn => {{
      btn.addEventListener('click', () => goToStage(parseInt(btn.dataset.next)));
    }});
    document.querySelectorAll('.btn-prev').forEach(btn => {{
      btn.addEventListener('click', () => goToStage(parseInt(btn.dataset.prev)));
    }});
    document.querySelectorAll('.btn-skip').forEach(btn => {{
      btn.addEventListener('click', () => goToStage(parseInt(btn.dataset.jump)));
    }});
    document.querySelectorAll('.step-pill').forEach(pill => {{
      pill.addEventListener('click', () => goToStage(parseInt(pill.dataset.step)));
    }});

    // APLICAR PRESET
    function applyPreset(key) {{
      if (presets[key]) {{
        const p = presets[key];
        document.getElementById('ingClasica').value = p.clasica;
        document.getElementById('ingHistoria').value = p.historia;
        document.getElementById('ingConceptos').value = p.conceptos;
        document.getElementById('ingFrases').value = p.frases;
        document.getElementById('ingBestiario').value = p.bestiario;
        document.getElementById('ingClima').value = p.clima;
        document.getElementById('ingMaterial').value = p.material;
        document.getElementById('ingEspacio').value = p.espacio;
        document.getElementById('ingQuiebre').value = p.quiebre;

        document.getElementById('rngBPM').value = p.bpm;
        document.getElementById('bpmDisplay').innerText = `${{p.bpm}} BPM`;
        document.getElementById('selModo').value = p.modo;

        document.getElementById('summaryTitle').innerText = p.title;
        document.getElementById('summaryBadgeBpm').innerText = `${{p.bpm}} BPM • ${{p.modo.split(' ')[0]}}`;
        if (imagesMap[p.artKey]) {{
          document.getElementById('summaryArtwork').src = imagesMap[p.artKey];
        }}
      }}
    }}

    document.getElementById('headerPresetSelect').addEventListener('change', (e) => {{
      const val = e.target.value;
      if (val) {{
        applyPreset(val);
        generarPrompts();
      }}
    }});

    // TABS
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

    // COPIAR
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

    document.getElementById('btnRegenerar').addEventListener('click', generarPrompts);

    // GENERAR PROMPTS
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
      const bpm = document.getElementById('rngBPM').value;
      const modo = document.getElementById('selModo').value;
      const fusion = document.getElementById('rngFusion').value;

      const isInstrumental = document.getElementById('chkInstrumental').checked;
      const isLirico = document.getElementById('chkLirico').checked;
      const isExtended30m = document.getElementById('chkExtended30m').checked;

      let fusionDesc = "";
      if (fusion < 35) fusionDesc = "pure acoustic gothic orchestration, visceral cello bowing, sacred choir";
      else if (fusion <= 65) fusionDesc = "dark fantasy hybrid, raw cellos layered with warm analog synth pads and modular sub-bass";
      else fusionDesc = "chillwave noir ambient, lush retro analog synthesizers, tape wow-and-flutter, slow deep sub-bass";

      let vocalStyle = isInstrumental ? "Instrumental only, no vocals, pure ambient score" : (isLirico ? "Ethereal dramatic soprano vocalise, ancient choir chants in Latin, Nordic sacred resonance" : "Sparse whispered murmurs");
      
      let extendedTags = isExtended30m ? "long extended atmospheric drift, vast spatial silences, contemplative slow pacing" : "focused dynamic progression";

      // 1. SUNO STYLE
      let sunoStylePrompt = `Dark fantasy epic orchestration, ${fusionDesc}, inspired by ${clasica}, ${bpm} BPM, harmonic mode ${modo}, raw acoustic textures (${material}), cavernous hall reverb (${espacio}), ${vocalStyle}, ${extendedTags}, solemn and sorrowful arcane atmosphere.`;
      document.getElementById('sunoStyle').value = sunoStylePrompt;

      // 2. SUNO LYRICS / STRUCTURE
      let lyricsStructure = "";
      if (isInstrumental || isExtended30m) {
        lyricsStructure = `[Instrumental Opening: ${bpm} BPM, drone of ${clima} and room decay of ${espacio}]
[Solo Rustic Cello - Slow ${modo} motif inspired by ${clasica}]
[Extended Ambient Drift: 2 minutes of sparse tape pads, wind, and ticking astrolabe]
[Subtle Entrance: Low modular bass and acoustic resonance of ${material}]

[Ritual Break: ${quiebre}]

[Climax: Deep Gothic Orchestral Swell with cavernous reverb decay]
[Quiet Emptiness: Solitary cold wind and dying bell chime]
[End]`;
      } else {
        lyricsStructure = `[Intro: Atmospheric drone, cold wind, room sound of ${espacio}]
[Verse 1 - Freja Soprano Solo: Gentle and wounded in ${modo}]
${frases.split('\\n')[0]}

[Build-up: Dark Celli and ancient choir swell]
Per tenebras ad astra,
Sanguis et cinis manent...

[Ritual Break: ${quiebre}]

[Chorus: Powerful Gothic Choir and Valkyrie High Notes]
${frases.split('\\n')[0]}
(Invocación de ${conceptos})

[Outro: Whispered prayer fading into ${clima}]
[End]`;
      }
      document.getElementById('sunoLyrics').value = lyricsStructure;

      // 3. UDIO
      let udioTags = [
        "dark fantasy neoclassical",
        fusionDesc,
        `inspired by ${clasica}`,
        `${bpm} bpm`,
        modo,
        isInstrumental ? "instrumental" : "nordic soprano, latin choir",
        "dramatic slow tempo",
        "heavy room impulse response",
        `soundscape of ${clima}`,
        "organic friction, bowing artifacts"
      ].join(", ");
      document.getElementById('udioPrompt').value = udioTags;

      // 4. MUSICGEN
      let musicgenPrompt = `A profound dark cinematic fantasy track in ${modo} at ${bpm} BPM, blending ${fusionDesc}. Inspired by ${clasica}, narrating ${historia}. Instrumentation features visceral cellos, sacred horn drones, and textures of ${material} in a ${espacio}. Midway ritual drop: ${quiebre}. Atmosphere mirrors ${clima} with presence of ${bestiario}.`;
      document.getElementById('musicgenPrompt').value = musicgenPrompt;

      // 5. MIDJOURNEY / FLUX
      let mjPrompt = `Cinematic dark fantasy photography, medium wide shot of music producer Freja Lindholm with platinum blonde braided hair and velvet corset standing in an ancient gothic observatory, overlooking ${clima}, ${bestiario} emerging from mystical mist, glowing runic sigils hovering, 8k resolution, cinematic lighting, octane render, mood inspired by ${clasica} --ar 16:9 --style raw`;
      document.getElementById('mjPrompt').value = mjPrompt;

      // 6. LORE POST
      let loreText = `⚔️ NUEVA SESIÓN DE 30 MINUTOS • CRÓNICAS DE EL GRAN ARCANO
Compositora & Productora: Freja Lindholm
Capítulo: ${historia}

🏺 EL CALDERO DE ESTA PÓCIMA:
• Matriz Armónica: ${clasica} (${bpm} BPM • ${modo})
• Fusión Sonora: ${fusionDesc}
• Raíz Alquímica: ${conceptos}
• Vínculo Físico: ${material}
• Fenómeno Climático: ${clima}
• Guardianes & Bestiario: ${bestiario}
• Espacio del Ritual: ${espacio}
• El Quiebre: ${quiebre}

📜 CÁNTICO EN LATÍN / NÓRDICO:
${frases}

🎧 Versión completa de 30 minutos diseñada para lectura, estudio y partidas de rol. Disponible en el Vault Secreto de Freja.`;
      document.getElementById('lorePost').value = loreText;
    }

    // HISTORIAL LOCALSTORAGE (EL GRIMORIO)
    let grimorioStorage = JSON.parse(localStorage.getItem('caldero_freja_grimorio') || '[]');

    function renderGrimorio() {
      const container = document.getElementById('grimorioList');
      if (grimorioStorage.length === 0) {
        container.innerHTML = '<p class="text-slate-500 italic">No hay recetas guardadas en esta sesión aún. Haz clic en "Guardar en Grimorio" para acumular los temas de tu álbum.</p>';
        return;
      }
      container.innerHTML = '';
      grimorioStorage.forEach((item, idx) => {
        const div = document.createElement('div');
        div.className = 'p-3 rounded-xl bg-purple-950/40 border border-emerald-500/30 flex items-center justify-between gap-3';
        div.innerHTML = `
          <div>
            <span class="text-emerald-300 font-bold">#${idx+1} ${item.title}</span>
            <p class="text-[11px] text-slate-400">${item.bpm} BPM • ${item.modo} • ${item.clasica}</p>
          </div>
          <button class="text-xs text-rose-400 hover:text-rose-200" onclick="borrarPocima(${idx})">🗑️</button>
        `;
        container.appendChild(div);
      });
    }

    document.getElementById('btnGuardarPocima').addEventListener('click', () => {
      const title = document.getElementById('summaryTitle').innerText;
      const bpm = document.getElementById('rngBPM').value;
      const modo = document.getElementById('selModo').value;
      const clasica = document.getElementById('ingClasica').value;
      const suno = document.getElementById('sunoStyle').value;

      grimorioStorage.push({ title, bpm, modo, clasica, suno, timestamp: new Date().toLocaleTimeString() });
      localStorage.setItem('caldero_freja_grimorio', JSON.stringify(grimorioStorage));
      renderGrimorio();
      alert(`✨ Pócima guardada en tu Grimorio (${grimorioStorage.length} temas en tu álbum).`);
    });

    window.borrarPocima = function(idx) {
      grimorioStorage.splice(idx, 1);
      localStorage.setItem('caldero_freja_grimorio', JSON.stringify(grimorioStorage));
      renderGrimorio();
    };

    document.getElementById('btnExportarGrimorio').addEventListener('click', () => {
      if (grimorioStorage.length === 0) {
        alert("El grimorio está vacío.");
        return;
      }
      let content = "=== ÁLBUM CONCEPTUAL • EL GRAN ARCANO (FREJA LINDHOLM) ===\\n\\n";
      grimorioStorage.forEach((item, idx) => {
        content += `PISTA ${idx+1}: ${item.title}\\nTempo: ${item.bpm} BPM | Escala: ${item.modo}\\nInspiración: ${item.clasica}\\nPrompt Suno: ${item.suno}\\n----------------------------------------\\n\\n`;
      });
      const blob = new Blob([content], { type: 'text/plain' });
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = 'Album_El_Gran_Arcano_Tracklist.txt';
      a.click();
    });

    // SINTETIZADOR AUDIO PAD (Dm9)
    let audioCtx = null;
    let synthNodes = [];
    let isSynthPlaying = false;

    document.getElementById('btnDroneAudio').addEventListener('click', () => {
      if (!isSynthPlaying) {
        audioCtx = new (window.AudioContext || window.webkitAudioContext)();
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

        freqs.forEach((f, idx) => {
          const osc = audioCtx.createOscillator();
          osc.type = (idx % 2 === 0) ? 'sawtooth' : 'triangle';
          osc.frequency.setValueAtTime(f, audioCtx.currentTime);
          osc.detune.setValueAtTime((Math.random() - 0.5) * 12, audioCtx.currentTime);
          osc.connect(filter);
          osc.start();
          synthNodes.push(osc);
        });

        filter.connect(masterGain);
        masterGain.connect(audioCtx.destination);

        isSynthPlaying = true;
        document.getElementById('droneIcon').innerText = '⏸️';
        document.getElementById('droneLabel').innerText = 'Pausar Synthwave Pad';
        document.getElementById('btnDroneAudio').classList.add('border-pink-500', 'text-pink-300', 'shadow-lg', 'shadow-pink-500/30');
      } else {
        if (synthNodes.length > 0) {
          const master = synthNodes[0];
          master.gain.setTargetAtTime(0, audioCtx.currentTime, 0.05);
          setTimeout(() => {
            synthNodes.forEach(node => { if (node.stop) node.stop(); });
            synthNodes = [];
            isSynthPlaying = false;
            document.getElementById('droneIcon').innerText = '✨';
            document.getElementById('droneLabel').innerText = 'Chillwave Pad 432Hz';
            document.getElementById('btnDroneAudio').classList.remove('border-pink-500', 'text-pink-300', 'shadow-lg', 'shadow-pink-500/30');
          }, 60);
        }
      }
    });

    renderGrimorio();
    generarPrompts();
  </script>
</body>
</html>
"""

with open('/Users/danielsantander/Documents/caldero_freja/index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

with open('/Users/danielsantander/.gemini/antigravity/brain/eecbb917-aa35-4739-8c47-8c896496d32e/caldero_freja.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("SUCCESS: Studio Suite v3 with Album Architecture & Extended Ambient Generated!")
