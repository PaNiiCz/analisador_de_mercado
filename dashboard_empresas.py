# dashboard_empresas.py
import dash
from dash import dcc, html, Input, Output, State, callback, dash_table
import dash_bootstrap_components as dbc
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from datetime import datetime
from solucao_definitiva import AnalisadorDefinitivo
import yfinance as yf

# ============================================
# INICIALIZA
# ============================================
analisador = AnalisadorDefinitivo()

# ============================================
# CARREGAR EMPRESAS
# ============================================
EMPRESAS = analisador.listar_empresas()
print(f"✅ {len(EMPRESAS)} empresas carregadas!")

OPCOES_PESQUISA = [{'label': f"{e['nome']} ({e['ticker']})", 'value': e['ticker']} for e in EMPRESAS]

SUGESTOES = [
    {'ticker': 'AAPL', 'nome': 'Apple'},
    {'ticker': 'MSFT', 'nome': 'Microsoft'},
    {'ticker': 'GOOGL', 'nome': 'Google'},
    {'ticker': 'AMZN', 'nome': 'Amazon'},
    {'ticker': 'TSLA', 'nome': 'Tesla'},
    {'ticker': 'WMT', 'nome': 'Walmart'},
    {'ticker': 'NVDA', 'nome': 'NVIDIA'},
    {'ticker': 'META', 'nome': 'Meta'},
    {'ticker': 'PETR4', 'nome': 'Petrobras'},
    {'ticker': 'VALE3', 'nome': 'Vale'}
]

CORES = {
    'primaria': '#6C63FF',
    'secundaria': '#00D4FF',
    'destaque': '#FF6B6B',
    'sucesso': '#00C851',
    'warning': '#FFB900',
}

# ============================================
# CONVERSOR DE DADOS
# ============================================
def converter_dados(dados):
    if not dados:
        return None
    return {
        'ticker': dados.get('ticker', ''),
        'nome': dados.get('nome', ''),
        'setor': dados.get('setor', 'N/A'),
        'valor_mercado': dados.get('valor_mercado', 0),
        'preco_atual': dados.get('preco', 0),
        'variacao_dia': dados.get('variacao', 0),
        'volume': dados.get('volume', 0),
        'dividendo': dados.get('dividendo', 0),
        'pe_ratio': dados.get('pe_ratio', 0),
    }

# ============================================
# PÁGINAS
# ============================================
def pagina_dashboard(empresa):
    if not empresa:
        return html.Div([html.H3("🔍 Pesquise uma empresa", style={'color': '#8899AA', 'textAlign': 'center', 'padding': '50px'})])
    
    cards = dbc.Row([
        dbc.Col(dbc.Card([dbc.CardBody([html.H6("💰 Valor de Mercado"), html.H3(f"${empresa['valor_mercado']:,.0f}", style={'color': CORES['primaria']})])], style={'background': '#1a1a2e', 'borderRadius': '10px'}), md=3),
        dbc.Col(dbc.Card([dbc.CardBody([html.H6("📈 Preço Atual"), html.H3(f"${empresa['preco_atual']:.2f}", style={'color': CORES['secundaria']})])], style={'background': '#1a1a2e', 'borderRadius': '10px'}), md=3),
        dbc.Col(dbc.Card([dbc.CardBody([html.H6("📊 Variação"), html.H3(f"{empresa['variacao_dia']:.2f}%", style={'color': CORES['sucesso'] if empresa['variacao_dia'] > 0 else CORES['destaque']})])], style={'background': '#1a1a2e', 'borderRadius': '10px'}), md=3),
        dbc.Col(dbc.Card([dbc.CardBody([html.H6("📉 Volume"), html.H3(f"{empresa['volume']:,.0f}", style={'color': CORES['warning']})])], style={'background': '#1a1a2e', 'borderRadius': '10px'}), md=3)
    ], className="mb-4")
    
    hist = analisador.buscar_historico(empresa['ticker'], '3mo')
    
    fig_preco = go.Figure()
    if not hist.empty:
        fig_preco.add_trace(go.Scatter(x=hist.index, y=hist['Close'], mode='lines', name='Preço', line=dict(color=CORES['primaria'], width=2)))
    fig_preco.update_layout(template='plotly_dark', paper_bgcolor='rgba(26,26,46,0)', plot_bgcolor='rgba(26,26,46,0)', font=dict(color='#FFFFFF'))
    
    fig_donut = go.Figure(data=[go.Pie(
        labels=['Valor', 'Preço', 'Volume', 'Dividendo'],
        values=[empresa['valor_mercado']/1e9 if empresa['valor_mercado']>0 else 1, 
                empresa['preco_atual']*1000 if empresa['preco_atual']>0 else 1,
                empresa['volume']/1e6 if empresa['volume']>0 else 1,
                empresa['dividendo']*1000 if empresa['dividendo']>0 else 1],
        hole=0.5,
        marker=dict(colors=[CORES['primaria'], CORES['secundaria'], CORES['destaque'], CORES['sucesso']])
    )])
    fig_donut.update_layout(template='plotly_dark', paper_bgcolor='rgba(26,26,46,0)', plot_bgcolor='rgba(26,26,46,0)', font=dict(color='#FFFFFF'))
    
    fig_volume = go.Figure()
    if not hist.empty:
        fig_volume.add_trace(go.Bar(x=hist.index, y=hist['Volume'], name='Volume', marker_color=CORES['secundaria']))
    fig_volume.update_layout(template='plotly_dark', paper_bgcolor='rgba(26,26,46,0)', plot_bgcolor='rgba(26,26,46,0)', font=dict(color='#FFFFFF'))
    
    return html.Div([
        cards,
        dbc.Row([
            dbc.Col(html.Div([dcc.Graph(figure=fig_preco)], style={'background': '#1a1a2e', 'borderRadius': '15px', 'padding': '20px'}), md=8),
            dbc.Col(html.Div([dcc.Graph(figure=fig_donut)], style={'background': '#1a1a2e', 'borderRadius': '15px', 'padding': '20px'}), md=4)
        ], className="mb-4"),
        dbc.Row([dbc.Col(html.Div([dcc.Graph(figure=fig_volume)], style={'background': '#1a1a2e', 'borderRadius': '15px', 'padding': '20px'}), md=12)])
    ])

def pagina_analise_tecnica(empresa):
    if not empresa:
        return html.Div([html.H3("🔍 Pesquise uma empresa", style={'color': '#8899AA', 'textAlign': 'center', 'padding': '50px'})])
    
    hist = analisador.buscar_historico(empresa['ticker'], '6mo')
    if hist.empty:
        return html.Div([html.H3("📊 Dados insuficientes", style={'color': '#8899AA', 'textAlign': 'center', 'padding': '50px'})])
    
    hist['SMA_20'] = hist['Close'].rolling(20).mean()
    hist['SMA_50'] = hist['Close'].rolling(50).mean()
    hist['SMA_200'] = hist['Close'].rolling(200).mean()
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=hist.index, y=hist['Close'], name='Preço', line=dict(color='#FFFFFF', width=2)))
    fig.add_trace(go.Scatter(x=hist.index, y=hist['SMA_20'], name='SMA 20', line=dict(color=CORES['primaria'], width=1, dash='dash')))
    fig.add_trace(go.Scatter(x=hist.index, y=hist['SMA_50'], name='SMA 50', line=dict(color=CORES['secundaria'], width=1, dash='dash')))
    fig.add_trace(go.Scatter(x=hist.index, y=hist['SMA_200'], name='SMA 200', line=dict(color=CORES['warning'], width=1, dash='dash')))
    fig.update_layout(template='plotly_dark', paper_bgcolor='rgba(26,26,46,0)', plot_bgcolor='rgba(26,26,46,0)', font=dict(color='#FFFFFF'))
    
    return html.Div([dbc.Row([dbc.Col(html.Div([dcc.Graph(figure=fig)], style={'background': '#1a1a2e', 'borderRadius': '15px', 'padding': '20px'}), md=12)])])

def pagina_mercado_global(empresa):
    top_tickers = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA', 'NVDA', 'META', 'NFLX', 'VALE3', 'PETR4']
    dados = []
    for ticker in top_tickers:
        try:
            info = yf.Ticker(ticker).info
            dados.append({'Ticker': ticker, 'Nome': info.get('shortName', ticker)[:20], 'Preço': info.get('regularMarketPrice', 0), 'Variação %': info.get('regularMarketChangePercent', 0), 'Setor': info.get('sector', 'N/A')})
        except: pass
    
    df = pd.DataFrame(dados)
    table = dash_table.DataTable(columns=[{"name": i, "id": i} for i in df.columns], data=df.to_dict('records'), style_table={'overflowX': 'auto'}, style_header={'backgroundColor': 'rgb(26,26,46)', 'color': '#FFFFFF'}, style_data={'backgroundColor': 'rgb(16,16,30)', 'color': '#FFFFFF'}, style_data_conditional=[{'if': {'filter_query': '{Variação %} > 0'}, 'color': '#00C851'}, {'if': {'filter_query': '{Variação %} < 0'}, 'color': '#FF6B6B'}])
    fig = px.bar(df, x='Ticker', y='Preço', title='Preço das Principais Ações', color='Setor', template='plotly_dark')
    fig.update_layout(paper_bgcolor='rgba(26,26,46,0)', plot_bgcolor='rgba(26,26,46,0)', font=dict(color='#FFFFFF'))
    
    return html.Div([html.H4("🌍 Mercado Global", style={'color': '#FFFFFF'}), dcc.Graph(figure=fig), html.Div([table], style={'background': 'rgba(26,26,46,0.5)', 'borderRadius': '10px', 'padding': '20px'})])

def pagina_acoes(empresa=None):
    dados = analisador.buscar_todas()
    if not dados:
        return html.Div([html.H3("📊 Nenhum dado", style={'color': '#8899AA', 'textAlign': 'center', 'padding': '50px'})])
    
    df = pd.DataFrame(dados)
    df['Ticker'] = df['ticker'].str.replace('.SA', '')
    df['Nome'] = df['nome']
    df['Preço'] = df['preco']
    df['Var %'] = df['variacao']
    df['Vol'] = df['volume']
    df['Valor Mercado'] = df['valor_mercado']
    df['P/L'] = df['pe_ratio']
    df['Setor'] = df['setor']
    
    df['Preço'] = df['Preço'].apply(lambda x: f"{x:.2f}" if pd.notna(x) and x > 0 else "—")
    df['Var %'] = df['Var %'].apply(lambda x: f"{x:.2f}%" if pd.notna(x) else "0.00%")
    df['Vol'] = df['Vol'].apply(lambda x: f"{x/1e6:.2f}M" if pd.notna(x) and x > 1e6 else f"{x/1e3:.1f}K" if pd.notna(x) and x > 1000 else str(x) if pd.notna(x) else "—")
    df['Valor Mercado'] = df['Valor Mercado'].apply(lambda x: f"{x/1e9:.2f}B" if pd.notna(x) and x > 1e9 else f"{x/1e6:.2f}M" if pd.notna(x) and x > 1e6 else "—")
    df['P/L'] = df['P/L'].apply(lambda x: f"{x:.2f}" if pd.notna(x) and isinstance(x, (int, float)) and x > 0 else "—")
    df['Setor'] = df['Setor'].fillna('N/A')
    
    table = dash_table.DataTable(
        columns=[{"name": i, "id": i} for i in ['Ticker', 'Nome', 'Preço', 'Var %', 'Vol', 'Valor Mercado', 'P/L', 'Setor']],
        data=df.to_dict('records'),
        style_table={'overflowX': 'auto', 'maxHeight': '500px', 'overflowY': 'auto', 'borderRadius': '10px'},
        style_header={'backgroundColor': 'rgb(26,26,46)', 'color': '#8899AA', 'fontWeight': 'bold', 'fontSize': '12px', 'padding': '10px', 'position': 'sticky', 'top': 0},
        style_data={'backgroundColor': 'rgb(16,16,30)', 'color': '#FFFFFF', 'fontSize': '13px', 'padding': '8px 10px'},
        style_cell={'fontFamily': 'Segoe UI, sans-serif', 'textAlign': 'right', 'minWidth': '80px'},
        style_cell_conditional=[
            {'if': {'column_id': 'Ticker'}, 'textAlign': 'left', 'fontWeight': 'bold', 'color': '#6C63FF'},
            {'if': {'column_id': 'Nome'}, 'textAlign': 'left', 'minWidth': '150px'},
            {'if': {'column_id': 'Setor'}, 'textAlign': 'left'},
        ],
        style_data_conditional=[
            {'if': {'filter_query': '{Var %} > 0'}, 'color': '#00C851', 'fontWeight': 'bold'},
            {'if': {'filter_query': '{Var %} < 0'}, 'color': '#FF6B6B', 'fontWeight': 'bold'}
        ],
        sort_action='native',
        filter_action='native',
        page_size=20
    )
    
    return html.Div([
        html.Div([html.H2("📊 Rastreador de Ações", style={'color': '#FFFFFF'}), html.Span(f"{len(df)} ações", style={'color': '#6C63FF'})], style={'display': 'flex', 'alignItems': 'center', 'justifyContent': 'space-between', 'padding': '15px 0', 'borderBottom': '1px solid rgba(255,255,255,0.05)'}),
        html.Div([html.Span("📈 Dados em tempo real", style={'color': '#8899AA'})], style={'marginBottom': '15px'}),
        table
    ], style={'background': 'radial-gradient(ellipse at top, #0a0a1a, #050510)', 'padding': '20px', 'borderRadius': '15px'})

# ============================================
# SIDEBAR E HEADER
# ============================================
def criar_sidebar(nome=None):
    return html.Div([
        html.Div([html.H4("📊 MarketAnalytics", style={'color': CORES['primaria']})], style={'padding': '20px', 'borderBottom': '1px solid rgba(255,255,255,0.05)'}),
        html.Div([
            html.Div([html.I(className="fas fa-chart-line", style={'marginRight': '10px'}), html.Span("Dashboard")], className="sidebar-item active", id='nav-dashboard'),
            html.Div([html.I(className="fas fa-chart-bar", style={'marginRight': '10px'}), html.Span("Análise Técnica")], className="sidebar-item", id='nav-tecnica'),
            html.Div([html.I(className="fas fa-globe-americas", style={'marginRight': '10px'}), html.Span("Mercado Global")], className="sidebar-item", id='nav-mercado'),
            html.Div([html.I(className="fas fa-table", style={'marginRight': '10px'}), html.Span("Ações")], className="sidebar-item", id='nav-tempo-real'),
        ], style={'padding': '10px 0'}),
        html.Div([html.Hr(style={'borderColor': 'rgba(255,255,255,0.05)'}), html.Div([html.Small("EMPRESA ATUAL", style={'color': '#8899AA'}), html.H6(nome if nome else "Nenhuma", style={'color': '#FFFFFF'})], style={'padding': '0 20px'})])
    ], style={'position': 'fixed', 'top': 0, 'left': 0, 'bottom': 0, 'width': '250px', 'background': 'linear-gradient(180deg, #0a0a1a, #1a1a2e)', 'padding': '20px 0', 'overflowY': 'auto', 'borderRight': '1px solid rgba(255,255,255,0.05)', 'zIndex': 1000})

def criar_header(nome=None):
    return html.Div([
        html.Div([
            html.Div([html.I(className="fas fa-search", style={'color': '#8899AA'})]),
            dcc.Dropdown(
                id='pesquisa-header', 
                options=OPCOES_PESQUISA, 
                placeholder='Pesquisar empresa...', 
                className='pesquisa-header', 
                style={'flex': '1', 'minWidth': '200px', 'zIndex': '999'}
            ),
            dbc.Button("🔎", id='btn-header', color='primary', style={'borderRadius': '50%', 'padding': '8px 15px', 'zIndex': '999'})
        ], style={'display': 'flex', 'alignItems': 'center', 'background': 'rgba(255,255,255,0.05)', 'borderRadius': '30px', 'padding': '5px 20px', 'maxWidth': '600px', 'width': '100%'}),
        html.Div([html.Span(f"📅 {datetime.now().strftime('%d/%m/%Y')}", style={'color': '#8899AA'})])
    ], style={'display': 'flex', 'justifyContent': 'space-between', 'alignItems': 'center', 'padding': '15px 30px', 'background': 'rgba(10,10,26,0.95)', 'borderBottom': '1px solid rgba(255,255,255,0.05)', 'position': 'sticky', 'top': 0, 'zIndex': 100, 'marginLeft': '250px'})

def criar_conteudo_principal(dados_empresa):
    empresa = converter_dados(dados_empresa)
    return html.Div([
        criar_sidebar(empresa['nome']),
        html.Div([
            criar_header(empresa['nome']),
            html.Div(id='conteudo-pagina', children=[pagina_dashboard(empresa)], style={'marginLeft': '270px', 'padding': '30px', 'background': 'radial-gradient(ellipse at top, #0a0a1a, #050510)', 'minHeight': '100vh'})
        ])
    ])

# ============================================
# APP
# ============================================
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.DARKLY, 'https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css'], suppress_callback_exceptions=True)
app.empresa_selecionada = None
app.pagina_atual = 'dashboard'

app.layout = html.Div([
    html.Div(id='pagina-inicial', children=[
        html.Div([html.H1("📊 MarketAnalytics", style={'color': CORES['primaria'], 'fontSize': '52px', 'fontWeight': 'bold', 'textAlign': 'center'}), html.H2("🔍 Qual empresa você gostaria de ver hoje?", style={'color': '#FFFFFF', 'fontSize': '28px', 'fontWeight': '300', 'textAlign': 'center'})], style={'marginBottom': '40px'}),
        html.Div([
            dcc.Dropdown(
                id='pesquisa-inicial', 
                options=OPCOES_PESQUISA, 
                placeholder='🔍 Digite o nome ou ticker...', 
                className='pesquisa-google', 
                style={'width': '100%', 'maxWidth': '700px', 'margin': '0 auto', 'fontSize': '18px'}
            )
        ], style={'display': 'flex', 'justifyContent': 'center'}),
        html.Div([dbc.Button("🔎 Pesquisar", id='btn-pesquisar-inicial', color='primary', size='lg', style={'padding': '12px 50px', 'fontSize': '18px', 'borderRadius': '30px'})], style={'display': 'flex', 'justifyContent': 'center', 'marginTop': '25px'}),
        html.Div([html.Span("💡 Sugestões: ", style={'color': '#8899AA'})] + [html.Span(t['ticker'], id={'type': 'sugestao', 'index': i}, className='sugestao-item', style={'color': '#FFFFFF', 'cursor': 'pointer', 'margin': '5px 10px', 'padding': '8px 20px', 'borderRadius': '25px', 'background': 'rgba(108,99,255,0.15)', 'border': '1px solid rgba(108,99,255,0.3)', 'display': 'inline-block', 'transition': 'all 0.3s ease'}) for i, t in enumerate(SUGESTOES)], style={'display': 'flex', 'justifyContent': 'center', 'flexWrap': 'wrap', 'marginTop': '35px'})
    ], style={'display': 'flex', 'flexDirection': 'column', 'justifyContent': 'center', 'alignItems': 'center', 'minHeight': '100vh', 'background': 'radial-gradient(ellipse at center, #0a0a1a, #050510)', 'padding': '20px'}),
    html.Div(id='conteudo-principal', style={'display': 'none'})
])

# ============================================
# CALLBACKS
# ============================================
@app.callback(
    [Output('pagina-inicial', 'style'), Output('conteudo-principal', 'style'), Output('conteudo-principal', 'children')],
    [Input('btn-pesquisar-inicial', 'n_clicks')], [State('pesquisa-inicial', 'value')]
)
def pesquisar_inicial(n, value):
    if not n or not value:
        return {'display': 'flex', 'flexDirection': 'column', 'justifyContent': 'center', 'alignItems': 'center', 'minHeight': '100vh', 'background': 'radial-gradient(ellipse at center, #0a0a1a, #050510)', 'padding': '20px'}, {'display': 'none'}, []
    dados = analisador.buscar_empresa(value)
    if not dados:
        return {'display': 'flex'}, {'display': 'none'}, []
    app.empresa_selecionada = dados
    return {'display': 'none'}, {'display': 'block'}, criar_conteudo_principal(dados)

@app.callback(
    [Output('pagina-inicial', 'style', allow_duplicate=True), Output('conteudo-principal', 'style', allow_duplicate=True), Output('conteudo-principal', 'children', allow_duplicate=True)],
    [Input({'type': 'sugestao', 'index': dash.dependencies.ALL}, 'n_clicks')],
    [State({'type': 'sugestao', 'index': dash.dependencies.ALL}, 'children')],
    prevent_initial_call=True
)
def sugestao_click(n_clicks, children):
    if not n_clicks or not any(n_clicks):
        return dash.no_update, dash.no_update, dash.no_update
    ticker = None
    for i, c in enumerate(n_clicks):
        if c and i < len(children):
            ticker = children[i]
            break
    if not ticker:
        return dash.no_update, dash.no_update, dash.no_update
    dados = analisador.buscar_empresa(ticker)
    if not dados:
        return dash.no_update, dash.no_update, dash.no_update
    app.empresa_selecionada = dados
    return {'display': 'none'}, {'display': 'block'}, criar_conteudo_principal(dados)

@app.callback(
    [Output('conteudo-principal', 'children', allow_duplicate=True), Output('pesquisa-header', 'value')],
    [Input('btn-header', 'n_clicks')], [State('pesquisa-header', 'value')],
    prevent_initial_call=True
)
def pesquisar_header(n, value):
    if not n or not value:
        return dash.no_update, dash.no_update
    dados = analisador.buscar_empresa(value)
    if not dados:
        return dash.no_update, dash.no_update
    app.empresa_selecionada = dados
    return criar_conteudo_principal(dados), value

@app.callback(
    Output('conteudo-pagina', 'children'),
    [Input('nav-dashboard', 'n_clicks'), Input('nav-tecnica', 'n_clicks'), Input('nav-mercado', 'n_clicks'), Input('nav-tempo-real', 'n_clicks')],
    prevent_initial_call=True
)
def navegar(n1, n2, n3, n4):
    if not app.empresa_selecionada:
        return html.Div([html.H3("🔍 Pesquise uma empresa", style={'color': '#8899AA', 'textAlign': 'center', 'padding': '50px'})])
    empresa = converter_dados(app.empresa_selecionada)
    trigger = dash.callback_context.triggered[0]['prop_id'].split('.')[0]
    if 'dashboard' in trigger:
        app.pagina_atual = 'dashboard'
        return pagina_dashboard(empresa)
    elif 'tecnica' in trigger:
        app.pagina_atual = 'tecnica'
        return pagina_analise_tecnica(empresa)
    elif 'mercado' in trigger:
        app.pagina_atual = 'mercado'
        return pagina_mercado_global(empresa)
    else:
        app.pagina_atual = 'tempo-real'
        return pagina_acoes(empresa)

# ============================================
# CSS COMPLETO COM DESIGN DAS CAIXAS DE PESQUISA
# ============================================
app.index_string = '''
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>MarketAnalytics</title>
        {%favicon%}
        {%css%}
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { font-family: 'Segoe UI', sans-serif; background: #0a0a1a; }
            ::-webkit-scrollbar { width: 8px; }
            ::-webkit-scrollbar-track { background: #0a0a1a; }
            ::-webkit-scrollbar-thumb { background: #6C63FF; border-radius: 10px; }
            
            /* ========== BARRA DE PESQUISA GOOGLE (PÁGINA INICIAL) ========== */
            .pesquisa-google .Select-control {
                background: rgba(255,255,255,0.08) !important;
                border: 2px solid rgba(108,99,255,0.3) !important;
                border-radius: 50px !important;
                height: 65px !important;
                box-shadow: 0 4px 30px rgba(108,99,255,0.1) !important;
                transition: all 0.3s ease !important;
            }
            .pesquisa-google .Select-control:hover {
                border-color: #6C63FF !important;
                box-shadow: 0 4px 40px rgba(108,99,255,0.2) !important;
            }
            .pesquisa-google .Select-control .Select-value {
                line-height: 65px !important;
                padding-left: 20px !important;
            }
            .pesquisa-google .Select-control .Select-value-label {
                color: ##1f5f61 !important;
                font-size: 18px !important;
            }
            .pesquisa-google .Select-control .Select-input {
                height: 65px !important;
            }
            .pesquisa-google .Select-control .Select-input input {
                color: #1f5f61 !important;
                font-size: 18px !important;
                padding-left: 20px !important;
            }
            .pesquisa-google .Select-placeholder {
                color: #8899AA !important;
                font-size: 18px !important;
                padding-left: 25px !important;
                line-height: 65px !important;
            }
            .pesquisa-google .Select-menu-outer {
                background: #1a1a2e !important;
                border: 1px solid rgba(108,99,255,0.2) !important;
                border-radius: 20px !important;
                margin-top: 10px !important;
                box-shadow: 0 10px 40px rgba(0,0,0,0.5) !important;
                overflow: hidden !important;
                max-height: 400px !important;
            }
            .pesquisa-google .Select-option {
                color: #1f5f61 !important;
                padding: 12px 25px !important;
                font-size: 16px !important;
                border-bottom: 1px solid rgba(255,255,255,0.05) !important;
                transition: all 0.2s ease !important;
            }
            .pesquisa-google .Select-option:hover {
                background: rgba(108,99,255,0.15) !important;
                padding-left: 30px !important;
            }
            .pesquisa-google .Select-option.is-focused {
                background: rgba(108,99,255,0.2) !important;
            }
            .pesquisa-google .Select-clear-zone { display: none !important; }
            .pesquisa-google .Select-arrow-zone { padding-right: 20px !important; }
            .pesquisa-google .Select-arrow { border-color: #6C63FF transparent transparent !important; }
            
            /* ========== BARRA DE PESQUISA HEADER ========== */
            .pesquisa-header .Select-control {
                background: rgba(255,255,255,0.08) !important;
                border: 1px solid rgba(108,99,255,0.2) !important;
                border-radius: 25px !important;
                height: 40px !important;
                min-height: 40px !important;
                transition: all 0.3s ease !important;
            }
            .pesquisa-header .Select-control:hover {
                border-color: rgba(108,99,255,0.5) !important;
                box-shadow: 0 0 20px rgba(108,99,255,0.1) !important;
            }
            .pesquisa-header .Select-control .Select-value {
                line-height: 40px !important;
                padding-left: 15px !important;
            }
            .pesquisa-header .Select-control .Select-value-label {
                color: #FFFFFF !important;
                font-size: 14px !important;
            }
            .pesquisa-header .Select-placeholder {
                color: #8899AA !important;
                font-size: 14px !important;
                line-height: 40px !important;
                padding-left: 15px !important;
            }
            .pesquisa-header .Select-control .Select-input {
                height: 40px !important;
            }
            .pesquisa-header .Select-control .Select-input input {
                color: #FFFFFF !important;
                font-size: 14px !important;
                padding-left: 15px !important;
                height: 40px !important;
            }
            .pesquisa-header .Select-menu-outer {
                background: #1a1a2e !important;
                border: 1px solid rgba(108,99,255,0.2) !important;
                border-radius: 15px !important;
                margin-top: 5px !important;
                max-height: 300px !important;
                box-shadow: 0 10px 30px rgba(0,0,0,0.5) !important;
                overflow: hidden !important;
            }
            .pesquisa-header .Select-option {
                color: #1f5f61 !important;
                padding: 8px 15px !important;
                font-size: 14px !important;
                transition: all 0.2s ease !important;
                border-bottom: 1px solid rgba(255,255,255,0.03) !important;
            }
            .pesquisa-header .Select-option:hover {
                background: rgba(108,99,255,0.15) !important;
            }
            .pesquisa-header .Select-option.is-focused {
                background: rgba(108,99,255,0.2) !important;
            }
            .pesquisa-header .Select-clear-zone { display: none !important; }
            .pesquisa-header .Select-arrow-zone { padding-right: 15px !important; }
            .pesquisa-header .Select-arrow { border-color: #6C63FF transparent transparent !important; }
            
            /* ========== SIDEBAR ========== */
            .sidebar-item {
                padding: 12px 20px;
                margin: 3px 10px;
                border-radius: 10px;
                cursor: pointer;
                transition: all 0.3s ease;
                color: #8899AA;
                font-size: 14px;
            }
            .sidebar-item:hover {
                background: rgba(108,99,255,0.1);
                color: #1f5f61;
                transform: translateX(5px);
            }
            .sidebar-item.active {
                background: linear-gradient(90deg, rgba(108,99,255,0.2), transparent);
                color: #6C63FF;
                border-left: 3px solid #6C63FF;
            }
            
            /* ========== CARDS ========== */
            .card { 
                transition: transform 0.3s ease !important;
                background: linear-gradient(145deg, #1a1a2e, #16213e) !important;
                border: none !important;
            }
            .card:hover { transform: translateY(-5px) !important; }
            
            /* ========== SUGESTÕES ========== */
            .sugestao-item {
                transition: all 0.3s ease !important;
                display: inline-block;
            }
            .sugestao-item:hover {
                background: rgba(108,99,255,0.3) !important;
                transform: scale(1.05) !important;
                box-shadow: 0 0 20px rgba(108,99,255,0.2) !important;
            }
            
            /* ========== TABELA ========== */
            .dash-table-container .dash-spreadsheet-container .dash-spreadsheet-inner table {
                --accent: #6C63FF;
            }
            
            /* ========== BOTÕES ========== */
            .btn-primary {
                background: linear-gradient(135deg, #6C63FF, #5a52d5) !important;
                border: none !important;
                transition: all 0.3s ease !important;
            }
            .btn-primary:hover {
                transform: scale(1.05) !important;
                box-shadow: 0 0 30px rgba(108,99,255,0.3) !important;
            }
        </style>
    </head>
    <body>{%app_entry%}<footer>{%config%}{%scripts%}{%renderer%}</footer></body>
</html>
'''

# ============================================
# RODAR
# ============================================
if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 MARKETANALYTICS - Dashboard de Empresas")
    print("="*60)
    print("📊 Dados em tempo real da Yahoo Finance")
    print("🌐 Acesse: http://localhost:8050")
    print("="*60 + "\n")
    app.run(debug=True, port=8050)