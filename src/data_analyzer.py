def analyze_data(data):
    """
    Analisa um DataFrame e retorna informações básicas.
    """

    analysis = {
        "linhas": data.shape[0],
        "colunas": data.shape[1],
        "valores_vazios": data.isnull().sum().sum(),
        "duplicados": data.duplicated().sum(),
        "tipos": data.dtypes.astype(str).to_dict(),
        "colunas_numericas": data.select_dtypes(include="number").columns.tolist()
    }

    estatisticas = data[analysis["colunas_numericas"]].describe()

    analysis["estatisticas"] = estatisticas.to_dict()

    return analysis