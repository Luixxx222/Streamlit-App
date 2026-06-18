import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

# Configuração da página
st.set_page_config(page_title="Sistema de Chamados T.I.", page_icon="💻", layout="wide")

# 1. INICIALIZAÇÃO DE VARIÁVEIS DE ESTADO
if "chamados" not in st.session_state:
    st.session_state.chamados = []

if "proximo_id" not in st.session_state:
    st.session_state.proximo_id = 1

# Inicializa o controle da aba ativa (0 = Registro, 1 = Dashboard)
if "aba_atual" not in st.session_state:
    st.session_state.aba_atual = 0


# 2. FUNÇÕES DE NAVEGAÇÃO (Com st.rerun para forçar a atualização da tela)
def ir_para_dashboard():
    st.session_state.aba_atual = 1
    st.rerun()

def ir_para_registro():
    st.session_state.aba_atual = 0
    st.rerun()


# 3. MENU DE NAVEGAÇÃO
abas = ["📝 Registro de Chamados", "📊 Dashboard Analítico"]
aba_selecionada = st.radio("Navegação", abas, index=st.session_state.aba_atual, horizontal=True, label_visibility="collapsed")

# Sincroniza o clique manual nas abas superiores
if aba_selecionada == abas[0] and st.session_state.aba_atual != 0:
    st.session_state.aba_atual = 0
    st.rerun()
elif aba_selecionada == abas[1] and st.session_state.aba_atual != 1:
    st.session_state.aba_atual = 1
    st.rerun()


# --- CONTEÚDO DA ABA 1: REGISTRO DE CHAMADOS ---
if st.session_state.aba_atual == 0:
    st.title("💻 Registro de Incidentes de T.I.")
    st.write("Insira os detalhes do problema abaixo para registrar o chamado.")

    # Formulário de Cadastro
    with st.form(key="form_chamado", clear_on_submit=True):
        col1, col2 = st.columns(2)
        
        with col1:
            data_envio = st.date_input("Data do Ocorrido", datetime.now())
            hora_envio = st.time_input("Hora do Ocorrido", datetime.now().time())
            
        with col2:
            tecnico = st.text_input("Técnico Responsável", placeholder="Nome do técnico")
            categoria = st.selectbox(
                "Categoria do Problema", 
                ["Sem conexão de internet", "Hardware", "Software", "Acessos/Senha", "Outros"]
            )

        observacao = st.text_area("Observações / Descrição do Problema", placeholder="Detalhe o que aconteceu...")
        botao_salvar = st.form_submit_button(label="Gravar Chamado")

    # Lógica para salvar os dados
    if botao_salvar:
        if tecnico.strip() == "" or observacao.strip() == "":
            st.error("Por favor, preencha o nome do técnico e a descrição do problema.")
        else:
            data_hora_formatada = datetime.combine(data_envio, hora_envio).strftime("%d/%m/%Y %H:%M")
            
            novo_chamado = {
                "ID": f"#{st.session_state.proximo_id:04d}",
                "Data/Hora": data_hora_formatada,
                "Problema": categoria,
                "Técnico": tecnico,
                "OBS": observacao
            }
            
            st.session_state.chamados.append(novo_chamado)
            st.session_state.proximo_id += 1
            st.success("Chamado registrado com sucesso!")

    # Lista de Chamados Cadastrados
    st.subheader("📋 Chamados Registrados")
    if st.session_state.chamados:
        df_chamados = pd.DataFrame(st.session_state.chamados)
        st.dataframe(df_chamados, use_container_width=True, hide_index=True)
    else:
        st.info("Nenhum chamado registrado até o momento.")

    # ÁREA DO BOTÃO LINKADO AO DASHBOARD
    st.write("") 
    col_btn, _ = st.columns([1, 3])
    with col_btn:
        st.button("📊 Ir para o DASHBOARD", use_container_width=True, on_click=ir_para_dashboard)


# --- CONTEÚDO DA ABA 2: DASHBOARD ANALÍTICO ---
elif st.session_state.aba_atual == 1:
    st.title("📊 Painel de Indicadores (Dashboard)")
    
    # Botão para voltar para o Registro
    col_voltar, _ = st.columns([1, 5])
    with col_voltar:
        st.button("⬅️ Voltar para Registros", use_container_width=True, on_click=ir_para_registro)
    
    st.write("")

    if st.session_state.chamados:
        df_dash = pd.DataFrame(st.session_state.chamados)
        
        # Métricas
        total_chamados = len(df_dash)
        total_tecnicos = df_dash["Técnico"].nunique()
        categoria_comum = df_dash["Problema"].mode()[0] if not df_dash["Problema"].empty else "N/A"
        
        m1, m2, m3 = st.columns(3)
        with m1:
            st.metric(label="Total de Chamados", value=total_chamados)
        with m2:
            st.metric(label="Técnicos Ativos", value=total_tecnicos)
        with m3:
            st.metric(label="Problema Mais Comum", value=categoria_comum)
            
        st.write("---")
        
        # Gráficos
        g1, g2 = st.columns(2)
        
        with g1:
            st.subheader("Distribuição por Categoria")
            df_categoria = df_dash["Problema"].value_counts().reset_index()
            df_categoria.columns = ["Categoria", "Quantidade"]
            fig_pizza = px.pie(df_categoria, names="Categoria", values="Quantidade", hole=0.4, color_discrete_sequence=px.colors.qualitative.Pastel)
            st.plotly_chart(fig_pizza, use_container_width=True)
            
        with g2:
            st.subheader("Chamados por Técnico")
            df_tecnico = df_dash["Técnico"].value_counts().reset_index()
            df_tecnico.columns = ["Técnico", "Quantidade"]
            fig_barra = px.bar(df_tecnico, x="Técnico", y="Quantidade", color="Técnico", text_auto=True, color_discrete_sequence=px.colors.qualitative.Safe)
            st.plotly_chart(fig_barra, use_container_width=True)
            
    else:
        st.info("Registre pelo menos um chamado na aba de Registro para visualizar os gráficos.")
