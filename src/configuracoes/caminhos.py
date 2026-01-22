"""
Centraliza os caminhos do projeto.
"""

from pathlib import Path

# Diretório do projeto
BASE_DIR = Path(__file__).resolve().parents[2]

# Diretorios dos arquivos brutos, processados e imagens
DADOS_BRUTOS = BASE_DIR / "dados" / "brutos"
DADOS_PROCESSADOS = BASE_DIR / "dados" / "processados"
PASTA_FIGURAS = BASE_DIR / "saidas" / "figuras"

# Arquivo de dados
ARQUIVO_DADOS_BRUTOS = DADOS_BRUTOS / "2025_viagem.csv"
ARQUIVO_DADOS_PROCESSADOS = DADOS_PROCESSADOS / "2025_viagem_processados.csv"