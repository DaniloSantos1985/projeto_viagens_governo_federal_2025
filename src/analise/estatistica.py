"""
Estatísticas descritivas.
"""

import pandas as pd


def resumo_estatistico(df, coluna):
    """
    Calcula e retorna as estatísticas descritivas básicas de uma coluna específica.

    Parâmetros
    ----------
    df : pd.DataFrame
    O conjunto de dados contendo a coluna a ser analisada.
    coluna : str
    O nome da coluna numérica para o cálculo das estatísticas.

    Retorno
    -------
    dict
    Dicionário contendo média, mediana, desvio padrão, valor mínimo e máximo.
    """
    stats = df[coluna].describe().round(2)
    return {
        "media": f'R$ {stats["mean"]}',
        # Median não vem no describe padrão
        "mediana": f'R$ {df[coluna].median()}',
        "desvio_padrao": f'R$ {stats["std"]}',
        "mínimo": f'R$ {stats["min"]}',
        "máximo": f'R$ {stats["max"]}'
    }
