import os
from dotenv import load_dotenv
from pathlib import Path

# Carregar variáveis de ambiente
load_dotenv()

# Diretórios base
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / 'data'
RAW_DIR = DATA_DIR / 'raw'
PROCESSED_DIR = DATA_DIR / 'processed'
REPORTS_DIR = DATA_DIR / 'reports'
LOGS_DIR = BASE_DIR / 'logs'

# Criar diretórios se não existirem
for dir_path in [RAW_DIR, PROCESSED_DIR, REPORTS_DIR, LOGS_DIR]:
    dir_path.mkdir(parents=True, exist_ok=True)

# Configurações das fontes de dados
DATA_SOURCES = {
    'excel': {
        'path': RAW_DIR / 'dados_operacionais.xlsx',
        'sheet': 'Vendas'
    },
    'csv': {
        'path': RAW_DIR / 'dados_clientes.csv',
        'encoding': 'utf-8'
    },
    'sql': {
        'type': os.getenv('DB_TYPE', 'postgresql'),
        'host': os.getenv('DB_HOST', 'localhost'),
        'port': os.getenv('DB_PORT', '5432'),
        'database': os.getenv('DB_NAME', 'empresa'),
        'user': os.getenv('DB_USER', 'user'),
        'password': os.getenv('DB_PASSWORD', 'password')
    },
    'api': {
        'url': os.getenv('API_URL', 'https://api.exemplo.com/dados'),
        'token': os.getenv('API_TOKEN', 'seu_token_aqui')
    }
}

# Configurações de relatórios
REPORT_CONFIG = {
    'daily': {
        'periodo': 'Diário',
        'arquivo': 'relatorio_diario_{date}.xlsx',
        'schedule_time': '08:00'
    },
    'weekly': {
        'periodo': 'Semanal',
        'arquivo': 'relatorio_semanal_{week}.xlsx',
        'schedule_time': '09:00',
        'schedule_day': 'monday'
    },
    'ondemand': {
        'periodo': 'Sob Demanda',
        'arquivo': 'relatorio_ondemand_{timestamp}.xlsx'
    }
}

# Métricas calculadas
METRICS = {
    'total_vendas': 'sum',
    'media_vendas': 'mean',
    'max_venda': 'max',
    'min_venda': 'min',
    'total_clientes': 'count_distinct',
    'ticket_medio': 'mean',
    'crescimento': 'pct_change'
}