def generate_report(analysis):
    """
    Gera um relatório textual a partir da análise.
    """

    if analysis["valores_vazios"] > 0:
        status_vazios = f"⚠️ Foram encontrados {analysis['valores_vazios']} valores ausentes."
    else:
        status_vazios = "✅ Nenhum valor ausente encontrado."

    if analysis["duplicados"] > 0:
        status_duplicados = f"⚠️ Foram encontrados {analysis['duplicados']} registros duplicados."
    else:
        status_duplicados = "✅ Nenhum registro duplicado encontrado."

    report = f"""
📊 DATA LENS REPORT

Quantidade de registros: {analysis['linhas']}
Quantidade de colunas: {analysis['colunas']}

Qualidade dos dados:

{status_vazios}
{status_duplicados}

Tipos das colunas: 

{analysis['tipos']}

Estatísticas numéricas:

{analysis['estatisticas']}

Frequências das categorias:

{analysis['frequencias']}
"""

    return report