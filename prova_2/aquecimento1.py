def cresce_decresce(lista):
    cont_crescimento = 0
    cont_decrescimento = 0
    amplitudes = []

    for i in range(len(lista)-2):
        
        if lista[i] < lista[i+1] < lista[i+2]:

            variacao = lista[i+2] - lista[i]
            amplitudes.append(variacao)
            cont_crescimento += 1

        elif lista[i] > lista[i+1] > lista[i+2]:

            variacao = lista[i] - lista[i+2]
            amplitudes.append(variacao)
            cont_decrescimento += 1

    print(f'Crescimentos: {cont_crescimento}')
    print(f'Decrescimentos: {cont_decrescimento}')
    print(amplitudes)

def preenche_lista(l):

    temp = int(input('insira a temperatura: '))
    while temp != -1:
        l.append(temp)
        temp = int(input('insira a temperatura: '))
    
    return l 

def main():
    temperaturas = []

    t = preenche_lista(temperaturas)
    cresce_decresce(t)

main()