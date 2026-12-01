import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import plotly.express as px

st.set_page_config(page_title="YourSAFEF | Segurança Inteligente", page_icon="🛡️", layout="wide")

st.markdown("""
<style>
:root{--bg:#0b1220;--panel:#111d30;--line:#2a405c;--text:#f3f6fb;--muted:#aab9cc}
.stApp{background:var(--bg);color:var(--text)}
[data-testid="stSidebar"]{background:#101b2c;border-right:1px solid var(--line)}
[data-testid="stSidebar"] *{color:var(--text)}
.block-container{padding-top:2rem;padding-bottom:3rem}
h1,h2,h3{color:var(--text)!important;letter-spacing:-.02em}
.hero{background:linear-gradient(115deg,#172d48,#12383b);border:1px solid #31546a;border-radius:18px;padding:26px 28px;margin-bottom:18px}
.hero-kicker{color:#75d9d0;text-transform:uppercase;letter-spacing:.12em;font-size:.75rem;font-weight:700}
.hero h1{margin:7px 0 5px;font-size:2.35rem}
.hero p{margin:0;color:#c5d4e5}
.demo{background:#332a17;border:1px solid #8a6d2c;color:#ffe5a3;padding:12px 15px;border-radius:12px;margin:12px 0 22px}
.section-note{color:#aab9cc;font-size:.9rem;margin-top:-8px;margin-bottom:14px}
.metric-card,.info-card{background:linear-gradient(145deg,#16263d,#111d30);border:1px solid #2a405c;border-radius:15px;padding:17px 18px;min-height:118px}
.metric-label{color:#aebed1;font-size:.82rem;margin-bottom:8px}
.metric-value{color:#f6f9ff;font-size:1.75rem;font-weight:750;line-height:1.15}
.metric-help{color:#8fa4bd;font-size:.75rem;margin-top:8px}
.status-pill{display:inline-block;border-radius:999px;padding:5px 10px;font-size:.78rem;font-weight:700;background:#3b3019;color:#ffdf91;border:1px solid #80652c}
.info-card p{margin-bottom:0;color:#aab9cc}
div[data-testid="stDataFrame"]{border:1px solid #2a405c;border-radius:12px;overflow:hidden}
hr{border-color:#2a405c}
</style>
""", unsafe_allow_html=True)

# Dados demonstrativos: não representam detecções reais.
agora = datetime.now()
eventos = pd.DataFrame([
    {"Horário": agora-timedelta(minutes=8), "Ocorrência":"Capacete ausente", "EPI":"Capacete", "Status":"Alerta"},
    {"Horário": agora-timedelta(minutes=24), "Ocorrência":"Colete detectado", "EPI":"Colete", "Status":"Seguro"},
    {"Horário": agora-timedelta(minutes=41), "Ocorrência":"Capacete detectado", "EPI":"Capacete", "Status":"Seguro"},
    {"Horário": agora-timedelta(minutes=57), "Ocorrência":"Colete ausente", "EPI":"Colete", "Status":"Alerta"},
    {"Horário": agora-timedelta(minutes=83), "Ocorrência":"Capacete detectado", "EPI":"Capacete", "Status":"Seguro"},
])

with st.sidebar:
    st.markdown("## 🛡️ YourSAFEF")
    st.caption("SEGURANÇA INTELIGENTE")
    st.divider()
    pagina = st.radio("MENU PRINCIPAL", ["Visão geral","Monitoramento","Ocorrências","Sobre o projeto"])
    st.divider()
    st.markdown("**STATUS DO PROJETO**")
    st.markdown('<span class="status-pill">Protótipo em desenvolvimento</span>', unsafe_allow_html=True)
    st.caption("Versão 0.2.0")
    st.caption("Câmera e modelos de IA ainda não conectados.")

st.markdown("""
<div class="hero">
  <div class="hero-kicker">Plataforma de segurança ocupacional</div>
  <h1>🛡️ YourSAFEF</h1>
  <p>Monitoramento inteligente do uso de equipamentos de proteção individual.</p>
</div>
<div class="demo"><strong>MODO DEMONSTRAÇÃO</strong> — os registros e indicadores desta versão são ilustrativos.
Nenhuma câmera ou modelo de inteligência artificial está conectado neste momento.</div>
""", unsafe_allow_html=True)

if pagina == "Visão geral":
    st.subheader("Painel geral")
    st.markdown('<div class="section-note">Resumo visual do protótipo. Os números abaixo não representam monitoramento real.</div>', unsafe_allow_html=True)
    metricas = [
        ("Pessoas monitoradas","—","Disponível após integração com a câmera"),
        ("EPIs identificados","—","Aguardando conexão dos modelos YOLO"),
        ("Ocorrências ilustrativas","2","Exemplo de alertas no painel"),
        ("Status do sistema","Em testes","Protótipo sem captura em tempo real"),
    ]
    cols = st.columns(4)
    for col,(rotulo,valor,ajuda) in zip(cols,metricas):
        with col:
            st.markdown(f'<div class="metric-card"><div class="metric-label">{rotulo}</div><div class="metric-value">{valor}</div><div class="metric-help">{ajuda}</div></div>',unsafe_allow_html=True)
    st.write("")
    st.subheader("Atividade recente")
    visual=eventos.copy()
    visual["Horário"]=visual["Horário"].dt.strftime("%d/%m/%Y %H:%M")
    st.dataframe(visual,use_container_width=True,hide_index=True)
    a,b=st.columns(2)
    with a:
        st.subheader("Ocorrências por EPI")
        dados=pd.DataFrame({"Tipo":["Capacete ausente","Colete ausente"],"Quantidade":[1,1]})
        fig=px.bar(dados,x="Tipo",y="Quantidade",text="Quantidade")
        fig.update_traces(marker_color="#55a6ff",textposition="outside")
        fig.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",margin=dict(l=10,r=10,t=25,b=10),showlegend=False)
        st.plotly_chart(fig,use_container_width=True)
    with b:
        st.subheader("Distribuição dos registros")
        dados_status=pd.DataFrame({"Status":["Seguro","Alerta"],"Quantidade":[3,2]})
        fig2=px.pie(dados_status,names="Status",values="Quantidade",hole=.62)
        fig2.update_traces(textposition="inside",textinfo="percent+label")
        fig2.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",margin=dict(l=10,r=10,t=25,b=10),showlegend=False)
        st.plotly_chart(fig2,use_container_width=True)

elif pagina == "Monitoramento":
    st.subheader("Central de monitoramento")
    st.markdown('<div class="section-note">Área preparada para receber a câmera e os modelos de visão computacional.</div>',unsafe_allow_html=True)
    st.warning("Captura de vídeo indisponível nesta versão. A câmera será integrada em uma etapa posterior.")
    c1,c2=st.columns(2)
    with c1:
        st.markdown('<div class="info-card"><h3>🪖 Capacete</h3><p><strong>Estado:</strong> aguardando integração</p><p><strong>Modelo:</strong> YOLO — capacete / sem capacete</p></div>',unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="info-card"><h3>🦺 Colete refletivo</h3><p><strong>Estado:</strong> aguardando integração</p><p><strong>Modelo:</strong> YOLO — colete / sem colete</p></div>',unsafe_allow_html=True)
    st.write("")
    st.markdown("#### Fluxo planejado")
    etapas=st.columns(4)
    for col,num,titulo,desc in zip(etapas,["01","02","03","04"],["Captura","Detecção","Validação","Alerta"],["Receber imagem da câmera","Identificar capacete e colete","Verificar ausência de EPI","Registrar e notificar ocorrência"]):
        with col:
            st.markdown(f'<div class="info-card"><div class="hero-kicker">{num}</div><h3>{titulo}</h3><p>{desc}</p></div>',unsafe_allow_html=True)

elif pagina == "Ocorrências":
    st.subheader("Registro de ocorrências")
    st.markdown('<div class="section-note">Histórico ilustrativo para validar a apresentação e os filtros do painel.</div>',unsafe_allow_html=True)
    f1,f2=st.columns(2)
    with f1:
        filtro_status=st.multiselect("Status",["Alerta","Seguro"],default=["Alerta","Seguro"])
    with f2:
        filtro_epi=st.multiselect("Equipamento",["Capacete","Colete"],default=["Capacete","Colete"])
    filtrados=eventos[eventos["Status"].isin(filtro_status)&eventos["EPI"].isin(filtro_epi)].copy()
    filtrados["Horário"]=filtrados["Horário"].dt.strftime("%d/%m/%Y %H:%M:%S")
    st.dataframe(filtrados,use_container_width=True,hide_index=True)
    st.caption(f"{len(filtrados)} registro(s) demonstrativo(s) exibido(s).")
    st.info("Na integração real, cada ocorrência será gerada pelas detecções, com data, horário, tipo de EPI e status.")

elif pagina == "Sobre o projeto":
    st.subheader("Sobre o YourSAFEF")
    st.write("O YourSAFEF é um protótipo de sistema de monitoramento inteligente voltado à identificação do uso de equipamentos de proteção individual (EPIs), com foco inicial em capacete e colete refletivo. A proposta é utilizar visão computacional para identificar situações de ausência de EPI e gerar registros e alertas.")
    st.markdown("### Arquitetura planejada")
    arquitetura=[
        ("Visão computacional","Modelos YOLO para identificar capacete, ausência de capacete, colete e ausência de colete."),
        ("Processamento","Python e OpenCV para receber imagens e tratar as detecções."),
        ("Painel web","Streamlit para apresentar indicadores, status e histórico."),
        ("Armazenamento","Banco de dados para guardar as ocorrências."),
        ("Notificações","Telegram para encaminhar alertas de segurança."),
        ("Sinalização local","Arduino, buzzer e sinalização visual conforme a lógica definida no protótipo."),
    ]
    for titulo,descricao in arquitetura:
        st.markdown(f"**{titulo}**")
        st.write(descricao)
    st.divider()
    st.caption("YourSAFEF • Protótipo em desenvolvimento • Versão 0.2.0")
