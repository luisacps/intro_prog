def lista_crescente(lista_v, lista_x):

    lista_y = lista_v + lista_x

    # primeira versão da solução

    # for i in range(len(lista_y)):
    #     for j in range(i+1, len(lista_y)):
    #         if lista_y[i] > lista_y[j]:
    #             guarda_elemento = lista_y[i]
    #             lista_y[i] = lista_y[j]
    #             lista_y[j] = guarda_elemento

    for i in range(len(lista_y)):
        menor = i

        for j in range(i+1, len(lista_y)):
            if lista_y[j] < lista_y[menor]:
                menor = j

        if menor != i:
            guarda_elemento = lista_y[i]
            lista_y[i] = lista_y[menor]
            lista_y[menor] = guarda_elemento

    return lista_y

def preenche_lista(l, tam):

    for _ in range(tam):
        n = int(input('digite um numero: '))
        l.append(n)

    return l

def main():
    tam = 10
    lista_v = []
    lista_x = []

    preenche_lista(lista_v, tam)
    preenche_lista(lista_x, tam)

    lista_y = lista_crescente(lista_v, lista_x)
    print(lista_y)

main()