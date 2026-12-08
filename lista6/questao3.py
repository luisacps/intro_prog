def ordena_matriz(m):

    for i in range(len(m)):
        for j in range(len(m[i])):
            menor = j

            for k in range(j+1, len(m[i])):
                if m[i][k] < m[i][menor]:
                    menor = k

            if menor != j:
                guarda_elemento = m[i][j]
                m[i][j] = m[i][menor]
                m[i][menor] = guarda_elemento

    return m

def imprime_matriz(m):
    for i in range(len(m)):
        print(m[i])

def preenche_matriz(m):

    for i in range(len(m)):
        for j in range(len(m)):
            n = int(input(f'insira o elemento {i}.{j} da matriz: '))
            m[i].append(n)

def main():
    m = [[],[],[],[],[]]

    preenche_matriz(m)
    matriz_ordenada = ordena_matriz(m)
    imprime_matriz(matriz_ordenada)

main()