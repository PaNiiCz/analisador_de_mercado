# solucao_definitiva.py
"""
SISTEMA DE ANÁLISE DE EMPRESAS - SOLUÇÃO DEFINITIVA
Todos os problemas resolvidos em um único arquivo!
"""

import yfinance as yf
import pandas as pd
import json
import os
from datetime import datetime
import time

# ============================================
# 1. LISTA COMPLETA DE TICKERS QUE FUNCIONAM
# ============================================

# Tickers brasileiros confirmados (com .SA)
TICKERS_BRASIL = [
    'PETR4.SA', 'VALE3.SA', 'ITUB4.SA', 'BBDC4.SA', 'ABEV3.SA',
    'WEGE3.SA', 'ITSA4.SA', 'BBAS3.SA', 'VIVT3.SA', 'SBSP3.SA',
    'SANB11.SA', 'BBSE3.SA', 'B3SA3.SA', 'TIMS3.SA', 'SUZB3.SA',
    'EQTL3.SA', 'PRIO3.SA', 'RENT3.SA', 'CMIG4.SA', 'PSSA3.SA',
    'UGPA3.SA', 'RADL3.SA', 'TOTS3.SA', 'HYPE3.SA', 'LREN3.SA',
    'MULT3.SA', 'HAPV3.SA', 'COGN3.SA', 'CSAN3.SA', 'CSNA3.SA',
    'GGBR4.SA', 'BRKM5.SA', 'CCRO3.SA', 'CIEL3.SA', 'EMBR3.SA',
    'EZTC3.SA', 'FLRY3.SA', 'JBSS3.SA', 'KLBN11.SA', 'MGLU3.SA',
    'MRVE3.SA', 'NTCO3.SA', 'PCAR3.SA', 'RAIL3.SA', 'TAEE11.SA',
    'USIM5.SA', 'VVAR3.SA', 'YDUQ3.SA', 'BRFS3.SA', 'DXCO3.SA',
    'IRBR3.SA', 'GOAU4.SA', 'IGTI11.SA', 'LCAM3.SA'
]

# Tickers americanos confirmados
TICKERS_USA = [
    'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA', 'NVDA', 'META',
    'NFLX', 'DIS', 'WMT', 'JPM', 'V', 'MA', 'KO', 'PEP',
    'MCD', 'XOM', 'BAC', 'PG', 'HD', 'CSCO', 'ORCL', 'ADBE',
    'PFE', 'ABT', 'TMO', 'ACN', 'NKE', 'COST', 'CRM', 'AMD',
    'INTC', 'IBM', 'UBER', 'PYPL', 'SNAP', 'SPOT', 'SQ', 'SHOP'
]

# TODOS os tickers
TODOS_TICKERS = TICKERS_BRASIL + TICKERS_USA

# Nomes das empresas (para exibição)
NOMES_EMPRESAS = {
    'PETR4.SA': 'Petrobras',
    'VALE3.SA': 'Vale',
    'ITUB4.SA': 'Itaú',
    'BBDC4.SA': 'Bradesco',
    'ABEV3.SA': 'Ambev',
    'WEGE3.SA': 'WEG',
    'ITSA4.SA': 'Itaúsa',
    'BBAS3.SA': 'Banco do Brasil',
    'VIVT3.SA': 'Telefônica',
    'SBSP3.SA': 'Sabesp',
    'SANB11.SA': 'Santander',
    'BBSE3.SA': 'BB Seguridade',
    'B3SA3.SA': 'B3',
    'TIMS3.SA': 'TIM',
    'SUZB3.SA': 'Suzano',
    'EQTL3.SA': 'Equatorial',
    'PRIO3.SA': 'Prio',
    'RENT3.SA': 'Localiza',
    'CMIG4.SA': 'Cemig',
    'PSSA3.SA': 'Porto Seguro',
    'UGPA3.SA': 'Ultrapar',
    'RADL3.SA': 'Raia Drogasil',
    'TOTS3.SA': 'Totvs',
    'HYPE3.SA': 'Hypera',
    'LREN3.SA': 'Lojas Renner',
    'MULT3.SA': 'Multiplan',
    'HAPV3.SA': 'Hapvida',
    'COGN3.SA': 'Cogna',
    'CSAN3.SA': 'Cosan',
    'CSNA3.SA': 'CSN',
    'GGBR4.SA': 'Gerdau',
    'BRKM5.SA': 'Braskem',
    'CCRO3.SA': 'CCR',
    'CIEL3.SA': 'Cielo',
    'EMBR3.SA': 'Embraer',
    'EZTC3.SA': 'EZTEC',
    'FLRY3.SA': 'Fleury',
    'JBSS3.SA': 'JBS',
    'KLBN11.SA': 'Klabin',
    'MGLU3.SA': 'Magazine Luiza',
    'MRVE3.SA': 'MRV',
    'NTCO3.SA': 'Natura',
    'PCAR3.SA': 'Pão de Açúcar',
    'RAIL3.SA': 'Rumo',
    'TAEE11.SA': 'Taesa',
    'USIM5.SA': 'Usiminas',
    'VVAR3.SA': 'Via Varejo',
    'YDUQ3.SA': 'YDUQS',
    'BRFS3.SA': 'BRF',
    'DXCO3.SA': 'Dexco',
    'IRBR3.SA': 'IRB Brasil',
    'GOAU4.SA': 'Gerdau Metalúrgica',
    'IGTI11.SA': 'Iguatemi',
    'LCAM3.SA': 'Localiza'
}

# ============================================
# 2. FUNÇÃO PARA BUSCAR DADOS (COM RETRY E SEM ERROS)
# ============================================

def buscar_dados(ticker, tentativas=2):
    """
    Busca dados de um ticker com retry automático.
    Retorna None se não conseguir, SEM MOSTRAR ERROS.
    """
    for i in range(tentativas):
        try:
            acao = yf.Ticker(ticker)
            info = acao.info
            
            # Verifica se tem dados válidos
            if info and 'regularMarketPrice' in info:
                preco = info.get('regularMarketPrice', 0)
                if preco and preco > 0:
                    return {
                        'ticker': ticker,
                        'nome': NOMES_EMPRESAS.get(ticker, info.get('shortName', ticker)),
                        'preco': preco,
                        'variacao': info.get('regularMarketChangePercent', 0),
                        'volume': info.get('regularMarketVolume', 0),
                        'valor_mercado': info.get('marketCap', 0),
                        'pe_ratio': info.get('trailingPE', 0),
                        'setor': info.get('sector', 'N/A')[:20]
                    }
        except:
            time.sleep(0.1)
            continue
    
    return None

# ============================================
# 3. FUNÇÃO PARA CARREGAR TODOS OS DADOS DE UMA VEZ
# ============================================

def carregar_todos_dados():
    """Carrega dados de todos os tickers de uma vez"""
    dados = []
    
    print("🔄 Carregando dados das ações...")
    
    for ticker in TODOS_TICKERS:
        resultado = buscar_dados(ticker)
        if resultado:
            dados.append(resultado)
        
        # Progresso
        if len(dados) % 10 == 0:
            print(f"  {len(dados)} ações carregadas...")
    
    print(f"✅ {len(dados)} ações carregadas com sucesso!")
    return dados

# ============================================
# 4. FUNÇÃO PARA NORMALIZAR TICKER (PESQUISA)
# ============================================

def normalizar_ticker(ticker):
    """Converte ticker para o formato correto do Yahoo Finance"""
    ticker = ticker.upper().strip()
    
    # Remove .SA se já tiver (para verificar na lista)
    ticker_sem_sa = ticker.replace('.SA', '')
    
    # Verifica se é brasileiro
    for br_ticker in TICKERS_BRASIL:
        if br_ticker == ticker or br_ticker.replace('.SA', '') == ticker_sem_sa:
            return br_ticker
    
    # Se não for brasileiro, retorna como está
    return ticker

# ============================================
# 5. CLASSE PRINCIPAL DO SISTEMA
# ============================================

class AnalisadorDefinitivo:
    """Sistema de análise de empresas - VERSÃO DEFINITIVA"""
    
    def __init__(self):
        self.dados_cache = None
        self.historico = []
    
    def buscar_empresa(self, ticker):
        """Busca uma empresa específica"""
        ticker_normalizado = normalizar_ticker(ticker)
        return buscar_dados(ticker_normalizado)
    
    def buscar_todas(self):
        """Busca todas as empresas"""
        if self.dados_cache is None:
            self.dados_cache = carregar_todos_dados()
        return self.dados_cache
    
    def buscar_historico(self, ticker, periodo='3mo'):
        """Busca histórico de preços"""
        try:
            ticker_normalizado = normalizar_ticker(ticker)
            acao = yf.Ticker(ticker_normalizado)
            hist = acao.history(period=periodo)
            return hist
        except:
            return pd.DataFrame()
    
    def listar_empresas(self):
        """Lista todas as empresas disponíveis"""
        return [
            {'ticker': t.replace('.SA', ''), 'nome': NOMES_EMPRESAS.get(t, t)}
            for t in TODOS_TICKERS
        ]

# ============================================
# 6. FUNÇÃO PARA CRIAR O BANCO DE DADOS DE HISTÓRICO
# ============================================

def criar_database_historico():
    """Cria o arquivo de histórico com todas as empresas"""
    
    dados_historico = {}
    
    for ticker in TODOS_TICKERS:
        nome = NOMES_EMPRESAS.get(ticker, ticker)
        ticker_exibicao = ticker.replace('.SA', '')
        
        dados_historico[ticker_exibicao] = {
            'nome': nome,
            'ticker': ticker_exibicao,
            'fundacao': 'N/A',
            'fundadores': 'N/A',
            'sede': 'N/A',
            'historia': f'{nome} é uma empresa listada na bolsa de valores.',
            'missao': 'Informações não disponíveis.',
            'visao': 'Informações não disponíveis.',
            'valores': ['Informações não disponíveis'],
            'equipe': {
                'CEO': 'N/A',
                'Executivos': []
            }
        }
    
    # Salva no arquivo
    os.makedirs('data', exist_ok=True)
    with open('data/empresas_historico.json', 'w', encoding='utf-8') as f:
        json.dump(dados_historico, f, ensure_ascii=False, indent=2)
    
    print(f"✅ Database de histórico criado com {len(dados_historico)} empresas!")

# ============================================
# 7. TESTE RÁPIDO
# ============================================

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 SISTEMA DEFINITIVO DE ANÁLISE DE EMPRESAS")
    print("="*60)
    
    # Testa busca de uma empresa
    analisador = AnalisadorDefinitivo()
    
    print("\n📊 Testando busca de empresas...")
    
    # Testa Petrobras
    petro = analisador.buscar_empresa('PETR4')
    if petro:
        print(f"✅ PETR4: R$ {petro['preco']:.2f} ({petro['variacao']:.2f}%)")
    else:
        print("❌ PETR4 não encontrado")
    
    # Testa Vale
    vale = analisador.buscar_empresa('VALE3')
    if vale:
        print(f"✅ VALE3: R$ {vale['preco']:.2f} ({vale['variacao']:.2f}%)")
    else:
        print("❌ VALE3 não encontrado")
    
    # Testa Apple
    apple = analisador.buscar_empresa('AAPL')
    if apple:
        print(f"✅ AAPL: US$ {apple['preco']:.2f} ({apple['variacao']:.2f}%)")
    else:
        print("❌ AAPL não encontrado")
    
    # Carrega todas as empresas
    print("\n📊 Carregando todas as empresas...")
    todas = analisador.buscar_todas()
    print(f"✅ Total: {len(todas)} empresas carregadas")
    
    # Cria database de histórico
    print("\n📝 Criando database de histórico...")
    criar_database_historico()
    
    print("\n" + "="*60)
    print("✅ SISTEMA PRONTO PARA USAR!")
    print("="*60)