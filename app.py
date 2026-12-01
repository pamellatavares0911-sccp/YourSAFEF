
import streamlit as st
import pandas as pd
from html import escape
import streamlit.components.v1 as components

# =====================================
# YOURSAFEF - VERSÃO 0.4.5
# =====================================

st.set_page_config(
    page_title="YourSAFEF | Segurança Inteligente",
    page_icon="🛡️",
    layout="wide"
)

# =====================================
# ESTILO VISUAL
# =====================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background: #080f1c;
    color: #edf4ff;
    font-family: Inter, sans-serif;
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
    background: #14263b;
    border: 1px solid #263e59;
    border-radius: 14px;
    padding: 20px;
    min-height: 120px;
}

.metric-label {
    color: #91a8c3;
    font-size: 12px;
}

.metric-value {
    font-size: 29px;
    font-weight: 800;
    margin-top: 12px;
}

.metric-note {
    color: #7dd3fc;
    font-size: 11px;
    margin-top: 5px;
}

.camera-screen {
    background: #101e30;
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

.status-ok {
    background: #103a30;
    color: #6ee7b7;
    border: 1px solid #1c7559;
    border-radius: 10px;
    padding: 18px;
    font-weight: 700;
    margin-bottom: 16px;
}

.status-alert {
    background: #401e29;
    color: #fda4af;
    border: 1px solid #8d3448;
    border-radius: 10px;
    padding: 18px;
    font-weight: 700;
    margin-bottom: 16px;
}

.muted {
    color: #91a8c3;
    font-size: 12px;
}

.info-card {
    background: #101e30;
    border: 1px solid #263e59;
    border-radius: 14px;
    padding: 22px;
    margin-bottom: 16px;
}

.info-card h3 {
    color: #67d6ff !important;
}

.stButton button {
    background: #087eaa;
    color: white;
    border: none;
    border-radius: 8px;
}

hr {
    border-color: #263e59;
}
</style>
""", unsafe_allow_html=True)


# =====================================
# DADOS DEMONSTRATIVOS
# =====================================

ocorrencias = pd.DataFrame([
    ["14:32:08", "Setor A", "Capacete ausente", "Alerta"],
    ["14:28:41", "Setor B", "Colete ausente", "Alerta"],
    ["14:15:20", "Setor A", "EPIs identificados", "Seguro"],
    ["13:58:12", "Setor C", "EPIs identificados", "Seguro"],
    ["13:42:55", "Setor B", "Capacete ausente", "Alerta"]
], columns=["Horário", "Área", "Ocorrência", "Status"])


# =====================================
# FUNÇÃO DA TABELA
# =====================================

def mostrar_tabela(dados):

    if dados.empty:
        st.info("Nenhuma ocorrência encontrada.")
        return

    linhas = []

    for _, item in dados.iterrows():

        if item["Status"] == "Alerta":
            status_html = (
                '<span style="background:#401e29;'
                'color:#fda4af;padding:7px 12px;'
                'border-radius:20px;font-weight:700;">'
                '● Alerta</span>'
            )
        else:
            status_html = (
                '<span style="background:#103a30;'
                'color:#6ee7b7;padding:7px 12px;'
                'border-radius:20px;font-weight:700;">'
                '● Seguro</span>'
            )

        linhas.append(
            "<tr>"
            f"<td>{escape(str(item['Horário']))}</td>"
            f"<td>{escape(str(item['Área']))}</td>"
            f"<td>{escape(str(item['Ocorrência']))}</td>"
            f"<td>{status_html}</td>"
            "</tr>"
        )

    html = """
    <div style="
        background:#101e30;
        border:1px solid #263e59;
        border-radius:14px;
        overflow-x:auto;
        width:100%;">

    <table style="
        width:100%;
        min-width:550px;
        border-collapse:collapse;
        color:#e5efff;
        font-family:Arial,sans-serif;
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
    """ + "".join(linhas) + """
    </tbody>
    </table>
    </div>
    """

    components.html(html, height=300, scrolling=True)


# =====================================
# MENU LATERAL
# =====================================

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
    st.markdown("🟡 Modo demonstração")
    st.caption("Versão 0.4.5")


# =====================================
# CABEÇALHO
# =====================================

st.markdown("""
<p style="
    color:#65c8ef;
    font-size:12px;
    font-weight:700;
    letter-spacing:2px;">
    INDUSTRIAL SAFETY INTELLIGENCE
</p>
""", unsafe_allow_html=True)

st.title("Painel de Segurança")

st.markdown(
    '<p class="muted">Monitoramento inteligente de equipamentos de proteção individual</p>',
    unsafe_allow_html=True
)


# =====================================
# VISÃO GERAL
# =====================================

if pagina == "Visão geral":

    st.markdown("### Indicadores operacionais")

    colunas = st.columns(4)

    indicadores = [
        ("TRABALHADORES MONITORADOS", "08", "Dados demonstrativos"),
        ("EPIs IDENTIFICADOS", "92%", "Taxa demonstrativa"),
        ("OCORRÊNCIAS", "03", "Registros ilustrativos"),
        ("STATUS DO SISTEMA", "ATIVO", "Painel demonstrativo")
    ]

    for coluna, (titulo, valor, nota) in zip(colunas, indicadores):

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
            <div style="font-size:55px;">📹</div>
            <h3>ÁREA DE MONITORAMENTO</h3>
            <p class="muted">
                Visualização reservada para a câmera industrial
            </p>
            <p style="color:#67d6ff;font-size:12px;">
                ● AGUARDANDO CONEXÃO COM A CÂMERA
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.caption("Captura de vídeo ainda não conectada.")

    with direita:

        st.markdown("### Verificação de EPIs")

        st.markdown("""
        <div class="status-ok">
            🟢 CAPACETE
            <p style="font-size:12px;font-weight:400;">
                Identificado — exemplo demonstrativo
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="status-alert">
            🔴 COLETE REFLETIVO
            <p style="font-size:12px;font-weight:400;">
                Ausente — exemplo demonstrativo
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### Histórico recente de ocorrências")

    mostrar_tabela(ocorrencias.head(4))


# =====================================
# MONITORAMENTO
# =====================================

elif pagina == "Monitoramento":

    st.markdown("### Central de monitoramento")

    st.markdown("""
    <div class="camera-screen" style="min-height:380px;">
        <div style="font-size:55px;">📹</div>
        <h3>MONITORAMENTO INDUSTRIAL</h3>
        <p class="muted">
            Área reservada para transmissão da câmera
            e análise por inteligência artificial.
        </p>
        <p style="color:#67d6ff;font-size:12px;">
            ● CÂMERA NÃO CONECTADA
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.info(
        "A integração com a câmera e os modelos de visão computacional "
        "será realizada na próxima etapa."
    )


# =====================================
# OCORRÊNCIAS
# =====================================

elif pagina == "Ocorrências":

    st.markdown("### Registro de ocorrências")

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


# =====================================
# SOBRE O PROJETO
# =====================================

elif pagina == "Sobre o projeto":

    st.markdown("### Sobre o YourSAFEF")

    # Conteúdo construído com componentes nativos do Streamlit
    # para evitar que o HTML apareça como texto.

    st.markdown("""
    <div class="info-card">
        <h3>🛡️ YourSAFEF</h3>
        <p style="font-size:16px;color:#e5efff;">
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
        <div class="info-card">
            <h3>🎯 Identificação de EPIs</h3>
            <p style="color:#dce8f7;">
                • Reconhecimento de capacetes<br>
                • Reconhecimento de coletes refletivos<br>
                • Identificação de possíveis ausências
            </p>
        </div>
        """, unsafe_allow_html=True)

    with b:

        st.markdown("""
        <div class="info-card">
            <h3>⚙️ Monitoramento e alertas</h3>
            <p style="color:#dce8f7;">
                • Exibição de informações no painel<br>
                • Registro de ocorrências<br>
                • Notificações de segurança
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("**Versão:** 0.4.5")


# =====================================
# RODAPÉ
# =====================================

st.markdown("---")

st.markdown("""
<div style="
    text-align:center;
    color:#647e99;
    font-size:11px;">
    YourSAFEF • Sistema Inteligente de Monitoramento de EPIs
    • Versão 0.4.5
</div>
""", unsafe_allow_html=True)
