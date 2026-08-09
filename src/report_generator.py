def generate_report(analysis):
    """
    Gera um relatório textual a partir da análise.
    """

    report = f"""
📊 DATA LENS REPORT

Quantidade de registros: {analysis['linhas']}
Quantidade de colunas: {analysis['colunas']}

Qualidade dos dados:

Valores vazios: {analysis['valores_vazios']}
Registros duplicados: {analysis['duplicados']}

Tipos das colunas: 

{analysis['tipos']}

Estatísticas numéricas:

{analysis['estatisticas']}
"""

    return report