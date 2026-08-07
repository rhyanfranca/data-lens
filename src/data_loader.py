import pandas as pd


def load_csv(file_path):
    """
    Carrega um arquivo CSV e retorna os dados.
    """

    data = pd.read_csv(file_path)

    return data