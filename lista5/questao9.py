def procura_valores_iguais(l):
    #para cada elemento, eu preciso verificar os demais elementos procurando por iguais

    for i in range(len(l)):
        for j in range(i+1, len(l)):
            if l[i] == l[j]:
                print(f'elemento {l[i]}, indice {i} = elemento {l[j]}, indice {j}')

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