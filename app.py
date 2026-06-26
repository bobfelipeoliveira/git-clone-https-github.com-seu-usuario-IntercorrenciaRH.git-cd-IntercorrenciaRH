"""
╔══════════════════════════════════════════════════════╗
║    IntercorrênciaRH — Solar Cuidados                 ║
║    Sistema de Gestão Operacional                     ║
║    Versão 2.0 — Plataforma Completa                  ║
╚══════════════════════════════════════════════════════╝
"""

import sys, os
sys.path.insert(0, os.path.dirname(__file__))

import streamlit as st
from datetime import datetime, date

# Inicializar banco antes de qualquer import
from database.db import init_db
from database.seed import seed_colaboradores
init_db()
seed_colaboradores()

from assets.colors import CSS_GLOBAL
from utils.helpers import autenticar, get_dashboard_stats, get_alertas_ativos, get_colaboradores_ativos, nome_abreviado

# ─── CONFIGURAÇÃO DA PÁGINA ─────────────────────────────────────────────────
st.set_page_config(
    page_title="IntercorrênciaRH · Solar Cuidados",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={"About": "IntercorrênciaRH v2.0 — Solar Cuidados"}
)

st.markdown(CSS_GLOBAL, unsafe_allow_html=True)

# ─── SESSION STATE ───────────────────────────────────────────────────────────
if "autenticado" not in st.session_state:
    st.session_state.autenticado = False
if "usuario" not in st.session_state:
    st.session_state.usuario = None
if "pagina" not in st.session_state:
    st.session_state.pagina = "Dashboard"


# ══════════════════════════════════════════════════════════════════════════════
# TELA DE LOGIN
# ══════════════════════════════════════════════════════════════════════════════
def tela_login():
    col_center = st.columns([1, 2, 1])[1]
    with col_center:
        st.markdown("""
        <div style="text-align:center; padding: 3rem 0 2rem 0;">
            <div style="font-size:4rem;">🏥</div>
            <h1 style="color:#64003C !important; font-size:2.2rem; margin:0.5rem 0 0 0;">
                IntercorrênciaRH
            </h1>
            <p style="color:#8A0052; font-weight:500; font-size:1rem; margin-top:0.3rem;">
                Solar Cuidados · Gestão Operacional
            </p>
            <div class="solar-divider" style="margin:1.5rem auto; width:80%;"></div>
        </div>
        """, unsafe_allow_html=True)

        with st.container():
            st.markdown("""
            <div class="solar-card" style="padding:2rem;">
            """, unsafe_allow_html=True)

            usuario = st.text_input("👤  Usuário", placeholder="Digite seu usuário")
            senha   = st.text_input("🔒  Senha",   placeholder="Digite sua senha", type="password")

            col1, col2 = st.columns([1, 1])
            with col2:
                if st.button("Entrar →", use_container_width=True):
                    user = autenticar(usuario, senha)
                    if user:
                        st.session_state.autenticado = True
                        st.session_state.usuario = user
                        st.success(f"Bem-vindo, {user['nome']}!")
                        st.rerun()
                    else:
                        st.error("Usuário ou senha incorretos.")

            st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("""
        <p style="text-align:center; color:#8A0052; font-size:0.78rem; margin-top:2rem;">
            🔐 Acesso restrito · Solar Cuidados © 2026
        </p>
        """, unsafe_allow_html=True)

        # Credenciais de demonstração
        with st.expander("ℹ️ Credenciais de demonstração"):
            st.code("Admin:       admin / admin123\nSupervisor:  supervisor / sup123")


# ══════════════════════════════════════════════════════════════════════════════
# SIDEBAR — MENU PRINCIPAL
# ══════════════════════════════════════════════════════════════════════════════
def render_sidebar():
    perfil = st.session_state.usuario["perfil"]

    with st.sidebar:
        # Logo / Header
        st.markdown("""
        <div style="text-align:center; padding:1.5rem 0 1rem 0;">
            <div style="font-size:2.8rem;">🏥</div>
            <div style="font-size:1.1rem; font-weight:800; color:white; margin-top:0.3rem;">
                IntercorrênciaRH
            </div>
            <div style="font-size:0.72rem; color:rgba(255,255,255,0.65); margin-top:0.2rem;">
                Solar Cuidados
            </div>
        </div>
        <hr style="border-color:rgba(255,255,255,0.2); margin:0 0 1rem 0;">
        """, unsafe_allow_html=True)

        # Usuário logado
        st.markdown(f"""
        <div style="background:rgba(255,255,255,0.12); border-radius:10px; padding:0.7rem 1rem; margin-bottom:1rem;">
            <div style="font-size:0.72rem; color:rgba(255,255,255,0.6);">Logado como</div>
            <div style="font-weight:700; font-size:0.9rem;">{st.session_state.usuario['nome']}</div>
            <div style="font-size:0.7rem; color:rgba(230,150,0,0.9); text-transform:uppercase; letter-spacing:1px;">
                {perfil}
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Menu
        menus = {
            "🏠  Dashboard":        "Dashboard",
            "👥  Equipe":           "Equipe",
            "🕐  Ponto":            "Ponto",
            "📅  Escalas":          "Escalas",
            "🔄  Trocas":           "Trocas",
            "🛡️  Coberturas":       "Coberturas",
            "⏱️  Banco de Horas":   "BancoHoras",
            "🏖️  Férias":           "Ferias",
            "📊  Indicadores":      "Indicadores",
            "📋  Relatórios":       "Relatorios",
            "💬  WhatsApp IA":      "WhatsApp",
            "🤖  Assistente IA":    "Assistente",
        }

        if perfil == "admin":
            menus["⚙️  Configurações"] = "Configuracoes"

        for label, pagina in menus.items():
            is_active = st.session_state.pagina == pagina
            btn_style = "background:rgba(255,255,255,0.18); border-radius:8px;" if is_active else ""
            if st.button(
                label,
                key=f"nav_{pagina}",
                use_container_width=True,
            ):
                st.session_state.pagina = pagina
                st.rerun()

        # Alertas rápidos
        alertas = get_alertas_ativos()
        if alertas:
            st.markdown(f"""
            <div style="background:rgba(230,150,0,0.2); border-radius:10px; padding:0.7rem; margin-top:1rem;">
                <div style="font-size:0.75rem; font-weight:700; color:#E69600;">
                    🔔 {len(alertas)} alerta(s) ativos
                </div>
            </div>
            """, unsafe_allow_html=True)

        # Logout
        st.markdown("<div style='margin-top:2rem;'></div>", unsafe_allow_html=True)
        if st.button("🚪 Sair", use_container_width=True):
            st.session_state.autenticado = False
            st.session_state.usuario = None
            st.session_state.pagina = "Dashboard"
            st.rerun()

        # Footer
        st.markdown(f"""
        <div style="position:fixed; bottom:1rem; left:0; width:240px; text-align:center;">
            <div style="font-size:0.65rem; color:rgba(255,255,255,0.4);">
                IntercorrênciaRH v2.0<br>
                {datetime.now().strftime('%d/%m/%Y %H:%M')}
            </div>
        </div>
        """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# DASHBOARD PRINCIPAL
# ══════════════════════════════════════════════════════════════════════════════
def pagina_dashboard():
    import plotly.graph_objects as go
    import plotly.express as px
    from database.db import get_conn
    import pandas as pd

    stats = get_dashboard_stats()
    alertas = get_alertas_ativos()

    # Header
    st.markdown(f"""
    <div class="page-header">
        <h1>🏠 Central de Comando</h1>
        <p>Intercorrência · Solar Cuidados · {datetime.now().strftime('%A, %d de %B de %Y').title()}</p>
    </div>
    """, unsafe_allow_html=True)

    # ── KPIs Principais ──────────────────────────────────────────────────────
    cols = st.columns(5)
    kpis = [
        ("👥", "Total Equipe",  stats["total"],        None),
        ("🟢", "Ativos",        stats["ativos"],       f"{stats['ativos']/max(stats['total'],1)*100:.0f}%"),
        ("🏖️", "Férias",        stats["ferias"],       None),
        ("⚪", "Afastados",     stats["afastados"],    None),
        ("💊", "Licença",       stats["licenca"],      None),
    ]
    for i, (emoji, label, val, delta) in enumerate(kpis):
        with cols[i]:
            st.metric(f"{emoji} {label}", val, delta)

    st.markdown("<div style='margin:1rem 0;'></div>", unsafe_allow_html=True)
    cols2 = st.columns(5)
    kpis2 = [
        ("❌", "Faltas/Mês",        stats["faltas_mes"],        None),
        ("🛡️", "Coberturas/Mês",    stats["coberturas_mes"],    None),
        ("🔄", "Trocas/Mês",        stats["trocas_mes"],        None),
        ("⚡", "H. Extras/Mês",     f"{stats['horas_extras_mes']:.0f}h", None),
        ("⚠️", "Advertências",      stats["advertencias"],      None),
    ]
    for i, (emoji, label, val, delta) in enumerate(kpis2):
        with cols2[i]:
            st.metric(f"{emoji} {label}", val, delta)

    st.markdown("<div class='solar-divider'></div>", unsafe_allow_html=True)

    # ── Gráficos ─────────────────────────────────────────────────────────────
    col_g1, col_g2 = st.columns([3, 2])

    with col_g1:
        # Status da equipe - pizza
        labels = ["Ativos", "Férias", "Afastados", "Licença"]
        vals   = [stats["ativos"], stats["ferias"], stats["afastados"], stats["licenca"]]
        colors = ["#16A34A", "#2563EB", "#E69600", "#7C3AED"]
        fig = go.Figure(data=[go.Pie(
            labels=labels, values=vals,
            hole=0.55,
            marker=dict(colors=colors, line=dict(color="#fff", width=2)),
            textfont=dict(size=13),
        )])
        fig.update_layout(
            title=dict(text="📊 Distribuição da Equipe", font=dict(size=16, color="#3D0025")),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            margin=dict(t=50, b=10, l=10, r=10),
            legend=dict(orientation="h", y=-0.1),
            height=320,
        )
        fig.add_annotation(text=f"<b>{stats['total']}</b><br>Total", x=0.5, y=0.5,
                           font_size=18, showarrow=False, font_color="#3D0025")
        st.plotly_chart(fig, use_container_width=True)

    with col_g2:
        # Status rápido dos colaboradores
        st.markdown("#### 🎯 Status da Equipe")
        colab = get_colaboradores_ativos()
        status_list = [
            ("🟢 Ativos", [c for c in colab if c["status"] == "Ativo"]),
            ("🏖️ Férias", [c for c in colab if c["status"] == "Férias"]),
            ("⚪ Afastados", [c for c in colab if c["status"] == "Afastado"]),
            ("💊 Licença", [c for c in colab if c["status"] == "Licença"]),
        ]
        for emoji_label, grupo in status_list:
            if grupo:
                with st.expander(f"{emoji_label} ({len(grupo)})", expanded=len(grupo) <= 3):
                    for c in grupo:
                        st.markdown(f"• {nome_abreviado(c['nome'])} · {c.get('turno','')}")

    # ── Alertas ───────────────────────────────────────────────────────────────
    if alertas:
        st.markdown("### 🔔 Alertas Ativos")
        for alerta in alertas[:8]:
            cor = "#DC2626" if alerta["prioridade"] == "Alta" else "#E69600"
            st.markdown(f"""
            <div style="background:white; border-left:4px solid {cor}; border-radius:10px;
                        padding:0.8rem 1rem; margin-bottom:0.5rem;
                        box-shadow:0 2px 8px rgba(0,0,0,0.06);">
                {alerta['mensagem']}
            </div>
            """, unsafe_allow_html=True)

    # ── Aniversariantes ───────────────────────────────────────────────────────
    if stats["aniversariantes"]:
        st.markdown("### 🎂 Aniversariantes do Mês")
        cols_aniv = st.columns(min(len(stats["aniversariantes"]), 4))
        for i, nome in enumerate(stats["aniversariantes"]):
            with cols_aniv[i % 4]:
                st.markdown(f"""
                <div class="solar-card" style="text-align:center; padding:1rem;">
                    <div style="font-size:2rem;">🎂</div>
                    <div style="font-weight:600; color:#64003C; font-size:0.85rem;">{nome_abreviado(nome)}</div>
                </div>
                """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# PÁGINA EQUIPE
# ══════════════════════════════════════════════════════════════════════════════
def pagina_equipe():
    from database.db import get_conn
    import pandas as pd

    st.markdown("""
    <div class="page-header">
        <h1>👥 Equipe — Intercorrência</h1>
        <p>Gestão completa dos colaboradores ativos</p>
    </div>
    """, unsafe_allow_html=True)

    perfil = st.session_state.usuario["perfil"]

    # ── Filtros ───────────────────────────────────────────────────────────────
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        busca = st.text_input("🔍 Buscar colaborador", placeholder="Nome...")
    with col2:
        filtro_status = st.selectbox("Status", ["Todos", "Ativo", "Férias", "Afastado", "Licença"])
    with col3:
        filtro_turno = st.selectbox("Turno", ["Todos", "Diurno", "Noturno"])
    with col4:
        filtro_lotacao = st.selectbox("Lotação", ["Todas", "Barra", "São Cristóvão"])

    conn = get_conn()
    df = pd.read_sql("""
        SELECT id, nome, funcao, atuacao, turno, lotacao, paridade, status,
               data_admissao, banco_horas, observacoes
        FROM colaboradores
        WHERE status != 'Desligado'
        ORDER BY nome
    """, conn)
    conn.close()

    # Filtros
    if busca:
        df = df[df["nome"].str.contains(busca, case=False, na=False)]
    if filtro_status != "Todos":
        df = df[df["status"] == filtro_status]
    if filtro_turno != "Todos":
        df = df[df["turno"] == filtro_turno]
    if filtro_lotacao != "Todas":
        df = df[df["lotacao"] == filtro_lotacao]

    st.markdown(f"**{len(df)} colaborador(es) encontrado(s)**")

    # ── Cards de colaboradores ────────────────────────────────────────────────
    cols_per_row = 3
    rows = [df.iloc[i:i+cols_per_row] for i in range(0, len(df), cols_per_row)]

    status_color = {"Ativo":"#16A34A","Férias":"#2563EB","Afastado":"#E69600",
                    "Licença":"#7C3AED","Desligado":"#DC2626","Extra":"#64003C"}

    for row_df in rows:
        cols = st.columns(cols_per_row)
        for i, (_, c) in enumerate(row_df.iterrows()):
            with cols[i]:
                cor_status = status_color.get(c["status"], "#6B7280")
                bh = c["banco_horas"] or 0
                cor_bh = "#DC2626" if bh > 30 else ("#E69600" if bh > 15 else "#16A34A")

                st.markdown(f"""
                <div class="solar-card" style="cursor:pointer;">
                    <div style="display:flex; justify-content:space-between; align-items:flex-start;">
                        <div style="font-size:2.2rem;">👤</div>
                        <span style="background:{cor_status}22; color:{cor_status};
                                     border-radius:20px; padding:2px 10px; font-size:0.72rem; font-weight:700;">
                            {c['status']}
                        </span>
                    </div>
                    <div style="font-weight:700; color:#3D0025; margin-top:0.5rem; font-size:0.9rem;">
                        {nome_abreviado(c['nome'])}
                    </div>
                    <div style="font-size:0.78rem; color:#6B7280; margin-top:0.2rem;">{c['funcao']}</div>
                    <div style="margin-top:0.8rem; display:flex; gap:0.5rem; flex-wrap:wrap;">
                        <span style="background:#F5E6F0; color:#64003C; border-radius:6px; padding:2px 8px; font-size:0.7rem;">
                            {c['turno'] or '—'}
                        </span>
                        <span style="background:#F5E6F0; color:#64003C; border-radius:6px; padding:2px 8px; font-size:0.7rem;">
                            {c['lotacao'] or '—'}
                        </span>
                        <span style="background:#F5E6F0; color:#64003C; border-radius:6px; padding:2px 8px; font-size:0.7rem;">
                            {c['paridade'] or '—'}
                        </span>
                    </div>
                    <div style="margin-top:0.7rem; font-size:0.78rem;">
                        ⏱️ Banco: <span style="color:{cor_bh}; font-weight:700;">{bh:+.1f}h</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                if st.button(f"Ver perfil", key=f"perfil_{c['id']}", use_container_width=True):
                    st.session_state.perfil_id = c["id"]
                    st.session_state.pagina = "Perfil"
                    st.rerun()

    # ── Adicionar colaborador (admin) ──────────────────────────────────────────
    if perfil == "admin":
        st.markdown("<div class='solar-divider'></div>", unsafe_allow_html=True)
        with st.expander("➕ Adicionar Novo Colaborador"):
            with st.form("form_add_colab"):
                c1, c2 = st.columns(2)
                with c1:
                    nome = st.text_input("Nome completo *")
                    funcao = st.selectbox("Função *", [
                        "Técnico de Enfermagem", "Enfermeiro de Rota",
                        "Enfermeiro da Intercorrência", "Enfermeiro", "Outro"
                    ])
                    turno = st.selectbox("Turno", ["Diurno", "Noturno"])
                    paridade = st.selectbox("Paridade", ["Ímpar", "Par", "—"])
                with c2:
                    data_adm = st.date_input("Data de Admissão")
                    atuacao = st.selectbox("Atuação", ["Interno", "Externo", "ATB"])
                    lotacao = st.selectbox("Lotação", ["Barra", "São Cristóvão", "Outra"])
                    status = st.selectbox("Status", ["Ativo", "Afastado", "Férias", "Licença"])
                obs = st.text_area("Observações")

                if st.form_submit_button("✅ Salvar Colaborador", use_container_width=True):
                    if nome:
                        conn = get_conn()
                        conn.execute("""
                            INSERT INTO colaboradores (nome, data_admissao, funcao, atuacao, turno,
                                        lotacao, paridade, status, observacoes, departamento)
                            VALUES (?,?,?,?,?,?,?,?,?,?)
                        """, (nome.upper(), data_adm.strftime("%Y-%m-%d"), funcao, atuacao,
                              turno, lotacao, paridade, status, obs, "INTERCORRÊNCIA"))
                        conn.commit()
                        conn.close()
                        st.success(f"✅ {nome} cadastrado com sucesso!")
                        st.rerun()
                    else:
                        st.error("Nome é obrigatório.")


# ══════════════════════════════════════════════════════════════════════════════
# PERFIL DO COLABORADOR
# ══════════════════════════════════════════════════════════════════════════════
def pagina_perfil():
    from database.db import get_conn
    from utils.helpers import get_stats_colaborador, get_historico_colaborador, calcular_tempo_empresa

    cid = st.session_state.get("perfil_id")
    if not cid:
        st.error("Colaborador não selecionado.")
        return

    conn = get_conn()
    c = conn.execute("SELECT * FROM colaboradores WHERE id=?", (cid,)).fetchone()
    conn.close()
    if not c:
        st.error("Colaborador não encontrado.")
        return
    c = dict(c)

    # Botão voltar
    if st.button("← Voltar para Equipe"):
        st.session_state.pagina = "Equipe"
        st.rerun()

    # Header do perfil
    cor_status = {"Ativo":"#16A34A","Férias":"#2563EB","Afastado":"#E69600","Licença":"#7C3AED"}.get(c["status"],"#6B7280")
    st.markdown(f"""
    <div class="page-header">
        <div style="display:flex; align-items:center; gap:1.5rem;">
            <div style="font-size:4rem;">👤</div>
            <div>
                <h1 style="margin:0;">{c['nome']}</h1>
                <p style="margin:0.3rem 0;">{c.get('funcao','—')} · {c.get('turno','—')} · {c.get('lotacao','—')}</p>
                <span style="background:{cor_status}33; color:{cor_status}; border-radius:20px;
                             padding:4px 16px; font-weight:700; font-size:0.85rem;">
                    {c['status']}
                </span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    stats = get_stats_colaborador(cid)

    # KPIs do colaborador
    cols = st.columns(4)
    with cols[0]: st.metric("❌ Faltas/mês", stats["faltas_mes"])
    with cols[1]: st.metric("🛡️ Coberturas feitas", stats["coberturas_feitas"])
    with cols[2]: st.metric("⚡ H. Extras/mês", f"{stats['horas_extras_mes']:.0f}h")
    with cols[3]:
        bh = stats["banco_horas"]
        cor = "normal" if abs(bh) < 15 else ("inverse" if bh < 0 else "off")
        st.metric("⏱️ Banco de Horas", f"{bh:+.1f}h")

    st.markdown("<div class='solar-divider'></div>", unsafe_allow_html=True)

    # Abas
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📋 Dados", "📅 Timeline", "🛡️ Coberturas", "🔄 Trocas", "⚠️ Advertências"
    ])

    with tab1:
        col_d1, col_d2 = st.columns(2)
        with col_d1:
            st.markdown("#### Informações Pessoais")
            st.write(f"**Admissão:** {c.get('data_admissao','—')[:10] if c.get('data_admissao') else '—'}")
            st.write(f"**Tempo de empresa:** {calcular_tempo_empresa(c.get('data_admissao'))}")
            st.write(f"**Função:** {c.get('funcao','—')}")
            st.write(f"**Atuação:** {c.get('atuacao','—')}")
            st.write(f"**Turno:** {c.get('turno','—')}")
            st.write(f"**Paridade:** {c.get('paridade','—')}")
            st.write(f"**Lotação:** {c.get('lotacao','—')}")
        with col_d2:
            st.markdown("#### Contato")
            st.write(f"**Telefone:** {c.get('telefone','—') or '—'}")
            st.write(f"**WhatsApp:** {c.get('whatsapp','—') or '—'}")
            st.write(f"**Email:** {c.get('email','—') or '—'}")
            st.write(f"**Gestor:** {c.get('gestor','—') or '—'}")
            st.write(f"**Observações:** {c.get('observacoes','—') or '—'}")

        # Edição (admin)
        if st.session_state.usuario["perfil"] == "admin":
            with st.expander("✏️ Editar dados"):
                with st.form(f"edit_{cid}"):
                    tel = st.text_input("Telefone", value=c.get("telefone","") or "")
                    wha = st.text_input("WhatsApp", value=c.get("whatsapp","") or "")
                    eml = st.text_input("Email", value=c.get("email","") or "")
                    ges = st.text_input("Gestor", value=c.get("gestor","") or "")
                    obs = st.text_area("Observações", value=c.get("observacoes","") or "")
                    novo_status = st.selectbox("Status", ["Ativo","Afastado","Férias","Licença","Desligado"],
                                               index=["Ativo","Afastado","Férias","Licença","Desligado"].index(c.get("status","Ativo")))
                    if st.form_submit_button("💾 Salvar"):
                        conn2 = get_conn()
                        conn2.execute("""
                            UPDATE colaboradores SET telefone=?, whatsapp=?, email=?, gestor=?,
                            observacoes=?, status=?, atualizado_em=datetime('now','localtime') WHERE id=?
                        """, (tel, wha, eml, ges, obs, novo_status, cid))
                        conn2.commit()
                        conn2.close()
                        st.success("✅ Dados atualizados!")
                        st.rerun()

    with tab2:
        historico = get_historico_colaborador(cid)
        if historico:
            for h in historico:
                tipo_emoji = {
                    "Falta":"❌","Cobertura":"🛡️","Troca":"🔄","Hora Extra":"⚡",
                    "Advertência":"⚠️","Férias":"🏖️","Banco de Horas":"⏱️"
                }.get(h["tipo"], "📌")
                st.markdown(f"""
                <div style="display:flex; gap:1rem; margin-bottom:0.8rem; align-items:flex-start;">
                    <div style="min-width:90px; font-size:0.75rem; color:#6B7280; padding-top:2px;">
                        {h['data_ocorrencia'][:10] if h.get('data_ocorrencia') else '—'}
                    </div>
                    <div style="width:3px; background:#F5E6F0; border-radius:2px; min-height:40px;"></div>
                    <div class="solar-card" style="flex:1; padding:0.8rem 1rem;">
                        <span style="font-weight:700; color:#64003C;">{tipo_emoji} {h['tipo']}</span>
                        <div style="font-size:0.85rem; color:#374151; margin-top:0.3rem;">{h['descricao']}</div>
                        <div style="font-size:0.72rem; color:#9CA3AF; margin-top:0.2rem;">
                            Registrado por: {h.get('registrado_por','Sistema')}
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("Nenhum histórico encontrado.")

    with tab3:
        conn2 = get_conn()
        cobs = conn2.execute("""
            SELECT cb.*, c2.nome as coberto_nome 
            FROM coberturas cb
            JOIN colaboradores c2 ON c2.id = cb.coberto_id
            WHERE cb.cobriu_id=? ORDER BY cb.data DESC LIMIT 20
        """, (cid,)).fetchall()
        conn2.close()
        if cobs:
            for cb in cobs:
                st.markdown(f"**{cb['data'][:10]}** — Cobriu {nome_abreviado(cb['coberto_nome'])} · {cb['horas']:.0f}h · {cb.get('motivo','—')}")
        else:
            st.info("Nenhuma cobertura registrada.")

    with tab4:
        conn2 = get_conn()
        trocas = conn2.execute("""
            SELECT t.*, ca.nome as nome_a, cb.nome as nome_b
            FROM trocas t
            JOIN colaboradores ca ON ca.id = t.colaborador_a_id
            JOIN colaboradores cb ON cb.id = t.colaborador_b_id
            WHERE t.colaborador_a_id=? OR t.colaborador_b_id=?
            ORDER BY t.data_troca DESC LIMIT 20
        """, (cid, cid)).fetchall()
        conn2.close()
        if trocas:
            for t in trocas:
                outro = nome_abreviado(t["nome_b"]) if t["colaborador_a_id"] == cid else nome_abreviado(t["nome_a"])
                st.markdown(f"**{t['data_troca'][:10]}** — Trocou com {outro} · Status: {t['status']}")
        else:
            st.info("Nenhuma troca registrada.")

    with tab5:
        conn2 = get_conn()
        advs = conn2.execute("SELECT * FROM advertencias WHERE colaborador_id=? ORDER BY data DESC", (cid,)).fetchall()
        conn2.close()
        if advs:
            for adv in advs:
                st.markdown(f"""
                <div class="solar-card" style="border-left:4px solid #DC2626;">
                    <strong>⚠️ {adv['tipo']}</strong> · {adv['data'][:10]}<br>
                    <span style="color:#374151;">{adv['motivo']}</span>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("Nenhuma advertência registrada.")


# ══════════════════════════════════════════════════════════════════════════════
# PONTO / OCORRÊNCIAS
# ══════════════════════════════════════════════════════════════════════════════
def pagina_ponto():
    from database.db import get_conn, registrar_historico, atualizar_banco_horas
    import pandas as pd

    st.markdown("""
    <div class="page-header">
        <h1>🕐 Controle de Ponto</h1>
        <p>Registro de faltas, atrasos, atestados e ocorrências</p>
    </div>
    """, unsafe_allow_html=True)

    perfil = st.session_state.usuario["perfil"]
    colab_list = get_colaboradores_ativos()
    nomes = {c["nome"]: c["id"] for c in colab_list}

    tab1, tab2, tab3 = st.tabs(["➕ Lançar Ocorrência", "📋 Histórico", "📊 Resumo por Colaborador"])

    with tab1:
        with st.form("form_ponto"):
            c1, c2, c3 = st.columns(3)
            with c1:
                colab_sel = st.selectbox("Colaborador *", list(nomes.keys()))
            with c2:
                tipo_occ = st.selectbox("Tipo *", [
                    "Falta Integral", "Falta Parcial", "Falta Justificada",
                    "Atestado", "Atraso", "Saída Antecipada", "Licença"
                ])
            with c3:
                data_occ = st.date_input("Data *", value=date.today())

            c4, c5 = st.columns(2)
            with c4:
                horas = st.number_input("Horas", min_value=0.5, max_value=24.0, value=12.0, step=0.5)
            with c5:
                aprovado_por = st.text_input("Aprovado por", value=st.session_state.usuario["nome"])

            justificativa = st.text_area("Justificativa / Observação")

            submitted = st.form_submit_button("✅ Registrar Ocorrência", use_container_width=True)
            if submitted:
                cid = nomes[colab_sel]
                conn = get_conn()
                conn.execute("""
                    INSERT INTO faltas (colaborador_id, data, tipo, horas, justificativa, aprovado_por)
                    VALUES (?,?,?,?,?,?)
                """, (cid, data_occ.strftime("%Y-%m-%d"), tipo_occ, horas, justificativa, aprovado_por))
                conn.commit()
                conn.close()

                registrar_historico(cid, "Falta", f"{tipo_occ} · {horas}h · {justificativa or ''}",
                                    data_occ.strftime("%Y-%m-%d"),
                                    registrado_por=st.session_state.usuario["nome"])

                if tipo_occ in ("Falta Integral", "Falta Parcial", "Atraso"):
                    atualizar_banco_horas(cid, horas, "Saída", f"Desconto: {tipo_occ}", data_occ.strftime("%Y-%m-%d"))

                st.success(f"✅ Ocorrência registrada para {nome_abreviado(colab_sel)}!")
                st.rerun()

    with tab2:
        conn = get_conn()
        df = pd.read_sql("""
            SELECT f.id, c.nome, f.data, f.tipo, f.horas, f.justificativa, f.aprovado_por, f.criado_em
            FROM faltas f JOIN colaboradores c ON c.id = f.colaborador_id
            ORDER BY f.data DESC LIMIT 100
        """, conn)
        conn.close()

        if not df.empty:
            busca = st.text_input("🔍 Filtrar", key="busca_ponto")
            if busca:
                df = df[df["nome"].str.contains(busca, case=False)]
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("Nenhuma ocorrência registrada.")

    with tab3:
        conn = get_conn()
        df = pd.read_sql("""
            SELECT c.nome, 
                   COUNT(f.id) as total_faltas,
                   SUM(CASE WHEN f.tipo LIKE '%Integral%' THEN 1 ELSE 0 END) as faltas_integrais,
                   SUM(CASE WHEN f.tipo = 'Atestado' THEN 1 ELSE 0 END) as atestados,
                   SUM(f.horas) as total_horas_perdidas
            FROM colaboradores c
            LEFT JOIN faltas f ON f.colaborador_id = c.id
            WHERE c.status != 'Desligado'
            GROUP BY c.id, c.nome
            ORDER BY total_faltas DESC
        """, conn)
        conn.close()
        st.dataframe(df, use_container_width=True, hide_index=True)


# ══════════════════════════════════════════════════════════════════════════════
# TROCAS
# ══════════════════════════════════════════════════════════════════════════════
def pagina_trocas():
    from database.db import get_conn, registrar_historico
    import pandas as pd

    st.markdown("""
    <div class="page-header">
        <h1>🔄 Controle de Trocas</h1>
        <p>Gestão de trocas de plantão entre colaboradores</p>
    </div>
    """, unsafe_allow_html=True)

    colab_list = get_colaboradores_ativos()
    nomes = {c["nome"]: c["id"] for c in colab_list}

    tab1, tab2 = st.tabs(["➕ Registrar Troca", "📋 Histórico de Trocas"])

    with tab1:
        with st.form("form_troca"):
            c1, c2 = st.columns(2)
            with c1:
                colab_a = st.selectbox("Colaborador A (solicitante) *", list(nomes.keys()))
                data_plantao_a = st.date_input("Plantão cedido por A")
            with c2:
                colab_b_opts = [n for n in nomes.keys() if n != colab_a]
                colab_b = st.selectbox("Colaborador B *", colab_b_opts)
                data_plantao_b = st.date_input("Plantão cedido por B")

            c3, c4 = st.columns(2)
            with c3:
                data_troca = st.date_input("Data da troca *", value=date.today())
                motivo = st.text_input("Motivo")
            with c4:
                aprovado = st.text_input("Aprovado por", value=st.session_state.usuario["nome"])
                status_troca = st.selectbox("Status", ["Aprovada", "Pendente", "Recusada"])

            obs = st.text_area("Observações")

            if st.form_submit_button("✅ Registrar Troca", use_container_width=True):
                cid_a = nomes[colab_a]
                cid_b = nomes.get(colab_b)
                conn = get_conn()
                conn.execute("""
                    INSERT INTO trocas (colaborador_a_id, colaborador_b_id, data_troca,
                                       data_plantao_a, data_plantao_b, motivo, aprovado_por, status, observacoes)
                    VALUES (?,?,?,?,?,?,?,?,?)
                """, (cid_a, cid_b, data_troca.strftime("%Y-%m-%d"),
                      data_plantao_a.strftime("%Y-%m-%d"), data_plantao_b.strftime("%Y-%m-%d"),
                      motivo, aprovado, status_troca, obs))
                conn.commit()
                conn.close()

                desc = f"Troca com {nome_abreviado(colab_b)} · {data_plantao_a} ↔ {data_plantao_b} · {motivo or ''}"
                registrar_historico(cid_a, "Troca", desc, data_troca.strftime("%Y-%m-%d"),
                                    registrado_por=st.session_state.usuario["nome"])
                desc_b = f"Troca com {nome_abreviado(colab_a)} · {data_plantao_b} ↔ {data_plantao_a} · {motivo or ''}"
                registrar_historico(cid_b, "Troca", desc_b, data_troca.strftime("%Y-%m-%d"),
                                    registrado_por=st.session_state.usuario["nome"])

                st.success(f"✅ Troca registrada entre {nome_abreviado(colab_a)} e {nome_abreviado(colab_b)}!")
                st.rerun()

    with tab2:
        conn = get_conn()
        df = pd.read_sql("""
            SELECT t.id, ca.nome as colaborador_a, cb.nome as colaborador_b,
                   t.data_troca, t.motivo, t.status, t.aprovado_por, t.observacoes
            FROM trocas t
            JOIN colaboradores ca ON ca.id = t.colaborador_a_id
            JOIN colaboradores cb ON cb.id = t.colaborador_b_id
            ORDER BY t.data_troca DESC LIMIT 100
        """, conn)
        conn.close()
        if not df.empty:
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("Nenhuma troca registrada.")


# ══════════════════════════════════════════════════════════════════════════════
# COBERTURAS
# ══════════════════════════════════════════════════════════════════════════════
def pagina_coberturas():
    from database.db import get_conn, registrar_historico, atualizar_banco_horas
    import pandas as pd

    st.markdown("""
    <div class="page-header">
        <h1>🛡️ Controle de Coberturas</h1>
        <p>Registro e gestão de coberturas de plantão</p>
    </div>
    """, unsafe_allow_html=True)

    colab_list = get_colaboradores_ativos()
    nomes = {c["nome"]: c["id"] for c in colab_list}

    tab1, tab2, tab3 = st.tabs(["➕ Registrar Cobertura", "📋 Histórico", "📊 Ranking"])

    with tab1:
        with st.form("form_cobertura"):
            c1, c2, c3 = st.columns(3)
            with c1:
                cobriu = st.selectbox("Quem cobriu *", list(nomes.keys()))
            with c2:
                coberto_opts = [n for n in nomes.keys() if n != cobriu]
                coberto = st.selectbox("Quem foi coberto *", coberto_opts)
            with c3:
                data_cob = st.date_input("Data *", value=date.today())

            c4, c5, c6 = st.columns(3)
            with c4:
                horas = st.number_input("Horas *", min_value=1.0, max_value=24.0, value=12.0, step=0.5)
            with c5:
                unidade = st.selectbox("Unidade", ["Barra", "São Cristóvão", "Outra"])
            with c6:
                autorizado = st.text_input("Autorizado por", value=st.session_state.usuario["nome"])

            motivo = st.text_input("Motivo da cobertura")
            obs = st.text_area("Observações")

            if st.form_submit_button("✅ Registrar Cobertura", use_container_width=True):
                cid_cobriu = nomes[cobriu]
                cid_coberto = nomes.get(coberto)
                conn = get_conn()
                conn.execute("""
                    INSERT INTO coberturas (cobriu_id, coberto_id, data, horas, unidade, motivo, autorizado_por, observacoes)
                    VALUES (?,?,?,?,?,?,?,?)
                """, (cid_cobriu, cid_coberto, data_cob.strftime("%Y-%m-%d"),
                      horas, unidade, motivo, autorizado, obs))
                conn.commit()
                conn.close()

                atualizar_banco_horas(cid_cobriu, horas, "Cobertura",
                                      f"Cobriu {nome_abreviado(coberto)}", data_cob.strftime("%Y-%m-%d"))

                registrar_historico(cid_cobriu, "Cobertura",
                                    f"Cobriu {nome_abreviado(coberto)} · {horas}h · {unidade} · {motivo or ''}",
                                    data_cob.strftime("%Y-%m-%d"), registrado_por=st.session_state.usuario["nome"])
                registrar_historico(cid_coberto, "Cobertura",
                                    f"Foi coberto por {nome_abreviado(cobriu)} · {horas}h · {motivo or ''}",
                                    data_cob.strftime("%Y-%m-%d"), registrado_por=st.session_state.usuario["nome"])

                st.success(f"✅ Cobertura registrada! {nome_abreviado(cobriu)} cobriu {nome_abreviado(coberto)}.")
                st.rerun()

    with tab2:
        conn = get_conn()
        df = pd.read_sql("""
            SELECT cb.id, c1.nome as quem_cobriu, c2.nome as quem_foi_coberto,
                   cb.data, cb.horas, cb.unidade, cb.motivo, cb.autorizado_por
            FROM coberturas cb
            JOIN colaboradores c1 ON c1.id = cb.cobriu_id
            JOIN colaboradores c2 ON c2.id = cb.coberto_id
            ORDER BY cb.data DESC LIMIT 100
        """, conn)
        conn.close()
        st.dataframe(df, use_container_width=True, hide_index=True)

    with tab3:
        conn = get_conn()
        df = pd.read_sql("""
            SELECT c.nome, 
                   COUNT(cb.id) as total_coberturas,
                   COALESCE(SUM(cb.horas),0) as total_horas
            FROM colaboradores c
            LEFT JOIN coberturas cb ON cb.cobriu_id = c.id
            WHERE c.status != 'Desligado'
            GROUP BY c.id, c.nome
            ORDER BY total_coberturas DESC
        """, conn)
        conn.close()

        import plotly.express as px
        if not df.empty and df["total_coberturas"].sum() > 0:
            fig = px.bar(df.head(10), x="nome", y="total_coberturas",
                         title="🏆 Ranking de Coberturas",
                         color="total_coberturas",
                         color_continuous_scale=["#F5E6F0", "#64003C"])
            fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                               showlegend=False, xaxis_tickangle=-30)
            st.plotly_chart(fig, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# BANCO DE HORAS
# ══════════════════════════════════════════════════════════════════════════════
def pagina_banco_horas():
    from database.db import get_conn, atualizar_banco_horas
    import pandas as pd

    st.markdown("""
    <div class="page-header">
        <h1>⏱️ Banco de Horas</h1>
        <p>Controle de saldo, entradas e saídas</p>
    </div>
    """, unsafe_allow_html=True)

    colab_list = get_colaboradores_ativos()
    nomes = {c["nome"]: c["id"] for c in colab_list}

    tab1, tab2, tab3 = st.tabs(["📊 Saldos", "➕ Lançamento Manual", "📋 Extrato"])

    with tab1:
        conn = get_conn()
        df = pd.read_sql("""
            SELECT nome, turno, lotacao, paridade, banco_horas
            FROM colaboradores
            WHERE status != 'Desligado'
            ORDER BY banco_horas DESC
        """, conn)
        conn.close()

        # KPIs
        col1, col2, col3 = st.columns(3)
        with col1: st.metric("🔴 Banco > 30h", len(df[df["banco_horas"] > 30]))
        with col2: st.metric("🟡 Banco 15–30h", len(df[(df["banco_horas"] >= 15) & (df["banco_horas"] <= 30)]))
        with col3: st.metric("⚠️ Banco Negativo", len(df[df["banco_horas"] < 0]))

        import plotly.express as px
        fig = px.bar(df, x="nome", y="banco_horas", title="Saldo de Banco de Horas por Colaborador",
                     color="banco_horas",
                     color_continuous_scale=["#DC2626", "#E69600", "#16A34A"],
                     color_continuous_midpoint=0)
        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                           xaxis_tickangle=-45, height=400)
        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(df, use_container_width=True, hide_index=True)

    with tab2:
        with st.form("form_bh"):
            c1, c2, c3 = st.columns(3)
            with c1:
                colab_sel = st.selectbox("Colaborador", list(nomes.keys()))
            with c2:
                tipo_bh = st.selectbox("Tipo", ["Entrada", "Saída", "Compensação", "Pagamento", "Extra"])
            with c3:
                horas_bh = st.number_input("Horas", min_value=0.5, max_value=100.0, value=6.0, step=0.5)

            data_bh = st.date_input("Data", value=date.today())
            desc_bh = st.text_input("Descrição")

            if st.form_submit_button("✅ Lançar"):
                cid = nomes[colab_sel]
                novo = atualizar_banco_horas(cid, horas_bh, tipo_bh, desc_bh, data_bh.strftime("%Y-%m-%d"))
                st.success(f"✅ Banco de horas atualizado! Novo saldo: **{novo:+.1f}h**")
                st.rerun()

    with tab3:
        colab_ext = st.selectbox("Colaborador", list(nomes.keys()), key="ext_colab")
        cid_ext = nomes[colab_ext]
        conn = get_conn()
        df = pd.read_sql("""
            SELECT data, tipo, horas, descricao, saldo_atual, criado_em
            FROM banco_horas WHERE colaborador_id=?
            ORDER BY data DESC, criado_em DESC LIMIT 50
        """, conn, params=(cid_ext,))
        conn.close()
        if not df.empty:
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("Nenhum lançamento encontrado.")


# ══════════════════════════════════════════════════════════════════════════════
# FÉRIAS
# ══════════════════════════════════════════════════════════════════════════════
def pagina_ferias():
    from database.db import get_conn, registrar_historico
    import pandas as pd

    st.markdown("""
    <div class="page-header">
        <h1>🏖️ Gestão de Férias</h1>
        <p>Planejamento e controle de períodos de férias</p>
    </div>
    """, unsafe_allow_html=True)

    colab_list = get_colaboradores_ativos()
    nomes = {c["nome"]: c["id"] for c in colab_list}

    tab1, tab2 = st.tabs(["📅 Agendar Férias", "📋 Calendário de Férias"])

    with tab1:
        with st.form("form_ferias"):
            c1, c2 = st.columns(2)
            with c1:
                colab_f = st.selectbox("Colaborador *", list(nomes.keys()))
                data_ini = st.date_input("Início das Férias *")
            with c2:
                data_fim = st.date_input("Fim das Férias *")
                status_f = st.selectbox("Status", ["Agendada", "Em Andamento", "Concluída"])

            aprovado_f = st.text_input("Aprovado por", value=st.session_state.usuario["nome"])
            obs_f = st.text_area("Observações")

            if st.form_submit_button("✅ Agendar Férias"):
                if data_fim <= data_ini:
                    st.error("Data fim deve ser após a data início.")
                else:
                    dias = (data_fim - data_ini).days
                    cid = nomes[colab_f]
                    conn = get_conn()
                    conn.execute("""
                        INSERT INTO ferias (colaborador_id, data_inicio, data_fim, dias, status, aprovado_por, observacoes)
                        VALUES (?,?,?,?,?,?,?)
                    """, (cid, data_ini.strftime("%Y-%m-%d"), data_fim.strftime("%Y-%m-%d"),
                          dias, status_f, aprovado_f, obs_f))
                    conn.execute("UPDATE colaboradores SET status='Férias' WHERE id=?", (cid,))
                    conn.commit()
                    conn.close()

                    registrar_historico(cid, "Férias",
                                        f"Férias agendadas: {data_ini} a {data_fim} ({dias} dias)",
                                        data_ini.strftime("%Y-%m-%d"),
                                        registrado_por=st.session_state.usuario["nome"])
                    st.success(f"✅ Férias agendadas para {nome_abreviado(colab_f)}: {dias} dias!")
                    st.rerun()

    with tab2:
        conn = get_conn()
        df = pd.read_sql("""
            SELECT c.nome, f.data_inicio, f.data_fim, f.dias, f.status, f.aprovado_por, f.observacoes
            FROM ferias f JOIN colaboradores c ON c.id = f.colaborador_id
            ORDER BY f.data_inicio DESC
        """, conn)
        conn.close()

        # Colaboradores atualmente de férias
        ferias_atual = [c for c in colab_list if c["status"] == "Férias"]
        if ferias_atual:
            st.markdown("#### 🏖️ Atualmente de Férias")
            cols = st.columns(min(len(ferias_atual), 4))
            for i, c in enumerate(ferias_atual):
                with cols[i % 4]:
                    st.markdown(f"""
                    <div class="solar-card" style="text-align:center; border-top:3px solid #2563EB;">
                        <div style="font-size:1.8rem;">🏖️</div>
                        <div style="font-weight:700; color:#1E40AF;">{nome_abreviado(c['nome'])}</div>
                        <div style="font-size:0.78rem; color:#6B7280;">{c.get('funcao','')}</div>
                    </div>
                    """, unsafe_allow_html=True)

        st.markdown("#### 📋 Histórico de Férias")
        if not df.empty:
            st.dataframe(df, use_container_width=True, hide_index=True)


# ══════════════════════════════════════════════════════════════════════════════
# INDICADORES / BI
# ══════════════════════════════════════════════════════════════════════════════
def pagina_indicadores():
    from database.db import get_conn
    import pandas as pd
    import plotly.express as px
    import plotly.graph_objects as go

    st.markdown("""
    <div class="page-header">
        <h1>📊 Dashboard Executivo — BI</h1>
        <p>Indicadores operacionais em tempo real</p>
    </div>
    """, unsafe_allow_html=True)

    conn = get_conn()

    # ── Faltas por mês ────────────────────────────────────────────────────────
    df_faltas = pd.read_sql("""
        SELECT strftime('%Y-%m', data) as mes, COUNT(*) as qtd,
               SUM(horas) as horas_perdidas
        FROM faltas
        GROUP BY mes ORDER BY mes
    """, conn)

    # ── Coberturas por colaborador ────────────────────────────────────────────
    df_cob = pd.read_sql("""
        SELECT c.nome, COUNT(cb.id) as coberturas, COALESCE(SUM(cb.horas),0) as horas
        FROM colaboradores c
        LEFT JOIN coberturas cb ON cb.cobriu_id = c.id
        WHERE c.status != 'Desligado'
        GROUP BY c.id, c.nome
        ORDER BY coberturas DESC LIMIT 15
    """, conn)

    # ── Trocas por colaborador ────────────────────────────────────────────────
    df_trocas = pd.read_sql("""
        SELECT c.nome,
               COUNT(CASE WHEN t.colaborador_a_id = c.id THEN 1 END) as solicitadas,
               COUNT(CASE WHEN t.colaborador_b_id = c.id THEN 1 END) as recebidas
        FROM colaboradores c
        LEFT JOIN trocas t ON (t.colaborador_a_id = c.id OR t.colaborador_b_id = c.id)
        WHERE c.status != 'Desligado'
        GROUP BY c.id, c.nome
        ORDER BY (solicitadas + recebidas) DESC LIMIT 10
    """, conn)

    # ── Banco de Horas ────────────────────────────────────────────────────────
    df_bh = pd.read_sql("""
        SELECT nome, banco_horas FROM colaboradores
        WHERE status != 'Desligado'
        ORDER BY banco_horas DESC
    """, conn)

    conn.close()

    # ── Gráfico Faltas por Mês ────────────────────────────────────────────────
    col1, col2 = st.columns(2)
    with col1:
        if not df_faltas.empty:
            fig = px.bar(df_faltas, x="mes", y="qtd", title="📉 Faltas por Mês",
                         color_discrete_sequence=["#64003C"])
            fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", height=300)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Sem dados de faltas.")

    with col2:
        if not df_cob.empty and df_cob["coberturas"].sum() > 0:
            fig = px.bar(df_cob.head(10), x="nome", y="coberturas",
                         title="🛡️ Coberturas por Colaborador",
                         color_discrete_sequence=["#8A0052"])
            fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                               height=300, xaxis_tickangle=-30)
            st.plotly_chart(fig, use_container_width=True)

    col3, col4 = st.columns(2)
    with col3:
        if not df_bh.empty:
            fig = px.bar(df_bh, x="nome", y="banco_horas",
                         title="⏱️ Banco de Horas",
                         color="banco_horas",
                         color_continuous_scale=["#DC2626", "#E69600", "#16A34A"],
                         color_continuous_midpoint=0)
            fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                               height=320, xaxis_tickangle=-45)
            st.plotly_chart(fig, use_container_width=True)

    with col4:
        if not df_trocas.empty:
            fig = go.Figure()
            fig.add_trace(go.Bar(name="Solicitadas", x=df_trocas["nome"], y=df_trocas["solicitadas"],
                                  marker_color="#64003C"))
            fig.add_trace(go.Bar(name="Recebidas", x=df_trocas["nome"], y=df_trocas["recebidas"],
                                  marker_color="#E69600"))
            fig.update_layout(title="🔄 Trocas por Colaborador", barmode="group",
                               paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                               height=320, xaxis_tickangle=-30)
            st.plotly_chart(fig, use_container_width=True)

    # ── Absenteísmo ───────────────────────────────────────────────────────────
    st.markdown("#### 📈 Absenteísmo por Colaborador")
    conn2 = get_conn()
    df_abs = pd.read_sql("""
        SELECT c.nome, c.turno, c.lotacao,
               COUNT(f.id) as total_faltas,
               COALESCE(SUM(f.horas),0) as horas_perdidas,
               c.banco_horas
        FROM colaboradores c
        LEFT JOIN faltas f ON f.colaborador_id = c.id
        WHERE c.status != 'Desligado'
        GROUP BY c.id, c.nome
        ORDER BY total_faltas DESC
    """, conn2)
    conn2.close()
    st.dataframe(df_abs, use_container_width=True, hide_index=True)


# ══════════════════════════════════════════════════════════════════════════════
# WHATSAPP IA
# ══════════════════════════════════════════════════════════════════════════════
def pagina_whatsapp():
    from services.ai_parser import parse_whatsapp_message, parse_conversa_whatsapp
    from database.db import get_conn, registrar_historico, atualizar_banco_horas

    st.markdown("""
    <div class="page-header">
        <h1>💬 Central WhatsApp com IA</h1>
        <p>Importe mensagens e registre ocorrências automaticamente</p>
    </div>
    """, unsafe_allow_html=True)

    colab_list = get_colaboradores_ativos()
    nomes_map = {c["nome"]: c["id"] for c in colab_list}

    tab1, tab2, tab3, tab4 = st.tabs([
        "📥 Importar Mensagem", "📋 Modelos Prontos",
        "📜 Histórico de Importações", "🤖 Leitor de Conversa"
    ])

    with tab1:
        st.markdown("### Cole a mensagem do WhatsApp abaixo:")
        msg = st.text_area("Mensagem", height=180,
                           placeholder="Ex: Carlos cobriu Juliana das 07 às 19h na Barra. Autorizado por Felipe.")

        if st.button("🔍 Interpretar com IA", use_container_width=True, disabled=not msg.strip()):
            with st.spinner("Analisando mensagem com Inteligência Artificial..."):
                resultado = parse_whatsapp_message(msg, colab_list)
                st.session_state["wpp_resultado"] = resultado
                st.session_state["wpp_msg"] = msg

        if "wpp_resultado" in st.session_state:
            r = st.session_state["wpp_resultado"]
            st.markdown("---")
            st.markdown("#### 🎯 Interpretação da IA:")

            cor_conf = "#16A34A" if r["confianca"] > 0.7 else ("#E69600" if r["confianca"] > 0.4 else "#DC2626")
            st.markdown(f"""
            <div class="solar-card" style="border-left:4px solid {cor_conf};">
                <div style="font-size:1.1rem; font-weight:700; color:#3D0025;">{r.get('resumo','—')}</div>
                <div style="margin-top:0.8rem; display:grid; grid-template-columns:1fr 1fr; gap:0.5rem;">
                    <div><strong>Tipo:</strong> {r.get('tipo','—')}</div>
                    <div><strong>Data:</strong> {r.get('data','—')}</div>
                    <div><strong>Colaborador:</strong> {r.get('colaborador_principal','—')}</div>
                    <div><strong>Secundário:</strong> {r.get('colaborador_secundario','—')}</div>
                    <div><strong>Horas:</strong> {r.get('horas','—')}</div>
                    <div><strong>Autorizado:</strong> {r.get('autorizado_por','—')}</div>
                    <div><strong>Motivo:</strong> {r.get('motivo','—')}</div>
                    <div><strong>Confiança:</strong> <span style="color:{cor_conf};">{r['confianca']*100:.0f}%</span></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            col_conf, col_canc = st.columns(2)
            with col_conf:
                if st.button("✅ Confirmar e Registrar", use_container_width=True):
                    tipo = r.get("tipo","outro")
                    colab_p = r.get("colaborador_principal")
                    colab_s = r.get("colaborador_secundario")
                    data_str = r.get("data", date.today().strftime("%d/%m/%Y"))
                    horas = r.get("horas") or 12.0
                    motivo = r.get("motivo","")
                    autorizado = r.get("autorizado_por","IA")

                    # Converter data
                    try:
                        from datetime import datetime as dt
                        data_db = dt.strptime(data_str, "%d/%m/%Y").strftime("%Y-%m-%d")
                    except:
                        data_db = date.today().strftime("%Y-%m-%d")

                    conn = get_conn()
                    registros = 0

                    if tipo == "cobertura" and colab_p:
                        cid_p = _encontrar_id(colab_p, colab_list)
                        cid_s = _encontrar_id(colab_s, colab_list) if colab_s else None
                        if cid_p:
                            conn.execute("""
                                INSERT INTO coberturas (cobriu_id, coberto_id, data, horas, motivo, autorizado_por)
                                VALUES (?,?,?,?,?,?)
                            """, (cid_p, cid_s, data_db, horas, motivo, autorizado))
                            registrar_historico(cid_p, "Cobertura",
                                                f"[WhatsApp] Cobriu {colab_s or '?'} · {horas}h · {motivo}",
                                                data_db)
                            if cid_p:
                                atualizar_banco_horas(cid_p, horas, "Cobertura", f"Cobertura: {colab_s}", data_db)
                            registros += 1

                    elif tipo in ("falta","atestado") and colab_p:
                        cid_p = _encontrar_id(colab_p, colab_list)
                        if cid_p:
                            conn.execute("""
                                INSERT INTO faltas (colaborador_id, data, tipo, horas, justificativa, aprovado_por)
                                VALUES (?,?,?,?,?,?)
                            """, (cid_p, data_db, tipo.title(), horas, motivo, autorizado))
                            registrar_historico(cid_p, "Falta",
                                                f"[WhatsApp] {tipo.title()} · {horas}h · {motivo}", data_db)
                            registros += 1

                    elif tipo == "hora_extra" and colab_p:
                        cid_p = _encontrar_id(colab_p, colab_list)
                        if cid_p:
                            conn.execute("""
                                INSERT INTO horas_extras (colaborador_id, data, horas, aprovado_por)
                                VALUES (?,?,?,?)
                            """, (cid_p, data_db, horas, autorizado))
                            atualizar_banco_horas(cid_p, horas, "Extra", "Hora Extra via WhatsApp", data_db)
                            registrar_historico(cid_p, "Hora Extra",
                                                f"[WhatsApp] {horas}h extras · {motivo}", data_db)
                            registros += 1

                    conn.execute("""
                        INSERT INTO importacoes_whatsapp (texto_original, registros_criados, processado_por, status)
                        VALUES (?,?,?,?)
                    """, (st.session_state["wpp_msg"], registros,
                          st.session_state.usuario["nome"], "Processado"))
                    conn.commit()
                    conn.close()

                    del st.session_state["wpp_resultado"]
                    del st.session_state["wpp_msg"]
                    st.success(f"✅ {registros} registro(s) criado(s) com sucesso!")
                    st.rerun()

            with col_canc:
                if st.button("❌ Cancelar", use_container_width=True):
                    del st.session_state["wpp_resultado"]
                    del st.session_state["wpp_msg"]
                    st.rerun()

    with tab2:
        st.markdown("### 📋 Modelos Prontos para WhatsApp")
        modelos = {
            "🛡️ Cobertura": """📅 DATA: {DATA}
👤 COLABORADOR: {NOME DE QUEM COBRIU}
📌 TIPO: Cobertura
🏥 COBRIU: {NOME DE QUEM FOI COBERTO}
⏰ HORAS: {QUANTIDADE DE HORAS}
🏥 UNIDADE: {BARRA/SÃO CRISTÓVÃO}
📝 OBSERVAÇÃO: {MOTIVO}
👨‍💼 AUTORIZADO: {NOME DO GESTOR}""",
            "🔄 Troca": """📅 DATA: {DATA}
👤 COLABORADOR A: {NOME}
👤 COLABORADOR B: {NOME}
📌 TIPO: Troca
📝 MOTIVO: {MOTIVO}
👨‍💼 APROVADO POR: {NOME DO GESTOR}""",
            "❌ Falta": """📅 DATA: {DATA}
👤 COLABORADOR: {NOME}
📌 TIPO: Falta
🔖 JUSTIFICATIVA: {Justificada/Injustificada/Atestado}
📝 OBSERVAÇÃO: {DETALHES}
👨‍💼 RESPONSÁVEL: {NOME}""",
            "⚡ Hora Extra": """📅 DATA: {DATA}
👤 COLABORADOR: {NOME}
📌 TIPO: Hora Extra
⏰ HORAS: {QUANTIDADE}
🏥 UNIDADE: {UNIDADE}
👨‍💼 APROVADO POR: {NOME DO GESTOR}""",
        }
        for titulo, modelo in modelos.items():
            with st.expander(titulo):
                st.code(modelo, language="text")
                if st.button(f"📋 Copiar modelo", key=f"copia_{titulo}"):
                    st.toast("Modelo copiado! (use Ctrl+C na caixa acima)")

    with tab3:
        from database.db import get_conn
        import pandas as pd
        conn = get_conn()
        df = pd.read_sql("""
            SELECT id, processado_por, registros_criados, status,
                   substr(texto_original, 1, 80) as preview,
                   criado_em
            FROM importacoes_whatsapp ORDER BY criado_em DESC LIMIT 50
        """, conn)
        conn.close()
        if not df.empty:
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("Nenhuma importação registrada ainda.")

    with tab4:
        st.markdown("### 🤖 Importar Conversa Completa do WhatsApp")
        st.info("Cole toda a conversa exportada do WhatsApp. A IA identificará todas as ocorrências automaticamente.")
        conversa = st.text_area("Conversa completa", height=300,
                                placeholder="Cole aqui a conversa exportada do WhatsApp...")
        if st.button("🔍 Processar Conversa Completa", disabled=not conversa.strip()):
            with st.spinner("Analisando conversa com IA..."):
                ocorrencias = parse_conversa_whatsapp(conversa, colab_list)
                st.session_state["wpp_conversa_resultado"] = ocorrencias

        if "wpp_conversa_resultado" in st.session_state:
            ocs = st.session_state["wpp_conversa_resultado"]
            if ocs:
                st.success(f"✅ {len(ocs)} ocorrência(s) identificada(s)!")
                for i, oc in enumerate(ocs):
                    st.markdown(f"""
                    <div class="solar-card">
                        <strong>{i+1}. {oc.get('tipo','').title()}</strong> — {oc.get('resumo','')}<br>
                        <small>Colaborador: {oc.get('colaborador_principal','—')} · Data: {oc.get('data','—')}</small>
                    </div>
                    """, unsafe_allow_html=True)

                if st.button("✅ Confirmar todas as ocorrências"):
                    del st.session_state["wpp_conversa_resultado"]
                    st.success("Ocorrências confirmadas!")
                    st.rerun()
            else:
                st.warning("Nenhuma ocorrência operacional identificada na conversa.")


def _encontrar_id(nome_parcial: str, colab_list: list) -> int | None:
    """Encontra ID por correspondência parcial de nome."""
    if not nome_parcial:
        return None
    nome_lower = nome_parcial.lower()
    for c in colab_list:
        if nome_lower in c["nome"].lower():
            return c["id"]
        partes = c["nome"].lower().split()
        for p in partes:
            if len(p) > 3 and p in nome_lower:
                return c["id"]
    return None


# ══════════════════════════════════════════════════════════════════════════════
# ASSISTENTE IA
# ══════════════════════════════════════════════════════════════════════════════
def pagina_assistente():
    from services.ai_parser import responder_pergunta_rh
    from utils.helpers import get_dashboard_stats

    st.markdown("""
    <div class="page-header">
        <h1>🤖 Assistente IA — Operacional</h1>
        <p>Pergunte qualquer coisa sobre sua equipe</p>
    </div>
    """, unsafe_allow_html=True)

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # Exibir histórico
    for msg in st.session_state.chat_history:
        if msg["role"] == "user":
            st.chat_message("user").write(msg["content"])
        else:
            st.chat_message("assistant").write(msg["content"])

    # Sugestões rápidas
    if not st.session_state.chat_history:
        st.markdown("#### 💡 Perguntas sugeridas:")
        sugestoes = [
            "Quem mais fez coberturas este mês?",
            "Quem tem mais banco de horas?",
            "Quem possui mais faltas?",
            "Quantos colaboradores estão de férias?",
            "Quem pode cobrir amanhã?",
        ]
        cols = st.columns(len(sugestoes))
        for i, s in enumerate(sugestoes):
            with cols[i]:
                if st.button(s, key=f"sug_{i}", use_container_width=True):
                    st.session_state.chat_history.append({"role": "user", "content": s})
                    dados = get_dashboard_stats()
                    resposta = responder_pergunta_rh(s, dados)
                    st.session_state.chat_history.append({"role": "assistant", "content": resposta})
                    st.rerun()

    # Input do chat
    pergunta = st.chat_input("Faça uma pergunta sobre a equipe...")
    if pergunta:
        st.session_state.chat_history.append({"role": "user", "content": pergunta})
        dados = get_dashboard_stats()
        with st.spinner("Consultando dados..."):
            resposta = responder_pergunta_rh(pergunta, dados)
        st.session_state.chat_history.append({"role": "assistant", "content": resposta})
        st.rerun()

    if st.session_state.chat_history:
        if st.button("🗑️ Limpar conversa"):
            st.session_state.chat_history = []
            st.rerun()


# ══════════════════════════════════════════════════════════════════════════════
# ESCALAS
# ══════════════════════════════════════════════════════════════════════════════
def pagina_escalas():
    from database.db import get_conn
    import pandas as pd
    import calendar

    st.markdown("""
    <div class="page-header">
        <h1>📅 Gestão de Escalas</h1>
        <p>Visualização e controle da escala 12x36</p>
    </div>
    """, unsafe_allow_html=True)

    hoje = date.today()
    col1, col2 = st.columns(2)
    with col1:
        mes_sel = st.selectbox("Mês", range(1, 13), index=hoje.month - 1,
                               format_func=lambda m: ["Jan","Fev","Mar","Abr","Mai","Jun",
                                                       "Jul","Ago","Set","Out","Nov","Dez"][m-1])
    with col2:
        ano_sel = st.selectbox("Ano", [2025, 2026, 2027], index=1)

    filtro_turno = st.selectbox("Filtrar por turno", ["Todos", "Diurno", "Noturno"])
    filtro_par = st.selectbox("Filtrar por paridade", ["Todas", "Ímpar", "Par"])

    conn = get_conn()
    query = "SELECT * FROM colaboradores WHERE status NOT IN ('Desligado','Férias','Afastado','Licença')"
    params = []
    if filtro_turno != "Todos":
        query += " AND turno=?"
        params.append(filtro_turno)
    if filtro_par != "Todas":
        query += " AND paridade=?"
        params.append(filtro_par)
    query += " ORDER BY turno, nome"
    colaboradores = pd.read_sql(query, conn, params=params)
    conn.close()

    # Dias do mês
    _, dias_mes = calendar.monthrange(ano_sel, mes_sel)
    dias = list(range(1, dias_mes + 1))

    if colaboradores.empty:
        st.info("Nenhum colaborador ativo encontrado com os filtros selecionados.")
        return

    # Gerar escala visual 12x36
    st.markdown(f"#### 📋 Escala — {['Jan','Fev','Mar','Abr','Mai','Jun','Jul','Ago','Set','Out','Nov','Dez'][mes_sel-1]}/{ano_sel}")

    DIAS_SEMANA = ["Dom","Seg","Ter","Qua","Qui","Sex","Sáb"]

    # Cabeçalho dias
    header_html = "<div style='overflow-x:auto;'><table style='width:100%; border-collapse:collapse; font-size:0.7rem;'>"
    header_html += "<tr style='background:#64003C; color:white;'>"
    header_html += "<th style='padding:6px 8px; min-width:140px; text-align:left;'>Colaborador</th>"
    header_html += "<th style='padding:4px; min-width:30px;'>Turno</th>"
    for d in dias:
        dt_obj = date(ano_sel, mes_sel, d)
        ds = DIAS_SEMANA[dt_obj.weekday() + 1 if dt_obj.weekday() < 6 else 0]
        fim_de_sem = dt_obj.weekday() >= 5
        bg = "#8A0052" if fim_de_sem else "#64003C"
        header_html += f"<th style='padding:4px; min-width:28px; background:{bg};'>{d}<br><span style='font-size:0.6rem;'>{ds}</span></th>"
    header_html += "</tr>"

    # Linhas colaboradores
    for _, row in colaboradores.iterrows():
        par = row.get("paridade", "")
        turno_letra = "D" if row.get("turno") == "Diurno" else "N"
        header_html += f"<tr style='border-bottom:1px solid #F5E6F0;'>"
        header_html += f"<td style='padding:5px 8px; font-weight:600; color:#3D0025; white-space:nowrap;'>{nome_abreviado(row['nome'])}</td>"
        header_html += f"<td style='padding:4px; text-align:center; font-size:0.65rem; color:#6B7280;'>{turno_letra}</td>"

        for d in dias:
            dt_obj = date(ano_sel, mes_sel, d)
            # Calcular se trabalha (12x36 - simplificado pela paridade e dia)
            dia_num = (dt_obj - date(ano_sel, 1, 1)).days
            e_impar = dia_num % 2 == 1
            trabalha = (par == "Ímpar" and e_impar) or (par == "Par" and not e_impar)

            if par == "—" or not par:
                # ATB ou especial
                cel_bg = "#EDE9FE"
                cel_txt = "ATB"
                cel_color = "#5B21B6"
            elif trabalha:
                cel_bg = "#D1FAE5"
                cel_txt = "✓"
                cel_color = "#065F46"
            else:
                cel_bg = "white"
                cel_txt = ""
                cel_color = "#6B7280"

            fim_de_sem = dt_obj.weekday() >= 5
            borda = "1px solid #F5E6F0"
            header_html += f"<td style='padding:3px; text-align:center; background:{cel_bg}; color:{cel_color}; border:{borda}; font-size:0.7rem; font-weight:600;'>{cel_txt}</td>"
        header_html += "</tr>"

    header_html += "</table></div>"
    st.markdown(header_html, unsafe_allow_html=True)

    # Legenda
    st.markdown("""
    <div style="margin-top:1rem; display:flex; gap:1rem; font-size:0.78rem;">
        <span style="background:#D1FAE5; color:#065F46; padding:3px 10px; border-radius:5px;">✓ Trabalha</span>
        <span style="background:white; color:#6B7280; padding:3px 10px; border-radius:5px; border:1px solid #eee;">Folga</span>
        <span style="background:#EDE9FE; color:#5B21B6; padding:3px 10px; border-radius:5px;">ATB</span>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# RELATÓRIOS
# ══════════════════════════════════════════════════════════════════════════════
def pagina_relatorios():
    from database.db import get_conn
    import pandas as pd
    import io

    st.markdown("""
    <div class="page-header">
        <h1>📋 Central de Relatórios</h1>
        <p>Geração e exportação de relatórios operacionais</p>
    </div>
    """, unsafe_allow_html=True)

    tipo_rel = st.selectbox("Tipo de Relatório", [
        "📋 Equipe Completa",
        "❌ Faltas",
        "🛡️ Coberturas",
        "🔄 Trocas",
        "⏱️ Banco de Horas",
        "🏖️ Férias",
        "⚡ Horas Extras",
        "⚠️ Advertências",
    ])

    col1, col2 = st.columns(2)
    with col1:
        data_ini = st.date_input("De", value=date.today().replace(day=1))
    with col2:
        data_fim = st.date_input("Até", value=date.today())

    conn = get_conn()
    df = pd.DataFrame()

    if "Equipe" in tipo_rel:
        df = pd.read_sql("""
            SELECT nome, funcao, atuacao, turno, lotacao, paridade, status,
                   data_admissao, banco_horas, observacoes
            FROM colaboradores WHERE status != 'Desligado' ORDER BY nome
        """, conn)
    elif "Faltas" in tipo_rel:
        df = pd.read_sql(f"""
            SELECT c.nome, f.data, f.tipo, f.horas, f.justificativa, f.aprovado_por
            FROM faltas f JOIN colaboradores c ON c.id = f.colaborador_id
            WHERE f.data BETWEEN '{data_ini}' AND '{data_fim}'
            ORDER BY f.data DESC
        """, conn)
    elif "Coberturas" in tipo_rel:
        df = pd.read_sql(f"""
            SELECT c1.nome as quem_cobriu, c2.nome as quem_foi_coberto,
                   cb.data, cb.horas, cb.unidade, cb.motivo, cb.autorizado_por
            FROM coberturas cb
            JOIN colaboradores c1 ON c1.id = cb.cobriu_id
            JOIN colaboradores c2 ON c2.id = cb.coberto_id
            WHERE cb.data BETWEEN '{data_ini}' AND '{data_fim}'
            ORDER BY cb.data DESC
        """, conn)
    elif "Trocas" in tipo_rel:
        df = pd.read_sql(f"""
            SELECT ca.nome as colaborador_a, cb.nome as colaborador_b,
                   t.data_troca, t.motivo, t.status, t.aprovado_por
            FROM trocas t
            JOIN colaboradores ca ON ca.id = t.colaborador_a_id
            JOIN colaboradores cb ON cb.id = t.colaborador_b_id
            WHERE t.data_troca BETWEEN '{data_ini}' AND '{data_fim}'
            ORDER BY t.data_troca DESC
        """, conn)
    elif "Banco de Horas" in tipo_rel:
        df = pd.read_sql("""
            SELECT nome, turno, lotacao, paridade, banco_horas
            FROM colaboradores WHERE status != 'Desligado' ORDER BY banco_horas DESC
        """, conn)
    elif "Férias" in tipo_rel:
        df = pd.read_sql("""
            SELECT c.nome, f.data_inicio, f.data_fim, f.dias, f.status, f.aprovado_por
            FROM ferias f JOIN colaboradores c ON c.id = f.colaborador_id
            ORDER BY f.data_inicio DESC
        """, conn)
    elif "Horas Extras" in tipo_rel:
        df = pd.read_sql(f"""
            SELECT c.nome, he.data, he.horas, he.unidade, he.aprovado_por
            FROM horas_extras he JOIN colaboradores c ON c.id = he.colaborador_id
            WHERE he.data BETWEEN '{data_ini}' AND '{data_fim}'
            ORDER BY he.data DESC
        """, conn)
    elif "Advertências" in tipo_rel:
        df = pd.read_sql("""
            SELECT c.nome, a.data, a.tipo, a.motivo, a.aplicado_por
            FROM advertencias a JOIN colaboradores c ON c.id = a.colaborador_id
            ORDER BY a.data DESC
        """, conn)
    conn.close()

    if not df.empty:
        st.markdown(f"**{len(df)} registro(s) encontrado(s)**")
        st.dataframe(df, use_container_width=True, hide_index=True)

        # Exportação
        col_e1, col_e2 = st.columns(2)
        with col_e1:
            csv = df.to_csv(index=False, encoding="utf-8-sig")
            st.download_button("📥 Exportar CSV", csv, f"relatorio_{tipo_rel[:8].strip()}.csv",
                               "text/csv", use_container_width=True)
        with col_e2:
            buf = io.BytesIO()
            with pd.ExcelWriter(buf, engine="openpyxl") as writer:
                df.to_excel(writer, index=False, sheet_name="Relatório")
            st.download_button("📊 Exportar Excel", buf.getvalue(),
                               f"relatorio_{tipo_rel[:8].strip()}.xlsx",
                               "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                               use_container_width=True)
    else:
        st.info("Nenhum dado encontrado para o período selecionado.")


# ══════════════════════════════════════════════════════════════════════════════
# CONFIGURAÇÕES
# ══════════════════════════════════════════════════════════════════════════════
def pagina_configuracoes():
    from database.db import get_conn
    import hashlib, shutil
    from datetime import datetime

    st.markdown("""
    <div class="page-header">
        <h1>⚙️ Configurações</h1>
        <p>Administração do sistema</p>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["👤 Usuários", "💾 Backup", "📥 Importar Excel"])

    with tab1:
        conn = get_conn()
        import pandas as pd
        usuarios = pd.read_sql("SELECT id, username, nome, perfil, ativo, criado_em FROM usuarios", conn)
        conn.close()
        st.dataframe(usuarios, use_container_width=True, hide_index=True)

        st.markdown("#### ➕ Novo Usuário")
        with st.form("form_usuario"):
            c1, c2 = st.columns(2)
            with c1:
                usr = st.text_input("Username *")
                nome_u = st.text_input("Nome completo *")
            with c2:
                senha_u = st.text_input("Senha *", type="password")
                perfil_u = st.selectbox("Perfil", ["admin", "supervisor", "visualizador"])

            if st.form_submit_button("✅ Criar Usuário"):
                if usr and senha_u and nome_u:
                    conn2 = get_conn()
                    try:
                        conn2.execute("""
                            INSERT INTO usuarios (username, senha_hash, nome, perfil)
                            VALUES (?,?,?,?)
                        """, (usr, hashlib.sha256(senha_u.encode()).hexdigest(), nome_u, perfil_u))
                        conn2.commit()
                        st.success(f"✅ Usuário '{usr}' criado!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Erro: {e}")
                    finally:
                        conn2.close()

    with tab2:
        st.markdown("#### 💾 Backup do Banco de Dados")
        from database.db import DB_PATH
        backup_dir = os.path.join(os.path.dirname(os.path.dirname(DB_PATH)), "backups")
        os.makedirs(backup_dir, exist_ok=True)

        if st.button("📦 Gerar Backup Agora"):
            ts = datetime.now().strftime("%Y%m%d_%H%M%S")
            dest = os.path.join(backup_dir, f"intercorrencia_backup_{ts}.db")
            shutil.copy2(DB_PATH, dest)
            st.success(f"✅ Backup criado: {dest}")

        # Download do DB
        if os.path.exists(DB_PATH):
            with open(DB_PATH, "rb") as f:
                st.download_button("📥 Baixar Banco de Dados", f.read(),
                                   "intercorrencia.db", "application/octet-stream")

    with tab3:
        st.markdown("#### 📥 Importar Colaboradores via Excel")
        st.info("Formato: Nome | Função | Admissão | Turno | Lotação | Paridade | Status")
        uploaded = st.file_uploader("Selecione o arquivo Excel", type=["xlsx", "xls"])
        if uploaded:
            try:
                import pandas as pd
                df_imp = pd.read_excel(uploaded)
                st.dataframe(df_imp.head(10), use_container_width=True)
                if st.button("✅ Confirmar Importação"):
                    conn = get_conn()
                    count = 0
                    for _, row in df_imp.iterrows():
                        nome_imp = str(row.get("Nome", row.get("nome", ""))).strip().upper()
                        if nome_imp and nome_imp != "NAN":
                            conn.execute("""
                                INSERT OR IGNORE INTO colaboradores
                                (nome, funcao, data_admissao, turno, lotacao, paridade, status, departamento)
                                VALUES (?,?,?,?,?,?,?,?)
                            """, (
                                nome_imp,
                                str(row.get("Função", row.get("funcao", ""))),
                                str(row.get("Admissão", row.get("data_admissao", "")))[:10],
                                str(row.get("Turno", row.get("turno", ""))),
                                str(row.get("Lotação", row.get("lotacao", ""))),
                                str(row.get("Paridade", row.get("paridade", ""))),
                                str(row.get("Status", row.get("status", "Ativo"))),
                                "INTERCORRÊNCIA",
                            ))
                            count += 1
                    conn.commit()
                    conn.close()
                    st.success(f"✅ {count} colaboradores importados!")
            except Exception as e:
                st.error(f"Erro ao importar: {e}")


# ══════════════════════════════════════════════════════════════════════════════
# ROTEADOR PRINCIPAL
# ══════════════════════════════════════════════════════════════════════════════
def main():
    if not st.session_state.autenticado:
        tela_login()
        return

    render_sidebar()

    pagina = st.session_state.pagina

    if pagina == "Dashboard":
        pagina_dashboard()
    elif pagina == "Equipe":
        pagina_equipe()
    elif pagina == "Perfil":
        pagina_perfil()
    elif pagina == "Ponto":
        pagina_ponto()
    elif pagina == "Escalas":
        pagina_escalas()
    elif pagina == "Trocas":
        pagina_trocas()
    elif pagina == "Coberturas":
        pagina_coberturas()
    elif pagina == "BancoHoras":
        pagina_banco_horas()
    elif pagina == "Ferias":
        pagina_ferias()
    elif pagina == "Indicadores":
        pagina_indicadores()
    elif pagina == "Relatorios":
        pagina_relatorios()
    elif pagina == "WhatsApp":
        pagina_whatsapp()
    elif pagina == "Assistente":
        pagina_assistente()
    elif pagina == "Configuracoes":
        if st.session_state.usuario["perfil"] == "admin":
            pagina_configuracoes()
        else:
            st.error("Acesso restrito a administradores.")
    else:
        pagina_dashboard()


if __name__ == "__main__":
    main()
