def procura_valor(lista):
    x = int(input('qual valor vamos procurar? '))

    qtd_repeticoes = 0
    primeira_rep = 0

    for i in range(len(lista)):
        if lista[i] == x:
            qtd_repeticoes += 1

            if qtd_repeticoes == 1:
                primeira_rep = i+1

    if qtd_repeticoes >= 1:
        print(f'a primeira posição em que foi encontrado o valor {x} foi na posição {primeira_rep}')
        print(f'foram encontradas {qtd_repeticoes} repetições do valor {x}')
    else:
        print(f'o valor {x} não foi encontrado na lista')


def preenche_lista(l,tam):

    for _ in range(tam):
        n = int(input('digite um numero: '))
        l.append(n)

def main():
    lista = []
    tam = 25

    preenche_lista(lista, tam)
    procura_valor(lista)

main()