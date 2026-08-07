from src.data_loader import load_csv
from src.data_analyzer import analyze_data
from src.report_generator import generate_report


arquivo = "data/clientes.csv"

dados = load_csv(arquivo)

analise = analyze_data(dados)

relatorio = generate_report(analise)

print(relatorio)