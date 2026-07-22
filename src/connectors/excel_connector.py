# src/connectors/excel_connector.py
import pandas as pd
import os

class ExcelConnector:
    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None
    
    def connect(self):
        if os.path.exists(self.file_path):
            self.df = pd.read_excel(self.file_path)
            print(f"✅ Dados carregados de {self.file_path}")
        else:
            print(f"⚠️ Arquivo {self.file_path} não encontrado")
            self.df = None
        return self
    
    def extract(self):
        return self.df
    
    def close(self):
        self.df = None