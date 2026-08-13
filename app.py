import streamlit as st
import pandas as pd

from src.data_loader import load_csv
from src.data_analyzer import analyze_data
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

    try:

        dados = load_csv(arquivo)

        analise = analyze_data(dados)

        st.success("Arquivo carregado com sucesso!")


        # RESUMO

        st.subheader("Resumo do dataset")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Registros", analise["linhas"])
        col2.metric("Colunas", analise["colunas"])
        col3.metric("Valores vazios", analise["valores_vazios"])
        col4.metric("Duplicados", analise["duplicados"])


        # QUALIDADE

        st.subheader("Qualidade dos dados")

        if analise["valores_vazios"] == 0:
            st.success("Nenhum valor ausente encontrado.")
        else:
            st.warning(
                f"Foram encontrados {analise['valores_vazios']} valores ausentes."
            )

        if analise["duplicados"] == 0:
            st.success("Nenhum registro duplicado encontrado.")
        else:
            st.warning(
                f"Foram encontrados {analise['duplicados']} registros duplicados."
            )


        # TIPOS DAS COLUNAS

        st.subheader("Tipos das colunas")

        st.write(analise["tipos"])


        # ESTATÍSTICAS

        st.subheader("Estatísticas numéricas")

        st.dataframe(
           analise["estatisticas"],
           use_container_width=True
        )


        # FREQUÊNCIAS

        st.subheader("Frequências das categorias")

        for coluna, frequencias in analise["frequencias"].items():

            st.write(f"**{coluna}**")

            tabela_frequencias = (
                pd.DataFrame(
                    list(frequencias.items()),
                    columns=["Categoria", "Frequência"]
                )
            )

        st.dataframe(
            tabela_frequencias,
            use_container_width=True,
            hide_index=True
        )


        # VISUALIZAÇÕES

        st.subheader("Visualizações")

        for coluna in analise["colunas_numericas"]:

            grafico = create_histogram(dados, coluna)

            st.pyplot(grafico)


    except Exception as erro:

        st.error("Não foi possível analisar o arquivo.")

        st.write(f"Detalhes do erro: {erro}")