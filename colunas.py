import streamlit as st

st.set_page_config(
    page_title="Colunas",
    layout="wide"
)
st.title(":red[Painel de Desempenho Acadêmico]")
st.subheader("Curso de Desenvolvimento de Sistemas - :blue[Etec Elias Nechar]")

st.info("Os dados abaixo SERÃO atualizados em tempo real diretamente do :green[Banco de Dados].")
st.divider()
st.markdown("### Métricas Gerais do Período")

col1, col2, col3= st.columns(3)
with col1:
    st.metric(label="Total alunos :green[Matriculados]", 
              value="142", 
              delta="-7 alunos")
    st.caption("Aumento de 6% em relação ao semestre anterior")

with col2:
    st.metric(label="Média :yellow[Geral das Turmas]", 
              value="7.8 / 10", 
              delta="0.2", 
              delta_color="normal") 
    st.caption("Meta institucional estabelecida: 7.0")

with col3:
    st.metric(label="Taxa de :red[Evasão (Desistência)]", 
              value="2.4%", 
              delta="-2.9", 
              delta_color="inverse")
    st.caption("Queda expressiva devido às aulas de Lógica de Programação!")