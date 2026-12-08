def negativo_para_modulo(m):
    for i in range(len(m)):
        for j in range(len(m)):
            if m[i][j] < 0:
                m[i][j] *= -1

    return m

def preenche_matriz(m):
    for i in range(len(m)):
        for _ in range(len(m)):
            num = int(input('insira um valor: '))
            m[i].append(num)

    return m

def main():
    m = [[], [], [], [], []]

    preenche_matriz(m)
    matriz_modularizada = negativo_para_modulo(m)

    print(matriz_modularizada)

main()