def alternativa_a(m):
    return

def alternativa_b(m):
    return
    

def preenche_matriz(m):

    for i in range(len(m)):
        for j in range(len(m)):
            n = int(input(f'insira o elemento {i}.{j}: '))
            m[i].append(n)
    
    print(m)

def main():
    m = [[], [], []]
    preenche_matriz(m)


main()