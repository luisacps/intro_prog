def media_populacao_capitais(m):

    soma_pop = 0

    for i in range(len(m)):
        soma_pop += m[i][0]

    media = soma_pop/len(m)

    print(f'A média populacional das capitais é {media:.2f}')

def mais_populoso(m):

    municipio_mais_populoso = m[0][0]
    indice_estado_mais_populoso = 0
    indice_municipio_mais_populoso = 0

    for i in range(len(m)):
        for j in range(len(m[i])):

            if m[i][j] > municipio_mais_populoso:
                municipio_mais_populoso = m[i][j]
                indice_estado_mais_populoso = i
                indice_municipio_mais_populoso = j

    print(f'O município mais populoso possui {municipio_mais_populoso} habitantes; ')
    print(f'Localização: estado {indice_estado_mais_populoso+1}; municipio {indice_municipio_mais_populoso+1}')

def preenche_matriz():

    matriz = []

    for i in range(3):
        lista = []
        for j in range(5):
            pop = int(input(f'populacao: estado {i+1}, municipio {j+1}: '))
            lista.append(pop)
        matriz.append(lista)

    return matriz

def main():

    matriz = preenche_matriz()
    print(matriz)

    mais_populoso(matriz)

    media_populacao_capitais(matriz)


main()