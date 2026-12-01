import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import plotly.express as px

st.set_page_config(
    page_title="YourSAFEF | Segurança Inteligente",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Identidade visual
st.markdown("""
<style>
    .stApp { background: #0b1220; color: #edf2f7; }
    [data-testid="stSidebar"] { background: #111c2d; }
    [data-testid="stMetric"] {
        background: #142238; border: 1px solid #263a55;
        padding: 16px; border-radius: 12px;
    }
    .hero {
        background: linear-gradient(115deg, #14283d, #102b32);
        border: 1px solid #29465a; padding: 22px 24px;
        border-radius: 16px; margin-bottom: 18px;
    }
    .muted { color: #a9b8ca; }
    .demo {
        background: #332b16; border: 1px solid #78622a;
        color: #f7df9b; padding: 10px 14px; border-radius: 10px;
        margin: 8px 0 18px 0;
    }
    div[data-testid="stDataFrame"] { border: 1px solid #263a55; border-radius: 10px; }
</style>
""", unsafe_allow_html=True)

# Dados fictícios apenas para demonstrar o layout. Substituir pela integração real.
now = datetime.now()
events = pd.DataFrame([
    {"Horário": now - timedelta(minutes=8), "Ocorrência": "Capacete ausente", "EPI": "Capacete", "Status": "Alerta"},
    {"Horário": now - timedelta(minutes=24), "Ocorrência": "Colete detectado", "EPI": "Colete", "Status": "Seguro"},
    {"Horário": now - timedelta(minutes=41), "Ocorrência": "Capacete detectado", "EPI": "Capacete", "Status": "Seguro"},
    {"Horário": now - timedelta(minutes=57), "Ocorrência": "Colete ausente", "EPI": "Colete", "Status": "Alerta"},
    {"Horário": now - timedelta(minutes=83), "Ocorrência": "Capacete detectado", "EPI": "Capacete", "Status": "Seguro"},
])

with st.sidebar:
    st.markdown("# 🛡️ YourSAFEF")
    st.caption("Monitoramento inteligente de EPIs")
    st.divider()
    page = st.radio("NAVEGAÇÃO", ["Visão geral", "Ocorrências", "Monitoramento", "Sobre o projeto"])
    st.divider()
    st.caption("Protótipo em desenvolvimento")
    st.caption("Versão 0.1.0")

if page == "Visão geral":
    st.markdown("""
    <div class="hero">
      <h1 style="margin:0;color:#f4f8fc;">YourSAFEF</h1>
      <p class="muted" style="margin:6px 0 0 0;">Sistema inteligente de identificação de equipamentos de proteção individual</p>
    </div>
    <div class="demo">⚠️ MODO DEMONSTRAÇÃO — os indicadores e ocorrências abaixo são dados fictícios. Ainda não estão conectados à câmera nem aos modelos de IA.</div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Pessoas monitoradas", "—", help="Será preenchido após integração com a visão computacional.")
    c2.metric("EPIs identificados", "—")
    c3.metric("Ocorrências hoje", "2", help="Número ilustrativo.")
    c4.metric("Status do sistema", "Em testes")

    st.subheader("Últimas ocorrências — dados ilustrativos")
    view = events.copy()
    view["Horário"] = view["Horário"].dt.strftime("%d/%m/%Y %H:%M:%S")
    st.dataframe(view, use_container_width=True, hide_index=True)

    left, right = st.columns(2)
    with left:
        st.subheader("Ocorrências por tipo")
        counts = pd.DataFrame({"Tipo": ["Capacete ausente", "Colete ausente"], "Quantidade": [1, 1]})
        fig = px.bar(counts, x="Tipo", y="Quantidade", color="Tipo", text="Quantidade")
        fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    with right:
        st.subheader("Distribuição de status")
        status = pd.DataFrame({"Status": ["Seguro", "Alerta"], "Quantidade": [3, 2]})
        fig2 = px.pie(status, names="Status", values="Quantidade", hole=.58)
        fig2.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig2, use_container_width=True)

elif page == "Ocorrências":
    st.title("Registro de ocorrências")
    st.markdown('<div class="demo">Dados fictícios para validação visual. A gravação automática será implementada na integração com o modelo.</div>', unsafe_allow_html=True)
    status_filter = st.multiselect("Filtrar por status", ["Alerta", "Seguro"], default=["Alerta", "Seguro"])
    filtered = events[events["Status"].isin(status_filter)].copy()
    filtered["Horário"] = filtered["Horário"].dt.strftime("%d/%m/%Y %H:%M:%S")
    st.dataframe(filtered, use_container_width=True, hide_index=True)
    st.caption("Na próxima etapa, este histórico será alimentado pelo sistema de detecção e salvo em banco de dados.")

elif page == "Monitoramento":
    st.title("Monitoramento")
    st.warning("Câmera ainda não conectada. O Google Colab executa o código em um ambiente remoto; o acesso à webcam USB precisa ser implementado por um método compatível.")
    st.info("Etapa planejada: receber as detecções dos modelos YOLO (capacete e colete), validar a ausência de EPI e registrar alertas.")
    a, b = st.columns(2)
    with a:
        st.markdown("### 🪖 Capacete")
        st.metric("Detecção", "Aguardando integração")
    with b:
        st.markdown("### 🦺 Colete")
        st.metric("Detecção", "Aguardando integração")

elif page == "Sobre o projeto":
    st.title("Sobre o YourSAFEF")
    st.write(
        "O YourSAFEF é um protótipo de sistema de monitoramento inteligente voltado à "
        "identificação do uso de equipamentos de proteção individual (EPIs), com foco "
        "inicial em capacete e colete. A proposta é utilizar visão computacional para "
        "identificar situações de ausência de EPI e gerar registros e alertas."
    )
    st.subheader("Arquitetura planejada")
    st.markdown("""
    1. **Visão computacional:** modelos YOLO para identificar capacete e colete.
    2. **Processamento:** Python e OpenCV para receber e tratar as detecções.
    3. **Painel web:** Streamlit para exibir status e histórico.
    4. **Banco de dados:** Supabase para armazenar ocorrências.
    5. **Notificações:** Telegram para envio de alertas.
    """)
    st.caption("Este painel é uma base inicial. A integração real será feita nas próximas etapas.")
