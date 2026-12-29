# ---------- CSS específico ----------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700;900&family=Rajdhani:wght@300;400;500;700&family=Orbitron:wght@400;700;900&display=swap');
    
    .alegria-container {
        background: linear-gradient(135deg, rgba(0,255,255,0.03), rgba(139,90,43,0.05));
        border: 2px solid rgba(0,255,255,0.3);
        border-radius: 20px;
        padding: 2rem;
        backdrop-filter: blur(10px);
        box-shadow: 0 0 40px rgba(0,255,255,0.2);
    }
    
    .patrimonio-header {
        background: linear-gradient(135deg, rgba(139,90,43,0.15), rgba(205,133,63,0.1));
        border: 2px solid rgba(205,133,63,0.5);
        border-radius: 15px;
        padding: 1.5rem;
        margin-bottom: 2rem;
        text-align: center;
        box-shadow: 0 0 30px rgba(205,133,63,0.3);
    }
    
    .patrimonio-titulo {
        font-family: 'Playfair Display', serif;
        font-size: 2.5rem;
        font-weight: 900;
        color: #d4a574;
        text-shadow: 0 0 20px rgba(205,133,63,0.6);
        margin-bottom: 0.5rem;
        letter-spacing: 2px;
    }
    
    .patrimonio-subtitulo {
        font-family: 'Rajdhani', sans-serif;
        color: #00ffff;
        font-size: 1.1rem;
        letter-spacing: 3px;
        text-transform: uppercase;
    }
    
    .patrimonio-badge {
        display: inline-block;
        background: linear-gradient(135deg, #d4a574, #8b5a2b);
        color: #0a0e27;
        padding: 5px 15px;
        border-radius: 20px;
        font-family: 'Orbitron', sans-serif;
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 2px;
        margin-top: 10px;
        box-shadow: 0 0 15px rgba(205,133,63,0.5);
    }
    
    .ejercicio-card {
        background: rgba(0,255,255,0.05);
        border: 2px solid rgba(0,255,255,0.3);
        border-radius: 15px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        transition: all 0.3s ease;
    }
    
    .ejercicio-card:hover {
        border-color: #00ffff;
        box-shadow: 0 0 25px rgba(0,255,255,0.4);
    }
    
    .ejercicio-titulo {
        font-family: 'Orbitron', sans-serif;
        color: #00ffff;
        font-size: 1.3rem;
        letter-spacing: 2px;
        margin-bottom: 1rem;
        text-shadow: 0 0 10px #00ffff;
    }
    
    .ejercicio-instruccion {
        font-family: 'Rajdhani', sans-serif;
        color: #fff;
        font-size: 1.1rem;
        margin-bottom: 1rem;
        padding: 10px 15px;
        background: rgba(0,255,255,0.08);
        border-left: 3px solid #00ffff;
        border-radius: 5px;
    }
    
    .canvas-trazo {
        background: #fff;
        border: 3px solid #00ffff;
        border-radius: 10px;
        cursor: crosshair;
        box-shadow: 0 0 20px rgba(0,255,255,0.4);
    }
    
    .sílaba-box {
        display: inline-flex;
        align-items: center;
        gap: 10px;
        padding: 15px 25px;
        background: rgba(0,255,255,0.1);
        border: 2px dashed rgba(0,255,255,0.5);
        border-radius: 10px;
        font-family: 'Playfair Display', serif;
        font-size: 2rem;
        color: #fff;
        min-width: 120px;
        justify-content: center;
    }
    
    .sílaba-box.completa {
        border-style: solid;
        border-color: #00ff00;
        background: rgba(0,255,0,0.1);
        box-shadow: 0 0 20px rgba(0,255,0,0.5);
    }
    
    .letra-btn {
        display: inline-block;
        width: 60px;
        height: 60px;
        background: linear-gradient(135deg, rgba(0,255,255,0.2), rgba(0,100,255,0.2));
        border: 2px solid #00ffff;
        border-radius: 10px;
        font-family: 'Playfair Display', serif;
        font-size: 1.8rem;
        font-weight: 700;
        color: #fff;
        cursor: pointer;
        transition: all 0.3s ease;
        text-align: center;
        line-height: 56px;
        margin: 5px;
        text-shadow: 0 0 10px #00ffff;
    }
    
    .letra-btn:hover {
        transform: translateY(-5px) scale(1.1);
        box-shadow: 0 0 20px rgba(0,255,255,0.6);
        background: linear-gradient(135deg, rgba(0,255,255,0.4), rgba(0,100,255,0.4));
    }
    
    .letra-btn.seleccionada {
        background: linear-gradient(135deg, #00ffff, #0080ff);
        color: #0a0e27;
        text-shadow: none;
        box-shadow: 0 0 25px rgba(0,255,255,0.8);
    }
    
    .union-item {
        display: flex;
        align-items: center;
        gap: 20px;
        padding: 15px;
        background: rgba(0,255,255,0.05);
        border: 2px solid rgba(0,255,255,0.3);
        border-radius: 10px;
        margin-bottom: 10px;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    
    .union-item:hover {
        background: rgba(0,255,255,0.15);
        border-color: #00ffff;
        transform: translateX(5px);
    }
    
    .union-item.correcta {
        border-color: #00ff00;
        background: rgba(0,255,0,0.1);
        box-shadow: 0 0 15px rgba(0,255,0,0.4);
    }
    
    .union-item.incorrecta {
        border-color: #ff4444;
        background: rgba(255,0,0,0.1);
        animation: shake 0.5s ease;
    }
    
    @keyframes shake {
        0%,100% { transform: translateX(0); }
        25% { transform: translateX(-10px); }
        75% { transform: translateX(10px); }
    }
    
    .emoji-grande {
        font-size: 3rem;
        filter: drop-shadow(0 0 10px rgba(0,255,255,0.5));
    }
    
    .docente-panel {
        background: linear-gradient(135deg, rgba(0,255,255,0.08), rgba(139,90,43,0.08));
        border: 2px solid rgba(0,255,255,0.5);
        border-radius: 15px;
        padding: 1.5rem;
        margin-top: 1rem;
    }
    
    .docente-titulo {
        font-family: 'Orbitron', sans-serif;
        color: #00ffff;
        font-size: 1.5rem;
        letter-spacing: 3px;
        margin-bottom: 1rem;
        text-shadow: 0 0 15px #00ffff;
    }
    
    .metrica-docente {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 10px 15px;
        background: rgba(0,0,0,0.3);
        border-radius: 8px;
        margin-bottom: 8px;
        border-left: 3px solid #00ffff;
    }
    
    .metrica-label {
        color: #00ffff;
        font-family: 'Rajdhani', sans-serif;
        font-size: 0.95rem;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .metrica-valor {
        color: #fff;
        font-family: 'Orbitron', sans-serif;
        font-size: 1.3rem;
        font-weight: 700;
        text-shadow: 0 0 10px #00ffff;
    }
    
    .progreso-barra {
        width: 100%;
        height: 10px;
        background: rgba(0,255,255,0.1);
        border-radius: 5px;
        overflow: hidden;
        margin: 10px 0;
    }
    
    .progreso-fill {
        height: 100%;
        background: linear-gradient(90deg, #00ffff, #d4a574);
        box-shadow: 0 0 10px #00ffff;
        transition: width 0.5s ease;
    }
    
    .btn-accion {
        background: linear-gradient(135deg, #00ffff, #0080ff);
        color: #0a0e27;
        border: none;
        padding: 12px 30px;
        border-radius: 8px;
        font-family: 'Orbitron', sans-serif;
        font-weight: 700;
        letter-spacing: 2px;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 0 20px rgba(0,255,255,0.5);
        font-size: 1rem;
    }
    
    .btn-accion:hover {
        transform: translateY(-3px);
        box-shadow: 0 0 30px rgba(0,255,255,0.8);
    }
    
    .btn-accion:disabled {
        opacity: 0.5;
        cursor: not-allowed;
        transform: none;
    }
    
    .paso-indicador {
        display: flex;
        justify-content: center;
        gap: 10px;
        margin-bottom: 2rem;
    }
    
    .paso-dot {
        width: 12px;
        height: 12px;
        border-radius: 50%;
        background: rgba(0,255,255,0.2);
        border: 2px solid rgba(0,255,255,0.5);
        transition: all 0.3s ease;
    }
    
    .paso-dot.activo {
        background: #00ffff;
        box-shadow: 0 0 15px #00ffff;
        transform: scale(1.3);
    }
    
    .paso-dot.completado {
        background: #00ff00;
        border-color: #00ff00;
        box-shadow: 0 0 10px #00ff00;
    }
    
    .intro-texto {
        font-family: 'Rajdhani', sans-serif;
        color: #fff;
        font-size: 1.15rem;
        line-height: 1.6;
        text-align: center;
        margin: 1rem 0;
    }
    
    .intro-texto strong {
        color: #d4a574;
    }
    
    .historia-box {
        background: rgba(139,90,43,0.1);
        border: 1px solid rgba(205,133,63,0.4);
        border-radius: 10px;
        padding: 1rem;
        margin: 1rem 0;
        font-family: 'Rajdhani', sans-serif;
        color: #d4a574;
        font-size: 0.95rem;
        font-style: italic;
    }
</style>
""", unsafe_allow_html=True)

# ---------- HEADER PATRIMONIAL ----------
st.markdown("""
<div class="patrimonio-header">
    <div class="patrimonio-titulo">📚 La Alegría de Leer</div>
    <div class="patrimonio-subtitulo">Cartilla Patrimonial Colombiana · 1932</div>
    <div class="patrimonio-badge">PATRIMONIO EDUCATIVO</div>
</div>
""", unsafe_allow_html=True)

# ---------- INDICADOR DE PASOS ----------
pasos = ['intro', 'trazo', 'silaba', 'union', 'docente']
paso_actual = st.session_state.alegria_paso
paso_idx = pasos.index(paso_actual)

st.markdown('<div class="paso-indicador">', unsafe_allow_html=True)
for i, p in enumerate(pasos):
    clase = 'paso-dot'
    if i == paso_idx:
        clase += ' activo'
    elif i < paso_idx:
        clase += ' completado'
    st.markdown(f'<div class="{clase}"></div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="alegria-container">', unsafe_allow_html=True)

# ---------- PASO 1: INTRODUCCIÓN ----------
if paso_actual == 'intro':
    st.markdown("""
    <div class="intro-texto">
        <strong>Maestro, bienvenido a la experiencia.</strong><br><br>
        Esta es la cartilla que enseñó a leer a millones de colombianos desde 1932.<br>
        Hoy la traemos de vuelta: interactiva, con métricas pedagógicas, lista para el aula del siglo XXI.
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="historia-box">
        📖 <strong>La Alegría de Leer</strong> fue escrita por Evangelista Quintana en 1930. 
        Es considerada la cartilla escolar más difundida en la historia de Colombia y tiene estatus patrimonial. 
        Su método combina el global (centros de interés) con el silábico y fonético, 
        usando color rojo para resaltar sílabas y gradación del tamaño de letra según dificultad.
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="ejercicio-card">
        <div class="ejercicio-titulo">🎯 ¿Qué vas a experimentar?</div>
        <div class="ejercicio-instruccion">
            Vivirás 3 ejercicios que haría un niño de 6 años en ~10 minutos:<br><br>
            ✏️ <strong>Trazo de vocal</strong> — como los ejercicios de caligrafía de la cartilla<br>
            🔤 <strong>Formación de sílaba</strong> — consonante + vocal en rojo<br>
            🔗 <strong>Unión imagen-palabra</strong> — el método global por centros de interés
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col2:
        if st.button("🚀 COMENZAR EXPERIENCIA", use_container_width=True):
            st.session_state.alegria_paso = 'trazo'
            st.session_state.alegria_inicio = time.time()
            st.rerun()

# ---------- PASO 2: TRAZO DE VOCAL ----------
elif paso_actual == 'trazo':
    st.markdown("""
    <div class="ejercicio-card">
        <div class="ejercicio-titulo">✏️ EJERCICIO 1: TRAZO DE LA VOCAL "A"</div>
        <div class="ejercicio-instruccion">
            Como en la cartilla original: traza la letra con tu dedo o mouse siguiendo la guía. 
            Los niños de 1932 lo hacían con lápiz sobre papel. Hoy lo haces en pantalla.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Canvas de trazo interactivo
    canvas_html = """
    <div style="text-align:center;">
        <canvas id="trazoCanvas" class="canvas-trazo" width="400" height="300"></canvas>
        <br><br>
        <button id="btnLimpiar" style="background:rgba(0,255,255,0.1);border:2px solid #00ffff;color:#00ffff;padding:10px 20px;border-radius:8px;cursor:pointer;font-family:'Orbitron',sans-serif;letter-spacing:2px;">🔄 LIMPIAR</button>
        <button id="btnListo" style="background:linear-gradient(135deg,#00ffff,#0080ff);color:#0a0e27;border:none;padding:10px 20px;border-radius:8px;cursor:pointer;font-family:'Orbitron',sans-serif;font-weight:700;letter-spacing:2px;margin-left:10px;">✅ LISTO</button>
    </div>
    <script>
        const canvas = document.getElementById('trazoCanvas');
        const ctx = canvas.getContext('2d');
        let drawing = false;
        let lastX = 0, lastY = 0;
        let trazos = 0;
        
        // Dibujar guía de la "A"
        function dibujarGuia() {
            ctx.strokeStyle = 'rgba(205,133,63,0.3)';
            ctx.lineWidth = 2;
            ctx.setLineDash([10, 10]);
            ctx.font = '200px Playfair Display, serif';
            ctx.fillStyle = 'rgba(205,133,63,0.15)';
            ctx.textAlign = 'center';
            ctx.textBaseline = 'middle';
            ctx.fillText('A', canvas.width/2, canvas.height/2);
            ctx.setLineDash([]);
        }
        dibujarGuia();
        
        function getPos(e) {
            const rect = canvas.getBoundingClientRect();
            const clientX = e.touches ? e.touches[0].clientX : e.clientX;
            const clientY = e.touches ? e.touches[0].clientY : e.clientY;
            return {
                x: (clientX - rect.left) * (canvas.width / rect.width),
                y: (clientY - rect.top) * (canvas.height / rect.height)
            };
        }
        
        function startDraw(e) {
            e.preventDefault();
            drawing = true;
            const pos = getPos(e);
            lastX = pos.x; lastY = pos.y;
        }
        
        function draw(e) {
            if (!drawing) return;
            e.preventDefault();
            const pos = getPos(e);
            ctx.strokeStyle = '#00ffff';
            ctx.lineWidth = 8;
            ctx.lineCap = 'round';
            ctx.lineJoin = 'round';
            ctx.shadowBlur = 10;
            ctx.shadowColor = '#00ffff';
            ctx.beginPath();
            ctx.moveTo(lastX, lastY);
            ctx.lineTo(pos.x, pos.y);
            ctx.stroke();
            ctx.shadowBlur = 0;
            lastX = pos.x; lastY = pos.y;
            trazos++;
        }
        
        function stopDraw() { drawing = false; }
        
        canvas.addEventListener('mousedown', startDraw);
        canvas.addEventListener('mousemove', draw);
        canvas.addEventListener('mouseup', stopDraw);
        canvas.addEventListener('mouseout', stopDraw);
        canvas.addEventListener('touchstart', startDraw);
        canvas.addEventListener('touchmove', draw);
        canvas.addEventListener('touchend', stopDraw);
        
        document.getElementById('btnLimpiar').addEventListener('click', () => {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            dibujarGuia();
            trazos = 0;
        });
        
        document.getElementById('btnListo').addEventListener('click', () => {
            if (trazos > 10) {
                window.parent.postMessage({type: 'trazo_completado', trazos: trazos}, '*');
            } else {
                alert('Traza la letra con más detalle antes de continuar');
            }
        });
    </script>
    """
    st.components.v1.html(canvas_html, height=400)
    
    st.markdown("""
    <div class="historia-box">
        💡 <strong>Dato pedagógico:</strong> En la cartilla de 1932, el trazo de vocales era el primer ejercicio. 
        Se hacía con caligrafía guiada, empezando por vocales y luego consonantes. 
        El tamaño de la letra se graduaba: grande al inicio, más pequeño con la práctica.
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("◀ VOLVER", use_container_width=True):
            st.session_state.alegria_paso = 'intro'
            st.rerun()
    with col2:
        if st.button("SIGUIENTE EJERCICIO ▶", use_container_width=True):
            st.session_state.alegria_ejercicios['trazo']['completado'] = True
            st.session_state.alegria_ejercicios['trazo']['intentos'] += 1
            st.session_state.alegria_paso = 'silaba'
            st.rerun()

# ---------- PASO 3: FORMAR SÍLABA ----------
elif paso_actual == 'silaba':
    st.markdown("""
    <div class="ejercicio-card">
        <div class="ejercicio-titulo">🔤 EJERCICIO 2: FORMAR LA SÍLABA "MA"</div>
        <div class="ejercicio-instruccion">
            En la cartilla original, las sílabas se mostraban en <strong style="color:#ff4444;">color rojo</strong>. 
            Selecciona primero la consonante y luego la vocal para formar la sílaba.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Estado de la sílaba
    if 'silaba_consonante' not in st.session_state:
        st.session_state.silaba_consonante = None
    if 'silaba_vocal' not in st.session_state:
        st.session_state.silaba_vocal = None
    
    consonantes = ['M', 'P', 'S', 'L', 'T']
    vocales = ['a', 'e', 'i', 'o', 'u']
    
    # Mostrar sílaba formada
    silaba_formada = ""
    if st.session_state.silaba_consonante and st.session_state.silaba_vocal:
        silaba_formada = st.session_state.silaba_consonante + st.session_state.silaba_vocal
    
    st.markdown(f"""
    <div style="text-align:center;margin:2rem 0;">
        <div class="sílaba-box {'completa' if silaba_formada == 'Ma' else ''}">
            {silaba_formada if silaba_formada else '___'}
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<div style='text-align:center;margin-bottom:1rem;color:#00ffff;font-family:Orbitron,sans-serif;letter-spacing:2px;'>SELECCIONA LA CONSONANTE:</div>", unsafe_allow_html=True)
    st.markdown('<div style="text-align:center;">', unsafe_allow_html=True)
    for c in consonantes:
        clase = 'letra-btn'
        if st.session_state.silaba_consonante == c:
            clase += ' seleccionada'
        if st.button(c, key=f"consonante_{c}"):
            st.session_state.silaba_consonante = c
            st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("<div style='text-align:center;margin:1.5rem 0 1rem;color:#00ffff;font-family:Orbitron,sans-serif;letter-spacing:2px;'>SELECCIONA LA VOCAL:</div>", unsafe_allow_html=True)
    st.markdown('<div style="text-align:center;">', unsafe_allow_html=True)
    for v in vocales:
        clase = 'letra-btn'
        if st.session_state.silaba_vocal == v:
            clase += ' seleccionada'
        if st.button(v, key=f"vocal_{v}"):
            st.session_state.silaba_vocal = v
            st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)
    
    if silaba_formada == 'Ma':
        st.success("🎉 ¡Excelente! Formaste la sílaba MA. En la cartilla de 1932, esta era una de las primeras sílabas que aprendían los niños.")
    
    st.markdown("""
    <div class="historia-box">
        💡 <strong>Dato pedagógico:</strong> La cartilla usaba <strong style="color:#ff4444;">color rojo</strong> para resaltar las sílabas nuevas. 
        El método combinaba silábico (ma-me-mi-mo-mu) con global (la sílaba dentro de una palabra con sentido). 
        "Mamá" era una de las primeras palabras completas.
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("◀ VOLVER", use_container_width=True):
            st.session_state.alegria_paso = 'trazo'
            st.rerun()
    with col2:
        if st.button("🔄 REINICIAR", use_container_width=True):
            st.session_state.silaba_consonante = None
            st.session_state.silaba_vocal = None
            st.rerun()
    with col3:
        if st.button("SIGUIENTE EJERCICIO ▶", use_container_width=True):
            st.session_state.alegria_ejercicios['silaba']['completado'] = True
            st.session_state.alegria_ejercicios['silaba']['intentos'] += 1
            st.session_state.alegria_paso = 'union'
            st.rerun()

# ---------- PASO 4: UNIÓN IMAGEN-PALABRA ----------
elif paso_actual == 'union':
    st.markdown("""
    <div class="ejercicio-card">
        <div class="ejercicio-titulo">🔗 EJERCICIO 3: UNIR IMAGEN CON PALABRA</div>
        <div class="ejercicio-instruccion">
            El método global de la cartilla partía de "centros de interés": una idea completa antes que la sílaba. 
            Toca la imagen y luego la palabra correcta.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    if 'union_seleccion_img' not in st.session_state:
        st.session_state.union_seleccion_img = None
    if 'union_parejas' not in st.session_state:
        st.session_state.union_parejas = {
            'sol': False, 'casa': False, 'mama': False
        }
    
    parejas = [
        {'id': 'sol', 'emoji': '☀️', 'palabra': 'SOL', 'distractores': ['LUNA', 'ESTRELLA']},
        {'id': 'casa', 'emoji': '🏠', 'palabra': 'CASA', 'distractores': ['CAMA', 'CALLE']},
        {'id': 'mama', 'emoji': '👩', 'palabra': 'MAMÁ', 'distractores': ['PAPÁ', 'BEBÉ']}
    ]
    
    for p in parejas:
        if st.session_state.union_parejas[p['id']]:
            st.markdown(f"""
            <div class="union-item correcta">
                <span class="emoji-grande">{p['emoji']}</span>
                <span style="font-family:'Playfair Display',serif;font-size:1.8rem;color:#00ff00;text-shadow:0 0 10px #00ff00;">{p['palabra']}</span>
                <span style="margin-left:auto;color:#00ff00;font-size:1.5rem;">✅</span>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="union-item">
                <span class="emoji-grande">{p['emoji']}</span>
                <span style="font-family:'Rajdhani',sans-serif;color:#fff;font-size:1.1rem;">¿Cuál palabra es?</span>
            </div>
            """, unsafe_allow_html=True)
            
            opciones = [p['palabra']] + p['distractores']
            import random
            random.shuffle(opciones)
            
            cols = st.columns(3)
            for i, op in enumerate(opciones):
                with cols[i]:
                    if st.button(op, key=f"union_{p['id']}_{op}"):
                        if op == p['palabra']:
                            st.session_state.union_parejas[p['id']] = True
                            st.session_state.alegria_ejercicios['union']['intentos'] += 1
                        else:
                            st.error(f"❌ Intenta de nuevo. Pista: empieza con '{p['palabra'][0]}'")
                        st.rerun()
    
    todas_completas = all(st.session_state.union_parejas.values())
    
    if todas_completas:
        st.success("🎉 ¡Perfecto! Completaste el método global: imagen → palabra → significado. Así aprendían los niños de 1932.")
    
    st.markdown("""
    <div class="historia-box">
        💡 <strong>Dato pedagógico:</strong> El método global de la cartilla partía de una <strong>idea completa</strong> 
        (la imagen del sol) antes que la palabra "SOL", y antes que la sílaba "SO". 
        La razón: "una idea completa dice más a la razón del niño que una palabra, una sílaba o una letra".
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("◀ VOLVER", use_container_width=True):
            st.session_state.alegria_paso = 'silaba'
            st.rerun()
    with col2:
        if st.button("VER ANÁLISIS DOCENTE ▶", use_container_width=True):
            st.session_state.alegria_ejercicios['union']['completado'] = True
            st.session_state.alegria_paso = 'docente'
            st.rerun()

# ---------- PASO 5: PANEL DOCENTE ----------
elif paso_actual == 'docente':
    tiempo_total = 0
    if st.session_state.alegria_inicio:
        tiempo_total = int(time.time() - st.session_state.alegria_inicio)
    
    ejercicios_completados = sum(1 for e in st.session_state.alegria_ejercicios.values() if e['completado'])
    progreso = (ejercicios_completados / 3) * 100
    
    st.markdown(f"""
    <div class="docente-panel">
        <div class="docente-titulo">📊 ANÁLISIS PEDAGÓGICO PARA EL DOCENTE</div>
        
        <div class="metrica-docente">
            <span class="metrica-label">Tiempo total de interacción</span>
            <span class="metrica-valor">{tiempo_total} seg</span>
        </div>
        
        <div class="metrica-docente">
            <span class="metrica-label">Ejercicios completados</span>
            <span class="metrica-valor">{ejercicios_completados} / 3</span>
        </div>
        
        <div class="progreso-barra">
            <div class="progress-fill" style="width:{progreso}%"></div>
        </div>
        
        <div class="metrica-docente">
            <span class="metrica-label">Intentos en trazo</span>
            <span class="metrica-valor">{st.session_state.alegria_ejercicios['trazo']['intentos']}</span>
        </div>
        
        <div class="metrica-docente">
            <span class="metrica-label">Intentos en sílaba</span>
            <span class="metrica-valor">{st.session_state.alegria_ejercicios['silaba']['intentos']}</span>
        </div>
        
        <div class="metrica-docente">
            <span class="metrica-label">Intentos en unión</span>
            <span class="metrica-valor">{st.session_state.alegria_ejercicios['union']['intentos']}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="ejercicio-card" style="margin-top:1.5rem;">
        <div class="ejercicio-titulo">🎓 INTERPRETACIÓN PARA EL AULA</div>
        <div class="ejercicio-instruccion">
            <strong>Lo que acabas de vivir es lo que haría un niño de 6 años en ~10 minutos.</strong><br><br>
            📌 <strong>Trazo:</strong> desarrolla motricidad fina. Un niño promedio necesita 5-8 intentos.<br>
            📌 <strong>Sílaba:</strong> consolida la relación fonema-grafema. El color rojo (como en 1932) ayuda a focalizar.<br>
            📌 <strong>Unión imagen-palabra:</strong> construye significado antes que decodificación (método global).<br><br>
            <strong>Aplicación en tu aula:</strong> estos 3 ejercicios pueden hacerse en 15 minutos diarios 
            durante las primeras 8 semanas de alfabetización.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="historia-box">
        🏛️ <strong>Legado patrimonial:</strong> La Alegría de Leer (1932) de Evangelista Quintana 
        es la cartilla escolar más difundida en la historia de Colombia. Tiene estatus patrimonial 
        y fue usada por generaciones de maestros rurales y urbanos. Hoy la tecnología permite 
        preservar su metodología y llevarla al siglo XXI.
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔄 REPETIR EXPERIENCIA", use_container_width=True):
            st.session_state.alegria_paso = 'intro'
            st.session_state.alegria_inicio = None
            st.session_state.alegria_ejercicios = {
                'trazo': {'completado': False, 'intentos': 0, 'tiempo': 0},
                'silaba': {'completado': False, 'intentos': 0, 'tiempo': 0},
                'union': {'completado': False, 'intentos': 0, 'tiempo': 0}
            }
            st.session_state.silaba_consonante = None
            st.session_state.silaba_vocal = None
            st.session_state.union_parejas = {'sol': False, 'casa': False, 'mama': False}
            st.rerun()
    with col2:
        if st.button("🏠 VOLVER AL CARRUSEL", use_container_width=True):
            st.session_state.current_app = '03'
            st.rerun()

st.markdown('</div>', unsafe_allow_html=True)
