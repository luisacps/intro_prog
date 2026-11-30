def imprime_lista(l):
    print(l)

def cria_lista2(l1, l2):

    for i in range(len(l1)):
        if i % 2 == 0:
            l2.append(l1[i] * 5)
        else:
            l2.append(l1[i] + 5)

    return l2

def cria_lista1(l1, tam_max):

    for i in range(tam_max):
        valor = int(input(f'digite o {i+1}o numero: '))
        l1.append(valor)

    return l1

def main():
    tam_max = 10
    lista1 = []
    lista2 = []

    cria_lista1(lista1, tam_max)
    cria_lista2(lista1, lista2)

    imprime_lista(lista1)
    imprime_lista(lista2)


main()