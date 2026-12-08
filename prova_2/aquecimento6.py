def reordena_lista(lista):
    primeiro_elemento = lista[0]
    lista.append(primeiro_elemento)
    lista.pop(0)

def descartes_e_resto(lista_cartas):

    descartes = []

    while len(lista_cartas) > 1:
        descartes.append(lista_cartas[0])
        lista_cartas.pop(0)

        reordena_lista(lista_cartas)

    print(f'Cartas descartadas: {descartes}')
    print(f'Carta restante: {lista_cartas[0]}')

def main():

    n = int(input('qtd de cartas: '))
    lista = []

    for i in range(n):
        lista.append(i+1)
    
    descartes_e_resto(lista)

main()