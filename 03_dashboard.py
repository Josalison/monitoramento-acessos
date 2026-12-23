import sqlite3
import pandas as pd
import streamlit as st

st.set_page_config(
        page_title="Dashboard",
        page_icon="🛡️",
        layout="wide")

st.title("🛡️ Painel de Monitoramento de Acessos")
st.markdown("**Análise de acessos com dados simulados, lidos do banco SQLite.**")

def carregar_dados():
    conexao=sqlite3.connect("seguranca.db")
    query = "SELECT * FROM registros_acesso"
    df = pd.read_sql_query(query, conexao)
    conexao.close()
    return df

try:
    df_acessos = carregar_dados()
    st.sidebar.header("Filtros de busca")
    alerta_disponiveis = df_acessos["nivel_alerta"].unique().tolist()
    alerta_selecionados = st.sidebar.multiselect(
        "Filtrar por niveis de riscos: ",
        options=alerta_disponiveis,
        default=alerta_disponiveis,
    )

    df_filtrando = df_acessos[df_acessos["nivel_alerta"].isin(alerta_selecionados)]

    col1, col2, col3, col4 = st.columns(4)

    total = len(df_filtrando)
    critico = len(df_filtrando[df_filtrando["nivel_alerta"] == "CRITICO"])
    suspeitos = len(df_filtrando[df_filtrando["nivel_alerta"] == "SUSPEITO"])
    normais = len(df_filtrando[df_filtrando["nivel_alerta"] =="NORMAL"])
    col1.metric("Total de acessos", total)
    col2.metric("Acessos criticos", critico)
    col3.metric("Acessos suspeitos", suspeitos)
    col4.metric("Acessos normais", normais)
    st.divider()

    colgraf_1, colgraf_2 = st.columns(2)

    with colgraf_1:
        st.subheader("Registro por nivel de riscos")
        grafico_de_risco  = df_filtrando["nivel_alerta"].value_counts()
        st.bar_chart(grafico_de_risco)

    with colgraf_2:
        st.subheader("Registro por setor")
        grafico_de_ponto_acesso = df_filtrando["ponto_acesso"].value_counts()
        st.bar_chart(grafico_de_ponto_acesso)

    st.divider()

    st.dataframe(df_filtrando, use_container_width=True)

except Exception as e:
    st.error(f"Erro ao carregar os dados: {e}")
