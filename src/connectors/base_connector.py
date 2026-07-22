from abc import ABC, abstractmethod
import pandas as pd

class BaseConnector(ABC):
    """Classe base para todos os conectores de dados"""
    
    @abstractmethod
    def connect(self):
        """Estabelece conexão com a fonte de dados"""
        pass
    
    @abstractmethod
    def extract(self, query=None):
        """Extrai dados da fonte"""
        pass
    
    @abstractmethod
    def close(self):
        """Fecha a conexão"""
        pass