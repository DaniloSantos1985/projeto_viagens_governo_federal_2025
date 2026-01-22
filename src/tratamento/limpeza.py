"""
Funções de limpeza e validação
"""

import pandas as pd


def normalizar_colunas(df):
    """
    Padroniza nomes das colunas (minúsculas, sem acentos e espaços por underline).

    Parâmetros
    ----------
    df : pd.DataFrame

    Retorno
    -------
    pd.DataFrame
    """
    df.columns = (
        df.columns.str.lower()
        .str.normalize("NFKD")
        .str.encode("ascii", errors="ignore")
        .str.decode("utf-8")
        # Substitui qualquer coisa que não seja letra ou número por '_'
        .str.replace(r"[^\w\s]", "_", regex=True)
        # Substitui espaços por '_'
        .str.replace(" ", "_")
        # Transforma múltiplos '__' em apenas um '_'
        .str.replace(r"_+", "_", regex=True)
        # Remove '_' no início ou no fim do nome, se houver
        .str.strip("_")
    )
    return df


def converter_colunas_numericas(df, colunas):
    """
    Converte colunas monetárias (formato string BR) para float.

    Parâmetros
    ----------
    df : pd.DataFrame
    colunas : list[str]

    Retorno
    -------
    pd.DataFrame
    """
    for coluna in colunas:
        df[coluna] = (
            df[coluna].astype(str)
            .str.replace(",", "", regex=False)
            .str.replace(".", ",", regex=False)
            .astype(float)
        )
    return df


def converter_colunas_data(df, colunas):
    """
    Converte colunas de string (formato BR) para o tipo datetime do pandas.
    :param df: Dataframe
    :param colunas: período_data_de_início e período_data_de_fim
    :return: df
    """
    for col in colunas:
        # dayfirst=True é essencial para o padrão brasileiro
        df[col] = pd.to_datetime(df[col], dayfirst=True, errors="coerce")
    return df


def tratar_valores_nulos(df):
    """
    Trata valores nulos substituindo números por 0 e textos por 'NA'.

    Parâmetros
    ----------
    df : pd.DataFrame

    Retorno
    -------
    pd.DataFrame
    """
    # 1. Identifica as colunas por tipo
    cols_numericas = df.select_dtypes(include=["number"]).columns
    cols_texto = df.select_dtypes(include=["object"]).columns

    # 2. Aplica o preenchimento diretamente nelas
    df[cols_numericas] = df[cols_numericas].fillna(0)
    df[cols_texto] = df[cols_texto].fillna("NA")

    return df


def validar_dados(df):
    """
    Remove linhas com valores de total líquido negativos.

    Parâmetros
    ---------
    df : pd.DataFrame

    Retorno
    -------
    pd.DataFrame
    """
    return df[df["valor_passagens"] >= 0]