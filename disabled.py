import streamlit as st

st.set_page_config(
    page_title="Disabled",
    layout="wide"
)

st.title(":red[Formulário de Cadastro.]")

aceitou_termos = st.checkbox(":green[Aceito os termos e condições de sistema.]")
bloquear_campo = not aceitou_termos

nome_completo = st.text_input(
    "Digite seu :blue[Nome Completo:] ",
    disabled=bloquear_campo,
    placeholder="Preencha os termos acima."
)
numero_celular = st.text_input(
    "Digite seu :blue[Número de Celular:] ",
    disabled=bloquear_campo,
    placeholder="Preencha os termos acima."
)

if st.button("Enviar Cadastro", disabled=bloquear_campo):
    st.success(f"Cadastro enviado com sucesso. Número: {numero_celular} e Nome: {nome_completo} - Coletados.")