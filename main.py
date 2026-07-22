# main.py
import sys
import argparse
import subprocess
import io

if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

def main():
    parser = argparse.ArgumentParser(description='Sistema de Analise de Empresas')
    parser.add_argument('--mode', choices=['dashboard', 'analise', 'historico'], 
                       default='dashboard')
    parser.add_argument('--ticker', help='Codigo da empresa (ex: AAPL, PETR4)')
    
    args = parser.parse_args()
    
    if args.mode == 'dashboard':
        print("📊 Iniciando Dashboard de Empresas...")
        print("🌐 Acesse: http://localhost:8050")
        subprocess.run([sys.executable, 'dashboard_empresas.py'])
    
    elif args.mode == 'analise':
        if not args.ticker:
            print("❌ Use --ticker para especificar a empresa")
            print("Exemplo: python main.py --mode analise --ticker AAPL")
            return
        
        print(f"🔍 Analisando {args.ticker}...")
        from analisador_empresas import AnalisadorEmpresas
        analisador = AnalisadorEmpresas()
        resultado = analisador.buscar_empresa(args.ticker)
        
        if resultado:
            print("\n" + "="*60)
            print(f"📊 {resultado['nome']} ({resultado['ticker']})")
            print("="*60)
            print(f"💰 Valor de Mercado: ${resultado['valor_mercado']:,.0f}")
            print(f"📈 Preco Atual: ${resultado['preco_atual']:.2f}")
            print(f"📊 Variacao: {resultado['variacao_dia']:.2f}%")
            print(f"📉 Volume: {resultado['volume']:,}")
            print("="*60)
        else:
            print(f"❌ Empresa {args.ticker} nao encontrada")
    
    elif args.mode == 'historico':
        print("📋 Historico de Pesquisas:")
        from analisador_empresas import AnalisadorEmpresas
        analisador = AnalisadorEmpresas()
        if analisador.historico:
            for item in analisador.historico[-10:][::-1]:
                print(f"🔹 {item['nome']} ({item['ticker']}) - {item['data']} - ${item['preco']:.2f}")
        else:
            print("Nenhuma pesquisa registrada ainda.")

if __name__ == "__main__":
    main()