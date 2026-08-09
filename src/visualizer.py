import matplotlib.pyplot as plt


def create_histogram(data, column):
    """
    Cria um histograma para uma coluna numérica.
    """

    plt.figure(figsize=(8, 5))

    plt.hist(data[column])

    plt.title(f"Distribuição de {column}")
    plt.xlabel(column)
    plt.ylabel("Frequência")

    plt.tight_layout()

    return plt