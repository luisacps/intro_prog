# aquecimento 1

# aquecimento 3

# aquecimento 4

# aquecimento 6

def descartes_e_resto(lista):

    descartes = []

    for _ in range(len(lista)-1):
        descartes.append(lista[0])
        lista.pop(0)
        lista.append(lista[0])
        lista.pop(0)

    print(f'Cartas descartadas: {descartes}')
    print(f'Carta restante: {lista[0]}')

def main():
    n = int(input('numero de cartas: '))
    l = []

    for i in range(n):
        l.append(i+1)

    descartes_e_resto(l)

main()

# lista 5, exercício 5

# lista 5, exercício 7

# lista 5, exercício 14
