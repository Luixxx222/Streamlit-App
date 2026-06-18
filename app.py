import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

# Configuração da página
st.set_page_config(page_title="Sistema de Chamados T.I.", page_icon="💻", layout="wide")

# 1. INICIALIZAÇÃO DO BANCO DE DADOS E ESTADOS
if "chamados" not in st.session_state:
    st.session_state.chamados = []

if "proximo_id" not in st.session_state:
    st.session_state.proximo_id = 1

# Controla qual aba começa ativa (0 = Registro, 1 = Dashboard)
if "aba_ativa" not in st.session_state:
    st.session_state.aba_ativa = 0


# 2. FUNÇÃO GATILHO DO BOTÃO
def ir_para_dashboard():
    st.session_state.aba_ativa = 1


# 3. ESTRUTURA DE ABAS DINÂMICAS
nome_abas = ["📝 Registro de Chamados", "📊 Dashboard Analítico"]
abas = st.tabs(nome_abas)


# --- CONTEÚDO DA ABA 1: REGISTRO DE CHAMADOS ---
with abas[0]:
    st.title("💻 Registro de Incidentes de T.I.")
    st.write("Insira os detalhes do problema abaixo para registrar o chamado.")

    # Formulário de Cadastro
    with st.form(key="form_chamado", clear_on_submit=True):
        col1, col2 = st.columns(2)
        
        with col1:
            data_envio = st.date_input("Data do Ocorrido", datetime.now())
            hora_envio = st.time_input("Hora do Ocorrido", datetime.now().time())
            
        with col2:
            # ALTERADO: Mudança de caixa de texto para lista de seleção fechada
            tecnico = st.selectbox(
                "Técnico Responsável",
                ["Luiz Henrique", "Ana Paula", "Carlos Eduardo", "Mariana Costa", "Suporte N1"]
            )
            categoria = st.selectbox(
                "Categoria do Problema", 
                ["Sem conexão de internet", "Hardware", "Software", "Acessos/Senha", "Outros"]
            )

        observacao = st.text_area("Observações / Descrição do Problema", placeholder="Detalhe o que aconteceu...")
        botao_salvar = st.form_submit_button(label="Gravar Chamado")

    # Lógica para salvar os dados
    if botao_salvar:
        if observacao.strip() == "":
            st.error("Por favor, preencha a descrição do problema.")
        else:
            data_hora_formatada = datetime.combine(data_envio, hora_envio).strftime("%d/%m/%Y %H:%M")
            
            novo_chamado = {
                "ID": f"#{st.session_state.proximo_id:04d}",
                "Data/Hora": data_hora_formatada,
                "Problema": categoria,
                "Técnico": tecnico,
                "OBS": observacao,
                "Status": "Não Concluído"
            }
            
            st.session_state.chamados.append(novo_chamado)
            st.session_state.proximo_id += 1
            st.success("Chamado registrado com sucesso!")

    # Lista de Chamados Cadastrados (Apenas visualização)
    st.subheader("📋 Chamados Registrados")
    if st.session_state.chamados:
        df_chamados = pd.DataFrame(st.session_state.chamados)
        st.dataframe(df_chamados, use_container_width=True, hide_index=True)
    else:
        st.info("Nenhum chamado registrado até o momento.")

    # ÁREA DO BOTÃO COM LINKAGEM CORRETA
    st.write("") 
    col_btn, _ = st.columns([1, 4])
    with col_btn:
        st.button("📊 Ir para o DASHBOARD", use_container_width=True, on_click=ir_para_dashboard)


# --- CONTEÚDO DA ABA 2: DASHBOARD ANALÍTICO ---
with abas[1]:
    st.title("📊 Painel de Indicadores e Gestão de Status")
    st.write("")

    if st.session_state.chamados:
        df_dash = pd.DataFrame(st.session_state.chamados)
        
        # --- SEÇÃO DE GESTÃO E SUBMIT DE STATUS ---
        st.subheader("⚙️ Alterar Status dos Chamados")
        st.info("Clique na coluna 'Status' de qualquer linha abaixo para alterar. Depois, clique fora da tabela para salvar automaticamente!")
        
        # Exibe o editor de dados mantendo a coluna de técnicos bloqueada contra digitação
        df_editado = st.data_editor(
            df_dash,
            use_container_width=True,
            hide_index=True,
            disabled=["ID", "Data/Hora", "Problema", "Técnico", "OBS"],
            column_config={
                "Status": st.column_config.SelectboxColumn(
                    "Status Atual",
                    help="Defina o andamento do chamado",
                    width="medium",
                    options=["Não Concluído", "Em Produção", "Concluído"],
                    required=True,
                )
            }
        )
        
        if not df_editado.equals(df_dash):
            st.session_state.chamados = df_editado.to_dict(orient="records")
            st.rerun()

        st.write("---")

        # --- RE-RENDERIZA OS GRÁFICOS COM OS STATUS ATUALIZADOS ---
        df_atualizado = pd.DataFrame(st.session_state.chamados)
        
        # Métricas Rápidas
        total_chamados = len(df_atualizado)
        em_producao = len(df_atualizado[df_atualizado["Status"] == "Em Produção"])
        concluidos = len(df_atualizado[df_atualizado["Status"] == "Concluído"])
        
        m1, m2, m3 = st.columns(3)
        with m1:
            st.metric(label="Total de Chamados", value=total_chamados)
        with m2:
            st.metric(label="Em Produção ⚙️", value=em_producao)
        with m3:
            st.metric(label="Concluídos ✅", value=concluidos)
            
        st.write("---")
        
        # Gráficos Dinâmicos
        g1, g2 = st.columns(2)
        
        with g1:
            st.subheader("Volumetria por Status")
            df_status_grafico = df_atualizado["Status"].value_counts().reset_index()
            df_status_grafico.columns = ["Status", "Quantidade"]
            
            cores_status = {"Não Concluído": "#EF553B", "Em Produção": "#FECB52", "Concluído": "#00CC96"}
            
            fig_pizza = px.pie(
                df_status_grafico, 
                names="Status", 
                values="Quantidade", 
                hole=0.4,
                color="Status",
                color_discrete_map=cores_status
            )
            st.plotly_chart(fig_pizza, use_container_width=True)
            
        with g2:
            st.subheader("Chamados por Técnico")
            df_tecnico = df_atualizado["Técnico"].value_counts().reset_index()
            df_tecnico.columns = ["Técnico", "Quantidade"]
            fig_barra = px.bar(df_tecnico, x="Técnico", y="Quantidade", color="Técnico", text_auto=True, color_discrete_sequence=px.colors.qualitative.Safe)
            st.plotly_chart(fig_barra, use_container_width=True)
            
    else:
        st.info("Registre pelo menos um chamado na aba de Registro para liberar o painel de controle.")


# 4. SCRIPT DE INJEÇÃO DE NAVEGAÇÃO
if st.session_state.aba_ativa == 1:
    st.components.v1.html(
        """
        <script>
            var tabs = window.parent.document.querySelectorAll('[data-baseweb="tab"]');
            if (tabs.length > 1) {
                tabs[1].click();
            }
        </script>
        """,
        height=0,
    )
    st.session_state.aba_ativa = 0
