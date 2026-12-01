def troca_posicoes(l):
    metade = len(l) // 2

    for i in range(metade):
        antigo_elemento = l[i]
        l[i] = l[metade + i]
        l[metade + i] = antigo_elemento

    return l

def preenche_lista(l, t):

    for _ in range(t):
        n = int(input('numero: '))
        l.append(n)
    
    return l

def main():
    lista = []
    tamanho = 16

    preenche_lista(lista, tamanho)
    nova_lista = troca_posicoes(lista)
    print(nova_lista)

main()