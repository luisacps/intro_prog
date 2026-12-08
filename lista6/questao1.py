def preenche_matriz(m):

    for i in range(len(m)):
        for _ in range(len(m)):
            num = int(input('digite um numero: '))
            m[i].append(num)

    return m

def multiplica_matriz_por_a(m, a):

    v = []
    for i in range(len(m)):
        for j in range(len(m)):
            produto = m[i][j] * a
            v.append(produto)

    return v

def main():
    s = [[], [], [], [], [], []]
    a = int(input('insira um valor: '))

    preenche_matriz(s)
    matriz_resultante = multiplica_matriz_por_a(s, a)
    print(f'vetor de resultado: {matriz_resultante}')

main()