import pandas as pd
from pathlib import Path
from .base_connector import BaseConnector

class CSVConnector(BaseConnector):
    def __init__(self, file_path, encoding='utf-8', delimiter=','):
        self.file_path = Path(file_path)
        self.encoding = encoding
        self.delimiter = delimiter
        self.data = None
        
    def connect(self):
        if not self.file_path.exists():
            raise FileNotFoundError(f"Arquivo {self.file_path} não encontrado")
        return self
    
    def extract(self, query=None):
        try:
            self.data = pd.read_csv(
                self.file_path,
                encoding=self.encoding,
                delimiter=self.delimiter
            )
            return self.data
        except Exception as e:
            raise Exception(f"Erro ao ler CSV: {str(e)}")
    
    def close(self):
        self.data = None