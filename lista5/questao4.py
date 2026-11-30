def procura_menor(lista):

    menor_elemento = lista[0]
    indice_menor = 0

    for i in range(len(lista)):

        if lista[i] < menor_elemento:
            menor_elemento = lista[i]
            indice_menor = i

    print(f'O menor elemento da lista é: {menor_elemento}; seu índice na lista é: {indice_menor}')


def preenche_lista(lista, tam):

    for i in range(tam):
        n = int(input(f'{i+1}o valor: '))
        lista.append(n)

    return lista


def main():
    lista = []
    tamanho = 5

    preenche_lista(lista, tamanho)
    procura_menor(lista)

main()