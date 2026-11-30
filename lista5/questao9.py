def procura_valores_iguais(l):
    #para cada elemento, eu preciso verificar os demais elementos procurando por iguais

    for i in range(len(l)):
        print()
    
def preenche_lista(l, tam):

    for _ in range(tam):
        n = int(input('insira um numero: '))
        l.append(n)

    return l

def main():

    lista = []
    tamanho = 10

    preenche_lista(lista, tamanho)
    procura_valores_iguais(lista)

main()