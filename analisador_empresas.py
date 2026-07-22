# analisador_empresas.py
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import json
import os

class AnalisadorEmpresas:
    def __init__(self):
        self.cache = {}
        self.historico = self.carregar_historico()
    
    def carregar_historico(self):
        """Carrega histórico de pesquisas"""
        if os.path.exists('data/historico.json'):
            try:
                with open('data/historico.json', 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def salvar_historico(self):
        """Salva histórico de pesquisas"""
        os.makedirs('data', exist_ok=True)
        with open('data/historico.json', 'w', encoding='utf-8') as f:
            json.dump(self.historico, f, ensure_ascii=False, indent=2)
    
    def buscar_empresa(self, ticker):
        """
        Busca dados de uma empresa em tempo real
        
        Args:
            ticker (str): Código da empresa (ex: 'AAPL' para Apple)
        
        Returns:
            dict: Dados da empresa
        """
        try:
            # Busca dados
            acao = yf.Ticker(ticker)
            info = acao.info
            
            # Dados básicos
            dados = {
                'ticker': ticker.upper(),
                'nome': info.get('longName', info.get('shortName', ticker)),
                'setor': info.get('sector', 'N/A'),
                'industria': info.get('industry', 'N/A'),
                'valor_mercado': info.get('marketCap', 0),
                'preco_atual': info.get('regularMarketPrice', 0),
                'variacao_dia': info.get('regularMarketChangePercent', 0),
                'volume': info.get('regularMarketVolume', 0),
                'dividendo': info.get('dividendYield', 0),
                'pe_ratio': info.get('trailingPE', 0),
                'max_52_sem': info.get('fiftyTwoWeekHigh', 0),
                'min_52_sem': info.get('fiftyTwoWeekLow', 0),
                'data_atualizacao': datetime.now().strftime('%d/%m/%Y %H:%M')
            }
            
            # Salva no histórico
            self.historico.append({
                'ticker': ticker.upper(),
                'nome': dados['nome'],
                'data': datetime.now().strftime('%d/%m/%Y %H:%M'),
                'preco': dados['preco_atual']
            })
            self.salvar_historico()
            
            return dados
            
        except Exception as e:
            print(f"Erro ao buscar {ticker}: {e}")
            return None
    
    def buscar_historico_precos(self, ticker, periodo='3mo'):
        """
        Busca histórico de preços para gráficos
        
        Args:
            ticker (str): Código da empresa
            periodo (str): 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, max
        
        Returns:
            DataFrame: Histórico de preços
        """
        try:
            acao = yf.Ticker(ticker)
            hist = acao.history(period=periodo)
            return hist
        except Exception as e:
            print(f"Erro ao buscar histórico de {ticker}: {e}")
            return pd.DataFrame()
    
    def listar_empresas_populares(self):
        """Retorna lista de empresas populares"""
        return [
            {'ticker': 'AAPL', 'nome': 'Apple Inc.'},
            {'ticker': 'MSFT', 'nome': 'Microsoft Corporation'},
            {'ticker': 'GOOGL', 'nome': 'Alphabet Inc. (Google)'},
            {'ticker': 'AMZN', 'nome': 'Amazon.com Inc.'},
            {'ticker': 'META', 'nome': 'Meta Platforms Inc.'},
            {'ticker': 'TSLA', 'nome': 'Tesla Inc.'},
            {'ticker': 'NVDA', 'nome': 'NVIDIA Corporation'},
            {'ticker': 'NFLX', 'nome': 'Netflix Inc.'},
            {'ticker': 'DIS', 'nome': 'The Walt Disney Company'},
            {'ticker': 'VALE3', 'nome': 'Vale S.A.'},
            {'ticker': 'PETR4', 'nome': 'Petrobras'},
            {'ticker': 'ITUB4', 'nome': 'Itau Unibanco'},
            {'ticker': 'BBDC4', 'nome': 'Banco Bradesco'},
            {'ticker': 'ABEV3', 'nome': 'Ambev'},
            {'ticker': 'B3SA3', 'nome': 'B3 S.A.'}
        ]
    
    def buscar_por_setor(self, setor):
        """Busca empresas por setor"""
        setores = {
            'Tecnologia': ['AAPL', 'MSFT', 'GOOGL', 'META', 'NVDA', 'NFLX'],
            'Financas': ['ITUB4', 'BBDC4', 'B3SA3'],
            'Varejo': ['AMZN'],
            'Energia': ['PETR4'],
            'Industria': ['VALE3']
        }
        
        tickers = setores.get(setor, [])
        resultados = []
        for ticker in tickers:
            dados = self.buscar_empresa(ticker)
            if dados:
                resultados.append(dados)
        return resultados
    
# analisador_empresas.py - ADICIONE ESTA FUNÇÃO

import financedatabase as fd

def carregar_todas_empresas(self):
    """Carrega TODAS as empresas do FinanceDatabase"""
    try:
        # Carrega todas as ações do mundo
        equities = fd.Equities()
        todas_empresas = equities.select()
        
        # Converte para lista de dicionários
        lista_empresas = []
        for ticker, info in todas_empresas.items():
            lista_empresas.append({
                'ticker': ticker,
                'nome': info.get('name', ticker),
                'setor': info.get('sector', 'N/A'),
                'pais': info.get('country', 'N/A')
            })
        
        # Salva em cache
        import json
        with open('data/todas_empresas.json', 'w', encoding='utf-8') as f:
            json.dump(lista_empresas, f, ensure_ascii=False, indent=2)
        
        return lista_empresas
    except Exception as e:
        print(f"Erro ao carregar FinanceDatabase: {e}")
        return self.listar_empresas_populares()  # Fallback

# analisador_empresas.py - ADICIONE ESTA FUNÇÃO

def carregar_todas_empresas_do_banco(self):
    """Carrega todas as empresas do FinanceDatabase"""
    from carregar_empresas import carregar_todas_empresas
    return carregar_todas_empresas()

def buscar_empresa_por_nome(self, nome_parcial):
    """Busca empresas pelo nome parcial"""
    todas = self.carregar_todas_empresas_do_banco()
    resultados = []
    nome_busca = nome_parcial.lower()
    
    for empresa in todas:
        if nome_busca in empresa['nome'].lower() or nome_busca in empresa['ticker'].lower():
            resultados.append(empresa)
    
    return resultados[:50]  # Limita a 50 resultados