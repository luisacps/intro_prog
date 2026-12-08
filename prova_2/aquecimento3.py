def verifica_arquivo(nome_arquivo):

    for i in range(len(nome_arquivo),1, 1):
        print(nome_arquivo[i])

def main():

    arquivo = input('arquivo: ')

    while arquivo != 'STOP':
        verifica_arquivo(arquivo)
        arquivo = input('arquivo: ')
        
main()