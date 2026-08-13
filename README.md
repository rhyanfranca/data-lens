# 📊 Data Lens

O Data Lens é uma aplicação desenvolvida em Python para exploração inicial e análise da qualidade de arquivos CSV.

A aplicação permite carregar um dataset e visualizar informações sobre sua estrutura, qualidade, estatísticas descritivas, frequências categóricas e distribuições numéricas.

## Funcionalidades

- Upload de arquivos CSV
- Contagem de registros e colunas
- Detecção de valores ausentes
- Detecção de registros duplicados
- Identificação dos tipos das colunas
- Estatísticas descritivas das colunas numéricas
- Frequência das categorias
- Histogramas das variáveis numéricas
- Interface interativa utilizando Streamlit

## Tecnologias utilizadas

- Python
- Pandas
- NumPy
- Matplotlib
- Streamlit

## Estrutura do projeto

```text
data-lens/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   └── clientes.csv
│
└── src/
    ├── data_loader.py
    ├── data_analyzer.py
    ├── report_generator.py
    └── visualizer.py