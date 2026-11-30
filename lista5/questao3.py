def procura_posicao(l):

    for i in range(len(l)):
        if l[i] <= 10:
            print(f'posição {i} | valor: {l[i]}')


def preenche_lista(l, tam):

    for _ in range(tam):
        n = int(input('digite um numero: '))
        l.append(n)

    return l

def main():
    tam = 10
    lista = []

    preenche_lista(lista, tam)
    procura_posicao(lista)


main() 