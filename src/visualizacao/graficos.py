"""
Gráficos profissionais para análise salarial.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from src.configuracoes.caminhos import PASTA_FIGURAS
import pandas as pd
from matplotlib.ticker import FuncFormatter
from src.tratamento.features import *
import textwrap
import matplotlib.dates as mdates


# Configurações Globais
plt.rcParams.update({
    "font.size": 11,
    "axes.titlesize": 14,
    "axes.titleweight": "bold",
    "axes.titlepad": 20,
    "axes.labelsize": 12,
    "axes.labelweight": "bold",
    "axes.labelpad":15,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "font.family": "sans-serif",

    # Cores (Paleta Viridis) para gráficos de linha, barras, etc.
    "axes.prop_cycle": plt.cycler(color=plt.cm.viridis(np.linspace(0, 0.8, 10))),

    # Mapa de cores para heatmaps e scatter plots
    "image.cmap": "viridis"
})

sns.set_palette("viridis")

def formatar_eixo_monetario_x(ax):
    """
    Formata o eixo X para exibir valores monetários completos (R$).

    Parâmetros
    ----------
    ax : matplotlib.axes.Axes
    Eixo do gráfico a ser formatado.
    """
    # ax.ticklabel_format(style="plain", axis="x")
    ax.xaxis.set_major_formatter(
        FuncFormatter(lambda x, _: f"R$ {x:,.0f}".replace(",", "."))
    )


def formatar_eixo_monetario_y(ax):
    # ax.ticklabel_format(style="plain", axis="y")
    ax.yaxis.set_major_formatter(
        FuncFormatter(lambda y, _: f"R$ {y:,.0f}".replace(",", "."))
    )


def adicionar_fonte(ax, y_offset=-0.15):
    ax.annotate(
        "Fonte: Portal da Transparência (https://portaldatransparencia.gov.br/download-de-dados/viagens)",
        xy=(1, y_offset),
        xycoords="axes fraction",
        ha="right",
        fontsize=9,
        color="#555555"
    )


def salvar_figura(nome):
    """
    Salva o gráfico atual no diretório de figuras com alta resolução.

    Parâmetros
    ----------
    nome : str
    Nome do arquivo de saída (ex: 'grafico.png').

    Retorno
    -------
    None
    """
    PASTA_FIGURAS.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(PASTA_FIGURAS / nome, dpi=300)
    plt.close()


def histograma_custo_total_focado(df):
    """
    Gera histograma da distribuição do custo total das viagens.
    """
    df_focado = df[df["custo_total_viagem"] <= 1500000]

    fig, ax = plt.subplots(figsize=(14, 7))

    sns.histplot(
        df_focado["custo_total_viagem"],
        bins=50,
        edgecolor="white",
        ax=ax,
        kde=True
    )

    # Ajustar os eixos
    ax.set_title("Distribuição do Custo Total das Viagens até R$ 1500.000,00 (Governo Federal - 2025)")
    ax.set_xlabel("Custo Total da Viagem (R$)")
    ax.set_ylabel("Quantidade de Viagens")

    ax.tick_params(axis="x", bottom=False, top=False)
    ax.tick_params(axis="y", left=False, right=False)

    formatar_eixo_monetario_x(ax)

    for spine in ["top", "left", "right", "bottom"]:
        ax.spines[spine].set_visible(False)

    ax.grid(axis="y", linestyle="--", alpha=0.7)

    adicionar_fonte(ax)

    salvar_figura("01_histograma_custo_total.png")


def linha_gasto_mensal(df):
    """
    Gera gráfico de linha do gasto total mensal.
    """

    # Criamos uma cópia para não alterar o df original fora da função
    df_temp = df.copy()

    # GARANTIA: Converte a coluna para datetime
    df_temp["periodo_data_de_inicio"] = pd.to_datetime(df_temp["periodo_data_de_inicio"])

    df_mensal = (
        # Criar índice para operações temporais
        df_temp.set_index("periodo_data_de_inicio")
        # Agrupar as linhas dentro do mesmo mês
        .resample("ME")["custo_total_viagem"]
        # Somar os custo de todas as viagens no mês
        .sum()
    )

    fig, ax = plt.subplots(figsize=(14, 7))

    ax.plot(
        df_mensal.index,
        df_mensal.values,
        linewidth=3,
        marker='o',
        markersize=8
    )

    # Lista com os meses em Português
    meses_pt = ['Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho',
                'Julho', 'Agosto', 'Setembro', 'Outubro', 'Novembro', 'Dezembro']

    # Aplicar o formatador fixando os nomes
    ax.set_xticks(df_mensal.index)
    ax.set_xticklabels(meses_pt)

    ax.set_title("Evolução Mensal do Gasto com Viagens (Governo Federal - 2025)")
    ax.set_xlabel("Mês")
    ax.set_ylabel("Gasto Total (R$)")

    formatar_eixo_monetario_y(ax)

    for spine in ["top", "left", "right"]:
        ax.spines[spine].set_visible(False)

    ax.grid(axis="y", linestyle="--", alpha=0.7)

    adicionar_fonte(ax)

    salvar_figura("02_linha_gasto_mensal.png")


def area_gastos_por_tipo(df):
    """
    Gera gráfico de área empilhada dos gastos por tipo ao longo do tempo.
    """
    # Criamos uma cópia para não alterar o df original fora da função
    df_temp = df.copy()

    # GARANTIA: Converte a coluna para datetime
    df_temp["periodo_data_de_inicio"] = pd.to_datetime(df_temp["periodo_data_de_inicio"])

    df_mensal = (
        df_temp.set_index("periodo_data_de_inicio")
        .resample("ME")[["valor_diarias", "valor_passagens", "valor_outros_gastos"]]
        .sum()
    )

    fig, ax = plt.subplots(figsize=(14, 7))

    df_mensal.plot.area(
        ax=ax,
        alpha=0.8,
        linewidth=0
    )

    # Lista com os meses em Português
    meses_pt = ['Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho',
                'Julho', 'Agosto', 'Setembro', 'Outubro', 'Novembro', 'Dezembro']

    # Aplicar o formatador fixando os nomes
    ax.set_xticks(df_mensal.index)
    ax.set_xticklabels(meses_pt)

    # Títulos e legendas
    ax.set_title("Composição Mensal dos Gastos com Viagens (Governo Federal - 2025)")
    ax.set_xlabel("Mês")
    ax.set_ylabel("Valor (R$)")

    # Configuração das legendas
    ax.legend(
        ["Diárias", "Passagens", "Outros gastos"],
        loc="lower left",
        frameon=True
    )

    formatar_eixo_monetario_y(ax)

    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)

    ax.grid(axis="y", linestyle="--", alpha=0.7)

    adicionar_fonte(ax, y_offset=-0.25)

    salvar_figura("03_area_gastos_por_tipo.png")


def barras_top_orgaos(df):
    """
    Gera gráfico de barras dos 10 órgãos com maior gasto total.
    """
    top_orgaos = (
        df.groupby("nome_do_orgao_superior")["custo_total_viagem"]
        .sum()
        .nlargest(10)
    )

    # Preparação dos Rótulos (Quebra de linha para cargos longos)
    labels_quebrados = [textwrap.fill(label, width=15) for label in top_orgaos.index]
    fig, ax = plt.subplots(figsize=(14, 7))

    # Cores viridis
    colors = plt.rcParams['axes.prop_cycle'].by_key()['color']

    # Plotagem
    ax.bar(
        labels_quebrados,
        top_orgaos.values,
        color= colors,
        edgecolor="white",
        alpha=0.9
    )

    ax.set_xticks(range(len(labels_quebrados)))
    ax.set_xticklabels(labels_quebrados, rotation=0, ha="center", fontsize=9)

    # Títulos e Eixos
    ax.set_title("Top 10 Órgãos com Maior Gasto em Viagens (Governo Federal - 2025)")
    ax.set_xlabel("Órgão")
    ax.set_ylabel("Gasto Total (R$)")

    ax.tick_params(axis="x", bottom=False)
    formatar_eixo_monetario_y(ax)

    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)

    ax.grid(axis="x", linestyle="--", alpha=0.7)

    # Fonte e Layout
    adicionar_fonte(ax, y_offset=-0.30)

    salvar_figura("04_barras_top_orgaos.png")


def boxplot_top10_orgaos(df):
    """
    Gera um boxplot dos 10 órgãos com maior gasto total,
    limitando o eixo X para visualizar a massa de dados.
    """
    # Identificar os 10 órgãos que mais gastaram no total
    top_10_orgaos = (
        df.groupby("nome_do_orgao_superior")["custo_total_viagem"]
        .sum()
        .nlargest(10)
        .index
    )

    # Filtrar o DataFrame original para conter apenas 10
    df_top = df[df["nome_do_orgao_superior"].isin(top_10_orgaos)].copy()

    fig, ax = plt.subplots(figsize=(16, 8))

    sns.boxplot(
        data=df_top,
        x="custo_total_viagem",
        y="nome_do_orgao_superior",
        hue="nome_do_orgao_superior",
        palette="viridis",
        orient="h",
        ax=ax,
        legend=False
    )

    # Ajustes nos eixos
    ax.set_xlim(0, 1000000)
    ax.set_title("Distribuição Top 10 do Custo das Viagens por Órgão (Governo Federal - 2025)")
    ax.set_xlabel("Custo Total (R$)")
    ax.set_ylabel("")

    formatar_eixo_monetario_x(ax)

    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)

    ax.grid(axis="x", linestyle="--", alpha=0.7)

    adicionar_fonte(ax)

    salvar_figura("05_boxplot_custo_por_orgao.png")


def gasto_medio_por_cargo(df):
    """
    Gera gráfico de barras do gasto médio por cargo.
    """
    # Agrupamento e Cálculo da Média
    gasto_cargo = (
        df.groupby("cargo")["custo_total_viagem"]
        .mean()
        .nlargest(10)
    )

    # Preparação dos Rótulos (Quebra de linha para cargos longos)
    labels_quebrados = [textwrap.fill(label, width=14) for label in gasto_cargo.index]
    fig, ax = plt.subplots(figsize=(14, 7))

    # Cores: Usando o ciclo global (Viridis)
    colors = plt.rcParams['axes.prop_cycle'].by_key()['color']

    # Plotagem
    ax.bar(
        labels_quebrados,
        gasto_cargo.values,
        color=colors,
        edgecolor="white",
        alpha=0.8,
    )

    ax.set_xticks(range(len(labels_quebrados)))
    ax.set_xticklabels(labels_quebrados, rotation=0, ha="center", fontsize=9)

    # Títulos e Eixos
    ax.set_title("Top 10 Cargos com Maior Gasto Médio por Viagem (Governo Federal - 2025)")
    ax.set_xlabel("Cargo")
    ax.set_ylabel("Gasto Médio (R$)")

    # Ajuste dos Rótulos
    ax.tick_params(axis="x", bottom=False)

    # Formatação Monetária
    formatar_eixo_monetario_y(ax)

    # Estética
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)

    ax.grid(axis="x", linestyle="--", alpha=0.7)

    # Fonte e Layout
    adicionar_fonte(ax, y_offset=-0.30)

    salvar_figura("06_barras_gasto_medio_total.png")


def violin_custo_por_funcao(df):
    """
    Gera violin plot da distribuição do custo por função (Top 10).
    """
    # 1. Limpeza Prévia: Converter para string e tratar códigos estranhos
    df_clean = df.copy()
    df_clean["funcao"] = df_clean["funcao"].astype(str).replace({
        "-1": "Não Informado",
        "-11": "Outros/Ignorado",
        "nan": "Não Informado"
    })

    # Identificar os nomes das Top 10 funções
    top10_nomes = (
        df_clean.groupby("funcao")["custo_total_viagem"]
        .sum()
        .nlargest(10)
        .index
    )

    # 2. Filtrar o DataFrame
    df_plot = df_clean[
        (df_clean["funcao"].isin(top10_nomes)) &
        (df_clean["custo_total_viagem"] <= 150000)
    ].copy()

    # 3. CORREÇÃO: Criar os rótulos quebrados diretamente no DataFrame
    # Usamos o 'top10_nomes' diretamente no loop, sem o '.index'
    mapeamento_labels = {nome: textwrap.fill(nome, width=15) for nome in top10_nomes}
    df_plot["funcao_rotulo"] = df_plot["funcao"].map(mapeamento_labels)

    fig, ax = plt.subplots(figsize=(14, 8))

    # 4. Cores: Usando o ciclo global (Viridis)
    colors = list(plt.cm.viridis(np.linspace(0, 1, 10)))

    # 5. Plotagem usando a nova coluna de rótulos
    sns.violinplot(
        data=df_plot,
        y="custo_total_viagem",
        x="funcao_rotulo",
        hue="funcao_rotulo",
        palette=colors,
        ax=ax,
        cut=0,
        inner="quartile",
        legend=False
    )

    # Garante que o gráfico não mostre valores abaixo de zero
    ax.set_ylim(bottom=0)

    # Títulos e formatação
    ax.set_title(
        "Top 10 - Distribuição do Custo das Viagens por Função até R$ 150.000,00 (Governo Federal - 2025)"
    )
    ax.set_ylabel("Custo total (R$)")
    ax.set_xlabel("Função do Servidor")

    formatar_eixo_monetario_y(ax)

    # Limpeza estética
    for spine in ["top", "right", "left"]:
        ax.spines[spine].set_visible(False)
    ax.grid(axis="x", linestyle="--", alpha=0.5)

    # Ajuste do offset da fonte para os nomes longos
    adicionar_fonte(ax, y_offset=-0.25)

    # Salvar a figura na pasta saídas
    salvar_figura("07_violin_custo_por_funcao.png")


def boxplot_top_10_viagem_urgente(df):
    """
    Compara o custo das viagens urgentes e não urgentes.
    """
    fig, ax = plt.subplots(figsize=(10, 7))

    sns.boxplot(
        data=df,
        x="custo_total_viagem",
        y="viagem_urgente",
        hue="viagem_urgente",
        palette="viridis",
        orient="h",
        ax=ax,
        showfliers=False,
        legend=False
    )

    # Ajustes nos eixos
    ax.set_xlim(0, 2000000)
    ax.set_title("Custo das Viagens: Urgentes vs Não Urgentes até R$ 2000.000,00 (Governo Federal - 2025)")
    ax.set_xlabel("Custo Total (R$)")
    ax.set_ylabel("Viagem Urgente")

    # Ajuste dos rótulos do eixo Y
    ax.set_yticks([0, 1])
    ax.set_yticklabels(["Não", "Sim"])

    formatar_eixo_monetario_x(ax)

    # Limpeza estética
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    ax.grid(axis="x", linestyle="--", alpha=0.5)

    # Ajuste do offset da fonte para nomes longos
    adicionar_fonte(ax, y_offset=-0.25)

    # Salvar a figura na pasta saídas
    salvar_figura("08_boxplot_top_10_viagem_urgente.png")


def scatter_custo_duracao(df):
    """
    Analisa a relação entre custo total e duração da viagem.
    """
    fig, ax = plt.subplots(figsize=(14, 7))

    sns.scatterplot(
        data=df,
        x="duracao_viagem_dias",
        y="custo_total_viagem",
        alpha=0.5,
        edgecolor="white",
        ax=ax
    )

    ax.set_title("Relação entre Custo Total e Duração da Viagem (Governo Federal - 2025)")
    ax.set_xlabel("Duração da Viagem (dias)")
    ax.set_ylabel("Custo Total (R$)")

    formatar_eixo_monetario_y(ax)

    # Limpeza estética
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    ax.grid(axis="x", linestyle="--", alpha=0.5)

    # Ajuste do offset da fonte para nomes longos
    adicionar_fonte(ax, y_offset=-0.25)

    # Salvar a figura na pasta saídas
    salvar_figura("09_scatter_custo_duracao.png")


def heatmap_correlacao(df):
    """
    Gera heatmap de correlação entre variáveis financeiras e temporais.
    """
    variaveis = df[
        ["custo_total_viagem", "valor_diarias", "valor_passagens", "valor_outros_gastos", "duracao_viagem_dias"]
    ]

    corr = variaveis.corr()

    fig, ax = plt.subplots(figsize=(10, 8))

    sns.heatmap(
        corr,
        annot=True,
        fmt=".2f",
        linewidths=0.5,
        ax=ax,
        cmap="viridis",
        vmin=-1, vmax=1,
        center=0
    )

    ax.set_title("Correlação entre Variáveis de Custo e Duração")

    # Ajuste manual para os rótulos não ficarem cortados
    plt.xticks(rotation=45, ha='right')
    plt.yticks(rotation=0)

    # Ajuste do offset da fonte para nomes longos
    adicionar_fonte(ax, y_offset=-0.40)

    # Salvar a figura na pasta saídas
    salvar_figura("10_heatmap_correlacao.png")














