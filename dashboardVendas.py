import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Dashboard Vendas",
    layout="wide"
)

st.title(":red[Dashboard de Vendas Simplificado]")

dados = {
    "Produto": ["Teclado Mecânico", "Mouse Wireless", "Monitor Ultrawide", "Cadeira Ergonômica"],
    "Cidade": ["Minas Gerais", "Pernambuco", "Rio de Janeiro", "São Paulo"],
    "Quantidade Vendida": [45, 80, 15, 23],
    "Faturamento (R$)": [11250, 14400, 21750, 25300]
}

filtro = [10, 20, 30, 40, 50]

df = pd.DataFrame(dados)

st.sidebar.header("Filtros do Sistema")
produto_selecionado = st.sidebar.selectbox("Escolha um :blue[produto] para inspecionar:",df["Produto"])

numero_filtro = st.sidebar.selectbox("Escolha um :green[valor] para inspecionar:",filtro)

dados_filtrados = df[df["Produto"] == produto_selecionado]

df_filtro = df[df["Quantidade Vendida"] > numero_filtro]

st.write(f"### Detalhes de:\n ### {produto_selecionado}")

col1, col2, col3 = st.columns(3)
col1.metric("Qtd Vendida", int(dados_filtrados["Quantidade Vendida"].iloc[0]))
col2.metric("Cidade", str(dados_filtrados["Cidade"].iloc[0]))
col3.metric("Faturamento", f"R$ {dados_filtrados['Faturamento (R$)'].iloc[0]:,}")

st.divider()
st.write("### Tabela de Produtos")
st.dataframe(dados_filtrados, use_container_width=True)
st.divider()
st.write("### Tabela de Quantidades")
st.dataframe(df_filtro, use_container_width=True)

st.write("### Gráfico de Faturamento por Produto")
st.bar_chart(data=df, x="Produto", y="Faturamento (R$)", color="Cidade")