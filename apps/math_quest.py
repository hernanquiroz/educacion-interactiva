"""
Alegría de Leer Interactiva - Tarjeta 01
Vitrina patrimonial para maestros - Cartilla de 1932
Versión 100% interactiva con botones Streamlit nativos
"""
import streamlit as st
import time
import random

def render_app():
    # ========== ESTADO DE LA SESIÓN ==========
    if 'alegria_paso' not in st.session_state:
        st.session_state.alegria_paso = 'intro'
    if 'alegria_inicio' not in st.session_state:
        st.session_state.alegria_inicio = None
    if 'alegria_stats' not in st.session_state:
        st.session_state.alegria_stats = {
            'trazo_intentos': 0,
            'silaba_intentos': 0,
            'union_intentos': 0,
            'trazo_ok': False,
            'silaba_ok': False,
            'union_ok': False
        }
    if 'silaba_con' not in st.session_state:
        st.session_state.silaba_con = None
    if 'silaba_voc' not in st.session_state:
        st.session_state.silaba_voc = None
    if 'union_pares' not in st.session_state:
        st.session_state.union_pares = {'sol': False, 'casa': False, 'mama': False}
    if 'trazo_puntos' not in st.session_state:
        st.session_state.trazo_puntos = []

    # ========== CSS ==========
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700;900&family=Rajdhani:wght@300;400;500;700&family=Orbitron:wght@400;700;900&display=swap');
        
        .patrimonio-header {
            background: linear-gradient(135deg, rgba(139,90,43,0.2), rgba(205,133,63,0.1));
            border: 2px solid rgba(205,133,63,0.6);
            border-radius: 15px;
            padding: 1.5rem;
            margin-bottom: 1.5rem;
            text-align: center;
            box-shadow: 0 0 30px rgba(205,133,63,0.4);
        }
        
        .patrimonio-titulo {
            font-family: 'Playfair Display', serif;
            font-size: 2.5rem;
            font-weight: 900;
            color: #d4a574;
            text-shadow: 0 0 20px rgba(205,133,63,0.8);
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
            box-shadow: 0 0 15px rgba(205,133,63,0.6);
        }
        
        .ejercicio-card {
            background: rgba(0,255,255,0.05);
            border: 2px solid rgba(0,255,255,0.4);
            border-radius: 15px;
            padding: 1.5rem;
            margin-bottom: 1.5rem;
            box-shadow: 0 0 20px rgba(0,255,255,0.2);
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
            padding: 12px 18px;
            background: rgba(0,255,255,0.08);
            border-left: 4px solid #00ffff;
            border-radius: 5px;
            line-height: 1.5;
        }
        
        .historia-box {
            background: rgba(139,90,43,0.15);
            border: 1px solid rgba(205,133,63,0.5);
            border-radius: 10px;
            padding: 1rem 1.2rem;
            margin: 1rem 0;
            font-family: 'Rajdhani', sans-serif;
            color: #e8c9a0;
            font-size: 1rem;
            line-height: 1.5;
        }
        
        .historia-box strong {
            color: #d4a574;
        }
        
        .intro-texto {
            font-family: 'Rajdhani', sans-serif;
            color: #fff;
            font-size: 1.2rem;
            line-height: 1.6;
            text-align: center;
            margin: 1.5rem 0;
            padding: 1rem;
        }
        
        .intro-texto strong {
            color: #d4a574;
            font-size: 1.3rem;
        }
        
        .paso-indicador {
            display: flex;
            justify-content: center;
            gap: 12px;
            margin-bottom: 2rem;
        }
        
        .paso-dot {
            width: 14px;
            height: 14px;
            border-radius: 50%;
            background: rgba(0,255,255,0.2);
            border: 2px solid rgba(0,255,255,0.5);
            transition: all 0.3s ease;
        }
        
        .paso-dot.activo {
            background: #00ffff;
            box-shadow: 0 0 15px #00ffff;
            transform: scale(1.4);
        }
        
        .paso-dot.completado {
            background: #00ff00;
            border-color: #00ff00;
            box-shadow: 0 0 10px #00ff00;
        }
        
        .letra-btn-container {
            display: flex;
            justify-content: center;
            gap: 15px;
            flex-wrap: wrap;
            margin: 1rem 0;
        }
        
        .letra-display {
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 15px;
            margin: 2rem 0;
        }
        
        .letra-caja {
            width: 100px;
            height: 120px;
            background: rgba(0,255,255,0.1);
            border: 3px dashed rgba(0,255,255,0.5);
            border-radius: 12px;
            display: flex;
            justify-content: center;
            align-items: center;
            font-family: 'Playfair Display', serif;
            font-size: 3rem;
            font-weight: 900;
            color: #fff;
            text-shadow: 0 0 15px #00ffff;
        }
        
        .letra-caja.llena {
            border-style: solid;
            border-color: #00ffff;
            background: rgba(0,255,255,0.2);
            box-shadow: 0 0 25px rgba(0,255,255,0.6);
        }
        
        .letra-caja.roja {
            border-color: #ff4444;
            background: rgba(255,68,68,0.2);
            color: #ff6666;
            text-shadow: 0 0 15px #ff4444;
        }
        
        .union-item {
            display: flex;
            align-items: center;
            gap: 20px;
            padding: 15px 20px;
            background: rgba(0,255,255,0.05);
            border: 2px solid rgba(0,255,255,0.3);
            border-radius: 12px;
            margin-bottom: 12px;
        }
        
        .union-item.correcta {
            border-color: #00ff00;
            background: rgba(0,255,0,0.15);
            box-shadow: 0 0 20px rgba(0,255,0,0.5);
        }
        
        .emoji-grande {
            font-size: 3rem;
            filter: drop-shadow(0 0 10px rgba(0,255,255,0.5));
        }
        
        .docente-panel {
            background: linear-gradient(135deg, rgba(0,255,255,0.08), rgba(139,90,43,0.1));
            border: 2px solid rgba(0,255,255,0.5);
            border-radius: 15px;
            padding: 1.5rem;
            margin-top: 1rem;
            box-shadow: 0 0 30px rgba(0,255,255,0.3);
        }
        
        .docente-titulo {
            font-family: 'Orbitron', sans-serif;
            color: #00ffff;
            font-size: 1.5rem;
            letter-spacing: 3px;
            margin-bottom: 1.2rem;
            text-shadow: 0 0 15px #00ffff;
            text-align: center;
        }
        
        .metrica-docente {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 12px 18px;
            background: rgba(0,0,0,0.3);
            border-radius: 8px;
            margin-bottom: 10px;
            border-left: 4px solid #00ffff;
        }
        
        .metrica-label {
            color: #00ffff;
            font-family: 'Rajdhani', sans-serif;
            font-size: 1rem;
            text-transform: uppercase;
            letter-spacing: 1px;
        }
        
        .metrica-valor {
            color: #fff;
            font-family: 'Orbitron', sans-serif;
            font-size: 1.4rem;
            font-weight: 700;
            text-shadow: 0 0 10px #00ffff;
        }
        
        .progreso-barra {
            width: 100%;
            height: 12px;
            background: rgba(0,255,255,0.1);
            border-radius: 6px;
            overflow: hidden;
            margin: 15px 0;
            border: 1px solid rgba(0,255,255,0.3);
        }
        
        .progreso-fill {
            height: 100%;
            background: linear-gradient(90deg, #00ffff, #d4a574);
            box-shadow: 0 0 15px #00ffff;
            transition: width 0.8s ease;
        }
        
        .trazo-canvas-container {
            background: #fff;
            border: 3px solid #00ffff;
            border-radius: 12px;
            padding: 10px;
            margin: 1rem auto;
            max-width: 500px;
            box-shadow: 0 0 30px rgba(0,255,255,0.5);
        }
        
        .trazo-instruccion {
            text-align: center;
            color: #00ffff;
            font-family: 'Orbitron', sans-serif;
            font-size: 0.9rem;
            letter-spacing: 2px;
            margin-bottom: 10px;
        }
    </style>
    """, unsafe_allow_html=True)

    # ========== HEADER PATRIMONIAL ==========
    st.markdown("""
    <div class="patrimonio-header">
        <div class="patrimonio-titulo">📚 La Alegría de Leer</div>
        <div class="patrimonio-subtitulo">Cartilla Patrimonial Colombiana · 1932</div>
        <div class="patrimonio-badge">PATRIMONIO EDUCATIVO</div>
    </div>
    """, unsafe_allow_html=True)

    # ========== INDICADOR DE PASOS ==========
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

    # ========== PASO 1: INTRODUCCIÓN ==========
    if paso_actual == 'intro':
        st.markdown("""
        <div class="intro-texto">
            <strong>👨‍🏫 Maestro, bienvenido a la experiencia.</strong><br><br>
            Esta es la cartilla que enseñó a leer a millones de colombianos desde 1932.<br>
            Hoy la traemos de vuelta: <strong>interactiva</strong>, con métricas pedagógicas, 
            lista para el aula del siglo XXI.
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="historia-box">
            📖 <strong>La Alegría de Leer</strong> fue escrita por Evangelista Quintana en 1930. 
            Es considerada la cartilla escolar más difundida en la historia de Colombia y tiene 
            <strong>estatus patrimonial</strong>. Su método combina el global (centros de interés) 
            con el silábico y fonético, usando <strong style="color:#ff6666;">color rojo</strong> 
            para resaltar sílabas y gradación del tamaño de letra según dificultad.
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="ejercicio-card">
            <div class="ejercicio-titulo">🎯 ¿Qué vas a experimentar?</div>
            <div class="ejercicio-instruccion">
                Vivirás <strong>3 ejercicios interactivos</strong> que haría un niño de 6 años en ~10 minutos:<br><br>
                ✏️ <strong>Ejercicio 1 — Trazo de vocal:</strong> toca los puntos en orden para formar la letra "A"<br>
                🔤 <strong>Ejercicio 2 — Formación de sílaba:</strong> selecciona consonante + vocal en rojo<br>
                🔗 <strong>Ejercicio 3 — Unión imagen-palabra:</strong> método global por centros de interés
            </div>
        </div>
        """, unsafe_allow_html=True)

        if st.button("🚀 COMENZAR EXPERIENCIA", use_container_width=True, type="primary"):
            st.session_state.alegria_paso = 'trazo'
            st.session_state.alegria_inicio = time.time()
            st.rerun()

    # ========== PASO 2: TRAZO INTERACTIVO ==========
    elif paso_actual == 'trazo':
        st.markdown("""
        <div class="ejercicio-card">
            <div class="ejercicio-titulo">✏️ EJERCICIO 1: TRAZO DE LA VOCAL "A"</div>
            <div class="ejercicio-instruccion">
                En la cartilla de 1932, los niños trazaban letras siguiendo guías. 
                <strong>Toca los 5 puntos en orden</strong> (de arriba hacia abajo) para formar la letra A.
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Canvas de trazo por puntos
        puntos_A = [
            {'id': 1, 'x': 50, 'y': 10, 'label': '1'},   # arriba
            {'id': 2, 'x': 10, 'y': 90, 'label': '2'},   # abajo izquierda
            {'id': 3, 'x': 50, 'y': 50, 'label': '3'},   # medio (cruce)
            {'id': 4, 'x': 90, 'y': 90, 'label': '4'},   # abajo derecha
            {'id': 5, 'x': 30, 'y': 50, 'label': '5'},   # barra horizontal izq
        ]

        st.markdown('<div class="trazo-canvas-container">', unsafe_allow_html=True)
        st.markdown('<div class="trazo-instruccion">TOCA LOS PUNTOS EN ORDEN: 1 → 2 → 3 → 4 → 5</div>', unsafe_allow_html=True)

        # Mostrar puntos como botones en grid
        cols_puntos = st.columns(5)
        for i, punto in enumerate(puntos_A):
            with cols_puntos[i]:
                tocado = (i + 1) <= len(st.session_state.trazo_puntos)
                label = f"✅ {punto['label']}" if tocado else punto['label']
                if st.button(label, key=f"punto_{punto['id']}", use_container_width=True):
                    if (i + 1) == len(st.session_state.trazo_puntos) + 1:
                        st.session_state.trazo_puntos.append(punto['id'])
                        st.session_state.alegria_stats['trazo_intentos'] += 1
                        if len(st.session_state.trazo_puntos) == 5:
                            st.session_state.alegria_stats['trazo_ok'] = True
                        st.rerun()
                    else:
                        st.warning(f"⚠️ Debes tocar el punto {len(st.session_state.trazo_puntos) + 1} primero")

        st.markdown('</div>', unsafe_allow_html=True)

        # Mostrar progreso del trazo
        progreso_trazo = len(st.session_state.trazo_puntos) / 5
        st.markdown(f"""
        <div class="progreso-barra">
            <div class="progreso-fill" style="width:{progreso_trazo * 100}%"></div>
        </div>
        """, unsafe_allow_html=True)
        st.caption(f"Puntos tocados: {len(st.session_state.trazo_puntos)} / 5")

        if st.session_state.alegria_stats['trazo_ok']:
            st.success("🎉 ¡Excelente! Trazaste la letra A correctamente. Así aprendían los niños de 1932.")

        st.markdown("""
        <div class="historia-box">
            💡 <strong>Dato pedagógico:</strong> En la cartilla de 1932, el trazo de vocales era el 
            primer ejercicio. Se hacía con caligrafía guiada, empezando por vocales y luego consonantes. 
            El tamaño de la letra se graduaba: grande al inicio, más pequeño con la práctica.
        </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            if st.button("◀ VOLVER AL INICIO", use_container_width=True):
                st.session_state.alegria_paso = 'intro'
                st.session_state.trazo_puntos = []
                st.rerun()
        with col2:
            if st.button("SIGUIENTE EJERCICIO ▶", use_container_width=True, type="primary"):
                st.session_state.alegria_paso = 'silaba'
                st.rerun()

    # ========== PASO 3: FORMAR SÍLABA ==========
    elif paso_actual == 'silaba':
        st.markdown("""
        <div class="ejercicio-card">
            <div class="ejercicio-titulo">🔤 EJERCICIO 2: FORMAR LA SÍLABA "MA"</div>
            <div class="ejercicio-instruccion">
                En la cartilla original, las sílabas se mostraban en <strong style="color:#ff6666;">color rojo</strong>. 
                Selecciona primero la consonante <strong>M</strong> y luego la vocal <strong>a</strong> 
                para formar la sílaba.
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Mostrar sílaba formada
        silaba_texto = ""
        if st.session_state.silaba_con and st.session_state.silaba_voc:
            silaba_texto = st.session_state.silaba_con + st.session_state.silaba_voc

        st.markdown('<div class="letra-display">', unsafe_allow_html=True)
        
        clase_con = 'letra-caja llena' if st.session_state.silaba_con else 'letra-caja'
        st.markdown(f'<div class="{clase_con}">{st.session_state.silaba_con or "?"}</div>', unsafe_allow_html=True)
        
        st.markdown('<div style="font-size:2rem;color:#00ffff;align-self:center;">+</div>', unsafe_allow_html=True)
        
        clase_voc = 'letra-caja llena roja' if st.session_state.silaba_voc else 'letra-caja'
        st.markdown(f'<div class="{clase_voc}">{st.session_state.silaba_voc or "?"}</div>', unsafe_allow_html=True)
        
        st.markdown('<div style="font-size:2rem;color:#00ffff;align-self:center;">=</div>', unsafe_allow_html=True)
        
        clase_final = 'letra-caja llena' if silaba_texto == 'Ma' else 'letra-caja'
        st.markdown(f'<div class="{clase_final}">{silaba_texto or "___"}</div>', unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)

        # Consonantes
        st.markdown("<div style='text-align:center;color:#00ffff;font-family:Orbitron,sans-serif;letter-spacing:2px;margin:1rem 0;'>SELECCIONA LA CONSONANTE:</div>", unsafe_allow_html=True)
        consonantes = ['M', 'P', 'S', 'L', 'T']
        cols_con = st.columns(5)
        for i, c in enumerate(consonantes):
            with cols_con[i]:
                if st.button(c, key=f"con_{c}", use_container_width=True):
                    st.session_state.silaba_con = c
                    st.session_state.alegria_stats['silaba_intentos'] += 1
                    st.rerun()

        # Vocales
        st.markdown("<div style='text-align:center;color:#00ffff;font-family:Orbitron,sans-serif;letter-spacing:2px;margin:1rem 0;'>SELECCIONA LA VOCAL:</div>", unsafe_allow_html=True)
        vocales = ['a', 'e', 'i', 'o', 'u']
        cols_voc = st.columns(5)
        for i, v in enumerate(vocales):
            with cols_voc[i]:
                if st.button(v, key=f"voc_{v}", use_container_width=True):
                    st.session_state.silaba_voc = v
                    st.session_state.alegria_stats['silaba_intentos'] += 1
                    if st.session_state.silaba_con == 'M' and v == 'a':
                        st.session_state.alegria_stats['silaba_ok'] = True
                    st.rerun()

        if st.session_state.alegria_stats['silaba_ok']:
            st.success("🎉 ¡Perfecto! Formaste la sílaba MA. En la cartilla de 1932, esta era una de las primeras sílabas. La vocal se mostraba en ROJO.")

        st.markdown("""
        <div class="historia-box">
            💡 <strong>Dato pedagógico:</strong> La cartilla usaba <strong style="color:#ff6666;">color rojo</strong> 
            para resaltar las sílabas nuevas. El método combinaba silábico (ma-me-mi-mo-mu) con global 
            (la sílaba dentro de una palabra con sentido). "Mamá" era una de las primeras palabras completas.
        </div>
        """, unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("◀ VOLVER", use_container_width=True):
                st.session_state.alegria_paso = 'trazo'
                st.rerun()
        with col2:
            if st.button("🔄 REINICIAR", use_container_width=True):
                st.session_state.silaba_con = None
                st.session_state.silaba_voc = None
                st.session_state.alegria_stats['silaba_ok'] = False
                st.rerun()
        with col3:
            if st.button("SIGUIENTE EJERCICIO ▶", use_container_width=True, type="primary"):
                st.session_state.alegria_paso = 'union'
                st.rerun()

    # ========== PASO 4: UNIÓN IMAGEN-PALABRA ==========
    elif paso_actual == 'union':
        st.markdown("""
        <div class="ejercicio-card">
            <div class="ejercicio-titulo">🔗 EJERCICIO 3: UNIR IMAGEN CON PALABRA</div>
            <div class="ejercicio-instruccion">
                El método global de la cartilla partía de "centros de interés": una idea completa 
                antes que la sílaba. Toca la palabra correcta para cada imagen.
            </div>
        </div>
        """, unsafe_allow_html=True)

        parejas = [
            {'id': 'sol', 'emoji': '☀️', 'palabra': 'SOL', 'distractores': ['LUNA', 'ESTRELLA']},
            {'id': 'casa', 'emoji': '🏠', 'palabra': 'CASA', 'distractores': ['CAMA', 'CALLE']},
            {'id': 'mama', 'emoji': '👩', 'palabra': 'MAMÁ', 'distractores': ['PAPÁ', 'BEBÉ']}
        ]

        for p in parejas:
            if st.session_state.union_pares[p['id']]:
                st.markdown(f"""
                <div class="union-item correcta">
                    <span class="emoji-grande">{p['emoji']}</span>
                    <span style="font-family:'Playfair Display',serif;font-size:2rem;color:#00ff00;text-shadow:0 0 10px #00ff00;margin-left:15px;">{p['palabra']}</span>
                    <span style="margin-left:auto;color:#00ff00;font-size:1.8rem;">✅</span>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="union-item">
                    <span class="emoji-grande">{p['emoji']}</span>
                    <span style="font-family:'Rajdhani',sans-serif;color:#fff;font-size:1.2rem;margin-left:15px;">¿Cuál palabra es?</span>
                </div>
                """, unsafe_allow_html=True)

                opciones = [p['palabra']] + p['distractores']
                random.shuffle(opciones)

                cols_op = st.columns(3)
                for i, op in enumerate(opciones):
                    with cols_op[i]:
                        if st.button(op, key=f"union_{p['id']}_{op}", use_container_width=True):
                            if op == p['palabra']:
                                st.session_state.union_pares[p['id']] = True
                                st.session_state.alegria_stats['union_intentos'] += 1
                                if all(st.session_state.union_pares.values()):
                                    st.session_state.alegria_stats['union_ok'] = True
                                st.rerun()
                            else:
                                st.session_state.alegria_stats['union_intentos'] += 1
                                st.error(f"❌ No es '{op}'. Pista: empieza con '{p['palabra'][0]}'")

        if st.session_state.alegria_stats['union_ok']:
            st.success("🎉 ¡Perfecto! Completaste el método global: imagen → palabra → significado. Así aprendían los niños de 1932.")

        st.markdown("""
        <div class="historia-box">
            💡 <strong>Dato pedagógico:</strong> El método global de la cartilla partía de una 
            <strong>idea completa</strong> (la imagen del sol) antes que la palabra "SOL", y antes 
            que la sílaba "SO". La razón: <em>"una idea completa dice más a la razón del niño que 
            una palabra, una sílaba o una letra"</em>.
        </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            if st.button("◀ VOLVER", use_container_width=True):
                st.session_state.alegria_paso = 'silaba'
                st.rerun()
        with col2:
            if st.button("VER ANÁLISIS DOCENTE ▶", use_container_width=True, type="primary"):
                st.session_state.alegria_paso = 'docente'
                st.rerun()

    # ========== PASO 5: PANEL DOCENTE ==========
    elif paso_actual == 'docente':
        tiempo_total = 0
        if st.session_state.alegria_inicio:
            tiempo_total = int(time.time() - st.session_state.alegria_inicio)

        ejercicios_ok = sum([
            st.session_state.alegria_stats['trazo_ok'],
            st.session_state.alegria_stats['silaba_ok'],
            st.session_state.alegria_stats['union_ok']
        ])
        progreso = (ejercicios_ok / 3) * 100

        st.markdown(f"""
        <div class="docente-panel">
            <div class="docente-titulo">📊 ANÁLISIS PEDAGÓGICO PARA EL DOCENTE</div>
            
            <div class="metrica-docente">
                <span class="metrica-label">⏱️ Tiempo total de interacción</span>
                <span class="metrica-valor">{tiempo_total} seg</span>
            </div>
            
            <div class="metrica-docente">
                <span class="metrica-label">✅ Ejercicios completados</span>
                <span class="metrica-valor">{ejercicios_ok} / 3</span>
            </div>
            
            <div class="progreso-barra">
                <div class="progreso-fill" style="width:{progreso}%"></div>
            </div>
            
            <div class="metrica-docente">
                <span class="metrica-label">✏️ Intentos en trazo</span>
                <span class="metrica-valor">{st.session_state.alegria_stats['trazo_intentos']}</span>
            </div>
            
            <div class="metrica-docente">
                <span class="metrica-label">🔤 Intentos en sílaba</span>
                <span class="metrica-valor">{st.session_state.alegria_stats['silaba_intentos']}</span>
            </div>
            
            <div class="metrica-docente">
                <span class="metrica-label">🔗 Intentos en unión</span>
                <span class="metrica-valor">{st.session_state.alegria_stats['union_intentos']}</span>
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
                st.session_state.alegria_stats = {
                    'trazo_intentos': 0,
                    'silaba_intentos': 0,
                    'union_intentos': 0,
                    'trazo_ok': False,
                    'silaba_ok': False,
                    'union_ok': False
                }
                st.session_state.silaba_con = None
                st.session_state.silaba_voc = None
                st.session_state.union_pares = {'sol': False, 'casa': False, 'mama': False}
                st.session_state.trazo_puntos = []
                st.rerun()
        with col2:
            if st.button("🏠 VOLVER AL CARRUSEL", use_container_width=True):
                st.session_state.current_app = '03'
                st.rerun()
