def numero_par(n):

    if n % 2 == 0:
        condicao = True
    else:
        condicao = False

    return condicao

def verifica_tamanho_lista(lista):

    # dá para substituir como return len(lista) < 10, resultado vai ser booleano

    if len(lista) < 10:
        cabe = True
    else:
        cabe = False

    return cabe

def limpa_lista(lista):
    lista.clear()
    return lista

def adiciona_na_lista(lista, n):
    lista.append(n)
    return lista

def imprime_lista(lista):
    print(lista)

def main():
    lista_par = []
    lista_impar = []

    for _ in range(30): 
        n = int(input('insira um numero: '))

        par_ou_impar = numero_par(n)

        if par_ou_impar: # o numero é par

            cabe_na_lista = verifica_tamanho_lista(lista_par)

            if cabe_na_lista:
                adiciona_na_lista(lista_par, n)
            else:
                imprime_lista(lista_par)
                limpa_lista(lista_par)
                adiciona_na_lista(lista_par, n)
        else:

            cabe_na_lista = verifica_tamanho_lista(lista_impar)

            if cabe_na_lista:
                adiciona_na_lista(lista_impar, n)
            else:
                imprime_lista(lista_impar)
                limpa_lista(lista_impar)
                adiciona_na_lista(lista_impar, n)

    print('listas finais: ')
    imprime_lista(lista_par)
    imprime_lista(lista_impar)

main()