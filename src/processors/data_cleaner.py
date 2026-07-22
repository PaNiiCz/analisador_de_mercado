import pandas as pd
import numpy as np
from datetime import datetime

class DataCleaner:
    """Classe para limpeza e padronização de dados"""
    
    @staticmethod
    def clean_dates(df, date_columns):
        """Padroniza colunas de data"""
        for col in date_columns:
            if col in df.columns:
                df[col] = pd.to_datetime(df[col], errors='coerce')
        return df
    
    @staticmethod
    def handle_missing(df, strategy='drop', fill_value=None):
        """Trata valores ausentes"""
        if strategy == 'drop':
            df = df.dropna()
        elif strategy == 'fill':
            if fill_value is not None:
                df = df.fillna(fill_value)
            else:
                # Preenche com média para numéricas e moda para categóricas
                for col in df.columns:
                    if pd.api.types.is_numeric_dtype(df[col]):
                        df[col] = df[col].fillna(df[col].mean())
                    else:
                        df[col] = df[col].fillna(df[col].mode()[0] if not df[col].mode().empty else 'Desconhecido')
        return df
    
    @staticmethod
    def remove_duplicates(df, subset=None):
        """Remove duplicatas"""
        return df.drop_duplicates(subset=subset)
    
    @staticmethod
    def standardize_text(df, text_columns):
        """Padroniza texto (maiúsculas, remove espaços)"""
        for col in text_columns:
            if col in df.columns and df[col].dtype == 'object':
                df[col] = df[col].str.strip().str.upper()
        return df
    
    @staticmethod
    def filter_outliers(df, columns, method='iqr', threshold=1.5):
        """Remove outliers usando IQR ou Z-score"""
        for col in columns:
            if col in df.columns and pd.api.types.is_numeric_dtype(df[col]):
                if method == 'iqr':
                    Q1 = df[col].quantile(0.25)
                    Q3 = df[col].quantile(0.75)
                    IQR = Q3 - Q1
                    lower_bound = Q1 - threshold * IQR
                    upper_bound = Q3 + threshold * IQR
                    df = df[(df[col] >= lower_bound) & (df[col] <= upper_bound)]
        return df