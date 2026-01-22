# Análise de Gastos com Viagens - Governo Federal (2025)

Este projeto realiza uma análise exploratória e estatística dos dados de viagens a serviço do Governo Federal Brasileiro durante o ano de 2025. O pipeline abrange desde o carregamento dos dados brutos até a geração de visualizações profissionais para suporte à tomada de decisão.

## 📊 Visão Geral
A análise busca identificar padrões de gastos, órgãos com maior demanda orçamentária e a eficiência de custos por cargo e tipo de viagem (urgente vs. planejada).

## 📁 Estrutura do Projeto
O projeto está organizado de forma modular para facilitar a manutenção e o reaproveitamento de código:

```text
projeto_viagens_governo_federal_2025/
├── dados/
│   ├── brutos/          # CSVs originais do Portal da Transparência
│   └── processados/     # Dados limpos e tipados
├── notebooks/           # Análises exploratórias e experimentais
├── saidas/
│   └── figuras/         # Gráficos exportados em alta definição
├── src/                 # Código-fonte modular
│   ├── analise/         # Estatísticas e cálculos
│   ├── configuracoes/   # Variáveis de ambiente e caminhos
│   ├── tratamento/      # Scripts de limpeza e pipeline
│   └── visualizacao/    # Funções de plotagem (graficos.py)
└── main.py              # Script principal
```

- **dados/**: Armazena os arquivos CSV (brutos e processados).
- **notebooks/**: Scripts experimentais e análise exploratória inicial.
- **saidas/figuras/**: Gráficos exportados em alta resolução (Paleta Viridis).
- **src/**: Código-fonte do projeto.
  - `tratamento/`: Limpeza e engenharia de atributos.
  - `visualizacao/`: Funções customizadas de plotagem utilizando `matplotlib` e `seaborn`.
  - `configuracoes/`: Gestão de caminhos e parâmetros globais.

## 🛠️ Tecnologias e Bibliotecas
- **Python 3.x**
- **Pandas**: Manipulação de dados.
- **Matplotlib & Seaborn**: Visualização de dados avançada.
- **Textwrap**: Formatação dinâmica de rótulos de texto.

## 📈 Visualizações Geradas
As visualizações foram padronizadas com configurações globais (`plt.rcParams`), garantindo consistência estética:
1. **Evolução Mensal**: Linha de gasto total por mês.
2. **Top 10 Órgãos**: Barras dos órgãos com maiores custos totais.
3. **Gasto Médio por Cargo**: Análise de custo-benefício por categoria funcional.
4. **Distribuição de Custos**: Boxplots e Violin plots para análise de densidade e outliers.
5. **Correlação**: Heatmap das variáveis financeiras.

## 🚀 Como Executar
1. Instale as dependências:
   ```bash
   pip install -r requirements.txt

2. Execute o pipeline de visualização
    ```bash
   python main.py

## Fonte dos dados:  
- https://portaldatransparencia.gov.br/download-de-dados/viagens