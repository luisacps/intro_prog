def inverte_numero(numero):

    numero = str(numero)
    novo_numero = ''

    for i in range(len(numero)-1, -1, -1):
        novo_numero += numero[i]

    return novo_numero

def main():
    n = int(input('qtd de numeros: '))

    for i in range(n):
        numero = int(input(f'digite o {i+1}o numero: '))
        resultado = inverte_numero(numero)
        print(resultado)

main()