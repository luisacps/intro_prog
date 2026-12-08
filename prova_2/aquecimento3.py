def verifica_arquivo(nome_arquivo):

    extensao = ['e','x','e']
    lista_extensao = []

    for i in range((len(nome_arquivo)-1), -1, -1):

        if nome_arquivo[i] == '.':
            break
        
        lista_extensao.append(nome_arquivo[i])

    if lista_extensao == extensao:
        print('Arquivo perigoso')
    else:
        print('Arquivo seguro')

def main():

    arquivo = input('arquivo: ')

    while arquivo != 'STOP':
        verifica_arquivo(arquivo)
        arquivo = input('arquivo: ')
        
main()