# 🏺 El Caldero de Freja • Registro Canónico de Versiones

> **Álbum / Proyecto:** *Crónicas de El Gran Arcano* (The Infinite Archive)  
> **Compositora & Productora Virtual:** Freja Lindholm  
> **Entorno:** Antigravity / Gemini Multimodal Audio Synthesis  
> **Última Actualización:** 2026-10-18

---

## 📑 Resumen del Historial de Versiones

| Versión | Fecha | Estado | Título / Variación | Formato | Duración | BPM / Modo | Motor / Método |
| :--- | :--- | :---: | :--- | :---: | :---: | :---: | :--- |
| **v1.0.0** | 18/10/2026 | **BASE DE REFERENCIA (BASELINE)** | *Puerta I: Invocación del Dragón Astral (Master Inicial)* | WAV / M4A | 1:14 (74.6s) | 74 BPM • D Dorian (432Hz) | DSP Híbrido Python + TTS Multilingüe + Web Audio |
| *v2.0.0* | *Pendiente* | *En cola* | *Exploración V2 (Próxima)* | — | — | — | — |
| *v3.0.0* | *Pendiente* | *En cola* | *Exploración V3 (Próxima)* | — | — | — | — |

---

## 🏛️ VERSIÓN 1.0 (Baseline de Referencia)

### 1. Ficha Técnica y Metadatos (Schema `AudioTrack`)
* **Track ID:** `ARC-TOME1-TRK01-V1`
* **Título:** *Puerta I: Invocación del Dragón Astral*
* **Tome Asociado:** *Tomo I: El Observatorio de las Cenizas* (Universo: `celestial_observatory`)
* **Modo Armónico / Escala:** Re Dórico (`D Dorian`) — Místico, noble, tonalidad menor modal con sexta mayor natural (Si natural).
* **Frecuencia de Referencia:** $A_4 = 432 \text{ Hz}$ (afinación pitagórica / mística, $D_3 \approx 145.7 \text{ Hz}$).
* **Tempo:** `74.0 BPM` (Métrico: 1 pulso = $0.8108\text{ s}$, 1 compás de $4/4$ = $3.243\text{ s}$).
* **Compases Totales:** 23 compases ($74.60\text{ segundos}$, $3\,289\,621\text{ muestras}$ a $44.1\text{ kHz}$).
* **Rango Dinámico & Nivel Pico:** Normalizado a $-0.5 \text{ dBFS}$ (True Peak: $-0.48 \text{ dBFS}$, LUFS integrado estimado: $-14.1 \text{ LUFS}$).
* **Elementos y Timbres:**
  1. Violonchelo rústico acústico (fricción de resina, armónicos y vibrato a $5.5\text{ Hz}$).
  2. Pads analógicos modulares a 432 Hz microdesafinados ($\pm 4\text{ cents}$) en estéreo.
  3. Campana mayor gótica de hierro (síntesis aditiva de 6 parciales inarmónicos con decaimiento de $7.0\text{ s}$).
  4. Foley atmosférico de ventisca polar (ruido rosa con barrido lento por filtro paso bajo).
  5. Bombo modular y timbales orquestales a $55\text{ Hz}$.
  6. Campana solitaria de cristal en $A_5$ para el *Ritual Break*.
  7. Voz lírica de Freja (soprano dramática) + Coro litúrgico masculino en latín + Susurro nórdico en sueco antiguo.

---

### 2. ¿Cómo se Generó Paso a Paso la Versión 1?

#### A. Pipeline Conceptual de Freja (Entrada Alquímica)
1. **Etapa 1 (Cimiento Sonoro):** Selección de *Danse Macabre* de Saint-Saëns fusionada con *Gymnopédie No. 1* en Re menor y arpegios analógicos lentos a 74 BPM.
2. **Etapa 2 (Alquimia Lírica):** Composición del cántico grecorromano:
   > *«Per tenebras astra peto, Cinis manet in secreto. Oculis clausis deum video, Sanguine portas aperio.»*
3. **Etapa 3 (Fauna & Fusión):** Ajuste del fader al 50% de hibridación (mitad acústico de cámara gótica, mitad sintetizador modular Chillwave Noir). Introducción del cuervo albino de 3 ojos y tejo carbonizado.
4. **Etapa 4 (Espacio & Quiebre):** Modelado acústico de cripta inundada con $7.5\text{ s}$ de cola de reverberación y definición del *Ritual Drop* súbito al silencio a los $52\text{ s}$.
5. **Etapa 5 (Crisol de Generación):** Exportación de prompts canónicos y compilación del máster sonoro.

#### B. Arquitectura Técnica de Síntesis DSP (Python / NumPy)
* **Generador de Código Fuente:** [`caldero_freja/generador_v1.py`](file:///Users/danielsantander/Documents/INCEL/caldero_freja/generador_v1.py)
* **Formulación del Chelo:**
  $$\text{Chelo}(t) = \left[ 0.55\sin(\phi) + 0.30\sin(2\phi) + 0.18\sin(3\phi) + 0.10\sin(4\phi) + 0.05\sin(5\phi) \right] \cdot \text{Env}_{\text{ADSR}}(t)$$
  donde la fase incluye modulación de frecuencia por vibrato: $\phi(t) = 2\pi f_0 \int (1 + 0.012\sin(2\pi \cdot 5.5 \cdot t))\,dt$.
* **Formulación de la Campana Gótica:**
  $$\text{Bell}(t) = \sum_{k=1}^{6} w_k \sin(2\pi \cdot f_{\text{bell}} \cdot p_k \cdot t) \cdot e^{-d_k t}$$
  con parciales $p = [1.0, 1.5, 2.0, 2.75, 4.07, 5.43]$ y coeficientes de amortiguación $d = [1.2, 1.8, 2.5, 3.2, 4.0, 5.0]$.
* **Red de Reverberación:** Matriz de retardos peines y paso todo con decaimiento cruzado ($120\text{ ms}$, factor $0.45$) emulando cámara de piedra.
* **Procesamiento Vocal Multilingüe:**
  - *Verso 1 (Freja):* Motor fonético español de cadencia media ($135\text{ ppm}$), panorámica izquierda/derecha suave, ecualización cálida.
  - *Pre-Coro (Monjes):* Voz litúrgica grave ($120\text{ ppm}$), compresión y reverberación profunda.
  - *Drop (Susurro en el vacío):* Desvanecimiento a $110\text{ ppm}$ en el canal central.
  - *Outro (Valkiria Nórdica):* Voz escandinava `Alva` (sv_SE) a $115\text{ ppm}$ panorámica $-0.2$.

---

### 3. Estructura Cronológica y Guía de Escucha

```text
[0:00 - 0:13] APERTURA INSTRUMENTAL
             - Viento polar sobre piedra volcánica y drone Re Dórico a 432 Hz.
             - Tañido distante de campana mayor de hierro (291 Hz y 218 Hz).

[0:13 - 0:26] VERSO 1 • FREJA LINDHOLM
             - Entrada de la melodía de chelo solista en Re Dórico.
             - Voz: «En la cúspide del mundo el fuego se apagó,
                     el astrolabio gira donde el tiempo tropezó.
                     Sostengo la ceniza del ayer,
                     la última palabra que juré no devolver.»

[0:26 - 0:39] PRE-CORO • CÁNTICO LITÚRGICO SACRO
             - Entrada de subgraves rítmicos modulares a 74 BPM.
             - Cántico en latín: «Silentium magnum in turre vetusta,
                                 tempus fugit sicut flumen in umbra...
                                 Audi vocem antiquorum.»

[0:39 - 0:52] CORO • CLÍMAX HÍBRIDO & TIMBALES
             - Explosión orquestal: timbales de guerra a 55 Hz, acordes Re menor / Fa / Do.
             - Canto al unísono: «Per tenebras astra peto, cinis manet in secreto!
                                 ¡Abre las fauces del cielo estelar!»

[0:52 - 0:58] RITUAL BREAK • EL DROP MÍSTICO
             - CORTE SÚBITO DE TODA LA MASA SONORA A SILENCIO ABSOLUTO (factor 0.01).
             - Campana solitaria de cristal resonando en La mayor (436 Hz).
             - Suspiro en el vacío: «...in secreto...»

[0:58 - 1:14] OUTRO • SUSURRO NÓRDICO & CIERRE
             - Retorno del subgrave envolvente.
             - Susurro nórdico: «Valkyrja bíðr í skugga... Sól tér sortna...»
             - Desvanecimiento final en el viento ártico.
```

---

### 4. Tabla de Criterios para Comparar con Futuras Versiones (v2, v3...)

Para evaluar las siguientes versiones frente a esta **Versión 1**, utilizaremos la siguiente rúbrica métrica:

| Criterio de Comparación | Métrica en Versión 1 (Baseline) | Objetivo / Variaciones Posibles en v2 / v3 |
| :--- | :--- | :--- |
| **Tempo & Pulso** | 74 BPM (Pausado, procesional) | ¿Probar a 88 BPM (más enérgico) o 62 BPM (más lúgubre/funeral)? |
| **Modo Armónico** | D Dorian (Heroico, místico) | ¿Explorar A Aeolian (puro dolor) o E Phrygian (tensión de batalla)? |
| **Balance Orgánico vs. Modular** | 50% / 50% (Híbrido equilibrado) | ¿Versión 80% acústica pura (cuerdas) o versión 80% Synthwave Noir? |
| **Idioma Predominante** | Español + Latín + Nórdico | ¿Versión 100% en Latín eclesiástico o 100% en Nórdico antiguo? |
| **Intensidad del Ritual Break** | Silencio total + Campana + Suspiro | ¿Probar un quiebre con solo de violonchelo raspado o caída de truenos? |
| **Duración del Arreglo** | Versión concentrada de 1:14 | ¿Versión extendida completa (3 minutos) o viaje de 30 minutos? |
| **Tratamiento Vocal** | Formantes TTS sintetizados con reverb | ¿Entrada de voces cantadas con síntesis neuronal Suno/Udio v4? |

---

### 5. Archivos Preservados de la Versión 1

* **Master Lossless WAV (16-bit 44.1kHz):**  
  [`caldero_freja/puerta_1_dragon_astral_v1.wav`](file:///Users/danielsantander/Documents/INCEL/caldero_freja/puerta_1_dragon_astral_v1.wav)
* **Master Liviano M4A (AAC 128kbps):**  
  [`caldero_freja/puerta_1_dragon_astral_v1.m4a`](file:///Users/danielsantander/Documents/INCEL/caldero_freja/puerta_1_dragon_astral_v1.m4a)
* **Script Generador Reproducible (Python):**  
  [`caldero_freja/generador_v1.py`](file:///Users/danielsantander/Documents/INCEL/caldero_freja/generador_v1.py)
* **Reproductor Interactivo Embebido (HTML):**  
  [`reproductor_freja.html`](file:///Users/danielsantander/.gemini/antigravity/brain/689c2d9e-50da-47a5-afea-f5c778284d39/reproductor_freja.html)
