def muda_posicao_elemento(l):
    metade = len(l) // 2 # qtd de vezes que o loop vai precisar se repetir

    for i in range(metade):
        antigo_elemento = l[i] # preserva o valor que vamos modificar, l[0] por exemplo
        l[i] = l[metade + i] # modifica para o novo valor, nesse caso, o valor do meio + 1 da lista
        l[metade + i] = antigo_elemento # coloca o antigo elemento que foi preservado, no lugar do elemento que colocamos no inicio da lista

    return l

def preenche_lista(lista, tam):

    for _ in range(tam):
        n = int(input('valor: '))
        lista.append(n)


def main():
    d = []
    tamanho = 6

    preenche_lista(d, tamanho)
    nova_lista = muda_posicao_elemento(d)
    print(nova_lista)

main()