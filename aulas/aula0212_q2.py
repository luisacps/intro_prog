def define_matriz_resultante(m, lista_somas):
    for i in range(len(m)):
        for j in range(3):
            novo_valor = m[i][j] * lista_somas[i]
            m[i][j] = novo_valor
            novo_valor = 0
    return m

def soma_linha(m):
    soma = 0
    lista_soma_por_linha = []
    for i in range(len(m)):
        for j in range(3):
            soma += m[i][j]
        
        lista_soma_por_linha.append(soma)
        soma = 0

    return lista_soma_por_linha
    
def imprime_matriz(m):
    for i in range(len(m)):
        for j in range(3):
            print(f'[{m[i][j]}]', end=' ')
        print()

def preenche_matriz(m):
    for i in range(len(m)):
        for j in range(3):
            n = int(input(f'informe o numero para o elemento {i}.{j}: '))
            m[i].append(n)
    return m

def main():
    m = [[], [], [], [], [], []]

    preenche_matriz(m)
    print('-- elementos da matriz m (original) --')
    imprime_matriz(m)

    lista_somas = soma_linha(m)
    matriz_resultante = define_matriz_resultante(m, lista_somas)
    print('-- elementos da matriz m (cada valor multiplicado pela soma de sua linha) --')
    imprime_matriz(matriz_resultante)

main()