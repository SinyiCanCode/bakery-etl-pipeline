import pandas as pd
import logging
from typing import Optional

logger = logging.getLogger(__name__)


class DataExtractor:
    """
    Extrai dados de fontes externas (CSV, API, DB).
    
    O trabalho aqui é simples:
    1. Ler o CSV
    2. Validar se o arquivo existe
    3. Garantir que tem as colunas esperadas
    4. Retornar um DataFrame limpo (sem filtros ainda)
    """
    
    def __init__(self, csv_path: str):
        """
        Inicializa o extrator.
        
        Args:
            csv_path: caminho para o arquivo CSV (ex: data/raw/sales_bakery.csv)
        """
        self.csv_path = csv_path
        self.expected_columns = [
            'id', 'date', 'customer', 'flavor', 'size',
            'price', 'cost', 'quantity', 'payment_method', 'status'
        ]
    
    def extract(self) -> pd.DataFrame:
        """
        Extrai dados do CSV.
        
        Returns:
            DataFrame com os dados brutos (sem transformação)
            
        Raises:
            FileNotFoundError: se o arquivo não existir
            ValueError: se as colunas esperadas não estiverem presentes
        """
        try:
            # Lê o CSV
            logger.info(f"Lendo CSV: {self.csv_path}")
            df = pd.read_csv(self.csv_path)
            
            # Valida se tem as colunas
            self._validate_columns(df)
            
            logger.info(f"✅ Extração bem-sucedida: {len(df)} linhas")
            return df
        
        except FileNotFoundError:
            logger.error(f"❌ Arquivo não encontrado: {self.csv_path}")
            raise
        except Exception as e:
            logger.error(f"❌ Erro ao extrair dados: {e}")
            raise
    
    def _validate_columns(self, df: pd.DataFrame) -> None:
        """
        Valida se o DataFrame tem as colunas esperadas.
        
        Args:
            df: DataFrame para validar
            
        Raises:
            ValueError: se colunas estão faltando
        """
        missing_columns = set(self.expected_columns) - set(df.columns)
        
        if missing_columns:
            raise ValueError(
                f"Colunas faltando: {missing_columns}\n"
                f"Colunas esperadas: {self.expected_columns}\n"
                f"Colunas encontradas: {df.columns.tolist()}"
            )
        
        logger.info(f"✅ Validação de colunas OK")


# ============================================================================
# SEU TURNO: Implemente validações adicionais
# ============================================================================
#
# DESAFIO 1: Adicione método que valida tipos de dados
#   - 'id' deve ser int
#   - 'date' deve ser string (vira timestamp depois)
#   - 'price' e 'cost' devem ser float
#
# DESAFIO 2: Adicione método que conta valores nulos
#   - Log quantos nulos tem por coluna
#   - Se tiver >10% em coluna crítica, lance warning
#
# DESAFIO 3: Adicione método que valida range de datas
#   - Data mínima não pode ser antes de 2025-01-01
#   - Data máxima não pode ser no futuro
#
# Dica: use logger.warning() para warnings, não lance exceção
# ============================================================================


if __name__ == "__main__":
    # Teste básico
    logging.basicConfig(level=logging.INFO)
    
    extractor = DataExtractor("data/raw/sales_bakery.csv")
    df = extractor.extract()
    
    print(f"\n📊 Dataset carregado com sucesso!")
    print(f"Shape: {df.shape}")
    print(f"\nPrimeiras linhas:")
    print(df.head())
