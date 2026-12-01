
import streamlit as st
import pandas as pd
from html import escape

# =========================================
# YOURSAFEF | VERSÃO 0.4.3
# =========================================

st.set_page_config(
    page_title="YourSAFEF | Segurança Inteligente",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================
# ESTILO VISUAL
# =========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #080f1c;
    color: #edf4ff;
}

[data-testid="stSidebar"] {
    background: #0d1929;
    border-right: 1px solid #263e59;
}

[data-testid="stSidebar"] * {
    color: #dce8f7;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    color: #f1f6ff !important;
}

.metric-card {
    background: linear-gradient(145deg, #14263b, #101c2d);
    border: 1px solid #263e59;
    border-radius: 14px;
    padding: 20px;
    min-height: 125px;
}

.metric-label {
    color: #91a8c3;
    font-size: 12px;
    font-weight: 600;
}

.metric-value {
    font-size: 29px;
    font-weight: 800;
    color: #f2f7ff;
    margin-top: 12px;
}

.metric-note {
    font-size: 11px;
    color: #7dd3fc;
    margin-top: 5px;
}

.panel {
    background: #101e30;
    border: 1px solid #263e59;
    border-radius: 14px;
    padding: 20px;
}

.panel-title {
    font-size: 17px;
    font-weight: 700;
    margin-bottom: 15px;
}

.camera-screen {
    background: radial-gradient(
        ellipse at center,
        #263d50,
        #101e2e 65%,
        #091321
    );
    border: 1px solid #31516d;
    border-radius: 14px;
    min-height: 300px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 25px;
}

.camera-icon {
    font-size: 55px;
    margin-bottom: 12px;
}

.camera-title {
    font-size: 19px;
    font-weight: 700;
    color: #e5f2ff;
}

.muted {
    color: #91a8c3;
    font-size: 12px;
}

.status-ok {
    background: #103a30;
    color: #6ee7b7;
    border: 1px solid #1c7559;
    border-radius: 10px;
    padding: 15px;
    font-weight: 700;
}

.status-alert {
    background: #401e29;
    color: #fda4af;
    border: 1px solid #8d3448;
    border-radius: 10px;
    padding: 15px;
    font-weight: 700;
}

.stButton button {
    background: #087eaa;
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: 600;
}

.stButton button:hover {
    background: #0b9bcf;
    color: white;
}

hr {
    border-color: #263e59;
}
</style>
""", unsafe_allow_html=True)


# =========================================
# DADOS DE DEMONSTRAÇÃO
# =========================================

ocorrencias = pd.DataFrame([
    ["14:32:08", "Setor A", "Capacete ausente", "Alerta"],
    ["14:28:41", "Setor B", "Colete ausente", "Alerta"],
    ["14:15:20", "Setor A", "EPIs identificados", "Seguro"],
    ["13:58:12", "Setor C", "EPIs identificados", "Seguro"],
    ["13:42:55", "Setor B", "Capacete ausente", "Alerta"]
], columns=["Horário", "Área", "Ocorrência", "Status"])


# =========================================
# COMPONENTE DE TABELA
# =========================================

def mostrar_tabela(dados):

    linhas = ""

    for _, item in dados.iterrows():

        status = escape(str(item["Status"]))

        if status == "Alerta":
            cor = "#fda4af"
            fundo = "#401e29"
        else:
            cor = "#6ee7b7"
            fundo = "#103a30"

        linhas += f"""
        <tr>
            <td>{escape(str(item["Horário"]))}</td>
            <td>{escape(str(item["Área"]))}</td>
            <td>{escape(str(item["Ocorrência"]))}</td>
            <td>
                <span style="
                    background:{fundo};
                    color:{cor};
                    padding:6px 12px;
                    border-radius:20px;
                    font-weight:700;
                    font-size:12px;">
                    {status}
                </span>
            </td>
        </tr>
        """

    html = f"""
    <div style="
        overflow-x:auto;
        background:#101e30;
        border:1px solid #263e59;
        border-radius:14px;">

        <table style="
            width:100%;
            min-width:550px;
            border-collapse:collapse;
            color:#e5efff;
            font-size:13px;">

            <thead>
                <tr style="background:#172b41;color:#7dd3fc;">
                    <th style="padding:16px;text-align:left;">HORÁRIO</th>
                    <th style="padding:16px;text-align:left;">ÁREA</th>
                    <th style="padding:16px;text-align:left;">OCORRÊNCIA</th>
                    <th style="padding:16px;text-align:left;">STATUS</th>
                </tr>
            </thead>

            <tbody>
                {linhas}
            </tbody>
        </table>
    </div>
    """

    st.markdown(html, unsafe_allow_html=True)


# =========================================
# MENU LATERAL
# =========================================

with st.sidebar:

    st.markdown("# 🛡️ YourSAFEF")
    st.caption("SEGURANÇA INTELIGENTE")
    st.markdown("---")

    pagina = st.radio(
        "NAVEGAÇÃO",
        [
            "Visão geral",
            "Monitoramento",
            "Ocorrências",
            "Sobre o projeto"
        ]
    )

    st.markdown("---")
    st.markdown("**SISTEMA**")
    st.markdown("🟡 Modo demonstração")
    st.caption("Versão 0.4.3")


# =========================================
# CABEÇALHO
# =========================================

st.markdown("""
<div style="color:#65c8ef;font-size:12px;font-weight:700;letter-spacing:2px;">
INDUSTRIAL SAFETY INTELLIGENCE
</div>
""", unsafe_allow_html=True)

st.title("Painel de Segurança")

st.markdown(
    '<p style="color:#91a8c3;">'
    'Monitoramento inteligente de equipamentos de proteção individual'
    '</p>',
    unsafe_allow_html=True
)


# =========================================
# VISÃO GERAL
# =========================================

if pagina == "Visão geral":

    st.markdown("### Indicadores operacionais")

    colunas = st.columns(4)

    indicadores = [
        ("TRABALHADORES MONITORADOS", "08", "Dados demonstrativos"),
        ("EPIs IDENTIFICADOS", "92%", "Taxa demonstrativa"),
        ("OCORRÊNCIAS", "03", "Registros ilustrativos"),
        ("STATUS DO SISTEMA", "ATIVO", "Painel demonstrativo")
    ]

    for coluna, indicador in zip(colunas, indicadores):

        titulo, valor, nota = indicador

        with coluna:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{titulo}</div>
                <div class="metric-value">{valor}</div>
                <div class="metric-note">{nota}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("")

    esquerda, direita = st.columns([1.6, 1])

    with esquerda:

        st.markdown("### Monitoramento visual")

        st.markdown("""
        <div class="camera-screen">
            <div class="camera-icon">📹</div>
            <div class="camera-title">ÁREA DE MONITORAMENTO</div>
            <p class="muted">
                Visualização reservada para a câmera industrial
            </p>
            <div style="color:#67d6ff;font-size:12px;margin-top:15px;">
                ● AGUARDANDO CONEXÃO COM A CÂMERA
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.caption("Captura de vídeo ainda não conectada.")

    with direita:

        st.markdown("### Verificação de EPIs")

        st.markdown("""
        <div class="status-ok">
            🟢 CAPACETE
            <div style="font-size:12px;font-weight:400;">
                Identificado — exemplo demonstrativo
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("")

        st.markdown("""
        <div class="status-alert">
            🔴 COLETE REFLETIVO
            <div style="font-size:12px;font-weight:400;">
                Ausente — exemplo demonstrativo
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("")
        st.markdown("""
        <div class="panel">
            <b>Central de alertas</b>
            <p style="color:#fda4af;font-size:13px;">
                ⚠ Ocorrência ilustrativa
            </p>
            <p class="muted">
                Exemplo de identificação de EPI ausente.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### Histórico recente de ocorrências")

    mostrar_tabela(ocorrencias.head(4))


# =========================================
# MONITORAMENTO
# =========================================

elif pagina == "Monitoramento":

    st.markdown("### Central de monitoramento")

    st.markdown("""
    <div class="camera-screen" style="min-height:380px;">
        <div class="camera-icon">📹</div>
        <div class="camera-title">
            MONITORAMENTO DE AMBIENTE INDUSTRIAL
        </div>
        <p class="muted">
            Área reservada para transmissão da câmera
            e análise por inteligência artificial.
        </p>
        <div style="color:#67d6ff;font-size:12px;margin-top:15px;">
            ● CÂMERA NÃO CONECTADA
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("")

    a, b = st.columns(2)

    with a:
        st.markdown("""
        <div class="status-ok">
            🟢 CAPACETE
            <div style="font-size:12px;font-weight:400;">
                Aguardando análise real
            </div>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="status-ok">
            🟢 COLETE REFLETIVO
            <div style="font-size:12px;font-weight:400;">
                Aguardando análise real
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.info(
        "A integração com a câmera e os modelos de visão computacional "
        "será realizada na próxima etapa."
    )


# =========================================
# OCORRÊNCIAS
# =========================================

elif pagina == "Ocorrências":

    st.markdown("### Registro de ocorrências")

    st.markdown(
        '<p class="muted">Consulte os registros demonstrativos.</p>',
        unsafe_allow_html=True
    )

    filtro = st.selectbox(
        "Filtrar registros",
        ["Todas", "Alerta", "Seguro"]
    )

    dados = ocorrencias.copy()

    if filtro != "Todas":
        dados = dados[dados["Status"] == filtro]

    mostrar_tabela(dados)

    st.markdown("---")
    st.markdown("### Distribuição dos registros")

    st.bar_chart(ocorrencias["Status"].value_counts())


# =========================================
# SOBRE O PROJETO
# =========================================

elif pagina == "Sobre o projeto":

    st.markdown("### Sobre o YourSAFEF")

    st.markdown("""
    <div class="panel">
        <h2 style="color:#67d6ff !important;">🛡️ YourSAFEF</h2>
        <p style="font-size:16px;">
            Sistema inteligente de monitoramento de
            Equipamentos de Proteção Individual.
        </p>
        <p style="color:#91a8c3;">
            O projeto utiliza visão computacional e inteligência artificial
            para auxiliar na identificação do uso de capacetes e coletes
            refletivos em ambientes industriais.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Objetivos")

    a, b = st.columns(2)

    with a:
        st.markdown("""
        **🎯 Identificação de EPIs**

        - Reconhecimento de capacetes.
        - Reconhecimento de coletes refletivos.
        - Identificação de possíveis ausências.
        """)

    with b:
        st.markdown("""
        **⚙️ Monitoramento e alertas**

        - Exibição de informações no painel.
        - Registro de ocorrências.
        - Notificações de segurança.
        """)

    st.markdown("---")
    st.markdown("**Versão:** 0.4.3")


# =========================================
# RODAPÉ
# =========================================

st.markdown("---")

st.markdown("""
<div style="text-align:center;color:#647e99;font-size:11px;">
    YourSAFEF • Sistema Inteligente de Monitoramento de EPIs
    • Versão 0.4.3
</div>
""", unsafe_allow_html=True)
