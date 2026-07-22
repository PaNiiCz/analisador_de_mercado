# src/processors/metrics_calculator.py
import pandas as pd
import numpy as np

class MetricsCalculator:
    def __init__(self, df):
        self.df = df
    
    def get_summary(self):
        return {
            'total_vendas': self.df['Vendas'].sum(),
            'media_vendas': self.df['Vendas'].mean(),
            'total_clientes': self.df['Clientes'].sum(),
            'ticket_medio': self.df['Vendas'].mean(),
            'total_registros': len(self.df),
            'max_venda': self.df['Vendas'].max(),
            'min_venda': self.df['Vendas'].min()
        }
    
    def get_by_category(self, coluna='Categoria'):
        return self.df.groupby(coluna)['Vendas'].sum().reset_index()
    
    def get_by_region(self):
        return self.df.groupby('Regiao')['Vendas'].sum().reset_index()