def calcula_folgas(lista_horas):
    dias_completos = []

    for i in range(len(lista_horas)):
        qtd_dias = lista_horas[i] // 8
        dias_completos.append(qtd_dias)

    return dias_completos

def analisa_folgas(lista_folgas):

    qtd_2_a_4_folgas = 0
    soma_folgas = 0

    for i in range(len(lista_folgas)):

        soma_folgas += lista_folgas[i]

        if 2 <= lista_folgas[i] <= 4:
            qtd_2_a_4_folgas += 1

    media_folgas = soma_folgas / len(lista_folgas)

    print(f'Funcionarios entre 2 e 4 folgas: {qtd_2_a_4_folgas}')
    print(f'Media de dias de folga: {media_folgas:.2f}')

def main():
    n = int(input('quantos funcionários serão analisados? '))

    horas_extras = []

    for i in range(n):
        horas_extras.append(int(input(f'insira a qtd de horas do funcionario {i+1}: ')))

    folgas = calcula_folgas(horas_extras)

    print(folgas)

    analisa_folgas(folgas)

main()