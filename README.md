# YourSAFEF — painel web

Protótipo inicial do painel de monitoramento de EPIs.

## Executar localmente

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Publicar

1. Crie um repositório no GitHub.
2. Envie `app.py`, `requirements.txt` e `README.md`.
3. No Streamlit Community Cloud, conecte o repositório e selecione `app.py`.

**Atenção:** o painel começa em modo demonstração. Indicadores e ocorrências são fictícios e não representam detecções reais. A conexão com os modelos YOLO, câmera, Supabase e Telegram ainda precisa ser implementada.
