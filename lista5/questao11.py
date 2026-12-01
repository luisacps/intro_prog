def interseccao(listaA, listaB):

    listaC = []

    for i in range(len(listaA)):
        for j in range(len(listaB)):
            if listaA[i] == listaB[j]:
                listaC.append(listaA[i])
    return listaC


def preenche_lista(lista, tam):

    for _ in range(tam):
        n = int(input('insira um numero: '))
        lista.append(n)
    
    return lista

def main():
    tamanho = 5
    listaA = []
    listaB = []

    preenche_lista(listaA, tamanho)
    preenche_lista(listaB, tamanho)

    listaC = interseccao(listaA, listaB)
    print(f'lista de intersecção: {listaC}')

main() 