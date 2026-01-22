"""
Responsável pelo carregamento dos dados.
"""

import pandas as pd
from src.configuracoes.caminhos import ARQUIVO_DADOS_BRUTOS, ARQUIVO_DADOS_PROCESSADOS


def carregar_dados_brutos():
    """
    Carrega os dados brutos originais.
    :return: pd.DataFrame
    """
    return pd.read_csv(
        ARQUIVO_DADOS_BRUTOS,
        encoding="latin1",
        sep=";",
        low_memory=False
    )


def carregar_dados_processados():
    """
    Carrega os dados limpos e validados.
    :return: pd.DataFrame
    """
    return pd.read_csv(
        ARQUIVO_DADOS_PROCESSADOS,
        encoding="utf-8"
    )