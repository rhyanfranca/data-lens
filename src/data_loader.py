import pandas as pd


def load_csv(file):
    """
    Carrega um arquivo CSV e retorna os dados.
    """

    data = pd.read_csv(file)

    return data