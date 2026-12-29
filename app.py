import streamlit as st
import json

st.set_page_config(
    page_title="Plataforma Educativa IA",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ========== ESTADO ==========
if 'metrics' not in st.session_state:
    st.session_state.metrics = {
        '01': {'name': 'Alegría de Leer', 'visits': 0},
        '02': {'name': 'Puzzle Numerico', 'visits': 0},
        '03': {'name': 'Tutor IA', 'visits': 0},
        '04': {'name': 'Quiz Challenge', 'visits': 0},
        '05': {'name': 'Visualizador 3D', 'visits': 0},
        '06': {'name': 'Code Playground', 'visits': 0},
        '07': {'name': 'Physics Lab', 'visits': 0},
        '08': {'name': 'Geo Explorer', 'visits': 0},
        '09': {'name': 'Bio Simulator', 'visits': 0},
        '10': {'name': 'Astro Quest', 'visits': 0}
    }
if 'current_app' not in st.session_state:
    st.session_state.current_app = '03'
if 'last_opened' not in st.session_state:
    st.session_state.last_opened = None

# ========== LEER QUERY PARAMS (compatible Streamlit 1.69) ==========
def get_query_param(key):
    """Lee query param de forma compatible con Streamlit 1.35+"""
    try:
        val = st.query_params.get(key)
        if isinstance(val, list):
            return val[0] if val else None
        return val
    except:
        return None

app_from_url = get_query_param('app')
r1_from_url = get_query_param('r1')
r2_from_url = get_query_param('r2')

r1 = int(r1_from_url) if r1_from_url else 0
r2 = int(r2_from_url) if r2_from_url else 0

# Si viene app desde URL, cambiar y contar visita
if app_from_url and app_from_url in st.session_state.metrics:
    if app_from_url != st.session_state.last_opened:
        st.session_state.current_app = app_from_url
        st.session_state.metrics[app_from_url]['visits'] += 1
        st.session_state.last_opened = app_from_url

# ========== CSS ==========
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;400;500;700&display=swap');
    html { font-size: 16px; }
    .stApp { background: linear-gradient(135deg, #0a0e27 0%, #1a1f3a 50%, #0f3460 100%); }
    .block-container { padding-top: 0.5rem !important; padding-bottom: 0.8rem !important; }
    [data-testid="stHeader"] { background: transparent; }
    .main-title { font-family: 'Orbitron', sans-serif; font-size: clamp(1.5rem, 4vw, 3rem); font-weight: 900; text-align: center; color: #00ffff; text-shadow: 0 0 20px #00ffff, 0 0 40px #00ffff; letter-spacing: 0.3em; margin: 0.3rem 0 0.6rem; animation: glow 2s ease-in-out infinite alternate; }
    @keyframes glow { from { text-shadow: 0 0 10px #00ffff, 0 0 20px #00ffff; } to { text-shadow: 0 0 30px #00ffff, 0 0 50px #00ffff, 0 0 70px #00ffff; } }
    .metrics-panel { background: rgba(0, 255, 255, 0.05); border: 2px solid rgba(0, 255, 255, 0.3); border-radius: 15px; padding: clamp(0.8rem, 2vw, 1.5rem); backdrop-filter: blur(10px); box-shadow: 0 0 30px rgba(0, 255, 255, 0.2); }
    .metric-title { font-family: 'Orbitron', sans-serif; color: #00ffff; text-align: center; font-size: clamp(1rem, 2.5vw, 1.5rem); letter-spacing: 3px; margin-bottom: 0.8rem; text-shadow: 0 0 10px #00ffff; }
    .metric-item { background: rgba(0, 255, 255, 0.05); border-left: 3px solid #00ffff; padding: clamp(0.5rem, 1.5vw, 0.8rem); margin-bottom: 0.6rem; border-radius: 8px; transition: all 0.3s ease; }
    .metric-item:hover { background: rgba(0, 255, 255, 0.1); transform: translateX(5px); }
    .metric-label { color: #00ffff; font-size: clamp(0.7rem, 1.2vw, 0.85rem); text-transform: uppercase; letter-spacing: 1px; font-family: 'Rajdhani', sans-serif; }
    .metric-value { color: #fff; font-size: clamp(1.2rem, 2.5vw, 1.8rem); font-weight: bold; text-shadow: 0 0 10px #00ffff; font-family: 'Orbitron', sans-serif; }
    .progress-bar { width: 100%; height: clamp(5px, 1vw, 8px); background: rgba(0, 255, 255, 0.1); border-radius: 4px; overflow: hidden; margin-top: 0.4rem; }
    .progress-fill { height: 100%; background: linear-gradient(90deg, #00ffff, #0080ff); box-shadow: 0 0 10px #00ffff; transition: width 0.5s ease; }
    .footer { text-align: center; color: rgba(0, 255, 255, 0.6); font-family: 'Rajdhani', sans-serif; padding: clamp(0.8rem, 2vw, 1.5rem); letter-spacing: 2px; }
    .app-selector { display: flex; flex-wrap: wrap; gap: 10px; justify-content: center; margin: 1rem 0; }
    .app-selector button { background: rgba(0,255,255,0.1); border: 2px solid #00ffff; color: #00ffff; padding: 8px 16px; border-radius: 8px; font-family: 'Orbitron', sans-serif; font-size: 0.85rem; cursor: pointer; transition: all 0.3s; }
    .app-selector button:hover { background: rgba(0,255,255,0.3); transform: translateY(-2px); }
    .app-selector button.active { background: linear-gradient(135deg, #00ffff, #0080ff); color: #0a0e27; box-shadow: 0 0 20px rgba(0,255,255,0.6); }
    @media (max-width: 768px) { .main-title { font-size: 1.5rem; letter-spacing: 0.15em; } .metrics-panel { padding: 0.8rem; } }
    @media (min-width: 769px) and (max-width: 1024px) { .main-title { font-size: 2rem; } }
    @media (min-width: 1025px) and (max-width: 1919px) { .main-title { font-size: 2.5rem; } }
    @media (min-width: 1920px) { html { font-size: 18px; } .main-title { font-size: 3rem; } }
    @media (min-width: 2560px) { html { font-size: 22px; } .main-title { font-size: 3.5rem; } }
    @media (min-width: 3840px) { html { font-size: 28px; } .main-title { font-size: 4rem; } }
</style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="main-title">PLATAFORMA EDUCATIVA IA</h1>', unsafe_allow_html=True)

# ========== DATOS CARRUSEL ==========
ROW1 = [["01", "Alegría de Leer"], ["02", "Puzzle Numerico"], ["03", "Tutor IA"], ["04", "Quiz Challenge"], ["05", "Visualizador 3D"]]
ROW2 = [["06", "Code Playground"], ["07", "Physics Lab"], ["08", "Geo Explorer"], ["09", "Bio Simulator"], ["10", "Astro Quest"]]

# ========== CARRUSEL HTML ==========
carrusel_html = """
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
    html, body { background: transparent; margin: 0; padding: 0; font-family: 'Rajdhani', Arial, sans-serif; overflow: hidden; box-sizing: border-box; }
    *, *::before, *::after { box-sizing: border-box; }
    .section-label { color: #00ffff; font-family: 'Orbitron', Arial, sans-serif; letter-spacing: 3px; font-size: clamp(0.7rem, 1.5vw, 0.95rem); margin: 4px 0 2px; text-shadow: 0 0 10px #00ffff; }
    .track { position: relative; width: 100%; height: 200px; perspective: 1400px; perspective-origin: 50% 50%; }
    .c-card { position: absolute; top: 50%; left: 50%; width: 130px; height: 165px; margin: -82px 0 0 -65px; background: linear-gradient(135deg, rgba(0,255,255,0.14), rgba(0,100,255,0.14)); border: 2px solid rgba(0,255,255,0.4); border-radius: 14px; box-shadow: 0 0 22px rgba(0,255,255,0.3), inset 0 0 22px rgba(0,255,255,0.08); display: flex; flex-direction: column; justify-content: center; align-items: center; transition: transform 0.6s cubic-bezier(0.34,1.56,0.64,1), opacity 0.6s ease, box-shadow 0.6s ease; transform-style: preserve-3d; cursor: pointer; opacity: 1; }
    .c-card::before { content:''; position:absolute; inset:7px; border:1px solid rgba(0,255,255,0.25); border-radius:10px; pointer-events:none; }
    .c-num { font-family:'Orbitron', Arial, sans-serif; font-size: clamp(1.5rem, 3vw, 2.2rem); font-weight:900; color:#00ffff; text-shadow:0 0 18px #00ffff; }
    .c-name { color:#fff; font-size: clamp(0.7rem, 1.2vw, 0.9rem); letter-spacing:1px; margin-top:4px; text-align:center; padding:0 6px; }
    .c-card.center { border-color:#00ffff; box-shadow:0 0 50px rgba(0,255,255,0.75), inset 0 0 35px rgba(0,255,255,0.2); }
    .c-open { margin-top:8px; background:linear-gradient(135deg,#00ffff,#0080ff); color:#06121f; border:none; border-radius:8px; padding: 5px 12px; font-family:'Orbitron', Arial, sans-serif; font-weight:700; letter-spacing:2px; cursor:pointer; box-shadow:0 0 18px rgba(0,255,255,0.8); font-size: clamp(0.65rem, 1vw, 0.8rem); opacity:0; transform:translateY(10px); transition:all 0.4s ease; pointer-events:none; }
    .c-card.center .c-open { opacity:1; transform:translateY(0); pointer-events:auto; }
    .c-open:hover { box-shadow:0 0 30px rgba(0,255,255,1); transform:scale(1.08); }
    .nav { display:flex; justify-content:center; align-items:center; gap: clamp(12px, 2vw, 18px); margin:2px 0 4px; }
    .nav-btn { background:rgba(0,255,255,0.08); border:2px solid #00ffff; color:#00ffff; width: clamp(30px, 5vw, 38px); height: clamp(30px, 5vw, 38px); border-radius:50%; font-size: clamp(0.9rem, 1.5vw, 1.1rem); cursor:pointer; transition:all 0.25s ease; }
    .nav-btn:hover { background:rgba(0,255,255,0.3); box-shadow:0 0 18px rgba(0,255,255,0.6); transform:scale(1.1); }
    .dots { display:flex; gap: clamp(5px, 1vw, 8px); }
    .dot { width: clamp(6px, 1vw, 9px); height: clamp(6px, 1vw, 9px); border-radius:50%; background:rgba(0,255,255,0.25); transition:all 0.3s ease; }
    .dot.on { background:#00ffff; box-shadow:0 0 12px #00ffff; transform:scale(1.4); }
    @media (max-width: 600px) { .track { height: 140px; } .c-card { width: 90px; height: 120px; margin: -60px 0 0 -45px; } .c-num { font-size: 1.4rem; } .c-name { font-size: 0.65rem; } .c-open { padding: 4px 8px; font-size: 0.6rem; } .nav-btn { width: 28px; height: 28px; font-size: 0.8rem; } }
    @media (min-width: 601px) and (max-width: 1024px) { .track { height: 170px; } .c-card { width: 115px; height: 145px; margin: -72px 0 0 -57px; } }
    @media (min-width: 1025px) and (max-width: 1919px) { .track { height: 200px; } .c-card { width: 130px; height: 165px; margin: -82px 0 0 -65px; } }
    @media (min-width: 1920px) { .track { height: 230px; } .c-card { width: 155px; height: 195px; margin: -97px 0 0 -77px; } .c-num { font-size: 2.5rem; } }
    @media (min-width: 2560px) { .track { height: 280px; } .c-card { width: 190px; height: 240px; margin: -120px 0 0 -95px; } .c-num { font-size: 3rem; } .c-name { font-size: 1.1rem; } }
    @media (min-width: 3840px) { .track { height: 380px; } .c-card { width: 260px; height: 330px; margin: -165px 0 0 -130px; } .c-num { font-size: 4rem; } .c-name { font-size: 1.4rem; } .c-open { font-size: 1rem; padding: 10px 20px; } }
</style>
</head>
<body>
    <div class="section-label">◈ APLICACIONES 01 — 05</div>
    <div class="track" id="track1"></div>
    <div class="nav">
        <button class="nav-btn" onclick="rotate(1,-1)">◀</button>
        <div class="dots" id="dots1"></div>
        <button class="nav-btn" onclick="rotate(1,1)">▶</button>
    </div>
    <div class="section-label">◈ APLICACIONES 06 — 10</div>
    <div class="track" id="track2"></div>
    <div class="nav">
        <button class="nav-btn" onclick="rotate(2,-1)">◀</button>
        <div class="dots" id="dots2"></div>
        <button class="nav-btn" onclick="rotate(2,1)">▶</button>
    </div>
<script>
    const ROW1 = __ROW1__;
    const ROW2 = __ROW2__;
    let idx1 = __R1__, idx2 = __R2__;
    const N = 5;
    function build(trackId, data) {
        const track = document.getElementById(trackId);
        if (!track) return;
        track.innerHTML = '';
        data.forEach((item, i) => {
            const card = document.createElement('div');
            card.className = 'c-card';
            card.innerHTML = '<div class="c-num">' + item[0] + '</div><div class="c-name">' + item[1] + '</div><button class="c-open">🚀 ABRIR</button>';
            card.querySelector('.c-open').addEventListener('click', function(e){
                e.stopPropagation();
                openApp(item[0]);
            });
            card.addEventListener('click', function(){
                if (trackId === 'track1') idx1 = i; else idx2 = i;
                layout();
            });
            track.appendChild(card);
        });
    }
    function layout() {
        ['track1','track2'].forEach((tid, t) => {
            const track = document.getElementById(tid);
            if (!track) return;
            const active = (t === 0) ? idx1 : idx2;
            const cards = track.querySelectorAll('.c-card');
            const w = track.offsetWidth || 600;
            const step = Math.min(w * 0.26, 150);
            cards.forEach((card, i) => {
                let off = i - active;
                if (off > N/2) off -= N;
                if (off < -N/2) off += N;
                const scale = Math.max(0.55, 1 - Math.abs(off) * 0.16);
                const tx = off * step;
                const ry = off * -22;
                const tz = Math.abs(off) * -80;
                const op = Math.max(0.2, 1 - Math.abs(off) * 0.3);
                const z = 100 - Math.abs(off) * 10;
                card.style.transform = 'translateX(' + tx + 'px) translateZ(' + tz + 'px) rotateY(' + ry + 'deg) scale(' + scale + ')';
                card.style.opacity = op;
                card.style.zIndex = z;
                if (off === 0) card.classList.add('center');
                else card.classList.remove('center');
            });
        });
        renderDots('dots1', idx1);
        renderDots('dots2', idx2);
    }
    function renderDots(id, active) {
        const el = document.getElementById(id);
        if (!el) return;
        el.innerHTML = '';
        for (let i = 0; i < N; i++) {
            const d = document.createElement('div');
            d.className = 'dot' + (i === active ? ' on' : '');
            el.appendChild(d);
        }
    }
    function rotate(track, dir) {
        if (track === 1) idx1 = (idx1 + dir + N) % N;
        else idx2 = (idx2 + dir + N) % N;
        layout();
    }
    function openApp(id) {
        // Método 1: postMessage al padre (Streamlit)
        try {
            window.parent.postMessage({type: 'open_app', appId: id, r1: idx1, r2: idx2}, '*');
        } catch(e) {}
        // Método 2: redirección directa (fallback)
        try {
            const currentUrl = new URL(window.location.href);
            const baseUrl = currentUrl.origin + currentUrl.pathname;
            window.top.location.href = baseUrl + '?app=' + id + '&r1=' + idx1 + '&r2=' + idx2;
        } catch(e) {
            window.location.href = '?app=' + id + '&r1=' + idx1 + '&r2=' + idx2;
        }
    }
    function init() {
        build('track1', ROW1);
        build('track2', ROW2);
        layout();
        setTimeout(layout, 150);
        setTimeout(layout, 500);
    }
    if (document.readyState === 'complete' || document.readyState === 'interactive') { init(); }
    else { window.addEventListener('DOMContentLoaded', init); }
    window.addEventListener('resize', layout);
</script>
</body>
</html>
"""

carrusel_html = (carrusel_html
                 .replace('__ROW1__', json.dumps(ROW1))
                 .replace('__ROW2__', json.dumps(ROW2))
                 .replace('__R1__', str(r1))
                 .replace('__R2__', str(r2)))

# ========== LAYOUT ==========
col_carrusel, col_metrics = st.columns([2.1, 1])

with col_carrusel:
    st.components.v1.html(carrusel_html, height=555, scrolling=False)
    
    # Botones de respaldo (por si el iframe no comunica bien)
    st.markdown("### 🎯 Selección rápida de aplicación", unsafe_allow_html=True)
    st.markdown('<div class="app-selector">', unsafe_allow_html=True)
    cols_btn = st.columns(5)
    for i, col in enumerate(cols_btn):
        with col:
            app_num = f"{i+1:02d}"
            active_class = "active" if st.session_state.current_app == app_num else ""
            if st.button(f"{app_num}\n{st.session_state.metrics[app_num]['name']}", key=f"btn_{app_num}", use_container_width=True):
                st.session_state.current_app = app_num
                st.session_state.metrics[app_num]['visits'] += 1
                st.session_state.last_opened = app_num
                st.rerun()
    
    cols_btn2 = st.columns(5)
    for i, col in enumerate(cols_btn2):
        with col:
            app_num = f"{i+6:02d}"
            active_class = "active" if st.session_state.current_app == app_num else ""
            if st.button(f"{app_num}\n{st.session_state.metrics[app_num]['name']}", key=f"btn_{app_num}", use_container_width=True):
                st.session_state.current_app = app_num
                st.session_state.metrics[app_num]['visits'] += 1
                st.session_state.last_opened = app_num
                st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

with col_metrics:
    st.markdown('<div class="metrics-panel">', unsafe_allow_html=True)
    st.markdown('<h2 class="metric-title">📊 MÉTRICAS</h2>', unsafe_allow_html=True)
    total_visits = sum(a['visits'] for a in st.session_state.metrics.values())
    st.markdown(f"""
    <div class="metric-item">
        <div class="metric-label">Total de Accesos</div>
        <div class="metric-value">{total_visits}</div>
        <div class="progress-bar"><div class="progress-fill" style="width: {min(100, total_visits)}%"></div></div>
    </div>
    """, unsafe_allow_html=True)
    if total_visits > 0:
        most_used = max(st.session_state.metrics.items(), key=lambda x: x[1]['visits'])
        st.markdown(f"""
        <div class="metric-item">
            <div class="metric-label">Más Usada</div>
            <div class="metric-value">{most_used[1]['name']}</div>
        </div>
        """, unsafe_allow_html=True)
    st.markdown("### 📈 Uso por Aplicación")
    sorted_apps = sorted(st.session_state.metrics.items(), key=lambda x: x[1]['visits'], reverse=True)
    max_visits = max([a['visits'] for a in st.session_state.metrics.values()] or [1])
    for app_num, app_data in sorted_apps:
        visits = app_data['visits']
        bar_width = (visits / max(1, max_visits)) * 100
        st.markdown(f"""
        <div class="metric-item">
            <div class="metric-label">{app_data['name']}</div>
            <div style="display:flex;justify-content:space-between;align-items:center;">
                <span style="color:#fff;font-size:1.2rem;font-weight:bold;">{visits}</span>
                <div class="progress-bar" style="flex:1;margin-left:1rem;">
                    <div class="progress-fill" style="width:{bar_width}%"></div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")
st.markdown(f"### 🎮 {st.session_state.metrics[st.session_state.current_app]['name']}")

current_app = st.session_state.current_app
try:
    if current_app == '01':   from apps.math_quest import render_app; render_app()
    elif current_app == '02': from apps.puzzle_numerico import render_app; render_app()
    elif current_app == '03': from apps.tutor_ia import render_app; render_app()
    elif current_app == '04': from apps.quiz_challenge import render_app; render_app()
    elif current_app == '05': from apps.visualizador_3d import render_app; render_app()
    elif current_app == '06': from apps.code_playground import render_app; render_app()
    elif current_app == '07': from apps.physics_lab import render_app; render_app()
    elif current_app == '08': from apps.geo_explorer import render_app; render_app()
    elif current_app == '09': from apps.bio_simulator import render_app; render_app()
    elif current_app == '10': from apps.astro_quest import render_app; render_app()
except ImportError as e:
    st.warning("⚠️ Aplicación en construcción")
    st.info(f"Detalle: {e}")

st.markdown('<div class="footer">🎓 PLATAFORMA EDUCATIVA IA | MEDELLÍN, COLOMBIA | 2026</div>', unsafe_allow_html=True)
