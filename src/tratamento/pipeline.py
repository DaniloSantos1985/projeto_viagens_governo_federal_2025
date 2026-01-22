"""
Pipeline completo de tratamento.
"""

from src.dados.carregamento import carregar_dados_brutos
from src.tratamento.limpeza import *
from src.configuracoes.caminhos import DADOS_PROCESSADOS
from src.tratamento.features import criar_variaveis_analiticas


def executar_pipeline():
    """
    Executa o fluxo completo de limpeza, transformação e persistência dos dados.

    O processo consiste em:
    1. Carregamento dos dados brutos.
    2. Normalização estética de nomes de colunas.
    3. Conversão de valores monetários (BRL string para float).
    4. Tratamento de valores ausentes (NaN).
    5. Filtragem de registros inconsistentes.
    6. Criação do diretório de destino e salvamento em CSV.

    Retorno
    -------
    None
    """
    # 1. Carregar os dados brutos
    df = carregar_dados_brutos()

    # 2.Tranformação dos nomes das colunas
    df = normalizar_colunas(df)

    # Definição das colunas que precisam de conversão numérica
    colunas_numericas = [
        "valor_diarias",
        "valor_passagens",
        "valor_devolucao",
        "valor_outros_gastos"
    ]

    # Definição das colunas que precisam de conversão de data
    colunas_datas = [
        "periodo_data_de_inicio",
        "periodo_data_de_fim"
    ]

    # 3. Transformação: Tipagem e limpeza
    df = converter_colunas_numericas(df, colunas_numericas)
    df = converter_colunas_data(df, colunas_datas)
    df = tratar_valores_nulos(df)
    df = validar_dados(df)

    # Engenharia de variáveis analíticsa
    df = criar_variaveis_analiticas(df)

    # 5. Carga
    DADOS_PROCESSADOS.mkdir(parents=True, exist_ok=True)
    df.to_csv(
        DADOS_PROCESSADOS / "2025_viagem_processados.csv",
        index=False
    )



