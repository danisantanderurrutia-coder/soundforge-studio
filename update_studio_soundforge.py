import json

with open('/Users/danielsantander/Documents/caldero_freja/images_data.js', 'r', encoding='utf-8') as f:
    content = f.read()
    json_str = content.replace('const ARCANO_IMAGES = ', '').rstrip(';').strip()
    images = json.loads(json_str)

with open('/Users/danielsantander/Documents/caldero_freja/icon_b64.txt', 'r', encoding='utf-8') as f:
    icon_b64 = f.read().strip()

with open('/Users/danielsantander/Documents/caldero_freja/build_interactive_studio.py', 'r', encoding='utf-8') as f:
    code = f.read()

# Update title and favicon
old_head = '<title>Sound Forge • Custom Music & Rap Hardware Workstation</title>'
new_head = f'''<title>SoundForge Studio • Hardware Audio & Beat Workstation</title>
  <link rel="icon" type="image/png" href="data:image/png;base64,{icon_b64}">'''
code = code.replace(old_head, new_head)

# Update brand header
old_brand = 'ANTIGRAVITY SOUND FORGE MK-IV'
new_brand = 'SOUNDFORGE STUDIO MK-IV'
code = code.replace(old_brand, new_brand)

# Add Bucle Continuo button to the tutorial / beatmaker bar
old_controls = '<button id="btnPracticeMode" class="px-4 py-2 rounded-xl font-orbitron text-xs font-bold bg-cyan-600 hover:bg-cyan-500 text-white shadow-[0_0_15px_rgba(0,245,212,0.3)] transition flex items-center gap-1.5">\n                <span id="practiceIcon">🎮</span> <span id="practiceLabel">Modo Práctica (Toca Tú)</span>\n              </button>'

new_controls = '''<button id="btnPracticeMode" class="px-4 py-2 rounded-xl font-orbitron text-xs font-bold bg-cyan-600 hover:bg-cyan-500 text-white shadow-[0_0_15px_rgba(0,245,212,0.3)] transition flex items-center gap-1.5">
                <span id="practiceIcon">🎮</span> <span id="practiceLabel">Modo Práctica (Toca Tú)</span>
              </button>
              <button id="btnLoopBeat" class="px-4 py-2 rounded-xl font-orbitron text-xs font-bold bg-purple-600 hover:bg-purple-500 text-white shadow-[0_0_15px_rgba(157,78,221,0.3)] transition flex items-center gap-1.5">
                <span id="loopIcon">🔁</span> <span id="loopLabel">Bucle Beat en Vivo</span>
              </button>'''
code = code.replace(old_controls, new_controls)

# Add Rhyme Helper to lyrics section
old_lyric_header = '''<div class="flex items-center justify-between text-xs font-mono text-slate-400">
              <span id="barrasCount">16 Barras recomendadas (Compases de 4 tiempos)</span>
              <span class="text-cyan-400">MICROPHONE INPUT READY</span>
            </div>'''

new_lyric_header = '''<!-- ASISTENTE DE RIMAS & FLOW ALCHEMIST -->
          <div class="p-3 bg-zinc-900/90 rounded-xl border border-white/5 space-y-2">
            <div class="flex items-center justify-between">
              <div class="flex items-center gap-2">
                <span class="text-amber-400 font-bold text-xs font-orbitron">💡 INSPIRADOR DE RIMAS & FLOW:</span>
                <span class="text-[10px] font-mono text-slate-400">Haz clic en una palabra para ver rimas con pegada</span>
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

          <div class="flex items-center justify-between text-xs font-mono text-slate-400">
            <span id="barrasCount">16 Barras recomendadas (Compases de 4 tiempos)</span>
            <span class="text-cyan-400">MICROPHONE INPUT READY</span>
          </div>'''
code = code.replace(old_lyric_header, new_lyric_header)

# Add Loop Beat logic and Rhyme dictionary to JS
js_addons = '''
    // ====================================================================
    // LOOP BEAT CONTINUO (PARA FLUIDEZ TOTAL AL RAPEAR)
    // ====================================================================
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
      isBeatLooping = true;
      loopIcon.innerText = '⏹️';
      loopLabel.innerText = 'Detener Beat Loop';
      btnLoopBeat.classList.add('bg-purple-500', 'text-black', 'shadow-[0_0_20px_#9d4edd]');

      const song = lessonSongs[currentSongKey];
      const stepDuration = ((60 / currentBpm) / 4) * 1000;
      loopStep = 0;

      loopTimer = setInterval(() => {
        // Step LEDs
        for (let i = 0; i < 16; i++) {
          const l = document.getElementById(`stepLed${i}`);
          if (l) l.className = 'step-led';
        }
        const activeLed = document.getElementById(`stepLed${loopStep}`);
        if (activeLed) activeLed.className = 'step-led active-step';

        // Hits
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
      loopLabel.innerText = 'Bucle Beat en Vivo';
      btnLoopBeat.classList.remove('bg-purple-500', 'text-black', 'shadow-[0_0_20px_#9d4edd]');
      for (let i = 0; i < 16; i++) {
        const l = document.getElementById(`stepLed${i}`);
        if (l) l.className = 'step-led';
      }
    }

    // ====================================================================
    // DICCIONARIO DE RIMAS & CONTADOR DE VERSOS
    // ====================================================================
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
'''

code = code.replace('// INITIAL CALL', js_addons + '\n    // INITIAL CALL')

with open('/Users/danielsantander/Documents/caldero_freja/build_interactive_studio.py', 'w', encoding='utf-8') as f:
    f.write(code)

print("Updated build_interactive_studio.py with SoundForge Studio identity and live rhyme/loop tools.")
