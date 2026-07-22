# carregar_empresas.py
import json
import os
from datetime import datetime

def carregar_todas_empresas():
    """Carrega uma lista extensa de empresas manualmente"""
    
    print("🔄 Construindo lista de empresas...")
    
    # ============================================
    # LISTA COMPLETA DE EMPRESAS (MANUAL)
    # ============================================
    empresas = []
    
    # 1. S&P 500 + Empresas Famosas (EUA)
    sp500 = [
        ('AAPL', 'Apple Inc.', 'Tecnologia', 'EUA'),
        ('MSFT', 'Microsoft Corporation', 'Tecnologia', 'EUA'),
        ('GOOGL', 'Alphabet Inc. (Google)', 'Tecnologia', 'EUA'),
        ('AMZN', 'Amazon.com Inc.', 'Varejo', 'EUA'),
        ('TSLA', 'Tesla Inc.', 'Automotivo', 'EUA'),
        ('NVDA', 'NVIDIA Corporation', 'Tecnologia', 'EUA'),
        ('META', 'Meta Platforms Inc.', 'Tecnologia', 'EUA'),
        ('NFLX', 'Netflix Inc.', 'Entretenimento', 'EUA'),
        ('WMT', 'Walmart Inc.', 'Varejo', 'EUA'),
        ('JPM', 'JPMorgan Chase & Co.', 'Finanças', 'EUA'),
        ('V', 'Visa Inc.', 'Finanças', 'EUA'),
        ('PG', 'Procter & Gamble Co.', 'Bens de consumo', 'EUA'),
        ('JNJ', 'Johnson & Johnson', 'Saúde', 'EUA'),
        ('HD', 'Home Depot Inc.', 'Varejo', 'EUA'),
        ('DIS', 'Walt Disney Co.', 'Entretenimento', 'EUA'),
        ('MA', 'Mastercard Inc.', 'Finanças', 'EUA'),
        ('BAC', 'Bank of America Corp.', 'Finanças', 'EUA'),
        ('XOM', 'Exxon Mobil Corp.', 'Energia', 'EUA'),
        ('KO', 'Coca-Cola Co.', 'Bebidas', 'EUA'),
        ('PFE', 'Pfizer Inc.', 'Saúde', 'EUA'),
        ('CSCO', 'Cisco Systems Inc.', 'Tecnologia', 'EUA'),
        ('ABT', 'Abbott Laboratories', 'Saúde', 'EUA'),
        ('TMO', 'Thermo Fisher Scientific', 'Saúde', 'EUA'),
        ('ACN', 'Accenture plc', 'Consultoria', 'EUA'),
        ('NKE', 'Nike Inc.', 'Vestuário', 'EUA'),
        ('COST', 'Costco Wholesale Corp.', 'Varejo', 'EUA'),
        ('CRM', 'Salesforce Inc.', 'Tecnologia', 'EUA'),
        ('AVGO', 'Broadcom Inc.', 'Tecnologia', 'EUA'),
        ('TXN', 'Texas Instruments Inc.', 'Tecnologia', 'EUA'),
        ('QCOM', 'Qualcomm Inc.', 'Tecnologia', 'EUA'),
        ('AMD', 'Advanced Micro Devices', 'Tecnologia', 'EUA'),
        ('INTC', 'Intel Corporation', 'Tecnologia', 'EUA'),
        ('IBM', 'International Business Machines', 'Tecnologia', 'EUA'),
        ('ORCL', 'Oracle Corporation', 'Tecnologia', 'EUA'),
        ('ADBE', 'Adobe Inc.', 'Tecnologia', 'EUA'),
        ('UBER', 'Uber Technologies Inc.', 'Transporte', 'EUA'),
        ('PYPL', 'PayPal Holdings Inc.', 'Finanças', 'EUA'),
        ('SNAP', 'Snap Inc.', 'Tecnologia', 'EUA'),
        ('SPOT', 'Spotify Technology S.A.', 'Entretenimento', 'EUA'),
        ('SQ', 'Block Inc.', 'Finanças', 'EUA'),
        ('SHOP', 'Shopify Inc.', 'Varejo', 'EUA'),
        ('BABA', 'Alibaba Group Holding Ltd.', 'Varejo', 'China'),
        ('JD', 'JD.com Inc.', 'Varejo', 'China'),
        ('PDD', 'Pinduoduo Inc.', 'Varejo', 'China'),
        ('BIDU', 'Baidu Inc.', 'Tecnologia', 'China'),
        ('NTES', 'NetEase Inc.', 'Tecnologia', 'China'),
    ]
    
    for ticker, nome, setor, pais in sp500:
        empresas.append({
            'ticker': ticker,
            'nome': nome,
            'setor': setor,
            'pais': pais
        })
    
    # 2. Ações Brasileiras (B3)
    b3 = [
        ('PETR4', 'Petrobras', 'Energia', 'Brasil'),
        ('VALE3', 'Vale S.A.', 'Mineração', 'Brasil'),
        ('ITUB4', 'Itaú Unibanco', 'Finanças', 'Brasil'),
        ('BBDC4', 'Banco Bradesco', 'Finanças', 'Brasil'),
        ('ABEV3', 'Ambev S.A.', 'Bebidas', 'Brasil'),
        ('B3SA3', 'B3 S.A.', 'Finanças', 'Brasil'),
        ('BBAS3', 'Banco do Brasil', 'Finanças', 'Brasil'),
        ('BBSE3', 'BB Seguridade', 'Finanças', 'Brasil'),
        ('BRAP4', 'Bradespar', 'Investimentos', 'Brasil'),
        ('BRFS3', 'BRF S.A.', 'Alimentos', 'Brasil'),
        ('BRKM5', 'Braskem S.A.', 'Química', 'Brasil'),
        ('CCRO3', 'CCR S.A.', 'Infraestrutura', 'Brasil'),
        ('CIEL3', 'Cielo S.A.', 'Finanças', 'Brasil'),
        ('CMIG4', 'Cemig', 'Energia', 'Brasil'),
        ('COGN3', 'Cogna Educação', 'Educação', 'Brasil'),
        ('CPLE6', 'Copel', 'Energia', 'Brasil'),
        ('CRFB3', 'Carrefour Brasil', 'Varejo', 'Brasil'),
        ('CSAN3', 'Cosan S.A.', 'Energia', 'Brasil'),
        ('CSNA3', 'CSN - Siderurgia', 'Indústria', 'Brasil'),
        ('CVCB3', 'CVC Brasil', 'Turismo', 'Brasil'),
        ('CYRE3', 'Cyrela', 'Construção', 'Brasil'),
        ('DXCO3', 'Dexco', 'Indústria', 'Brasil'),
        ('ECOR3', 'Ecorodovias', 'Infraestrutura', 'Brasil'),
        ('EGIE3', 'Engie Brasil', 'Energia', 'Brasil'),
        ('ELET3', 'Eletrobras', 'Energia', 'Brasil'),
        ('ELET6', 'Eletrobras', 'Energia', 'Brasil'),
        ('EMBR3', 'Embraer', 'Aeroespacial', 'Brasil'),
        ('ENBR3', 'Energisa', 'Energia', 'Brasil'),
        ('ENGI11', 'Energisa', 'Energia', 'Brasil'),
        ('EQTL3', 'Equatorial Energia', 'Energia', 'Brasil'),
        ('EZTC3', 'EZTEC', 'Construção', 'Brasil'),
        ('FLRY3', 'Fleury', 'Saúde', 'Brasil'),
        ('GGBR4', 'Gerdau', 'Indústria', 'Brasil'),
        ('GOAU4', 'Gerdau', 'Indústria', 'Brasil'),
        ('HAPV3', 'Hapvida', 'Saúde', 'Brasil'),
        ('HYPE3', 'Hypera Pharma', 'Saúde', 'Brasil'),
        ('IGTI11', 'Iguatemi', 'Imobiliário', 'Brasil'),
        ('IRBR3', 'IRB Brasil', 'Finanças', 'Brasil'),
        ('ITSA4', 'Itaúsa', 'Investimentos', 'Brasil'),
        ('JBSS3', 'JBS S.A.', 'Alimentos', 'Brasil'),
        ('KLBN11', 'Klabin', 'Indústria', 'Brasil'),
        ('LCAM3', 'Localiza', 'Aluguel', 'Brasil'),
        ('LREN3', 'Lojas Renner', 'Varejo', 'Brasil'),
        ('MGLU3', 'Magazine Luiza', 'Varejo', 'Brasil'),
        ('MRVE3', 'MRV Engenharia', 'Construção', 'Brasil'),
        ('MULT3', 'Multiplan', 'Imobiliário', 'Brasil'),
        ('NTCO3', 'Natura Cosméticos', 'Cosméticos', 'Brasil'),
        ('PCAR3', 'Pão de Açúcar', 'Varejo', 'Brasil'),
        ('POMO4', 'Marcopolo', 'Indústria', 'Brasil'),
        ('PRIO3', 'PetroRio', 'Energia', 'Brasil'),
        ('RADL3', 'Raia Drogasil', 'Saúde', 'Brasil'),
        ('RAIL3', 'Rumo Logística', 'Logística', 'Brasil'),
        ('RENT3', 'Localiza', 'Aluguel', 'Brasil'),
        ('SANB11', 'Santander Brasil', 'Finanças', 'Brasil'),
        ('SBSP3', 'Sabesp', 'Saneamento', 'Brasil'),
        ('SUZB3', 'Suzano', 'Indústria', 'Brasil'),
        ('TAEE11', 'Taesa', 'Energia', 'Brasil'),
        ('TIMS3', 'TIM Brasil', 'Telecomunicações', 'Brasil'),
        ('TOTS3', 'Totvs', 'Tecnologia', 'Brasil'),
        ('UGPA3', 'Ultrapar', 'Energia', 'Brasil'),
        ('USIM5', 'Usiminas', 'Indústria', 'Brasil'),
        ('VIVT3', 'Telefônica Brasil', 'Telecomunicações', 'Brasil'),
        ('VVAR3', 'Via Varejo', 'Varejo', 'Brasil'),
        ('WEGE3', 'WEG S.A.', 'Indústria', 'Brasil'),
        ('YDUQ3', 'YDUQS Educação', 'Educação', 'Brasil'),
    ]
    
    for ticker, nome, setor, pais in b3:
        empresas.append({
            'ticker': ticker,
            'nome': nome,
            'setor': setor,
            'pais': pais
        })
    
    # 3. Empresas Europeias
    europa = [
        ('SAP', 'SAP SE', 'Tecnologia', 'Alemanha'),
        ('ASML', 'ASML Holding N.V.', 'Tecnologia', 'Holanda'),
        ('GSK', 'GSK plc', 'Saúde', 'Reino Unido'),
        ('AZN', 'AstraZeneca plc', 'Saúde', 'Reino Unido'),
        ('BP', 'BP plc', 'Energia', 'Reino Unido'),
        ('SHEL', 'Shell plc', 'Energia', 'Reino Unido'),
        ('HSBA', 'HSBC Holdings plc', 'Finanças', 'Reino Unido'),
        ('BARC', 'Barclays plc', 'Finanças', 'Reino Unido'),
        ('DBK', 'Deutsche Bank AG', 'Finanças', 'Alemanha'),
        ('AIR', 'Airbus SE', 'Aeroespacial', 'França'),
        ('OR', 'LVMH Moët Hennessy', 'Vestuário', 'França'),
        ('MC', 'LVMH', 'Vestuário', 'França'),
        ('VOW3', 'Volkswagen AG', 'Automotivo', 'Alemanha'),
        ('BMW', 'BMW AG', 'Automotivo', 'Alemanha'),
        ('MBG', 'Mercedes-Benz Group', 'Automotivo', 'Alemanha'),
    ]
    
    for ticker, nome, setor, pais in europa:
        empresas.append({
            'ticker': ticker,
            'nome': nome,
            'setor': setor,
            'pais': pais
        })
    
    # 4. Empresas Asiáticas
    asia = [
        ('TM', 'Toyota Motor Corp.', 'Automotivo', 'Japão'),
        ('HMC', 'Honda Motor Co.', 'Automotivo', 'Japão'),
        ('SONY', 'Sony Group Corp.', 'Tecnologia', 'Japão'),
        ('MUFG', 'Mitsubishi UFJ Financial', 'Finanças', 'Japão'),
        ('SMFG', 'Sumitomo Mitsui Financial', 'Finanças', 'Japão'),
        ('SFTBY', 'SoftBank Group Corp.', 'Tecnologia', 'Japão'),
        ('TCEHY', 'Tencent Holdings Ltd.', 'Tecnologia', 'China'),
        ('SE', 'Sea Limited', 'Tecnologia', 'Singapura'),
    ]
    
    for ticker, nome, setor, pais in asia:
        empresas.append({
            'ticker': ticker,
            'nome': nome,
            'setor': setor,
            'pais': pais
        })
    
    # Remove duplicatas e ordena
    vistos = set()
    empresas_unicas = []
    for emp in empresas:
        if emp['ticker'] not in vistos:
            vistos.add(emp['ticker'])
            empresas_unicas.append(emp)
    
    empresas = sorted(empresas_unicas, key=lambda x: x['nome'])
    
    print(f"✅ {len(empresas)} empresas carregadas!")
    
    # Salva em cache
    os.makedirs('data', exist_ok=True)
    with open('data/todas_empresas.json', 'w', encoding='utf-8') as f:
        json.dump(empresas, f, ensure_ascii=False, indent=2)
    
    print("💾 Cache salvo!")
    return empresas

if __name__ == "__main__":
    empresas = carregar_todas_empresas()
    print(f"\n✅ Total: {len(empresas)} empresas carregadas")
    print("\n📊 Exemplos (primeiras 20):")
    for i in range(min(20, len(empresas))):
        print(f"  - {empresas[i]['ticker']}: {empresas[i]['nome']} ({empresas[i]['pais']})")
    
    # Verifica se Walmart está na lista
    walmart = [e for e in empresas if 'WMT' in e['ticker'] or 'walmart' in e['nome'].lower()]
    if walmart:
        print(f"\n✅ Walmart encontrado: {walmart[0]['ticker']} - {walmart[0]['nome']}")
    else:
        print("\n⚠️ Walmart não encontrado. Verifique a lista.")
    
    # Conta por país
    paises = {}
    for e in empresas:
        pais = e['pais']
        paises[pais] = paises.get(pais, 0) + 1
    
    print("\n📊 Distribuição por país:")
    for pais, qtd in sorted(paises.items(), key=lambda x: -x[1]):
        print(f"  - {pais}: {qtd} empresas")