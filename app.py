import streamlit as st

from src.data_loader import load_csv
from src.data_analyzer import analyze_data
from src.report_generator import generate_report
from src.visualizer import create_histogram


st.set_page_config(
    page_title="Data Lens",
    page_icon="📊"
)


st.title("📊 Data Lens")
st.write("Explore e analise a qualidade dos seus dados.")


arquivo = st.file_uploader(
    "Escolha um arquivo CSV",
    type=["csv"]
)


if arquivo is not None:

    st.success("Arquivo carregado com sucesso!")

    dados = load_csv(arquivo)

    analise = analyze_data(dados)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Registros", analise["linhas"])
    col2.metric("Colunas", analise["colunas"])
    col3.metric("Valores vazios", analise["valores_vazios"])
    col4.metric("Duplicados", analise["duplicados"])

    relatorio = generate_report(analise)

    st.text(relatorio)

    for coluna in analise["colunas_numericas"]:

        grafico = create_histogram(dados, coluna)

        st.pyplot(grafico)