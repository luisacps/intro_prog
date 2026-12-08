def descartes_e_resto(lista_cartas):

    descartes = []

    while len(lista_cartas) > 1:
        descartes.append(lista_cartas[0])
        lista_cartas.pop(0)

        novo_primeiro_elemento = lista_cartas[0]
        print(novo_primeiro_elemento)

        #indice_ultima_carta = len(lista_cartas)-1

        #antiga_ultima_carta = lista_cartas[indice_ultima_carta]
        #lista_cartas[indice_ultima_carta] = lista_cartas[0]
        #lista_cartas[0] = antiga_ultima_carta

    print(f'Cartas descartadas: {descartes}')
    print(f'Carta restante: {lista_cartas[0]}')

def main():

    n = int(input('qtd de cartas: '))
    lista = []

    for i in range(n):
        lista.append(i+1)
    
    descartes_e_resto(lista)

main()