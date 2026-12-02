def imprime_num_acertos(num_cartao, qtd_acertos):
    print(f'Número do cartão: {num_cartao} | Qtd de acertos: {qtd_acertos}')

def conferencia(gabarito, resposta):

    qtd_acertos = 0

    for i in range(len(gabarito)):

        if gabarito[i] == resposta[i]:
            qtd_acertos += 1

    return qtd_acertos

def preenche_lista(lista, tam):

    for _ in range(tam):
        n = int(input('digite a aposta (1/0/2): '))
        lista.append(n)

    return lista

def main():
    tamanho = 13
    gabarito = []

    print('PREENCHA O GABARITO: ')
    preenche_lista(gabarito, tamanho)

    num_jogadores = 5
    jogadores_muitos_acertos = 0
    jogadores_poucos_acertos = 0

    for _ in range(num_jogadores):
        r = []
        num_cartao = int(input('numero do cartão: '))
        resposta = preenche_lista(r, tamanho)
        qtd_acertos = conferencia(gabarito, resposta)
        imprime_num_acertos(num_cartao, qtd_acertos)

        if qtd_acertos >= 10:
            jogadores_muitos_acertos += 1
        else:
            jogadores_poucos_acertos += 1

    percentual_muitos_acertos = (jogadores_muitos_acertos / num_jogadores) * 100
    percentual_poucos_acertos = (jogadores_poucos_acertos / num_jogadores) * 100

    print(f'o percentual de jogadores com 10 a 13 acertos foi {percentual_muitos_acertos}%')
    print(f'o percentual de jogadores com menos de 10 acertos foi {percentual_poucos_acertos}%')

main()