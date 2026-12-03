
import streamlit as st
import pandas as pd
from html import escape
import streamlit.components.v1 as components
from datetime import datetime

# =====================================
# YOURSAFEF - VERSÃO 0.6.3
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

header[data-testid="stHeader"] { background: #080f1c; }
[data-testid="stToolbar"] { right: 1rem; }
#MainMenu, footer { visibility: hidden; }

[data-testid="stSidebar"] {
    background: #0d1929;
    border-right: 1px solid #263e59;
}

[data-testid="stSidebar"] * { color: #dce8f7; }

.block-container {
    padding-top: 1rem;
    padding-bottom: 2rem;
}

h1, h2, h3 { color: #f1f6ff !important; }

.brand-header {
    display: flex;
    align-items: center;
    gap: 16px;
    background: linear-gradient(110deg, #10243a, #0d1929);
    border: 1px solid #263e59;
    border-radius: 16px;
    padding: 20px 24px;
    margin-bottom: 25px;
}

.brand-icon {
    width: 58px;
    height: 58px;
    border-radius: 14px;
    background: #123b58;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 32px;
    flex-shrink: 0;
}

.brand-name {
    color: #f1f6ff;
    font-size: 25px;
    font-weight: 800;
    letter-spacing: 1px;
}

.brand-subtitle {
    color: #7dd3fc;
    font-size: 11px;
    letter-spacing: 2px;
    font-weight: 600;
    margin-top: 4px;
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

.info-card h3 { color: #67d6ff !important; }

.alert-section {
    background: #101e30;
    border: 1px solid #263e59;
    border-radius: 14px;
    padding: 20px 22px;
    margin-bottom: 14px;
}

.section-description {
    color: #91a8c3;
    font-size: 12px;
    margin-top: -8px;
    margin-bottom: 18px;
}

.stButton button,
.stFormSubmitButton button {
    background: #087eaa;
    color: white;
    border: none;
    border-radius: 8px;
    min-height: 40px;
    font-weight: 600;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background: #0b91c2;
    color: white;
    border: none;
}

div[data-baseweb="select"] > div {
    background: #14263b;
    border-color: #31516d;
}

.stTextInput input {
    background: #14263b;
    color: #edf4ff;
    border-color: #31516d;
}

hr { border-color: #263e59; }

div[data-testid="stForm"] {
    background: #101e30;
    border: 1px solid #263e59;
    border-radius: 14px;
    padding: 20px;
}
</style>
""", unsafe_allow_html=True)


# =====================================
# GRÁFICO HORIZONTAL ESTÁTICO
# =====================================

def mostrar_grafico_horizontal(dados, cores=None):

    dados = pd.Series(dados)
    dados = pd.to_numeric(dados, errors="coerce").fillna(0)

    maior_valor = float(dados.max())

    if maior_valor <= 0:
        maior_valor = 1

    if cores is None:
        cores = ["#38bdf8"] * len(dados)

    linhas = []

    for indice, (rotulo, valor) in enumerate(dados.items()):

        cor = cores[indice % len(cores)]
        percentual = (float(valor) / maior_valor) * 100

        linhas.append(f"""
        <div style="margin-bottom:17px;">
            <div style="
                display:flex;
                justify-content:space-between;
                align-items:center;
                margin-bottom:7px;
                font-size:12px;
                color:#cbd8e8;">
                <span>{escape(str(rotulo))}</span>
                <strong style="color:#f1f6ff;">{int(valor)}</strong>
            </div>
            <div style="
                width:100%;
                height:8px;
                background:#20344a;
                border-radius:10px;
                overflow:hidden;">
                <div style="
                    width:{percentual:.1f}%;
                    height:8px;
                    background:{cor};
                    border-radius:10px;">
                </div>
            </div>
        </div>
        """)

    html = """
    <div style="
        background:#101e30;
        border:1px solid #263e59;
        border-radius:12px;
        padding:20px 22px 5px 22px;
        font-family:Inter,Arial,sans-serif;">
    """ + "".join(linhas) + "</div>"

    altura = max(105, len(dados) * 55 + 35)

    components.html(html, height=altura, scrolling=False)


# =====================================
# CONEXÃO COM SUPABASE E DADOS REAIS
# =====================================

from supabase import create_client
from uuid import uuid4

@st.cache_resource
def conectar_supabase():
    url = st.secrets["SUPABASE_URL"].rstrip("/")
    chave = st.secrets["SUPABASE_SERVICE_KEY"]
    return create_client(url, chave)

try:
    supabase = conectar_supabase()
    resposta = (
        supabase.table("ocorrencias")
        .select("*")
        .order("data_hora", desc=True)
        .execute()
    )
    registros_banco = resposta.data or []
except Exception:
    supabase = None
    registros_banco = []
    st.error(
        "Não foi possível conectar ao banco de dados. "
        "Confira os Secrets do Streamlit e a conexão com o Supabase."
    )

colunas_alertas = [
    "ID", "Horário", "Setor", "EPI ausente",
    "Gravidade", "Status", "Observação"
]

if registros_banco:
    dados_banco = pd.DataFrame(registros_banco)
    datas = pd.to_datetime(
        dados_banco["data_hora"], utc=True, errors="coerce"
    ).dt.tz_convert("America/Sao_Paulo")
    dados_banco["horario_formatado"] = datas.dt.strftime("%d/%m/%Y %H:%M:%S")
    dados_banco["tipo_formatado"] = (
        dados_banco["tipo_epi"].fillna("EPI não identificado").astype(str)
    )

    alertas = pd.DataFrame({
        "ID": dados_banco["id"],
        "Horário": dados_banco["horario_formatado"],
        "Setor": dados_banco["area"].fillna("Não informado"),
        "EPI ausente": dados_banco["tipo_formatado"],
        "Gravidade": dados_banco["gravidade"].fillna("Média"),
        "Status": dados_banco["status"].fillna("Pendente"),
        "Observação": dados_banco["observacao"].fillna("")
    })
    alertas["ID"] = pd.to_numeric(alertas["ID"], errors="coerce").fillna(0).astype(int)

    ocorrencias = pd.DataFrame({
        "Horário": dados_banco["horario_formatado"],
        "Área": dados_banco["area"].fillna("Não informado"),
        "Ocorrência": dados_banco["tipo_formatado"],
        "Status": dados_banco["status"].apply(
            lambda valor: "Alerta" if str(valor).lower() == "pendente" else "Seguro"
        )
    })
else:
    alertas = pd.DataFrame(columns=colunas_alertas)
    ocorrencias = pd.DataFrame(
        columns=["Horário", "Área", "Ocorrência", "Status"]
    )

st.session_state.alertas = alertas.copy()


def registrar_ocorrencia(tipo_epi, area, gravidade, observacao):
    if supabase is None:
        raise RuntimeError("O banco de dados não está conectado.")

    registro = {
        "tipo_epi": tipo_epi,
        "data_hora": datetime.now().astimezone().isoformat(),
        "area": area,
        "gravidade": gravidade,
        "status": "Pendente",
        "observacao": observacao.strip(),
        "origem": "Painel Streamlit",
        "instante_video": 0,
        "video": "Registro manual pelo painel",
        "telegram_enviado": False,
        "id_evento": f"painel_{uuid4().hex}"
    }
    supabase.table("ocorrencias").insert(registro).execute()


def resolver_ocorrencia(ocorrencia_id):
    if supabase is None:
        raise RuntimeError("O banco de dados não está conectado.")
    supabase.table("ocorrencias").update(
        {"status": "Resolvido"}
    ).eq("id", int(ocorrencia_id)).execute()


# =====================================
# TABELA DE HISTÓRICO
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
# CARTÕES DA CENTRAL DE ALERTAS - 0.6.3
# =====================================

def mostrar_alertas(dados):

    if dados.empty:
        st.info("Nenhum alerta encontrado com esses filtros.")
        return

    cartoes = []

    for _, item in dados.iterrows():

        gravidade = str(item["Gravidade"])
        status = str(item["Status"])
        epi = str(item["EPI ausente"])
        observacao = str(item.get("Observação", "")).strip()

        if gravidade == "Crítica":
            cor = "#fb7185"
            fundo = "#351d2a"
            borda = "#713b43"
            icone = "🚨"
            chamada = "AÇÃO IMEDIATA"
        elif gravidade == "Alta":
            cor = "#fb923c"
            fundo = "#35251d"
            borda = "#715039"
            icone = "⚠️"
            chamada = "ATENÇÃO NECESSÁRIA"
        else:
            cor = "#facc15"
            fundo = "#332d1c"
            borda = "#715b32"
            icone = "⚠️"
            chamada = "ATENÇÃO"

        if status == "Pendente":
            status_cor = "#fda4af"
            status_fundo = "#401e29"
            status_texto = "● PENDENTE"
        else:
            status_cor = "#6ee7b7"
            status_fundo = "#103a30"
            status_texto = "● RESOLVIDO"

        observacao_html = (
            escape(observacao)
            if observacao
            else "Nenhuma observação registrada."
        )

        if "Capacete" in epi and "colete" in epi.lower():
            icone_epi = "🦺"
        elif "Capacete" in epi:
            icone_epi = "⛑️"
        else:
            icone_epi = "🦺"

        cartoes.append(f"""
        <div style="
            background:linear-gradient(110deg, #17283b, #111e30);
            border:1px solid {borda};
            border-left:5px solid {cor};
            border-radius:13px;
            padding:19px 21px;
            margin-bottom:14px;
            font-family:Inter,Arial,sans-serif;
            color:#edf4ff;">

            <div style="
                display:flex;
                justify-content:space-between;
                align-items:center;
                flex-wrap:wrap;
                gap:10px;
                margin-bottom:15px;">

                <span style="
                    color:#9db0c8;
                    font-size:11px;
                    font-weight:700;
                    letter-spacing:1px;">
                    ALERTA #{int(item['ID']):03d}
                </span>

                <span style="
                    background:{fundo};
                    color:{cor};
                    border:1px solid {borda};
                    padding:6px 11px;
                    border-radius:20px;
                    font-size:10px;
                    font-weight:800;
                    letter-spacing:.7px;">
                    {escape(gravidade.upper())}
                </span>
            </div>

            <div style="
                display:flex;
                align-items:center;
                gap:14px;
                margin-bottom:15px;">

                <div style="
                    width:47px;
                    height:47px;
                    flex-shrink:0;
                    display:flex;
                    align-items:center;
                    justify-content:center;
                    background:{fundo};
                    border-radius:12px;
                    font-size:24px;">
                    {icone_epi}
                </div>

                <div style="flex:1;min-width:0;">
                    <div style="
                        font-size:16px;
                        font-weight:800;
                        color:#f1f6ff;
                        margin-bottom:5px;">
                        {escape(epi.upper())} AUSENTE
                    </div>

                    <div style="
                        color:#9db0c8;
                        font-size:12px;">
                        📍 {escape(str(item['Setor']))}
                        &nbsp;&nbsp;•&nbsp;&nbsp;
                        🕒 {escape(str(item['Horário']))}
                    </div>
                </div>
            </div>

            <div style="
                background:#0c1929;
                border:1px solid #263e59;
                border-radius:9px;
                padding:12px 14px;
                margin-bottom:14px;">

                <div style="
                    color:#7dd3fc;
                    font-size:9px;
                    font-weight:800;
                    letter-spacing:1.2px;
                    margin-bottom:6px;">
                    OBSERVAÇÃO DO REGISTRO
                </div>

                <div style="
                    color:#c1cede;
                    font-size:12px;
                    line-height:1.6;
                    overflow-wrap:anywhere;">
                    {observacao_html}
                </div>
            </div>

            <div style="
                display:flex;
                justify-content:space-between;
                align-items:center;
                flex-wrap:wrap;
                gap:10px;">

                <span style="
                    background:{status_fundo};
                    color:{status_cor};
                    padding:7px 11px;
                    border-radius:7px;
                    font-size:10px;
                    font-weight:800;">
                    {status_texto}
                </span>

                <span style="
                    color:{cor};
                    font-size:10px;
                    font-weight:800;
                    letter-spacing:.7px;">
                    {chamada if status == "Pendente" else "OCORRÊNCIA FINALIZADA"}
                </span>
            </div>
        </div>
        """)

    html = """
    <div style="
        width:100%;
        font-family:Inter,Arial,sans-serif;">
    """ + "".join(cartoes) + "</div>"

    altura = min(1500, max(180, len(dados) * 280 + 10))

    components.html(
        html,
        height=altura,
        scrolling=True
    )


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
    st.markdown("🟢 Banco de dados conectado" if supabase is not None else "🔴 Banco desconectado")
    st.caption("Versão 0.6.3")


# =====================================
# CABEÇALHO
# =====================================

st.markdown("""
<div class="brand-header">
    <div class="brand-icon">🛡️</div>
    <div>
        <div class="brand-name">YourSAFEF</div>
        <div class="brand-subtitle">
            MONITORAMENTO INTELIGENTE DE EPIs
        </div>
    </div>
</div>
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

    alertas = st.session_state.alertas

    total_alertas = len(alertas)
    total_pendentes = len(alertas[alertas["Status"] == "Pendente"])
    total_resolvidos = len(alertas[alertas["Status"] == "Resolvido"])

    total_criticos = len(
        alertas[
            (alertas["Gravidade"] == "Crítica") &
            (alertas["Status"] == "Pendente")
        ]
    )

    st.markdown("### Indicadores operacionais")

    colunas = st.columns(4)

    indicadores = [
        ("TOTAL DE ALERTAS", total_alertas, "Registros cadastrados", "#7dd3fc"),
        ("PENDENTES", total_pendentes, "Aguardando resolução", "#fda4af"),
        ("RESOLVIDOS", total_resolvidos, "Ocorrências finalizadas", "#6ee7b7"),
        ("CRÍTICOS", total_criticos, "Alertas críticos pendentes", "#fdba74")
    ]

    for coluna, (titulo, valor, nota, cor) in zip(colunas, indicadores):

        with coluna:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{titulo}</div>
                <div class="metric-value" style="color:{cor};">{valor}</div>
                <div class="metric-note">{nota}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("")
    st.markdown("### Distribuição de alertas por gravidade")

    ordem_gravidade = ["Crítica", "Alta", "Média"]

    distribuicao = (
        alertas["Gravidade"]
        .value_counts()
        .reindex(ordem_gravidade, fill_value=0)
    )

    if total_alertas > 0:
        mostrar_grafico_horizontal(
            distribuicao,
            ["#fb7185", "#f59e0b", "#38bdf8"]
        )
    else:
        st.info("Ainda não existem alertas cadastrados.")

    st.markdown("---")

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
        "A câmera e a análise por inteligência artificial ainda não estão conectadas diretamente a esta página. "
        "Os registros de ocorrências são carregados do Supabase."
    )


# =====================================
# OCORRÊNCIAS E CENTRAL DE ALERTAS
# =====================================

elif pagina == "Ocorrências":

    st.markdown("### MONITOR DE SEGURANÇA")
    st.markdown(
        '<p class="section-description">YourSAFEF • Gestão de ocorrências e acompanhamento operacional.</p>',
        unsafe_allow_html=True
    )

    alertas = st.session_state.alertas

    total = len(alertas)
    pendentes = len(alertas[alertas["Status"] == "Pendente"])
    resolvidos = len(alertas[alertas["Status"] == "Resolvido"])

    criticos = len(
        alertas[
            (alertas["Gravidade"] == "Crítica") &
            (alertas["Status"] == "Pendente")
        ]
    )

    # INDICADORES OPERACIONAIS

    c1, c2, c3, c4 = st.columns(4)

    indicadores_alertas = [
        (c1, "TOTAL DE ALERTAS", total, "#7dd3fc"),
        (c2, "PENDENTES", pendentes, "#fda4af"),
        (c3, "RESOLVIDOS", resolvidos, "#6ee7b7"),
        (c4, "CRÍTICOS", criticos, "#fdba74")
    ]

    for coluna, titulo, valor, cor in indicadores_alertas:

        with coluna:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{titulo}</div>
                <div class="metric-value" style="color:{cor};">{valor}</div>
                <div class="metric-note">Dados da sessão</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")

    # CADASTRAR NOVO ALERTA

    st.markdown("### ＋ Registrar novo alerta")

    st.markdown(
        '<p class="section-description">Registre uma ocorrência para acompanhamento da equipe de segurança.</p>',
        unsafe_allow_html=True
    )

    with st.form("form_novo_alerta"):

        coluna1, coluna2 = st.columns(2)

        with coluna1:

            novo_setor = st.selectbox(
                "Setor da ocorrência",
                ["Setor A", "Setor B", "Setor C", "Setor D"]
            )

            novo_epi = st.selectbox(
                "Equipamento ausente",
                ["Capacete", "Colete refletivo", "Capacete e colete"]
            )

        with coluna2:

            nova_gravidade = st.selectbox(
                "Nível de gravidade",
                ["Média", "Alta", "Crítica"]
            )

            observacao = st.text_input(
                "Observação (opcional)",
                placeholder="Ex.: Trabalhador sem capacete"
            )

        cadastrar = st.form_submit_button(
            "＋ Cadastrar alerta",
            use_container_width=True
        )

        if cadastrar:

            try:
                registrar_ocorrencia(novo_epi, novo_setor, nova_gravidade, observacao)
                st.session_state["ultimo_alerta_cadastrado"] = novo_epi
                st.rerun()
            except Exception as erro:
                st.error(f"Não foi possível salvar a ocorrência: {erro}")

    if "ultimo_alerta_cadastrado" in st.session_state:

        st.success(
            f"Alerta #{st.session_state['ultimo_alerta_cadastrado']} "
            "cadastrado com sucesso!"
        )

    st.markdown("---")

    # FILTROS

    st.markdown("### Filtros de alertas")

    st.markdown(
        '<p class="section-description">Utilize os filtros para localizar ocorrências específicas.</p>',
        unsafe_allow_html=True
    )

    f1, f2, f3 = st.columns(3)

    with f1:
        filtro_status = st.selectbox(
            "Status",
            ["Todos", "Pendente", "Resolvido"]
        )

    with f2:
        filtro_gravidade = st.selectbox(
            "Gravidade",
            ["Todas", "Crítica", "Alta", "Média"]
        )

    with f3:
        filtro_epi = st.selectbox(
            "Equipamento",
            ["Todos", "Capacete", "Colete refletivo", "Capacete e colete"]
        )

    dados_filtrados = st.session_state.alertas.copy()

    if filtro_status != "Todos":
        dados_filtrados = dados_filtrados[
            dados_filtrados["Status"] == filtro_status
        ]

    if filtro_gravidade != "Todas":
        dados_filtrados = dados_filtrados[
            dados_filtrados["Gravidade"] == filtro_gravidade
        ]

    if filtro_epi != "Todos":
        dados_filtrados = dados_filtrados[
            dados_filtrados["EPI ausente"] == filtro_epi
        ]

    st.markdown("---")

    # CARTÕES DE ALERTAS

    st.markdown("### OCORRÊNCIAS RECENTES")

    st.caption(
        f"Exibindo {len(dados_filtrados)} de {total} alerta(s) cadastrado(s)."
    )

    mostrar_alertas(dados_filtrados)

    st.markdown("---")

    # GERENCIAR OCORRÊNCIAS

    st.markdown("### Gerenciar ocorrências")

    st.markdown(
        '<p class="section-description">Selecione um alerta pendente para registrar sua resolução.</p>',
        unsafe_allow_html=True
    )

    pendentes_df = st.session_state.alertas[
        st.session_state.alertas["Status"] == "Pendente"
    ]

    if not pendentes_df.empty:

        opcoes = {}

        for _, item in pendentes_df.iterrows():

            descricao = (
                f"Alerta #{item['ID']} — {item['Setor']} — "
                f"{item['EPI ausente']} — {item['Horário']}"
            )

            opcoes[descricao] = item["ID"]

        selecionado = st.selectbox(
            "Selecione um alerta para resolver",
            list(opcoes.keys())
        )

        if st.button("✓ Marcar alerta como resolvido"):

            alerta_id = opcoes[selecionado]

            try:
                resolver_ocorrencia(alerta_id)
                st.session_state.pop("ultimo_alerta_cadastrado", None)
                st.rerun()
            except Exception as erro:
                st.error(f"Não foi possível atualizar a ocorrência: {erro}")

    else:
        st.success("Todos os alertas foram resolvidos!")

    st.markdown("---")

    # HISTÓRICO GERAL

    st.markdown("### Histórico geral de ocorrências")

    filtro_historico = st.selectbox(
        "Filtrar histórico",
        ["Todas", "Alerta", "Seguro"]
    )

    historico = ocorrencias.copy()

    if filtro_historico != "Todas":
        historico = historico[
            historico["Status"] == filtro_historico
        ]

    mostrar_tabela(historico)

    st.markdown("### Distribuição dos registros")

    distribuicao_status = (
        ocorrencias["Status"]
        .value_counts()
        .reindex(["Alerta", "Seguro"], fill_value=0)
    )

    mostrar_grafico_horizontal(
        distribuicao_status,
        ["#fb7185", "#34d399"]
    )


# =====================================
# SOBRE O PROJETO
# =====================================

elif pagina == "Sobre o projeto":

    st.markdown("### Sobre o YourSAFEF")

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
    st.markdown("**Versão:** 0.6.3")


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
    • Versão 0.6.3
</div>
""", unsafe_allow_html=True)
