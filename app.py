
import os
import re
import threading
import requests
from datetime import datetime
from html import escape
from uuid import uuid4

import av
import cv2
import gdown
import pandas as pd
import streamlit as st
from streamlit_webrtc import WebRtcMode, webrtc_streamer
from supabase import create_client
from ultralytics import YOLO
import streamlit.components.v1 as components

# =====================================
# YOURSAFEF - VERSÃO 0.7.2
# Webcam ao vivo + YOLO + Telegram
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
.stApp {background:#080f1c;color:#edf4ff;font-family:Inter,sans-serif}
header[data-testid="stHeader"] {background:#080f1c}
#MainMenu,footer {visibility:hidden}
[data-testid="stSidebar"] {background:#0d1929;border-right:1px solid #263e59}
[data-testid="stSidebar"] * {color:#dce8f7}
.block-container {padding-top:1rem;padding-bottom:2rem}
h1,h2,h3 {color:#f1f6ff!important}
.brand-header {display:flex;align-items:center;gap:16px;background:linear-gradient(110deg,#10243a,#0d1929);border:1px solid #263e59;border-radius:16px;padding:20px 24px;margin-bottom:25px}
.brand-icon {width:58px;height:58px;border-radius:14px;background:#123b58;display:flex;align-items:center;justify-content:center;font-size:32px}
.brand-name {color:#f1f6ff;font-size:25px;font-weight:800;letter-spacing:1px}
.brand-subtitle {color:#7dd3fc;font-size:11px;letter-spacing:2px;font-weight:600;margin-top:4px}
.metric-card,.info-card,.alert-section {background:#101e30;border:1px solid #263e59;border-radius:14px;padding:20px;margin-bottom:14px}
.metric-label {color:#91a8c3;font-size:12px}
.metric-value {font-size:29px;font-weight:800;margin-top:12px}
.metric-note,.muted,.section-description {color:#91a8c3;font-size:12px}
.camera-screen {background:#101e30;border:1px solid #31516d;border-radius:14px;padding:22px;text-align:center}
.status-ok {background:#103a30;color:#6ee7b7;border:1px solid #1c7559;border-radius:10px;padding:18px;font-weight:700;margin-bottom:16px}
.status-alert {background:#401e29;color:#fda4af;border:1px solid #8d3448;border-radius:10px;padding:18px;font-weight:700;margin-bottom:16px}
.info-card h3 {color:#67d6ff!important}
.stButton button,.stFormSubmitButton button {background:#087eaa;color:white;border:0;border-radius:8px;min-height:40px;font-weight:600}
.stButton button:hover,.stFormSubmitButton button:hover {background:#0b91c2;color:white}
div[data-baseweb="select"]>div,.stTextInput input {background:#14263b;color:#edf4ff;border-color:#31516d}
hr {border-color:#263e59}
div[data-testid="stForm"] {background:#101e30;border:1px solid #263e59;border-radius:14px;padding:20px}
</style>
""", unsafe_allow_html=True)


# =====================================
# MODELOS YOLO - GOOGLE DRIVE
# =====================================

@st.cache_resource(show_spinner=False)
def carregar_modelos_yolo():
    id_capacete = str(st.secrets["GDRIVE_CAPACETE_ID"]).strip()
    id_colete = str(st.secrets["GDRIVE_COLETE_ID"]).strip()

    caminho_capacete = "/tmp/yoursafef_capacete.pt"
    caminho_colete = "/tmp/yoursafef_colete.pt"

    if not os.path.isfile(caminho_capacete):
        resultado = gdown.download(
            id=id_capacete,
            output=caminho_capacete,
            quiet=False
        )
        if not resultado or not os.path.isfile(caminho_capacete):
            raise RuntimeError(
                "Falha ao baixar o modelo de capacete do Google Drive."
            )

    if not os.path.isfile(caminho_colete):
        resultado = gdown.download(
            id=id_colete,
            output=caminho_colete,
            quiet=False
        )
        if not resultado or not os.path.isfile(caminho_colete):
            raise RuntimeError(
                "Falha ao baixar o modelo de colete do Google Drive."
            )

    return YOLO(caminho_capacete), YOLO(caminho_colete)


def nome_classe(modelo, classe):
    nomes = modelo.names
    nome = nomes.get(classe, str(classe)) if isinstance(nomes, dict) else nomes[classe]
    nome = str(nome).strip().lower()
    nome = nome.replace("_", " ").replace("-", " ")
    return " ".join(nome.split())


def identificar_status(nome, tipo):
    if tipo == "capacete":
        ausentes = {
            "no helmet", "no capacete", "sem capacete",
            "helmet absent", "without helmet"
        }
        presentes = {
            "helmet", "capacete", "hard hat"
        }
    else:
        ausentes = {
            "no vest", "no colete", "sem colete",
            "vest absent", "without vest"
        }
        presentes = {
            "vest", "colete", "reflective vest"
        }

    if nome in ausentes:
        return "ausente"
    if nome in presentes:
        return "presente"
    return None


class ProcessadorYourSAFEF:
    def __init__(self, modelo_capacete, modelo_colete):
        self.modelo_capacete = modelo_capacete
        self.modelo_colete = modelo_colete
        self.lock = threading.Lock()

    def recv(self, frame):
        imagem = frame.to_ndarray(format="bgr24")

        with self.lock:
            modelos = (
                (self.modelo_capacete, "capacete"),
                (self.modelo_colete, "colete")
            )

            for modelo, tipo in modelos:
                resultado = modelo.predict(
                    imagem,
                    conf=0.50,
                    imgsz=640,
                    verbose=False
                )[0]

                for caixa in resultado.boxes:
                    classe = int(caixa.cls[0].item())
                    confianca = float(caixa.conf[0].item())
                    nome = nome_classe(modelo, classe)
                    status = identificar_status(nome, tipo)

                    if status is None:
                        continue

                    ausente = status == "ausente"

                    if tipo == "capacete":
                        texto = "SEM CAPACETE" if ausente else "CAPACETE"
                    else:
                        texto = "SEM COLETE" if ausente else "COLETE"

                    x1, y1, x2, y2 = map(
                        int, caixa.xyxy[0].tolist()
                    )

                    cor = (0, 0, 255) if ausente else (60, 200, 120)

                    cv2.rectangle(
                        imagem, (x1, y1), (x2, y2), cor, 2
                    )

                    cv2.putText(
                        imagem,
                        f"{texto} {confianca:.0%}",
                        (x1, max(22, y1 - 8)),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        cor,
                        2,
                        cv2.LINE_AA
                    )

        return av.VideoFrame.from_ndarray(imagem, format="bgr24")


# =====================================
# TELEGRAM - NOTIFICAÇÕES
# =====================================

def enviar_telegram(mensagem):
    token = st.secrets["TELEGRAM_BOT_TOKEN"]
    chat_id = st.secrets["TELEGRAM_CHAT_ID"]

    url = f"https://api.telegram.org/bot{token}/sendMessage"

    resposta = requests.post(
        url,
        data={
            "chat_id": chat_id,
            "text": mensagem
        },
        timeout=15
    )

    resposta.raise_for_status()

    resultado = resposta.json()

    if not resultado.get("ok"):
        raise RuntimeError("Telegram não confirmou o envio.")

    return True


def criar_mensagem_telegram(tipo_epi, area, gravidade, horario):
    mensagem = (
        "🚨 ALERTA DE SEGURANÇA - YOURSAFEF\n\n"
        f"⚠️ EPI ausente: {tipo_epi}\n"
        f"📍 Setor: {area}\n"
        f"🔴 Gravidade: {gravidade}\n"
        f"🕒 Horário: {horario}\n\n"
        "Atenção! Verifique a ocorrência registrada."
    )

    return mensagem


# =====================================
# SUPABASE
# =====================================

@st.cache_resource
def conectar_supabase():
    return create_client(
        st.secrets["SUPABASE_URL"].rstrip("/"),
        st.secrets["SUPABASE_SERVICE_KEY"]
    )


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
        "Não foi possível conectar ao Supabase. "
        "Confira os Secrets e a tabela ocorrencias."
    )


colunas_alertas = [
    "ID", "Horário", "Setor", "EPI ausente",
    "Gravidade", "Status", "Observação"
]

if registros_banco:
    dados_banco = pd.DataFrame(registros_banco)

    datas = pd.to_datetime(
        dados_banco["data_hora"],
        utc=True,
        errors="coerce"
    ).dt.tz_convert("America/Sao_Paulo")

    dados_banco["horario_formatado"] = datas.dt.strftime(
        "%d/%m/%Y %H:%M:%S"
    )

    dados_banco["tipo_formatado"] = dados_banco["tipo_epi"].fillna(
        "EPI não identificado"
    ).astype(str)

    alertas = pd.DataFrame({
        "ID": dados_banco["id"],
        "Horário": dados_banco["horario_formatado"],
        "Setor": dados_banco["area"].fillna("Não informado"),
        "EPI ausente": dados_banco["tipo_formatado"],
        "Gravidade": dados_banco["gravidade"].fillna("Média"),
        "Status": dados_banco["status"].fillna("Pendente"),
        "Observação": dados_banco["observacao"].fillna("")
    })

    alertas["ID"] = pd.to_numeric(
        alertas["ID"],
        errors="coerce"
    ).fillna(0).astype(int)

    ocorrencias = pd.DataFrame({
        "Horário": dados_banco["horario_formatado"],
        "Área": dados_banco["area"].fillna("Não informado"),
        "Ocorrência": dados_banco["tipo_formatado"],
        "Status": dados_banco["status"].apply(
            lambda v: "Alerta" if str(v).lower() == "pendente" else "Seguro"
        )
    })

else:
    alertas = pd.DataFrame(columns=colunas_alertas)

    ocorrencias = pd.DataFrame(
        columns=["Horário", "Área", "Ocorrência", "Status"]
    )


st.session_state.alertas = alertas.copy()


# =====================================
# REGISTRAR OCORRÊNCIA + TELEGRAM
# =====================================

def registrar_ocorrencia(tipo_epi, area, gravidade, observacao):

    if supabase is None:
        raise RuntimeError("O banco de dados não está conectado.")

    agora = datetime.now().astimezone()

    horario = agora.strftime("%d/%m/%Y %H:%M:%S")

    id_evento = f"painel_{uuid4().hex}"

    registro = {
        "tipo_epi": tipo_epi,
        "data_hora": agora.isoformat(),
        "area": area,
        "gravidade": gravidade,
        "status": "Pendente",
        "observacao": observacao.strip(),
        "origem": "Painel Streamlit",
        "instante_video": 0,
        "video": "Registro manual pelo painel",
        "telegram_enviado": False,
        "id_evento": id_evento
    }

    # Primeiro salva a ocorrência no Supabase.
    supabase.table("ocorrencias").insert(
        registro
    ).execute()

    # Depois tenta enviar a notificação.
    mensagem = criar_mensagem_telegram(
        tipo_epi,
        area,
        gravidade,
        horario
    )

    try:
        enviar_telegram(mensagem)

        # Marca como enviado somente após confirmação do Telegram.
        supabase.table("ocorrencias").update(
            {"telegram_enviado": True}
        ).eq(
            "id_evento", id_evento
        ).execute()

        return True, "Alerta salvo e enviado pelo Telegram!"

    except Exception as erro:
        return False, (
            "Alerta salvo no Supabase, mas o Telegram não conseguiu "
            f"enviar a mensagem: {erro}"
        )


def resolver_ocorrencia(ocorrencia_id):
    if supabase is None:
        raise RuntimeError("O banco de dados não está conectado.")

    supabase.table("ocorrencias").update(
        {"status": "Resolvido"}
    ).eq("id", int(ocorrencia_id)).execute()


# =====================================
# FUNÇÕES DE EXIBIÇÃO
# =====================================

def mostrar_grafico_horizontal(dados, cores=None):
    dados = pd.to_numeric(
        pd.Series(dados),
        errors="coerce"
    ).fillna(0)

    maior = max(float(dados.max()), 1)
    cores = cores or ["#38bdf8"] * len(dados)
    linhas = []

    for i, (rotulo, valor) in enumerate(dados.items()):
        percentual = float(valor) / maior * 100

        linhas.append(f"""
        <div style="margin-bottom:17px">
          <div style="display:flex;justify-content:space-between;color:#cbd8e8;font-size:12px;margin-bottom:7px">
            <span>{escape(str(rotulo))}</span><strong>{int(valor)}</strong>
          </div>
          <div style="height:8px;background:#20344a;border-radius:10px;overflow:hidden">
            <div style="width:{percentual:.1f}%;height:8px;background:{cores[i % len(cores)]}"></div>
          </div>
        </div>""")

    html = (
        '<div style="background:#101e30;border:1px solid #263e59;'
        'border-radius:12px;padding:20px 22px 5px;font-family:Arial">'
        + "".join(linhas) + "</div>"
    )

    components.html(
        html,
        height=max(105, len(dados) * 55 + 35),
        scrolling=False
    )


def mostrar_tabela(dados):
    if dados.empty:
        st.info("Nenhuma ocorrência encontrada.")
        return

    linhas = []

    for _, item in dados.iterrows():
        alerta = item["Status"] == "Alerta"

        cor, fundo, texto = (
            ("#fda4af", "#401e29", "● Alerta")
            if alerta else ("#6ee7b7", "#103a30", "● Seguro")
        )

        status_html = (
            f'<span style="background:{fundo};color:{cor};padding:7px 12px;'
            f'border-radius:20px;font-weight:700">{texto}</span>'
        )

        linhas.append(
            "<tr>"
            f"<td>{escape(str(item['Horário']))}</td>"
            f"<td>{escape(str(item['Área']))}</td>"
            f"<td>{escape(str(item['Ocorrência']))}</td>"
            f"<td>{status_html}</td></tr>"
        )

    html = """
    <div style="background:#101e30;border:1px solid #263e59;border-radius:14px;overflow-x:auto">
    <table style="width:100%;min-width:550px;border-collapse:collapse;color:#e5efff;font:13px Arial">
    <thead><tr style="background:#172b41;color:#7dd3fc">
    <th style="padding:16px;text-align:left">HORÁRIO</th>
    <th style="padding:16px;text-align:left">ÁREA</th>
    <th style="padding:16px;text-align:left">OCORRÊNCIA</th>
    <th style="padding:16px;text-align:left">STATUS</th>
    </tr></thead><tbody>""" + "".join(linhas) + "</tbody></table></div>"

    components.html(html, height=300, scrolling=True)


def mostrar_alertas(dados):
    if dados.empty:
        st.info("Nenhum alerta encontrado com esses filtros.")
        return

    for _, item in dados.iterrows():
        gravidade = str(item["Gravidade"])
        status = str(item["Status"])

        cor = {
            "Crítica": "#fb7185",
            "Alta": "#fb923c"
        }.get(gravidade, "#facc15")

        st.markdown(f"""
        <div style="background:#17283b;border:1px solid #713b43;border-left:5px solid {cor};border-radius:13px;padding:18px 21px;margin-bottom:12px">
          <div style="display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap">
            <b style="color:#f1f6ff">ALERTA #{int(item['ID']):03d} — {escape(str(item['EPI ausente']).upper())} AUSENTE</b>
            <b style="color:{cor}">{escape(gravidade.upper())}</b>
          </div>
          <p style="color:#9db0c8;font-size:12px">📍 {escape(str(item['Setor']))} &nbsp; • &nbsp; 🕒 {escape(str(item['Horário']))}</p>
          <p style="color:#c1cede;font-size:12px">{escape(str(item.get('Observação', '') or 'Nenhuma observação registrada.'))}</p>
          <b style="color:{'#fda4af' if status == 'Pendente' else '#6ee7b7'}">{'● PENDENTE' if status == 'Pendente' else '● RESOLVIDO'}</b>
        </div>""", unsafe_allow_html=True)


# =====================================
# MENU LATERAL E CABEÇALHO
# =====================================

with st.sidebar:
    st.markdown("# 🛡️ YourSAFEF")
    st.caption("SEGURANÇA INTELIGENTE")
    st.markdown("---")

    pagina = st.radio(
        "NAVEGAÇÃO",
        ["Visão geral", "Monitoramento", "Ocorrências", "Sobre o projeto"]
    )

    st.markdown("---")

    st.markdown(
        "🟢 Banco de dados conectado" if supabase is not None
        else "🔴 Banco desconectado"
    )

    st.caption("Versão 0.7.2")

st.markdown("""
<div class="brand-header">
  <div class="brand-icon">🛡️</div>
  <div><div class="brand-name">YourSAFEF</div>
  <div class="brand-subtitle">MONITORAMENTO INTELIGENTE DE EPIs</div></div>
</div>""", unsafe_allow_html=True)

st.title("Painel de Segurança")

st.markdown(
    '<p class="muted">Monitoramento inteligente de equipamentos de proteção individual</p>',
    unsafe_allow_html=True
)


# =====================================
# VISÃO GERAL
# =====================================

if pagina == "Visão geral":

    dados = st.session_state.alertas

    total = len(dados)
    pendentes = len(dados[dados["Status"] == "Pendente"])
    resolvidos = len(dados[dados["Status"] == "Resolvido"])

    criticos = len(
        dados[
            (dados["Gravidade"] == "Crítica")
            & (dados["Status"] == "Pendente")
        ]
    )

    st.markdown("### Indicadores operacionais")

    cols = st.columns(4)

    indicadores = [
        ("TOTAL DE ALERTAS", total, "Registros cadastrados", "#7dd3fc"),
        ("PENDENTES", pendentes, "Aguardando resolução", "#fda4af"),
        ("RESOLVIDOS", resolvidos, "Ocorrências finalizadas", "#6ee7b7"),
        ("CRÍTICOS", criticos, "Alertas críticos pendentes", "#fdba74")
    ]

    for col, (titulo, valor, nota, cor) in zip(cols, indicadores):
        with col:
            st.markdown(
                f'<div class="metric-card"><div class="metric-label">{titulo}</div>'
                f'<div class="metric-value" style="color:{cor}">{valor}</div>'
                f'<div class="metric-note">{nota}</div></div>',
                unsafe_allow_html=True
            )

    st.markdown("### Distribuição de alertas por gravidade")

    distribuicao = dados["Gravidade"].value_counts().reindex(
        ["Crítica", "Alta", "Média"],
        fill_value=0
    )

    if total:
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

        st.markdown(
            '<div class="camera-screen"><div style="font-size:48px">📹</div>'
            '<h3>ÁREA DE MONITORAMENTO</h3>'
            '<p class="muted">Acesse a página Monitoramento para iniciar a webcam.</p></div>',
            unsafe_allow_html=True
        )

    with direita:
        st.markdown("### Verificação de EPIs")

        st.markdown(
            '<div class="status-ok">🟢 CAPACETE'
            '<p style="font-size:12px;font-weight:400">Exemplo demonstrativo</p></div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="status-alert">🔴 COLETE REFLETIVO'
            '<p style="font-size:12px;font-weight:400">Exemplo demonstrativo</p></div>',
            unsafe_allow_html=True
        )

    st.markdown("---")
    st.markdown("### Histórico recente de ocorrências")

    mostrar_tabela(ocorrencias.head(4))


# =====================================
# MONITORAMENTO AO VIVO
# =====================================

elif pagina == "Monitoramento":

    st.markdown("### Central de monitoramento")

    st.markdown("""
    <div class="camera-screen">
      <h3>📹 MONITORAMENTO INDUSTRIAL</h3>
      <p class="muted">Detecção por inteligência artificial de capacete e colete refletivo.</p>
    </div>""", unsafe_allow_html=True)

    st.warning(
        "A câmera será acessada pelo navegador. Clique em START e permita o uso da câmera."
    )

    try:
        with st.spinner("Carregando os modelos de capacete e colete..."):
            modelo_capacete, modelo_colete = carregar_modelos_yolo()

        st.success("Modelos YOLO carregados. Aguardando a câmera.")

        with st.expander("Diagnóstico dos modelos — abrir para conferir"):
            st.write("Classes do modelo de capacete:", modelo_capacete.names)
            st.write("Classes do modelo de colete:", modelo_colete.names)

            st.caption(
                "Confira se o modelo de capacete apresenta helmet/no_helmet "
                "e se o modelo de colete apresenta vest/no vest."
            )

        webrtc_streamer(
            key="yoursafef-live-camera",
            mode=WebRtcMode.SENDRECV,
            video_processor_factory=lambda: ProcessadorYourSAFEF(
                modelo_capacete,
                modelo_colete
            ),
            media_stream_constraints={
                "video": True,
                "audio": False
            },
            rtc_configuration={
                "iceServers": [
                    {"urls": ["stun:stun.l.google.com:19302"]}
                ]
            },
            async_processing=True
        )

        st.caption(
            "As caixas e etiquetas são resultados da inferência dos modelos. "
            "Esta versão ainda não grava automaticamente as detecções no Supabase."
        )

    except Exception as erro:
        st.error(f"Não foi possível iniciar a câmera/modelos: {erro}")

        st.info(
            "Confira se os Secrets GDRIVE_CAPACETE_ID e GDRIVE_COLETE_ID "
            "contêm os IDs corretos e se os arquivos do Drive permitem acesso por link."
        )


# =====================================
# OCORRÊNCIAS
# =====================================

elif pagina == "Ocorrências":

    st.markdown("### MONITOR DE SEGURANÇA")

    st.markdown(
        '<p class="section-description">YourSAFEF • Gestão de ocorrências e acompanhamento operacional.</p>',
        unsafe_allow_html=True
    )

    dados = st.session_state.alertas

    total = len(dados)
    pendentes = len(dados[dados["Status"] == "Pendente"])
    resolvidos = len(dados[dados["Status"] == "Resolvido"])

    criticos = len(
        dados[
            (dados["Gravidade"] == "Crítica")
            & (dados["Status"] == "Pendente")
        ]
    )

    cols = st.columns(4)

    for col, titulo, valor, cor in zip(
        cols,
        ["TOTAL DE ALERTAS", "PENDENTES", "RESOLVIDOS", "CRÍTICOS"],
        [total, pendentes, resolvidos, criticos],
        ["#7dd3fc", "#fda4af", "#6ee7b7", "#fdba74"]
    ):
        with col:
            st.markdown(
                f'<div class="metric-card"><div class="metric-label">{titulo}</div>'
                f'<div class="metric-value" style="color:{cor}">{valor}</div>'
                '<div class="metric-note">Dados do Supabase</div></div>',
                unsafe_allow_html=True
            )

    st.markdown("---")
    st.markdown("### ＋ Registrar novo alerta")

    with st.form("form_novo_alerta"):

        c1, c2 = st.columns(2)

        with c1:
            novo_setor = st.selectbox(
                "Setor da ocorrência",
                ["Setor A", "Setor B", "Setor C", "Setor D"]
            )

            novo_epi = st.selectbox(
                "Equipamento ausente",
                ["Capacete", "Colete refletivo", "Capacete e colete"]
            )

        with c2:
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
                telegram_ok, mensagem_resultado = registrar_ocorrencia(
                    novo_epi,
                    novo_setor,
                    nova_gravidade,
                    observacao
                )

                if telegram_ok:
                    st.success(mensagem_resultado)
                else:
                    st.warning(mensagem_resultado)

                st.rerun()

            except Exception as erro:
                st.error(
                    f"Não foi possível salvar a ocorrência: {erro}"
                )

    st.markdown("---")
    st.markdown("### Filtros de alertas")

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

    filtrados = dados.copy()

    if filtro_status != "Todos":
        filtrados = filtrados[
            filtrados["Status"] == filtro_status
        ]

    if filtro_gravidade != "Todas":
        filtrados = filtrados[
            filtrados["Gravidade"] == filtro_gravidade
        ]

    if filtro_epi != "Todos":
        filtrados = filtrados[
            filtrados["EPI ausente"] == filtro_epi
        ]

    st.markdown("### OCORRÊNCIAS RECENTES")

    st.caption(
        f"Exibindo {len(filtrados)} de {total} alerta(s)."
    )

    mostrar_alertas(filtrados)

    st.markdown("---")
    st.markdown("### Gerenciar ocorrências")

    pendentes_df = dados[dados["Status"] == "Pendente"]

    if not pendentes_df.empty:

        opcoes = {
            f"Alerta #{item['ID']} — {item['Setor']} — "
            f"{item['EPI ausente']} — {item['Horário']}": item["ID"]
            for _, item in pendentes_df.iterrows()
        }

        selecionado = st.selectbox(
            "Selecione um alerta para resolver",
            list(opcoes.keys())
        )

        if st.button("✓ Marcar alerta como resolvido"):
            try:
                resolver_ocorrencia(opcoes[selecionado])
                st.rerun()

            except Exception as erro:
                st.error(
                    f"Não foi possível atualizar a ocorrência: {erro}"
                )

    else:
        st.success("Todos os alertas foram resolvidos!")

    st.markdown("---")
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

    distribuicao_status = ocorrencias["Status"].value_counts().reindex(
        ["Alerta", "Seguro"],
        fill_value=0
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
      <p style="font-size:16px;color:#e5efff">Sistema inteligente de monitoramento de Equipamentos de Proteção Individual.</p>
      <p style="color:#91a8c3">O projeto utiliza visão computacional e inteligência artificial para auxiliar na identificação do uso de capacetes e coletes refletivos em ambientes industriais.</p>
    </div>""", unsafe_allow_html=True)

    a, b = st.columns(2)

    with a:
        st.markdown("""
        <div class="info-card"><h3>🎯 Identificação de EPIs</h3>
        <p style="color:#dce8f7">• Reconhecimento de capacetes<br>• Reconhecimento de coletes refletivos<br>• Identificação de possíveis ausências</p></div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="info-card"><h3>⚙️ Monitoramento e alertas</h3>
        <p style="color:#dce8f7">• Exibição de informações no painel<br>• Registro de ocorrências<br>• Notificações de segurança pelo Telegram</p></div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("**Versão:** 0.7.2")


# =====================================
# RODAPÉ
# =====================================

st.markdown("---")

st.markdown("""
<div style="text-align:center;color:#647e99;font-size:11px">
YourSAFEF • Sistema Inteligente de Monitoramento de EPIs • Versão 0.7.2
</div>""", unsafe_allow_html=True)
