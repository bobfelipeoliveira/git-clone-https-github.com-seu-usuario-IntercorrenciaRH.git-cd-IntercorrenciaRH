"""
Identidade Visual — Solar Cuidados / IntercorrênciaRH
"""

# Paleta principal
ROXO_PRINCIPAL = "#64003C"
ROXO_ESCURO    = "#3D0025"
ROXO_MEDIO     = "#8A0052"
ROXO_CLARO     = "#F5E6F0"
FUNDO          = "#FBF3F8"
DOURADO        = "#E69600"
DOURADO_ESCURO = "#B87800"
VERDE          = "#16A34A"
VERMELHO       = "#DC2626"
AZUL           = "#2563EB"
CINZA          = "#6B7280"
BRANCO         = "#FFFFFF"

# CSS Global injetado via st.markdown
CSS_GLOBAL = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"] {{
    font-family: 'Inter', sans-serif;
}}

/* ─── Fundo principal ─── */
.stApp {{
    background: {FUNDO};
}}

/* ─── Sidebar ─── */
[data-testid="stSidebar"] {{
    background: linear-gradient(180deg, {ROXO_ESCURO} 0%, {ROXO_PRINCIPAL} 100%) !important;
    border-right: none;
}}
[data-testid="stSidebar"] * {{
    color: white !important;
}}
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] p {{
    color: rgba(255,255,255,0.85) !important;
}}

/* ─── Botões primários ─── */
.stButton > button {{
    background: linear-gradient(135deg, {ROXO_PRINCIPAL}, {ROXO_MEDIO}) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    padding: 0.5rem 1.5rem !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 15px rgba(100,0,60,0.3) !important;
}}
.stButton > button:hover {{
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(100,0,60,0.4) !important;
}}

/* ─── Inputs ─── */
.stTextInput > div > div > input,
.stSelectbox > div > div,
.stTextArea > div > div > textarea {{
    border-radius: 10px !important;
    border: 2px solid {ROXO_CLARO} !important;
    background: white !important;
}}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {{
    border-color: {ROXO_PRINCIPAL} !important;
    box-shadow: 0 0 0 3px rgba(100,0,60,0.15) !important;
}}

/* ─── Métricas KPI ─── */
[data-testid="metric-container"] {{
    background: white;
    border-radius: 16px;
    padding: 1rem;
    border: 1px solid {ROXO_CLARO};
    box-shadow: 0 2px 12px rgba(100,0,60,0.08);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}}
[data-testid="metric-container"]:hover {{
    transform: translateY(-3px);
    box-shadow: 0 8px 24px rgba(100,0,60,0.15);
}}
[data-testid="metric-container"] [data-testid="stMetricValue"] {{
    color: {ROXO_PRINCIPAL} !important;
    font-weight: 800 !important;
    font-size: 2rem !important;
}}
[data-testid="metric-container"] [data-testid="stMetricLabel"] {{
    color: {CINZA} !important;
    font-weight: 500 !important;
}}

/* ─── Headers ─── */
h1, h2, h3 {{
    color: {ROXO_ESCURO} !important;
    font-weight: 800 !important;
}}

/* ─── Tabs ─── */
.stTabs [data-baseweb="tab-list"] {{
    gap: 8px;
    background: {ROXO_CLARO};
    border-radius: 12px;
    padding: 4px;
}}
.stTabs [data-baseweb="tab"] {{
    border-radius: 8px;
    font-weight: 600;
    color: {ROXO_PRINCIPAL};
}}
.stTabs [aria-selected="true"] {{
    background: {ROXO_PRINCIPAL} !important;
    color: white !important;
}}

/* ─── DataFrames ─── */
.stDataFrame {{
    border-radius: 12px;
    overflow: hidden;
    box-shadow: 0 2px 12px rgba(100,0,60,0.08);
}}

/* ─── Alertas/Info boxes ─── */
.stAlert {{
    border-radius: 12px !important;
}}

/* ─── Expander ─── */
.streamlit-expanderHeader {{
    background: {ROXO_CLARO} !important;
    border-radius: 10px !important;
    color: {ROXO_ESCURO} !important;
    font-weight: 600 !important;
}}

/* ─── Scrollbar ─── */
::-webkit-scrollbar {{ width: 6px; height: 6px; }}
::-webkit-scrollbar-track {{ background: {ROXO_CLARO}; border-radius: 3px; }}
::-webkit-scrollbar-thumb {{ background: {ROXO_PRINCIPAL}; border-radius: 3px; }}

/* ─── Card customizado ─── */
.solar-card {{
    background: white;
    border-radius: 16px;
    padding: 1.5rem;
    border: 1px solid {ROXO_CLARO};
    box-shadow: 0 2px 12px rgba(100,0,60,0.07);
    margin-bottom: 1rem;
    transition: all 0.25s ease;
}}
.solar-card:hover {{
    box-shadow: 0 8px 28px rgba(100,0,60,0.14);
    transform: translateY(-2px);
}}
.solar-card-title {{
    font-size: 1.1rem;
    font-weight: 700;
    color: {ROXO_ESCURO};
    margin-bottom: 0.5rem;
}}

/* ─── Badge status ─── */
.badge-ativo   {{ background:#D1FAE5; color:#065F46; border-radius:20px; padding:2px 10px; font-weight:600; font-size:0.75rem; }}
.badge-ferias  {{ background:#DBEAFE; color:#1E40AF; border-radius:20px; padding:2px 10px; font-weight:600; font-size:0.75rem; }}
.badge-afastado{{ background:#FEF3C7; color:#92400E; border-radius:20px; padding:2px 10px; font-weight:600; font-size:0.75rem; }}
.badge-licenca {{ background:#EDE9FE; color:#5B21B6; border-radius:20px; padding:2px 10px; font-weight:600; font-size:0.75rem; }}
.badge-extra   {{ background:#FCE7F3; color:#9D174D; border-radius:20px; padding:2px 10px; font-weight:600; font-size:0.75rem; }}

/* ─── Divider Solar ─── */
.solar-divider {{
    height: 3px;
    background: linear-gradient(90deg, {ROXO_PRINCIPAL}, {DOURADO}, {ROXO_PRINCIPAL});
    border-radius: 2px;
    margin: 1rem 0;
}}

/* ─── Header da página ─── */
.page-header {{
    background: linear-gradient(135deg, {ROXO_ESCURO} 0%, {ROXO_PRINCIPAL} 60%, {ROXO_MEDIO} 100%);
    border-radius: 20px;
    padding: 2rem;
    color: white;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}}
.page-header::before {{
    content: '';
    position: absolute;
    top: -50%;
    right: -10%;
    width: 300px;
    height: 300px;
    background: rgba(230,150,0,0.15);
    border-radius: 50%;
}}
.page-header h1 {{
    color: white !important;
    margin: 0;
    font-size: 1.8rem;
}}
.page-header p {{
    color: rgba(255,255,255,0.8);
    margin: 0.3rem 0 0 0;
    font-size: 0.95rem;
}}

/* ─── KPI Especial ─── */
.kpi-box {{
    background: white;
    border-radius: 16px;
    padding: 1.2rem 1.5rem;
    border-left: 5px solid {ROXO_PRINCIPAL};
    box-shadow: 0 2px 15px rgba(100,0,60,0.09);
    margin-bottom: 0.8rem;
}}
.kpi-value {{
    font-size: 2.2rem;
    font-weight: 800;
    color: {ROXO_PRINCIPAL};
    line-height: 1;
}}
.kpi-label {{
    font-size: 0.82rem;
    color: {CINZA};
    font-weight: 500;
    margin-top: 0.3rem;
}}
.kpi-delta {{
    font-size: 0.78rem;
    font-weight: 600;
    margin-top: 0.2rem;
}}
.delta-pos {{ color: {VERDE}; }}
.delta-neg {{ color: {VERMELHO}; }}
</style>
"""

STATUS_COLORS = {
    "Ativo":      VERDE,
    "Afastado":   DOURADO,
    "Férias":     AZUL,
    "Licença":    "#7C3AED",
    "Desligado":  VERMELHO,
    "Extra":      ROXO_MEDIO,
    "Folga":      CINZA,
}

STATUS_EMOJI = {
    "Ativo":      "🟢",
    "Afastado":   "⚪",
    "Férias":     "🟣",
    "Licença":    "🟡",
    "Desligado":  "🔴",
    "Extra":      "🔵",
    "Folga":      "⬜",
}
