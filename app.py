import streamlit as st
import pandas as pd
import pyodbc
import plotly.express as px

# =====================================
# CONFIGURAÇÃO DA PÁGINA
# =====================================

st.set_page_config(
    page_title="Dashboard Saúde Pública DF",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 Dashboard Saúde Pública - Distrito Federal")
st.markdown("### Equipe 04")

# =====================================
# CONEXÃO COM O SQL SERVER
# =====================================

def criar_conexao():
    return pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=DESKTOP-RMDFT6M;"
        "DATABASE=SaudeDF;"
        "Trusted_Connection=yes;"
    )

# =====================================
# LEITURA DOS DADOS
# =====================================

try:

    conn = criar_conexao()

    query = """
    SELECT *
    FROM dbo.Atendimentos
    """

    df = pd.read_sql(query, conn)

    conn.close()

except Exception as erro:
    st.error(f"Erro ao conectar ao banco:\n\n{erro}")
    st.stop()

# =====================================
# AJUSTE DOS DADOS
# =====================================

df["i_qtd"] = pd.to_numeric(df["i_qtd"], errors="coerce").fillna(0)

# =====================================
# FILTROS
# =====================================

st.sidebar.header("Filtros")

lista_unidades = sorted(df["i_desc_estab_cnes"].dropna().unique())

unidade = st.sidebar.selectbox(
    "Unidade de Saúde",
    ["Todas"] + list(lista_unidades)
)

if unidade != "Todas":
    df = df[df["i_desc_estab_cnes"] == unidade]

# =====================================
# KPIs
# =====================================

total_atendimentos = int(df["i_qtd"].sum())

total_procedimentos = df["i_desc_proc_realizado"].nunique()

total_unidades = df["i_desc_estab_cnes"].nunique()

media = round(df["i_qtd"].mean(), 2)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total de Atendimentos",
    f"{total_atendimentos:,}"
)

col2.metric(
    "Procedimentos",
    total_procedimentos
)

col3.metric(
    "Unidades",
    total_unidades
)

col4.metric(
    "Média por Registro",
    media
)

st.divider()

# =====================================
# TOP 10 PROCEDIMENTOS
# =====================================

top10 = (
    df.groupby("i_desc_proc_realizado")["i_qtd"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig1 = px.bar(
    top10,
    x="i_qtd",
    y="i_desc_proc_realizado",
    orientation="h",
    title="Top 10 Procedimentos",
    labels={
        "i_qtd": "Quantidade",
        "i_desc_proc_realizado": "Procedimento"
    },
    color="i_qtd"
)

fig1.update_layout(
    yaxis={"categoryorder": "total ascending"}
)

st.plotly_chart(fig1, use_container_width=True)

# =====================================
# TIPO DE ATENDIMENTO
# =====================================

st.divider()

tipo = (
    df.groupby("i_desc_car_int_atend")["i_qtd"]
    .sum()
    .reset_index()
)

fig2 = px.pie(
    tipo,
    values="i_qtd",
    names="i_desc_car_int_atend",
    title="Distribuição por Tipo de Atendimento"
)

st.plotly_chart(fig2, use_container_width=True)

# =====================================
# PROCEDIMENTOS POR MÊS
# =====================================

st.divider()

mes = (
    df.groupby("i_mes_compt")["i_qtd"]
    .sum()
    .reset_index()
)

fig3 = px.line(
    mes,
    x="i_mes_compt",
    y="i_qtd",
    markers=True,
    title="Atendimentos por Mês"
)

st.plotly_chart(fig3, use_container_width=True)

# =====================================
# TABELA
# =====================================

st.divider()

st.subheader("Dados")

st.dataframe(
    df,
    use_container_width=True,
    height=500
)