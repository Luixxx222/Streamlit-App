import streamlit as st

st.set_page_config(
    page_title="Hello World",
    layout="wide"
)

st.title(":red[Primeiro App com Streamlit]")

st.subheader("Bem-vindo ao Curso de Desenvolvimento de Sistemas de :blue[Urupês]")

nome_aluno = st.text_input("Digite o seu nome: ")

if st.button(":green[Confirmar]"):
    if nome_aluno.strip():
        st.success(f"Olá, :blue[{nome_aluno}]! Seu primeiro :red[app web] está funcionando.")
    else:
        st.error("Por favor, digite um nome válido.")