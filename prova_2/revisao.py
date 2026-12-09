# # aquecimento 1
# def amplitude(maior, menor):
#     return maior - menor

# def analisa(temp):
#     crescimentos = 0
#     decrescimentos = 0
#     amplitudes = []

#     for i in range(len(temp)-2):

#         if temp[i] > temp[i+1] > temp[i+2]:
#             decrescimentos += 1
#             amplitude_absoluta = amplitude(temp[i], temp[i+2])
#             amplitudes.append(amplitude_absoluta)
        
#         elif temp[i] < temp[i+1] < temp[i+2]:
#             crescimentos += 1
#             amplitude_absoluta = amplitude(temp[i+2], temp[i])
#             amplitudes.append(amplitude_absoluta)

#     print(f'crescimentos: {crescimentos}')
#     print(f'decrescimentos: {decrescimentos}')
#     print(amplitudes)


# def main():

#     temp = []

#     t = int(input('insira a temperatura: '))
#     while t != -1:
#         temp.append(t)
#         t = int(input('insira a temperatura: '))

#     analisa(temp)

# main()


# aquecimento 3

def operacao(lista_arquivo):
    for i in range(len(lista_arquivo)):
        avalia(lista_arquivo[i])

def avalia(arquivo):
    extensao = ['e', 'x', 'e']
    lista_extensao = []

    for i in range(len(arquivo)-1, -1, -1):

        if arquivo[i] == '.':
            break

        lista_extensao.append(arquivo[i])

    if extensao == lista_extensao:
        print('Arquivo perigoso')
    else:
        print('Arquivo seguro')


def main():
    arq = input('arquivo: ')
    lista_arq = []

    while arq != 'STOP':
        lista_arq.append(arq)
        arq = input('arquivo: ')

    operacao(lista_arq)
    
main()
# aquecimento 4

# def inverte(n):
#     n = str(n)
#     novo_numero = ''

#     for i in range(len(n)-1, -1, -1):
#         novo_numero += n[i]
#     print(novo_numero)
    
# tudo isso poderia ser substituido por um simples: print(n[::-1])


# def main():
#     n = int(input('qtd de numeros: '))

#     for _ in range(n):
#         num = int(input('numero: '))
#         inverte(num)

#main()

# aquecimento 6

# def descartes_e_resto(lista):

#     descartes = []

#     for _ in range(len(lista)-1):
#         descartes.append(lista[0])
#         lista.pop(0)
#         lista.append(lista[0])
#         lista.pop(0)

#     print(f'Cartas descartadas: {descartes}')
#     print(f'Carta restante: {lista[0]}')

# def main():
#     n = int(input('numero de cartas: '))
#     l = []

#     for i in range(n):
#         l.append(i+1)

#     descartes_e_resto(l)

# main()

# lista 5, exercício 5

# def muda_posicoes(lista):
#     metade = len(lista) // 2

#     for i in range((len(lista)//2)):
#         guarda_elemento = lista[i]
#         lista[i] = lista[metade]
#         lista[metade] = guarda_elemento
#         metade += 1

#     print(lista)

# def main():
#     lista = []

#     for _ in range(6):
#         n = int(input('insira o numero: '))
#         lista.append(n)
#     print(lista)

#     muda_posicoes(lista)

# main()


# lista 5, exercício 7

# lista 5, exercício 14



# def inverte(n):
#     n = str(n)
#     novo_numero = ''

#     for i in range(len(n)-1, -1, -1):
#         novo_numero += n[i]
#     print(novo_numero)
    
#     print(n[4:1:-1])


# def main():
#     n = int(input('qtd de numeros: '))

#     for _ in range(n):
#         num = int(input('numero: '))
#         inverte(num)

# main()