import sqlite3
import pandas as pd
import streamlit as st

st.set_page_config(
        page_title="Dashboard",
        page_icon="🛡️",
        layout="wide")

st.title("🛡️ Painel de Monitoramento de Acessos")
st.markdown("**Análise de segurança em tempo real com dados do banco SQLite.**")

def carregar_dados():
    conexao=sqlite3.connect("seguranca.db")
    query = "SELECT * FROM registros_acesso"
    df = pd.read_sql_query(query, conexao)
    conexao.close()
    return df

df = carregar_dados()
st.dataframe(df)

try:
    df_acessos = carregar_dados()
    st.sidebar.header("Filtros de busca")
    alerta_disponiveis = df_acessos["nivel_alerta"].unique().tolist()
    alerta_selecionados = st.sidebar.multiselect(
        "Filtrar por niveis de riscos: ",
        options=alerta_disponiveis,
        default=alerta_disponiveis,
    )



    

