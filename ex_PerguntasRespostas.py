# sistema simples de perguntas e respostas
# Usaremos DICIONÁRIOS, MÉTODOS para dicionários,
# FUNÇÕES COM CLOSURE E ESTRUTURA DE DADOS

# QUESTOES É UMA LISTA COM DICIONÁRIOS DENTRO
# DICIONÁRIOS ESSES QUE CONTÉM CHAVE : VALOR
questoes =[
    {
        'Pergunta': 'Qual o ano do descobrimento do Brasil?',
        'Opções': ['1500', '1920', '1440', '1445'],
        'Resposta': '1'
    },
    {
        'Pergunta': 'Quanto é 5 x 5',
        'Opções': ['25', '30', '55', '50'],
        'Resposta': '1'
    },
    {
        'Pergunta': 'Qual o nome do último imperador Brasileiro?',
        'Opções': ['Pedro Bosco ', 'Dom Pedro II', 'Pedro Dom', 'Paulo Sérgio'],
        'Resposta': '2'
    }

]

# FUNÇÃO PARA EXIBIR PERGUNTAS E RESPOSTA RECEBE ARGUMENTO INDICE
# DINAMICO, O QUE FACILITA A LEGIBILIDADE E DIMINUI MUITO O TAMANHO
# DO CODIGO, SENDO REUTILIZAVEL.

def perguntas(indice):

    # A QUESTÃO É IGUAL AO VALOR DA CHAVE PERGUNTA NO INDICE DADO
    question = questoes[indice]['Pergunta']
    print(question)

    # Exibe as opções enumeradas para o usuário
    for i, opcao in enumerate(questoes[indice]['Opções'], start=1):
        print(f'{i}) {opcao}')

    # A RESPOSTA É IGUAL AO VALOR DA CHAVE RESPOSTA
    answer = questoes[indice]['Resposta']

    # VERIFICA A RESPOSTA DADA PELO USER!
    def verifica_resposta(resposta):

        # SE A PERGUNTA FOR IGUAL A RESPOSTA, INFORMA QUE ESTÁ CORRETO
        if answer == resposta:
            return 'Resposta correta! :) '
        
        # SE NÃO ESTIVER, INFORMA QUE ESTÁ ERRADO
        else:
            return f'Resposta errada! :( '
        
    # FORA DA FUNÇÃO ANINHADA, RETORNA A FUNÇÃO VERIFICA_RESPOSTA
    return verifica_resposta

# PARA CADA INDICE DENTRE OS INDICES DAS QUESTÕES
for i in range(len(questoes)):

    # PERGUNTA_FUNC RECEBE A FUNÇÃO PERGUNTAS COM O PARAMETRO DO
    # INDICE
    pergunta_func = perguntas(i)

    # DENTRO DA FUNÇÃO PERGUNTA_FUNC, RECEBE DO USER A RESPOSTA
    # DA QUESTÃO!
    print(pergunta_func(input('Insira a resposta: ')))