# database_empresas.py
import json
import os

class DatabaseEmpresas:
    def __init__(self):
        self.dados = self.carregar_dados()
    
    def carregar_dados(self):
        """Carrega dados históricos das empresas"""
        dados_padrao = {
            "AAPL": {
                "nome": "Apple Inc.",
                "ticker": "AAPL",
                "fundacao": "1976",
                "fundadores": "Steve Jobs, Steve Wozniak, Ronald Wayne",
                "sede": "Cupertino, Califórnia, EUA",
                "historia": """
                    A Apple foi fundada em 1º de abril de 1976 por Steve Jobs, Steve Wozniak e Ronald Wayne.
                    O primeiro produto foi o Apple I, um computador pessoal.
                    
                    Em 1984, lançou o Macintosh, revolucionando a indústria com interface gráfica.
                    
                    Em 1997, Steve Jobs retornou à empresa e iniciou uma era de inovação:
                    - 1998: iMac
                    - 2001: iPod
                    - 2007: iPhone (revolucionou a telefonia móvel)
                    - 2010: iPad
                    
                    Em 2011, Tim Cook assumiu como CEO após o falecimento de Steve Jobs.
                    A Apple se tornou a primeira empresa americana a valer US$ 1 trilhão em 2018.
                """,
                "missao": """
                    "Trazer a melhor experiência de usuário através de hardware, software e serviços inovadores."
                """,
                "visao": """
                    "Criar produtos que enriquecem a vida das pessoas e transformam a maneira como vivemos, 
                    trabalhamos e nos conectamos."
                """,
                "valores": [
                    "Inovação constante",
                    "Design centrado no usuário",
                    "Privacidade e segurança",
                    "Sustentabilidade ambiental",
                    "Diversidade e inclusão"
                ],
                "equipe": {
                    "CEO": "Tim Cook",
                    "Fundadores": "Steve Jobs (1955-2011), Steve Wozniak, Ronald Wayne",
                    "Executivos": [
                        {"nome": "Tim Cook", "cargo": "CEO"},
                        {"nome": "Luca Maestri", "cargo": "CFO"},
                        {"nome": "Jeff Williams", "cargo": "COO"},
                        {"nome": "Craig Federighi", "cargo": "SVP de Engenharia de Software"}
                    ]
                },
                "curiosidades": [
                    "O nome 'Apple' foi escolhido por Steve Jobs por ser 'divertido, animado e não intimidador'.",
                    "O primeiro logo da Apple tinha Isaac Newton embaixo de uma macieira.",
                    "A Apple tem mais de 500 lojas físicas no mundo."
                ]
            },
            
            "MSFT": {
                "nome": "Microsoft Corporation",
                "ticker": "MSFT",
                "fundacao": "1975",
                "fundadores": "Bill Gates, Paul Allen",
                "sede": "Redmond, Washington, EUA",
                "historia": """
                    A Microsoft foi fundada em 4 de abril de 1975 por Bill Gates e Paul Allen.
                    
                    Em 1980, a Microsoft fechou um acordo com a IBM para fornecer o sistema operacional 
                    MS-DOS para seus computadores.
                    
                    Em 1985, lançou o Windows 1.0, que se tornaria o sistema operacional mais usado do mundo.
                    
                    Em 1990, lançou o Microsoft Office, dominando o mercado de produtividade.
                    
                    Em 2014, Satya Nadella assumiu como CEO, transformando a Microsoft em uma empresa 
                    focada em nuvem e inteligência artificial.
                    
                    Hoje, a Microsoft é uma das maiores empresas de tecnologia do mundo.
                """,
                "missao": """
                    "Empoderar cada pessoa e cada organização no planeta a alcançar mais."
                """,
                "visao": """
                    "Ser a plataforma de produtividade e serviços de nuvem mais confiável e inovadora do mundo."
                """,
                "valores": [
                    "Empatia e respeito",
                    "Inovação",
                    "Responsabilidade social",
                    "Trabalho em equipe",
                    "Aprendizado contínuo"
                ],
                "equipe": {
                    "CEO": "Satya Nadella",
                    "Fundadores": "Bill Gates, Paul Allen",
                    "Executivos": [
                        {"nome": "Satya Nadella", "cargo": "CEO"},
                        {"nome": "Amy Hood", "cargo": "CFO"},
                        {"nome": "Kevin Scott", "cargo": "CTO"},
                        {"nome": "Brad Smith", "cargo": "Presidente"}
                    ]
                },
                "curiosidades": [
                    "Bill Gates leu o manual do computador Altair 8800 antes de escrever o código.",
                    "A Microsoft doou mais de US$ 2 bilhões em software para escolas.",
                    "O Windows é usado por mais de 1,4 bilhão de pessoas no mundo."
                ]
            },
            
            "GOOGL": {
                "nome": "Alphabet Inc. (Google)",
                "ticker": "GOOGL",
                "fundacao": "1998",
                "fundadores": "Larry Page, Sergey Brin",
                "sede": "Mountain View, Califórnia, EUA",
                "historia": """
                    O Google foi fundado em 4 de setembro de 1998 por Larry Page e Sergey Brin 
                    enquanto faziam doutorado na Universidade de Stanford.
                    
                    O nome 'Google' veio de 'googol', o número 1 seguido de 100 zeros.
                    
                    Em 2004, a empresa abriu seu capital (IPO) e se tornou uma das maiores 
                    empresas de tecnologia do mundo.
                    
                    Em 2015, criou a Alphabet Inc. como holding, com o Google como sua subsidiária.
                    
                    O Google revolucionou a busca na internet, a publicidade digital, 
                    o email (Gmail), o navegador (Chrome), o sistema operacional (Android) 
                    e a computação em nuvem.
                """,
                "missao": """
                    "Organizar a informação do mundo e torná-la universalmente acessível e útil."
                """,
                "visao": """
                    "Fornecer o melhor serviço de busca do mundo, impulsionando a inovação e 
                    a acessibilidade da informação para todos."
                """,
                "valores": [
                    "Inovação tecnológica",
                    "Acesso livre à informação",
                    "Simplicidade e eficiência",
                    "Foco no usuário",
                    "Responsabilidade social"
                ],
                "equipe": {
                    "CEO": "Sundar Pichai",
                    "Fundadores": "Larry Page, Sergey Brin",
                    "Executivos": [
                        {"nome": "Sundar Pichai", "cargo": "CEO"},
                        {"nome": "Ruth Porat", "cargo": "CFO"},
                        {"nome": "Jeff Dean", "cargo": "Chefe de IA"},
                        {"nome": "James Manyika", "cargo": "VP de Políticas"}
                    ]
                },
                "curiosidades": [
                    "O Google processa mais de 8,5 bilhões de pesquisas por dia.",
                    "O nome 'Google' é uma brincadeira com a palavra 'googol'.",
                    "O primeiro 'Google Doodle' foi criado em 1998 para o Burning Man."
                ]
            },
            
            "AMZN": {
                "nome": "Amazon.com Inc.",
                "ticker": "AMZN",
                "fundacao": "1994",
                "fundadores": "Jeff Bezos",
                "sede": "Seattle, Washington, EUA",
                "historia": """
                    A Amazon foi fundada em 5 de julho de 1994 por Jeff Bezos em uma garagem 
                    em Bellevue, Washington.
                    
                    Inicialmente, era uma livraria online, mas rapidamente se expandiu para 
                    outros produtos, tornando-se a 'loja de tudo'.
                    
                    Em 2006, lançou a Amazon Web Services (AWS), se tornando a líder em 
                    computação em nuvem.
                    
                    Em 2014, lançou o Amazon Echo e a Alexa, revolucionando a interação 
                    por voz com tecnologia.
                    
                    Jeff Bezos deixou o cargo de CEO em 2021, com Andy Jassy assumindo o comando.
                    
                    A Amazon é a maior empresa de comércio eletrônico e computação em nuvem do mundo.
                """,
                "missao": """
                    "Ser a empresa mais centrada no cliente do mundo, onde os clientes podem 
                    encontrar e descobrir qualquer coisa que desejam comprar online."
                """,
                "visao": """
                    "Construir um ecossistema global onde clientes, vendedores e criadores 
                    possam prosperar com inovação e conveniência."
                """,
                "valores": [
                    "Obsessão pelo cliente",
                    "Inovação",
                    "Excelência operacional",
                    "Pensamento de longo prazo",
                    "Diversidade"
                ],
                "equipe": {
                    "CEO": "Andy Jassy",
                    "Fundador": "Jeff Bezos",
                    "Executivos": [
                        {"nome": "Andy Jassy", "cargo": "CEO"},
                        {"nome": "Brian Olsavsky", "cargo": "CFO"},
                        {"nome": "Dave Clark", "cargo": "CEO de Varejo"},
                        {"nome": "Adam Selipsky", "cargo": "CEO da AWS"}
                    ]
                },
                "curiosidades": [
                    "A Amazon começou como uma livraria online.",
                    "O primeiro livro vendido foi 'Fluid Concepts and Creative Analogies'.",
                    "A Amazon tem mais de 1,5 milhão de funcionários no mundo."
                ]
            },
            
            "TSLA": {
                "nome": "Tesla Inc.",
                "ticker": "TSLA",
                "fundacao": "2003",
                "fundadores": "Martin Eberhard, Marc Tarpenning (Elon Musk entrou depois)",
                "sede": "Austin, Texas, EUA",
                "historia": """
                    A Tesla foi fundada em 2003 por Martin Eberhard e Marc Tarpenning.
                    Elon Musk entrou como investidor em 2004 e se tornou CEO em 2008.
                    
                    Em 2008, lançou o Tesla Roadster, o primeiro carro elétrico de alta performance.
                    
                    Em 2012, lançou o Model S, que revolucionou a indústria automotiva.
                    
                    Em 2015, lançou o Model X (SUV) e em 2017 o Model 3 (carro acessível).
                    
                    A Tesla também revolucionou o setor de energia com baterias (Powerwall) 
                    e painéis solares.
                    
                    Elon Musk tornou a Tesla a montadora mais valiosa do mundo, 
                    ultrapassando as tradicionais.
                """,
                "missao": """
                    "Acelerar a transição do mundo para a energia sustentável."
                """,
                "visao": """
                    "Criar a empresa mais convincente do século XXI, impulsionando a era 
                    dos veículos elétricos e da energia limpa."
                """,
                "valores": [
                    "Sustentabilidade",
                    "Inovação disruptiva",
                    "Excelência tecnológica",
                    "Paixão pelo futuro",
                    "Transparência"
                ],
                "equipe": {
                    "CEO": "Elon Musk",
                    "Fundadores": "Martin Eberhard, Marc Tarpenning",
                    "Executivos": [
                        {"nome": "Elon Musk", "cargo": "CEO"},
                        {"nome": "Zachary Kirkhorn", "cargo": "CFO"},
                        {"nome": "Franz von Holzhausen", "cargo": "Chefe de Design"}
                    ]
                },
                "curiosidades": [
                    "O nome Tesla é uma homenagem ao inventor Nikola Tesla.",
                    "O Tesla Roadster original foi o primeiro carro elétrico a usar baterias de íon-lítio.",
                    "Elon Musk quer levar humanos para Marte com a SpaceX."
                ]
            },
            
            "PETR4": {
                "nome": "Petróleo Brasileiro S.A. (Petrobras)",
                "ticker": "PETR4",
                "fundacao": "1953",
                "fundadores": "Governo Brasileiro",
                "sede": "Rio de Janeiro, RJ, Brasil",
                "historia": """
                    A Petrobras foi fundada em 3 de outubro de 1953 durante o governo do 
                    presidente Getúlio Vargas, com o monopólio da exploração de petróleo no Brasil.
                    
                    Em 1968, descobriu a maior reserva de petróleo do Brasil na Bacia de Campos.
                    
                    Em 2006, descobriu o pré-sal, uma das maiores reservas de petróleo do mundo.
                    
                    A Petrobras se tornou uma das maiores empresas de energia do mundo.
                    
                    Em 2014, foi alvo da Operação Lava Jato, que revelou um grande escândalo de corrupção.
                    
                    Hoje, a Petrobras é uma empresa focada em energia sustentável e tecnologia offshore.
                """,
                "missao": """
                    "Gerar valor para os acionistas, clientes e sociedade de forma sustentável, 
                    com segurança e responsabilidade socioambiental."
                """,
                "visao": """
                    "Ser uma das melhores empresas de energia do mundo, integrada, 
                    sustentável e inovadora."
                """,
                "valores": [
                    "Integridade",
                    "Sustentabilidade",
                    "Segurança",
                    "Respeito à vida",
                    "Excelência operacional"
                ],
                "equipe": {
                    "CEO": "Magda Chambriard",
                    "Fundador": "Governo Brasileiro",
                    "Executivos": [
                        {"nome": "Magda Chambriard", "cargo": "CEO"},
                        {"nome": "Fernando Melo", "cargo": "CFO"},
                        {"nome": "Maurício Tolmasquim", "cargo": "Diretor de Transição Energética"}
                    ]
                },
                "curiosidades": [
                    "O nome Petrobras vem de 'Petróleo' + 'Brasil'.",
                    "A Petrobras foi a primeira empresa a produzir petróleo em águas profundas.",
                    "A Petrobras é a maior empresa da América Latina."
                ]
            },
            
            "VALE3": {
                "nome": "Vale S.A.",
                "ticker": "VALE3",
                "fundacao": "1942",
                "fundadores": "Governo Brasileiro",
                "sede": "Rio de Janeiro, RJ, Brasil",
                "historia": """
                    A Vale foi fundada em 1º de junho de 1942 como Companhia Vale do Rio Doce.
                    
                    A empresa começou como uma estatal, sendo privatizada em 1997.
                    
                    Em 2000, a Vale se tornou a maior produtora de minério de ferro do mundo.
                    
                    Em 2007, adquiriu a Inco, se tornando a segunda maior mineradora do mundo.
                    
                    Em 2019, ocorreu o rompimento da barragem em Brumadinho, 
                    um dos maiores desastres ambientais do Brasil.
                    
                    Hoje, a Vale é uma das maiores mineradoras do mundo, 
                    com operações em mais de 30 países.
                """,
                "missao": """
                    "Transformar recursos naturais em riqueza e desenvolvimento sustentável."
                """,
                "visao": """
                    "Ser a maior mineradora global em valor, com operações seguras, 
                    sustentáveis e inovadoras."
                """,
                "valores": [
                    "Segurança em primeiro lugar",
                    "Respeito ao meio ambiente",
                    "Inovação e tecnologia",
                    "Responsabilidade social",
                    "Integridade"
                ],
                "equipe": {
                    "CEO": "Eduardo Bartolomeo",
                    "Fundador": "Governo Brasileiro",
                    "Executivos": [
                        {"nome": "Eduardo Bartolomeo", "cargo": "CEO"},
                        {"nome": "Gustavo Pimenta", "cargo": "CFO"},
                        {"nome": "Carlos Medeiros", "cargo": "VP de Operações"}
                    ]
                },
                "curiosidades": [
                    "O nome Vale vem do Vale do Rio Doce, onde a empresa começou.",
                    "A Vale é a maior produtora de minério de ferro do mundo.",
                    "A Vale opera ferrovias e portos próprios para escoar sua produção."
                ]
            }
        }
        
        # Carrega do arquivo se existir
        if os.path.exists('data/empresas_historico.json'):
            try:
                with open('data/empresas_historico.json', 'r', encoding='utf-8') as f:
                    dados_carregados = json.load(f)
                    # Atualiza com dados novos, mantendo os antigos
                    dados_carregados.update(dados_padrao)
                    return dados_carregados
            except:
                pass
        
        # Salva dados padrão
        os.makedirs('data', exist_ok=True)
        with open('data/empresas_historico.json', 'w', encoding='utf-8') as f:
            json.dump(dados_padrao, f, ensure_ascii=False, indent=2)
        
        return dados_padrao
    
    def salvar_dados(self):
        """Salva dados no arquivo JSON"""
        os.makedirs('data', exist_ok=True)
        with open('data/empresas_historico.json', 'w', encoding='utf-8') as f:
            json.dump(self.dados, f, ensure_ascii=False, indent=2)
    
    def get_empresa(self, ticker):
        """Retorna dados históricos de uma empresa"""
        ticker = ticker.upper()
        if ticker in self.dados:
            return self.dados[ticker]
        
        # Retorna dados genéricos se não encontrada
        return {
            "nome": ticker,
            "ticker": ticker,
            "historia": "Informações históricas não disponíveis para esta empresa.",
            "missao": "Missão não disponível.",
            "visao": "Visão não disponível.",
            "valores": ["Valores não disponíveis"],
            "equipe": {"CEO": "Não disponível", "Executivos": []}
        }
    
    def adicionar_empresa(self, ticker, dados):
        """Adiciona ou atualiza dados de uma empresa"""
        self.dados[ticker.upper()] = dados
        self.salvar_dados()
    
    def listar_tickers(self):
        """Lista todos os tickers disponíveis"""
        return list(self.dados.keys())