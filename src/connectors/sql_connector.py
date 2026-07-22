import pandas as pd
from sqlalchemy import create_engine
from .base_connector import BaseConnector

class SQLConnector(BaseConnector):
    def __init__(self, db_type, host, port, database, user, password):
        self.connection_string = f"{db_type}://{user}:{password}@{host}:{port}/{database}"
        self.engine = None
        self.connection = None
        
    def connect(self):
        try:
            self.engine = create_engine(self.connection_string)
            self.connection = self.engine.connect()
            return self
        except Exception as e:
            raise Exception(f"Erro ao conectar ao SQL: {str(e)}")
    
    def extract(self, query=None):
        if query is None:
            raise ValueError("Query SQL é obrigatória")
        try:
            return pd.read_sql(query, self.connection)
        except Exception as e:
            raise Exception(f"Erro ao executar query: {str(e)}")
    
    def close(self):
        if self.connection:
            self.connection.close()
        if self.engine:
            self.engine.dispose()
            