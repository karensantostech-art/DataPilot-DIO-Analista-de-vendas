import pandas as pd
import plotly.express as px
import streamlit as st

from src.llm import ask_openrouter
from src.metrics import (
    ticket_medio,
    receita_por_mes,
    total_pedidos,
    receita_total
)

@st.cache_data
def load_data():
    return pd.read_csv("data_processed/data_processed.csv", sep=';', decimal=',')

def main():
    st.set_page_config(
    page_title="DataPilot",
    layout="wide",
    )
    df = load_data()

    with st.sidebar:
        st.subheader("Controle")
        st.caption("Filtre a visualização")
        categories = st.pills(
            "Categorias",
            sorted(df["categoria"].unique()),
            selection_mode="multi",
            width="stretch",
            key="categories",
        )
    filtered_df = df[df["categoria"].isin(categories)] if categories else df

    data = receita_por_mes(filtered_df)

    with st.container(horizontal=True, horizontal_alignment="distribute", vertical_alignment="center"):
        with st.container(gap="xxsmall"):
            st.title("DataPilot - Analista de Vendas", anchor=False)
            st.caption("Vendas por categoria e período")
        st.badge("Painel de vendas")
    st.space("small")

    painel_receita, painel_secundario = st.columns([1.65,1])
    painel_receita.metric(
        "Receita total:",
        f"R$ {receita_total(filtered_df):,.2f}",
        border=True,
        height=280,
        chart_data=data["receita"],
        chart_type="area",
        delta_color="violet"
    )

    with painel_secundario:
        st.metric(
            "Pedidos",
            total_pedidos(filtered_df),
            border=True,
            height=132,
        )
        st.metric(
            "Ticket médio",
            f"R$ {ticket_medio(filtered_df):,.2f}",
            border=True,
            height=132,
        )
    st.space("small")

    fig = px.line(data, x="mes", y="receita", markers=True)
    fig.update_traces(
        line={"color": "#cba6f7", "width": 3},
        marker={"color": "#b4befe", "size": 7},
        fill="tozeroy",
        fillcolor="rgba(203, 166, 247, 0.08)",
    )
    fig.update_layout(
        height=380,
        margin={"l":20, "r":20, "t":20, "b":15},
        hovermode="x unified",
        xaxis_title=None,
        yaxis_title=None,
    )
    fig.update_yaxes(tickprefix="R$", tickformat="~s")

    with st.container(border=True):
        with st.container(horizontal=True, horizontal_alignment="distribute", vertical_alignment="center"):
            st.subheader("Receita por mês")
            st.badge("Mensal", color="blue")
        st.plotly_chart(
            fig,
            width="stretch",
            config={"displayModeBar": False, "scrollZoom": False},
        )

    st.divider()

    # 4. Área do Chatbot
    st.subheader("Converse com os dados")

    # Inicializa o histórico na primeira vez que a página abre
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Redesenha todas as mensagens anteriores na tela
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Caixa de entrada de pergunta do usuário
    if pergunta := st.chat_input("Faça uma pergunta sobre as vendas..."):
        # Mostra e salva a pergunta do usuário
        st.session_state.messages.append({"role": "user", "content": pergunta})
        with st.chat_message("user"):
            st.markdown(pergunta)

        # Chama o seu LLM e mostra/salva a resposta
        with st.chat_message("assistant"):
            with st.spinner("Analisando os dados..."):
                resposta = ask_openrouter(pergunta, filtered_df)
            st.markdown(resposta)

        st.session_state.messages.append({"role": "assistant", "content": resposta})
if __name__ == "__main__":
    main()