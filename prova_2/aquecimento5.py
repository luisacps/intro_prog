def calcula_pontuacao(palavra):

    lista_vogais = ['a', 'e', 'i', 'o', 'u']
    vogais = 0
    consoantes = 0

    for i in range(len(palavra)):

        if palavra[i] in lista_vogais:
            vogais += 2
        else:
            consoantes += 1

    pontuacao = vogais + consoantes

    return pontuacao

def pontua_equipes(lista_equipes):

    matriz_pontuacoes = []

    for i in range(len(lista_equipes)):
        lista_pontuacoes = []
        for j in range(len(lista_equipes[i])):
            ponto = calcula_pontuacao(lista_equipes[i][j])
            lista_pontuacoes.append(ponto)
        matriz_pontuacoes.append(lista_pontuacoes)

    return matriz_pontuacoes

def analisa_resultados(lista_pontuacoes):
    pontuacao_total = 0
    qtd_equipes_10_pt = 0
    maior_pontuacao = pontuacao_total

    for i in range(len(lista_pontuacoes)):
        for j in range(len(lista_pontuacoes[i])):
            pontuacao_total += lista_pontuacoes[i][j]

            if lista_pontuacoes[i][j] >= 10:
                qtd_equipes_10_pt += 1

        if pontuacao_total > maior_pontuacao:
            maior_pontuacao = pontuacao_total
            equipe_vencedora = i+1
        
        print(f'Equipe {i+1}: {pontuacao_total}')
        pontuacao_total = 0

    print(f'Palavras com 10 pontos ou mais: {qtd_equipes_10_pt}')
    print(f'Equipe vencedora: {equipe_vencedora}')

def main():
    n = int(input('qtd de equipes: '))

    equipes = []

    for i in range(n):
        m = int(input(f'qtd de palavras da equipe {i+1}: '))

        palavras = []

        for j in range(m):
            palavras.append(input(f'insira a {j+1} palavra: '))

        equipes.append(palavras)

    pontuacoes = pontua_equipes(equipes)

    analisa_resultados(pontuacoes)

main()