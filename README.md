# 📊 Analisador de Mercado

Sistema em Python para análise financeira de empresas em tempo real, com dashboard interativo, geração de relatórios automatizados e um pipeline de ETL para dados operacionais internos.

O projeto reúne duas frentes:

1. **Dashboard de Mercado** (`dashboard_empresas.py`) — visualização em tempo real de ações (Brasil e EUA), com dados vindos do Yahoo Finance.
2. **Pipeline de Relatórios** (`src/`) — conectores, limpeza de dados e geração de relatórios Excel a partir de fontes internas (CSV, Excel, SQL), com agendamento automático.

---

## ✨ Funcionalidades

- 🔍 **Busca de empresas em tempo real** por ticker (ex: `AAPL`, `PETR4`)
- 📈 **Dashboard interativo** (Dash + Plotly) com preço atual, variação, volume e valor de mercado
- 📉 **Análise técnica**: médias móveis (SMA 20, 50 e 200)
- 🌍 **Visão de mercado global** com as principais ações do mundo
- 🗂️ **Histórico de pesquisas** salvo automaticamente
- 🔌 **Conectores de dados**: CSV, Excel e SQL (via SQLAlchemy)
- 📊 **Cálculo de métricas**: total de vendas, ticket médio, crescimento, etc.
- 📄 **Geração de relatórios em Excel** formatados
- ⏰ **Agendamento automático** de relatórios diários e semanais, com log de execução

---

## 🗂️ Estrutura do projeto

```
analisador_de_mercado/
├── main.py                    # Ponto de entrada via linha de comando
├── dashboard_empresas.py      # Dashboard web (Dash) - porta 8050
├── analisador_empresas.py     # Busca de dados de empresas via Yahoo Finance
├── solucao_definitiva.py      # Lista de tickers (BR/EUA) e lógica de análise
├── database_empresas.py       # Base de dados histórica/institucional das empresas
├── carregar_empresas.py       # Monta a lista completa de empresas suportadas
├── requirements.txt
├── .env                       # Variáveis de ambiente (não versionar!)
│
├── config/
│   └── settings.py            # Configurações centrais (paths, banco, relatórios)
│
├── src/
│   ├── connectors/            # Conectores de dados (CSV, Excel, SQL)
│   ├── processors/            # Limpeza de dados, métricas e geração de relatórios
│   └── scheduler/             # Agendador de relatórios automáticos
│
├── data/
│   ├── raw/                   # Dados de entrada (ex: dados_operacionais.xlsx)
│   ├── processed/             # Dados tratados
│   └── reports/                # Relatórios gerados (.xlsx)
│
└── logs/
    └── scheduler.log          # Log de execução do agendador
```

---

## 🛠️ Tecnologias utilizadas

- **Python 3**
- [Dash](https://dash.plotly.com/) + [Plotly](https://plotly.com/python/) — dashboard e gráficos
- [yfinance](https://pypi.org/project/yfinance/) — dados de mercado em tempo real
- [pandas](https://pandas.pydata.org/) — manipulação de dados
- [openpyxl](https://openpyxl.readthedocs.io/) — geração de relatórios em Excel
- [schedule](https://pypi.org/project/schedule/) — agendamento de tarefas
- [python-dotenv](https://pypi.org/project/python-dotenv/) — variáveis de ambiente

---

## 🚀 Como executar

### 1. Clonar o repositório

```bash
git clone <url-do-seu-repositorio>
cd analisador_de_mercado
```

### 2. Criar e ativar um ambiente virtual

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto (não inclua ele no Git) com o seguinte modelo:

```env
# Banco de dados
DB_TYPE=postgresql
DB_HOST=localhost
DB_PORT=5432
DB_NAME=empresa
DB_USER=user
DB_PASSWORD=password

# API externa
API_URL=https://api.exemplo.com/dados
API_TOKEN=seu_token_aqui

# E-mail (envio de relatórios)
SMTP_HOST=
SMTP_PORT=
SMTP_USER=
SMTP_PASSWORD=
```

### 5. Rodar o projeto

**Dashboard interativo:**
```bash
python main.py --mode dashboard
```
Depois acesse: [http://localhost:8050](http://localhost:8050)

**Analisar uma empresa específica pelo terminal:**
```bash
python main.py --mode analise --ticker AAPL
```

**Ver histórico de pesquisas:**
```bash
python main.py --mode historico
```

---

## ⚠️ Atenção — segurança

O arquivo `.env` contém credenciais (banco de dados, API, e-mail) e **não deve ser enviado ao GitHub**. Recomenda-se criar um arquivo `.gitignore` com pelo menos:

```
venv/
__pycache__/
.env
logs/
data/reports/
```

---

## 📌 Status do projeto

Projeto em desenvolvimento pessoal, com foco em estudo de análise de dados financeiros, dashboards interativos e automação de relatórios.

---

## 👤 Autor

Desenvolvido por [seu nome aqui].
