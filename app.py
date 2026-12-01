
import streamlit as st
import pandas as pd
from html import escape

# ==========================================
# YOURSAFEF 0.4.2
# Sistema Inteligente de Monitoramento de EPIs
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
    border-right: 1px solid #20344c;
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
    padding: 19px;
    min-height: 125px;
}

.metric-label {
    color: #91a8c3;
    font-size: 13px;
    margin-bottom: 12px;
}

.metric-value {
    font-size: 30px;
    font-weight: 800;
    color: #f2f7ff;
}

.metric-note {
    font-size: 12px;
    color: #7dd3fc;
    margin-top: 5px;
}

.panel-title {
    font-size: 17px;
    font-weight: 700;
    color: #edf5ff;
    margin-bottom: 15px;
}

.camera-screen {
    background: radial-gradient(
        ellipse at center,
        #263d50 0%,
        #101e2e 65%,
        #091321 100%
    );
    border: 1px solid #31516d;
    border-radius: 12px;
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

.camera-main {
    color: #e5f2ff;
    font-size: 18px;
    font-weight: 700;
}

.camera-sub {
    color: #91a8c3;
    font-size: 12px;
    margin-top: 8px;
}

.status-ok {
    background: #103a30;
    color: #6ee7b7;
    border: 1px solid #1c7559;
    border-radius: 9px;
    padding: 15px;
    font-weight: 700;
}

.status-alert {
    background: #401e29;
    color: #fda4af;
    border: 1px solid #8d3448;
    border-radius: 9px;
    padding: 15px;
    font-weight: 700;
}

.small-muted {
    color: #91a8c3;
    font-size: 12px;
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
    border: none;
}

hr {
    border-color: #263e59;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# DADOS DEMONSTRATIVOS
# ==========================================

ocorrencias = pd.DataFrame([
    {
        "Horário": "14:32:08",
        "Área": "Setor A",
        "Ocorrência": "Capacete ausente",
        "Status": "Alerta"
    },
    {
        "Horário": "14:28:41",
        "Área": "Setor B",
        "Ocorrência": "Colete ausente",
        "Status": "Alerta"
    },
    {
        "Horário": "14:15:20",
        "Área": "Setor A",
        "Ocorrência": "EPIs identificados",
        "Status": "Seguro"
    },
    {
        "Horário": "13:58:12",
        "Área": "Setor C",
        "Ocorrência": "EPIs identificados",
        "Status": "Seguro"
    },
    {
        "Horário": "13:42:55",
        "Área": "Setor B",
        "Ocorrência": "Capacete ausente",
        "Status": "Alerta"
    }
])


# ==========================================
# FUNÇÃO: TABELA PERSONALIZADA
# ==========================================

def mostrar_tabela(dados):

    linhas_html = ""

    for _, item in dados.iterrows():

        status = escape(str(item["Status"]))
        horario = escape(str(item["Horário"]))
        area = escape(str(item["Área"]))
        ocorrencia = escape(str(item["Ocorrência"]))

        if status == "Alerta":
            cor_texto = "#fda4af"
            cor_fundo = "#401e29"
            icone = "●"
        else:
            cor_texto = "#6ee7b7"
            cor_fundo = "#103a30"
            icone = "●"

        linhas_html += f"""
        <tr>
            <td>{horario}</td>
            <td>{area}</td>
            <td>{ocorrencia}</td>
            <td>
                <span style="
                    display:inline-block;
                    background:{cor_fundo};
                    color:{cor_texto};
                    padding:6px 12px;
                    border-radius:20px;
                    font-size:12px;
                    font-weight:700;
                    white-space:nowrap;">
                    {icone} {status}
                </span>
            </td>
        </tr>
        """

    tabela_html = f"""
    <div style="
        width:100%;
        overflow-x:auto;
        background:#101e30;
        border:1px solid #263e59;
        border-radius:14px;
        margin-top:10px;">

        <table style="
            width:100%;
            min-width:550px;
            border-collapse:collapse;
            color:#e5efff;
            font-family:Inter,Arial,sans-serif;
            font-size:13px;">

            <thead>
                <tr style="
                    background:#172b41;
                    color:#7dd3fc;
                    text-align:left;">

                    <th style="padding:16px;">HORÁRIO</th>
                    <th style="padding:16px;">ÁREA</th>
                    <th style="padding:16px;">OCORRÊNCIA</th>
                    <th style="padding:16px;">STATUS</th>
                </tr>
            </thead>

            <tbody>
                {linhas_html}
            </tbody>

        </table>
    </div>
    """

    st.markdown(tabela_html, unsafe_allow_html=True)


# ==========================================
# MENU LATERAL
# ==========================================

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
    st.markdown("🟡 Modo de demonstração")
    st.caption("Versão 0.4.2")

    st.markdown("---")
    st.caption("YourSAFEF © 2026")


# ==========================================
# CABEÇALHO
# ==========================================

st.markdown("""
<div>
    <div style="
        color:#65c8ef;
        font-size:12px;
        font-weight:700;
        letter-spacing:2px;">
        INDUSTRIAL SAFETY INTELLIGENCE
    </div>

    <h1 style="margin:5px 0 0 0;">
        Painel de Segurança
    </h1>

    <p style="color:#91a8c3; margin-top:5px;">
        Monitoramento inteligente de equipamentos de proteção individual
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# PÁGINA: VISÃO GERAL
# ==========================================

if pagina == "Visão geral":

    st.markdown("### Indicadores operacionais")

    c1, c2, c3, c4 = st.columns(4)

    indicadores = [
        (c1, "TRABALHADORES MONITORADOS", "08", "Monitoramento ilustrativo"),
        (c2, "EPIs IDENTIFICADOS", "92%", "Taxa demonstrativa"),
        (c3, "OCORRÊNCIAS", "03", "Registros ilustrativos"),
        (c4, "STATUS DO SISTEMA", "ATIVO", "Interface em demonstração")
    ]

    for coluna, titulo, valor, nota in indicadores:

        with coluna:

            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{titulo}</div>
                <div class="metric-value">{valor}</div>
                <div class="metric-note">{nota}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("")

    esquerda, direita = st.columns([1.65, 1])

    with esquerda:

        st.markdown(
            '<div class="panel-title">Monitoramento visual</div>',
            unsafe_allow_html=True
        )

        st.markdown("""
        <div class="camera-screen">

            <div class="camera-icon">📹</div>

            <div class="camera-main">
                ÁREA DE MONITORAMENTO
            </div>

            <div class="camera-sub">
                Visualização ilustrativa do ambiente industrial
            </div>

            <div style="
                margin-top:22px;
                color:#67d6ff;
                font-size:12px;">
                ● AGUARDANDO CONEXÃO COM A CÂMERA
            </div>

        </div>
        """, unsafe_allow_html=True)

        st.caption(
            "Pré-visualização demonstrativa. "
            "Captura de vídeo ainda não conectada."
        )

    with direita:

        st.markdown(
            '<div class="panel-title">Verificação de EPIs</div>',
            unsafe_allow_html=True
        )

        st.markdown("""
        <div class="status-ok">
            🟢 CAPACETE<br>
            <span style="font-size:12px;font-weight:400;">
                Status demonstrativo: identificado
            </span>
        </div>

        <br>

        <div class="status-alert">
            🔴 COLETE REFLETIVO<br>
            <span style="font-size:12px;font-weight:400;">
                Status demonstrativo: ausência detectada
            </span>
        </div>

        <br>

        <div style="
            background:#101e30;
            border:1px solid #263e59;
            border-radius:12px;
            padding:16px;">

            <div style="
                font-weight:700;
                margin-bottom:10px;">
                Central de alertas
            </div>

            <div style="
                color:#fda4af;
                font-size:14px;
                font-weight:700;">
                ⚠ Atenção: ocorrência ilustrativa
            </div>

            <div class="small-muted">
                Exemplo de identificação de EPI ausente.
            </div>

        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### Histórico recente de ocorrências")

    mostrar_tabela(ocorrencias.head(4))

    st.caption(
        "Os indicadores e registros desta versão são exclusivamente demonstrativos."
    )


# ==========================================
# PÁGINA: MONITORAMENTO
# ==========================================

elif pagina == "Monitoramento":

    st.markdown("### Central de monitoramento")

    st.markdown("""
    <div class="camera-screen" style="min-height:380px;">

        <div class="camera-icon">📹</div>

        <div class="camera-main">
            MONITORAMENTO DE AMBIENTE INDUSTRIAL
        </div>

        <div class="camera-sub">
            Área reservada para transmissão da câmera
            e análise por inteligência artificial.
        </div>

        <div style="
            margin-top:25px;
            color:#67d6ff;
            font-size:12px;">
            ● CÂMERA NÃO CONECTADA
        </div>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("")

    a, b = st.columns(2)

    with a:

        st.markdown(
            '<div class="status-ok">'
            '🟢 Capacete — aguardando análise real'
            '</div>',
            unsafe_allow_html=True
        )

    with b:

        st.markdown(
            '<div class="status-ok">'
            '🟢 Colete — aguardando análise real'
            '</div>',
            unsafe_allow_html=True
        )

    st.info(
        "A integração com a câmera e os modelos de visão computacional "
        "será realizada na próxima etapa."
    )


# ==========================================
# PÁGINA: OCORRÊNCIAS
# ==========================================

elif pagina == "Ocorrências":

    st.markdown("### Registro de ocorrências")

    st.markdown(
        '<div class="small-muted">'
        'Consulte os registros demonstrativos de identificação de EPIs.'
        '</div>',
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

    st.caption(
        "Histórico fictício para demonstração da interface."
    )

    st.markdown("---")

    st.markdown("### Distribuição dos registros")

    quantidade = ocorrencias["Status"].value_counts()

    st.bar_chart(quantidade)


# ==========================================
# PÁGINA: SOBRE O PROJETO
# ==========================================

elif pagina == "Sobre o projeto":

    st.markdown("### Sobre o YourSAFEF")

    st.markdown("""
    <div style="
        background:#101e30;
        border:1px solid #263e59;
        border-radius:14px;
        padding:22px;">

        <h2 style="color:#67d6ff !important;">
            🛡️ YourSAFEF
        </h2>

        <p style="font-size:16px;color:#dce8f7;">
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

    c1, c2 = st.columns(2)

    with c1:

        st.markdown("""
        **🎯 Identificação de EPIs**

        - Reconhecimento de capacetes.
        - Reconhecimento de coletes refletivos.
        - Identificação de possíveis ausências.
        """)

    with c2:

        st.markdown("""
        **⚙️ Monitoramento e alertas**

        - Exibição de informações em painel.
        - Registro de ocorrências.
        - Notificações de segurança.
        """)

    st.markdown("---")

    st.markdown("**Versão:** 0.4.2")
    st.markdown("**Projeto:** YourSAFEF — Segurança Inteligente")


# ==========================================
# RODAPÉ
# ==========================================

st.markdown("---")

st.markdown("""
<div style="
    text-align:center;
    color:#647e99;
    font-size:11px;">
    YourSAFEF • Sistema Inteligente de Monitoramento de EPIs
    • Versão 0.4.2
</div>
""", unsafe_allow_html=True)
