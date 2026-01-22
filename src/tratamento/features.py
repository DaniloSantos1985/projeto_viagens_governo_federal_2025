"""
Engenharia de variáveis analíticas para o projeto de viagens governamentais.
"""

import pandas as pd


def criar_variaveis_analiticas(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cria variáveis derivadas essenciais para análise estatística e visual.

    Variáveis criadas
    -----------------
    custo_total_viagem : float
        Soma dos custos da viagem descontando devoluções.
    duracao_viagem_dias : int
        Duração total da viagem em dias.
    """
    df = df.copy()

    # GARANTIA: Converte para datetime caso ainda sejam strings
    df["periodo_data_de_inicio"] = pd.to_datetime(
        df["periodo_data_de_inicio"],
        errors="coerce"
    )

    df["periodo_data_de_fim"] = pd.to_datetime(
        df["periodo_data_de_fim"],
        errors="coerce"
    )

    # Cálculo do custo (certifique-se que os valores são float!)
    df["custo_total_viagem"] = (
            df["valor_diarias"]
            + df["valor_passagens"]
            + df["valor_outros_gastos"]
            - df["valor_devolucao"]
    )

    # Cálculo da duração (Agora o sinal de '-' funcionará entre objetos datetime)
    df["duracao_viagem_dias"] = (
            df["periodo_data_de_fim"] - df["periodo_data_de_inicio"]
    ).dt.days

    return df
