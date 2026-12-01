
import streamlit as st
import pandas as pd
from datetime import datetime, timedelta

# ==========================================
# CONFIGURAÇÃO
# ==========================================

st.set_page_config(
    page_title="YourSAFEF | Segurança Inteligente",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# IDENTIDADE VISUAL
# ==========================================

st.markdown("""
<style>
.stApp {
    background: #0b1220;
    color: #f1f5f9;
}

[data-testid="stSidebar"] {
    background: #111c2e;
    border-right: 1px solid #263750;
}

[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

.hero {
    background: linear-gradient(110deg, #142c47, #103b42);
    border: 1px solid #28566a;
    border-radius: 18px;
    padding: 30px;
    margin-bottom: 22px;
}

.hero-label {
    color: #55e1d1;
    font-size: 11px;
    font-weight: bold;
    letter-spacing: 2px;
}

.hero h1 {
    color: white;
    font-size: 36px;
    margin: 12px 0;
}

.hero p {
    color: #cbd5e1;
    margin-bottom: 0;
}

.demo {
    background: #352b17;
    border: 1px solid #a47a28;
    color: #ffd77a;
    padding: 13px 17px;
    border-radius: 10px;
    margin-bottom: 25px;
    font-size: 13px;
}

.metric {
    background: #152238;
    border: 1px solid #2a405e;
    border-radius: 14px;
    padding: 20px;
    min-height: 125px;
}

.metric-label {
    color: #a9bfd9;
    font-size: 13px;
}

.metric-value {
    color: white;
    font-size: 30px;
    font-weight: 700;
    margin-top: 9px;
}

.metric-detail {
    color: #65d9cc;
    font-size: 11px;
    margin-top: 5px;
}

.section-title {
    color: #f8fafc;
    font-size: 21px;
    font-weight: 700;
    margin-top: 30px;
    margin-bottom: 5px;
}

.section-subtitle {
    color: #94a3b8;
    font-size: 12px;
    margin-bottom: 18px;
}

.info-card {
    background: #152238;
    border: 1px solid #2a405e;
    border-radius: 14px;
    padding: 20px;
    margin-bottom: 12px;
}

.status-pending {
    background: #352b17;
    border: 1px solid #a47a28;
    color: #ffd77a;
    padding: 12px;
    border-radius: 9px;
}

.status-safe {
    color: #65d9cc;
    font-weight: bold;
}

.small-text {
    color: #94a3b8;
    font-size: 12px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #2a405e;
    border-radius: 10px;
}

h1, h2, h3 {
    color: #f8fafc !important;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# DADOS ILUSTRATIVOS
# ==========================================

agora = datetime.now()

ocorrencias = pd.DataFrame([
    {
        "Horário": (agora - timedelta(minutes=5)).strftime("%d/%m/%Y %H:%M"),
        "Ocorrência": "Capacete ausente",
        "EPI": "Capacete",
        "Status": "Alerta"
    },
    {
        "Horário": (agora - timedelta(minutes=15)).strftime("%d/%m/%Y %H:%M"),
        "Ocorrência": "Colete detectado",
        "EPI": "Colete",
        "Status": "Seguro"
    },
    {
        "Horário": (agora - timedelta(minutes=25)).strftime("%d/%m/%Y %H:%M"),
        "Ocorrência": "Capacete detectado",
        "EPI": "Capacete",
        "Status": "Seguro"
    },
    {
        "Horário": (agora - timedelta(minutes=35)).strftime("%d/%m/%Y %H:%M"),
        "Ocorrência": "Colete ausente",
        "EPI": "Colete",
        "Status": "Alerta"
    },
    {
        "Horário": (agora - timedelta(minutes=45)).strftime("%d/%m/%Y %H:%M"),
        "Ocorrência": "Capacete detectado",
        "EPI": "Capacete",
        "Status": "Seguro"
    }
])

# ==========================================
# MENU LATERAL
# ==========================================

with st.sidebar:
    st.markdown("## 🛡️ YourSAFEF")
    st.caption("SEGURANÇA INTELIGENTE")
    st.divider()

    pagina = st.radio(
        "MENU PRINCIPAL",
        [
            "Visão geral",
            "Monitoramento",
            "Ocorrências",
            "Sobre o projeto"
        ]
    )

    st.divider()

    st.markdown("### STATUS DO PROJETO")
    st.success("Protótipo em desenvolvimento")
    st.caption("Versão 0.3.0")
    st.caption("Integração com câmera e IA pendente.")

# ==========================================
# CABEÇALHO
# ==========================================

st.markdown("""
<div class="hero">
    <div class="hero-label">PLATAFORMA DE SEGURANÇA OCUPACIONAL</div>
    <h1>🛡️ YourSAFEF</h1>
    <p>Monitoramento inteligente do uso de equipamentos de proteção individual.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="demo">
    ⚠️ <b>MODO DEMONSTRAÇÃO</b> — Os registros e indicadores apresentados
    são ilustrativos. A câmera e os modelos de inteligência artificial
    ainda não estão conectados.
</div>
""", unsafe_allow_html=True)

# ==========================================
# VISÃO GERAL
# ==========================================

if pagina == "Visão geral":

    st.markdown("## Painel geral")
    st.markdown(
        '<div class="section-subtitle">Resumo ilustrativo dos indicadores de segurança.</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)

    indicadores = [
        (col1, "PESSOAS MONITORADAS", "—", "Aguardando câmera"),
        (col2, "EPIs IDENTIFICADOS", "—", "Aguardando modelos YOLO"),
        (col3, "OCORRÊNCIAS", "2", "Registros ilustrativos"),
        (col4, "STATUS DO SISTEMA", "Em testes", "Protótipo em desenvolvimento")
    ]

    for coluna, titulo, valor, detalhe in indicadores:
        with coluna:
            st.markdown(f"""
            <div class="metric">
                <div class="metric-label">{titulo}</div>
                <div class="metric-value">{valor}</div>
                <div class="metric-detail">{detalhe}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Monitoramento de EPIs</div>',
                unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">Equipamentos previstos para identificação pelo sistema.</div>',
        unsafe_allow_html=True
    )

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("""
        <div class="info-card">
            <h3>🪖 Capacete de segurança</h3>
            <p class="small-text">Identificação de capacete presente ou ausente.</p>
            <div class="status-pending">⏳ Modelo de IA aguardando integração</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="info-card">
            <h3>🦺 Colete refletivo</h3>
            <p class="small-text">Identificação de colete presente ou ausente.</p>
            <div class="status-pending">⏳ Modelo de IA aguardando integração</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Atividade recente</div>',
                unsafe_allow_html=True)

    st.dataframe(
        ocorrencias,
        use_container_width=True,
        hide_index=True
    )

    st.markdown('<div class="section-title">Análise de ocorrências</div>',
                unsafe_allow_html=True)

    graf1, graf2 = st.columns(2)

    with graf1:
        st.markdown("#### Ocorrências por equipamento")
        st.bar_chart(
            pd.DataFrame({
                "Ocorrências": [1, 1]
            }, index=["Capacete", "Colete"])
        )

    with graf2:
        st.markdown("#### Distribuição dos registros")
        st.bar_chart(
            pd.DataFrame({
                "Registros": [3, 2]
            }, index=["Seguro", "Alerta"])
        )

    st.caption("Gráficos baseados exclusivamente nos dados ilustrativos desta demonstração.")

# ==========================================
# MONITORAMENTO
# ==========================================

elif pagina == "Monitoramento":

    st.markdown("## Central de monitoramento")
    st.caption("Área destinada ao acompanhamento dos EPIs identificados pela inteligência artificial.")

    st.markdown("""
    <div class="info-card">
        <h3>📹 Captura de imagem</h3>
        <div class="status-pending">
            ⏳ Câmera ainda não conectada
        </div>
        <p class="small-text">
            A captura em tempo real será integrada posteriormente.
        </p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("""
        <div class="info-card">
            <h3>🪖 Detecção de capacete</h3>
            <p class="small-text">Modelo YOLO para identificação de capacete e ausência de capacete.</p>
            <div class="status-pending">Aguardando integração</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="info-card">
            <h3>🦺 Detecção de colete</h3>
            <p class="small-text">Modelo YOLO para identificação de colete e ausência de colete.</p>
            <div class="status-pending">Aguardando integração</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### Fluxo de funcionamento previsto")

    st.info(
        "Câmera → Processamento de imagem → Inteligência artificial "
        "→ Identificação dos EPIs → Registro de ocorrência → Alerta de segurança."
    )

# ==========================================
# OCORRÊNCIAS
# ==========================================

elif pagina == "Ocorrências":

    st.markdown("## Histórico de ocorrências")
    st.caption("Consulta dos registros ilustrativos do protótipo.")

    filtro = st.selectbox(
        "Filtrar por status",
        ["Todas", "Alerta", "Seguro"]
    )

    if filtro == "Todas":
        dados = ocorrencias
    else:
        dados = ocorrencias[ocorrencias["Status"] == filtro]

    st.dataframe(
        dados,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("### Resumo")

    c1, c2 = st.columns(2)

    with c1:
        st.metric("Alertas ilustrativos", 2)

    with c2:
        st.metric("Registros seguros ilustrativos", 3)

    st.caption("Os dados exibidos não representam eventos reais.")

# ==========================================
# SOBRE O PROJETO
# ==========================================

elif pagina == "Sobre o projeto":

    st.markdown("## Sobre o YourSAFEF")

    st.markdown("""
    O **YourSAFEF** é um projeto de tecnologia voltado à segurança
    ocupacional, utilizando visão computacional e inteligência artificial
    para auxiliar na identificação do uso de Equipamentos de Proteção
    Individual (EPIs).
    """)

    st.markdown("### Objetivo")

    st.write(
        "Desenvolver um sistema capaz de identificar a utilização "
        "de capacetes e coletes de segurança, contribuindo para "
        "a prevenção de situações de risco no ambiente industrial."
    )

    st.markdown("### Tecnologias previstas")

    tecnologias = [
        ("Python", "Linguagem de programação"),
        ("YOLO", "Detecção de objetos por inteligência artificial"),
        ("OpenCV", "Processamento de imagens"),
        ("Streamlit", "Interface da plataforma"),
        ("Arduino", "Sinalização física de alertas"),
        ("Telegram", "Envio de notificações de segurança")
    ]

    for nome, descricao in tecnologias:
        st.markdown(f"- **{nome}:** {descricao}")

    st.markdown("### Equipamentos monitorados")

    st.markdown("""
    - 🪖 Capacete de segurança
    - 🦺 Colete refletivo
    """)

    st.markdown("### Desenvolvimento")

    st.markdown("""
    **YourSAFEF — Sistema inteligente de monitoramento de EPIs**

    <span style="color:#55e1d1">Versão 0.3.0</span>

    Protótipo em desenvolvimento.
    """, unsafe_allow_html=True)

# ==========================================
# RODAPÉ
# ==========================================

st.divider()

st.markdown(
    "<div style='text-align:center;color:#718096;font-size:11px;'>"
    "YourSAFEF © 2026 | Segurança inteligente e tecnologia industrial"
    "</div>",
    unsafe_allow_html=True
)

