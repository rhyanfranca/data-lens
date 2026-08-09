from src.data_loader import load_csv
from src.data_analyzer import analyze_data
from src.report_generator import generate_report
from src.visualizer import create_histogram


arquivo = "data/clientes.csv"

dados = load_csv(arquivo)

analise = analyze_data(dados)

relatorio = generate_report(analise)

print(relatorio)

for coluna in analise["colunas_numericas"]:
    grafico = create_histogram(dados, coluna)
    grafico.show()