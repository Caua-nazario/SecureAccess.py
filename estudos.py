# usuario
nome = 'caua'
senha = '123'
tentativas_restantes = 3

# login
while True:
    nome1 = input('digite seu nome: ')
    senha1 = input('digite sua senha: ')

    # acesso
    if nome1 == nome and senha1 == senha:
        print(f'acesso liberado!, bem vindo {nome}')
        break

    elif nome1 == nome and senha1 != senha:
        tentativas_restantes -= 1
        print(f'nome correto e senha incorreta, tentativas restantes {tentativas_restantes}')

    elif nome1 != nome and senha1 == senha:
        tentativas_restantes -= 1
        print(f'nome incorreto e senha correta, tentativas restantes {tentativas_restantes}')

    elif nome1 != nome and senha1 != senha:
        tentativas_restantes -= 1
        print(f'nome e senha incorretos, tentativas restantes {tentativas_restantes}')

    if tentativas_restantes <= 0:
        print('tentativas esgotadas, tente novamente mais tarde')
        break