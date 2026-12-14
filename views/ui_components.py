import streamlit as st
from html import escape


def render_global_styles():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');
    :root { --navy:#142b4a; --blue:#477da8; --teal:#6caaa5; --cream:#f7f5ef; --ink:#24364b; }
    html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
    .stApp { background:linear-gradient(180deg,#f8fafc 0%,#f4f7fa 48%,#f8f7f2 100%); color:var(--ink); }
    [data-testid="stHeader"] { background:rgba(248,250,252,.82); }
    [data-testid="stSidebar"] { background:linear-gradient(180deg,#142b4a 0%,#1c4263 100%); }
    [data-testid="stSidebar"] * { color:#f4f8fc !important; }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color:#dce8f2 !important; }
    [data-testid="stSidebar"] [role="radiogroup"] label { border-radius:12px; padding:8px 10px; margin:3px 0; }
    [data-testid="stSidebar"] [role="radiogroup"] label:hover { background:rgba(255,255,255,.12); }
    /* Tombol Logout: override warna teks putih global di sidebar agar kontras */
    [data-testid="stSidebar"] div.stButton > button {
        background:linear-gradient(135deg,#f4f8fb 0%,#e4eff3 100%) !important;
        color:#173650 !important;
        border:1px solid #c8dce5 !important;
        border-radius:13px !important;
        font-weight:800 !important;
        box-shadow:0 5px 14px rgba(5,22,38,.14) !important;
    }
    [data-testid="stSidebar"] div.stButton > button * {
        color:#173650 !important;
        opacity:1 !important;
    }
    [data-testid="stSidebar"] div.stButton > button:hover {
        background:linear-gradient(135deg,#dcefeb 0%,#c9e3df 100%) !important;
        color:#123b4d !important;
        border-color:#8ebeb7 !important;
        box-shadow:0 8px 18px rgba(5,22,38,.2) !important;
        transform:translateY(-1px);
    }
    [data-testid="stSidebar"] div.stButton > button:hover * {
        color:#123b4d !important;
    }
    h1,h2,h3 { font-family:'Manrope','DM Sans',sans-serif !important; color:#183653; letter-spacing:-.035em; }
    h1 { font-weight:800 !important; }
    [data-testid="stMetric"] { background:#fff; border:1px solid #e5edf3; border-radius:18px; padding:16px 18px; box-shadow:0 8px 24px rgba(26,55,82,.045); }
    [data-testid="stMetricLabel"] { color:#688097; }
    [data-testid="stMetricValue"] { color:#183653; font-weight:800; }
    div.stButton > button, div.stFormSubmitButton > button { border-radius:12px; border:1px solid #d8e3eb; font-weight:700; min-height:42px; transition:all .18s ease; }
    div.stButton > button[kind="primary"], div.stFormSubmitButton > button[kind="primary"] { background:#244e70; color:white; border-color:#244e70; }
    div.stButton > button:hover, div.stFormSubmitButton > button:hover { transform:translateY(-1px); border-color:#6caaa5; box-shadow:0 7px 18px rgba(36,78,112,.12); }
    [data-testid="stTextInput"] input, [data-testid="stNumberInput"] input, [data-testid="stSelectbox"] div[data-baseweb="select"], [data-testid="stDateInput"] input { border-radius:11px; }
    [data-testid="stExpander"] { background:#fff; border:1px solid #e5edf3; border-radius:15px; overflow:hidden; }
    [data-testid="stAlert"] { border-radius:13px; }
    hr { border-color:#e4ebf0; }
    .hero-panel { position:relative; display:grid; grid-template-columns:minmax(0,1.45fr) minmax(210px,.8fr); align-items:center; gap:18px; overflow:hidden; border-radius:24px; padding:27px 30px; margin:4px 0 22px; color:#fff; background:linear-gradient(112deg,#142b4a 0%,#285779 58%,#6caaa5 120%); box-shadow:0 16px 34px rgba(25,58,85,.15); isolation:isolate; }
    .hero-panel:before { content:''; position:absolute; z-index:-1; width:340px; height:340px; right:-105px; top:-205px; border-radius:50%; background:rgba(255,255,255,.09); }
    .hero-panel:after { content:''; position:absolute; z-index:-1; width:220px; height:220px; right:18%; bottom:-185px; border-radius:50%; background:rgba(255,255,255,.055); }
    .hero-content { position:relative; z-index:1; min-width:0; }
    .hero-kicker { color:#d3e9e8; text-transform:uppercase; letter-spacing:.16em; font-size:11px; font-weight:800; }
    .hero-title { color:#fff !important; font-family:'Manrope',sans-serif; font-size:clamp(25px,3vw,38px); font-weight:800; line-height:1.12; margin:8px 0; overflow-wrap:anywhere; }
    .hero-subtitle { color:#f0f6f8; font-size:14px; max-width:610px; line-height:1.7; }
    .bus-art { position:relative; z-index:1; display:flex; justify-content:center; align-items:center; min-height:120px; animation:busFloat 4s ease-in-out infinite; }
    .bus-art svg { width:100%; max-width:390px; animation:busDrive 7s ease-in-out infinite alternate; filter:drop-shadow(0 12px 12px rgba(8,27,43,.18)); }
    @keyframes busFloat { 0%,100%{transform:translateY(0)} 50%{transform:translateY(-7px)} }
    @keyframes busDrive { from{transform:translateX(-12px)} to{transform:translateX(12px)} }
    .soft-card { background:#fff; border:1px solid #e4ebf0; border-radius:18px; padding:17px 18px; box-shadow:0 8px 22px rgba(28,57,82,.045); margin-bottom:12px; }
    .soft-card h3 { margin:0 0 7px; font-size:17px; }
    .soft-muted { color:#6e8294; font-size:13px; }
    .route-line { color:#1e4968; font-size:20px; font-weight:800; letter-spacing:-.02em; }
    .pill { display:inline-block; padding:5px 10px; border-radius:999px; background:#eaf3f5; color:#2b6b70; font-size:11px; font-weight:800; }
    .payment-demo { background:linear-gradient(135deg,#fff9e9,#f5f8fb); border:1px dashed #c8b98d; border-radius:18px; padding:22px; text-align:center; }
    .payment-demo strong { color:#8b6823; letter-spacing:.08em; }
    .footer-note { color:#8293a2; font-size:11px; text-align:center; padding:18px 0 4px; }
    @media (max-width:760px) { .hero-panel{grid-template-columns:1fr;gap:8px;padding:22px 20px}.bus-art{min-height:80px;justify-content:flex-end}.bus-art svg{max-width:300px}.soft-card{padding:14px}.hero-subtitle{font-size:13px} }
    @media (prefers-reduced-motion:reduce) { .bus-art,.bus-art svg { animation:none !important; } div.stButton > button, div.stFormSubmitButton > button { transition:none; } }
    </style>
    """, unsafe_allow_html=True)


def bus_svg(kind="ekonomi"):
    executive = kind == "eksekutif"
    accent = "#79b7b1" if executive else "#78a9ce"
    label = "EXECUTIVE" if executive else "ECONOMY"
    return f'''<svg viewBox="0 0 520 220" role="img" aria-label="Ilustrasi bus {label.lower()}" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:520px;height:auto">
    <ellipse cx="260" cy="190" rx="205" ry="15" fill="#102b45" opacity=".22"/>
    <path d="M55 142V77Q55 51 85 45L392 30Q438 28 453 67L474 130V153H55Z" fill="#f5f8fb" stroke="#dce8ef" stroke-width="4"/>
    <path d="M75 78Q78 61 99 58L383 44Q414 43 428 69L439 103H75Z" fill="{accent}"/>
    <path d="M83 84H431L441 112H83Z" fill="#24445e" opacity=".96"/>
    <path d="M90 91H153V108H90ZM164 88H228V108H164ZM239 85H303V108H239ZM314 82H378V108H314ZM389 79H423L433 108H389Z" fill="#d9eaf2" opacity=".88"/>
    <path d="M55 126H464L474 148Q474 160 458 160H70Q55 160 55 145Z" fill="#e7eef2"/>
    <path d="M55 139H470V153H55Z" fill="{accent}"/>
    <rect x="77" y="119" width="65" height="8" rx="4" fill="#f0c77b"/>
    <rect x="394" y="119" width="49" height="8" rx="4" fill="#f0c77b"/>
    <circle cx="135" cy="160" r="27" fill="#19354d"/><circle cx="135" cy="160" r="13" fill="#cbd7df"/><circle cx="393" cy="160" r="27" fill="#19354d"/><circle cx="393" cy="160" r="13" fill="#cbd7df"/>
    <text x="260" y="133" text-anchor="middle" font-size="12" font-weight="800" letter-spacing="3" fill="#fff">{label}</text>
    <path d="M455 108L466 133H452Z" fill="#f4d28e"/>
    </svg>'''


def render_hero(title, subtitle, kicker="PERJALANAN LEBIH NYAMAN"):
    title = escape(str(title))
    subtitle = escape(str(subtitle))
    kicker = escape(str(kicker))
    st.markdown(f'''<section class="hero-panel"><div class="hero-content"><div class="hero-kicker">{kicker}</div><div class="hero-title">{title}</div><div class="hero-subtitle">{subtitle}</div></div><div class="bus-art">{bus_svg("eksekutif")}</div></section>''', unsafe_allow_html=True)


def render_bus_card(kind="ekonomi"):
    st.markdown(f'<div class="soft-card" style="padding:8px 12px 0">{bus_svg(kind)}</div>', unsafe_allow_html=True)


def terminal_svg():
    return """<svg viewBox='0 0 520 190' xmlns='http://www.w3.org/2000/svg' style='width:100%;max-width:520px;height:auto' aria-label='Ilustrasi terminal dan loket tiket'>
    <rect x='22' y='145' width='476' height='12' rx='6' fill='#dbe6eb'/>
    <path d='M55 75L255 25L465 75Z' fill='#477da8'/>
    <rect x='75' y='75' width='370' height='70' rx='8' fill='#edf3f5' stroke='#d5e2e9' stroke-width='3'/>
    <rect x='100' y='91' width='85' height='54' rx='5' fill='#c4dce5'/>
    <rect x='205' y='91' width='110' height='54' rx='5' fill='#fff' stroke='#b9cbd5' stroke-width='2'/>
    <rect x='330' y='91' width='90' height='54' rx='5' fill='#c4dce5'/>
    <rect x='218' y='102' width='84' height='15' rx='3' fill='#244e70'/>
    <text x='260' y='113' fill='#fff' font-size='9' text-anchor='middle' font-weight='700'>LOKET TIKET</text>
    <rect x='230' y='123' width='60' height='15' rx='2' fill='#d9e9ed'/>
    <path d='M108 81V67H176V81M342 81V67H410V81' stroke='#fff' stroke-width='5'/>
    <circle cx='132' cy='153' r='6' fill='#6caaa5'/><circle cx='390' cy='153' r='6' fill='#6caaa5'/>
    <text x='260' y='174' fill='#6c8292' font-size='11' font-weight='800' text-anchor='middle' letter-spacing='3'>TERMINAL NUSABUS</text>
    </svg>"""
