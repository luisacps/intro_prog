def soma_elementos(a):

    soma_pares = 0
    soma_impares = 0

    for i in range(len(a)):

        if a[i] % 2 == 0:
            soma_pares += a[i]
        else:
            soma_impares += a[i]

    print(f'soma dos elementos pares da lista: {soma_pares}')
    print(f'soma dos elementos impares da lista: {soma_impares}')

def preenche_lista(a, tam):

    for _ in range(tam):
        num = int(input('insira um numero: '))
        a.append(num)

    return a

def main():
    a = []
    tamanho = 5

    preenche_lista(a, tamanho)
    soma_elementos(a)

main()