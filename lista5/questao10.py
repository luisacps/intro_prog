def nota_aluno(acertos):
    return acertos * 2

def corrigir_prova(gabarito, respostas_aluno):
    qtd_acertos = 0

    for i in range(len(gabarito)):
        if gabarito[i] == respostas_aluno[i]:
            qtd_acertos += 1

    return qtd_acertos

def preenche_lista(lista, tamanho):

    for i in range(tamanho):
        resposta = input(f'insira a {i+1}a alternativa: ').upper()
        lista.append(resposta)

    return lista

def main():
    g = []
    tamanho_lista = 5
    qtd_alunos = 15

    print('PREENCHA O GABARITO: ')
    preenche_lista(g, tamanho_lista)

    print('CORRIJA A PROVA, POR ALUNO: ')

    for _ in range(qtd_alunos):
        r = []
        nome = input('nome do aluno: ')

        preenche_lista(r, tamanho_lista)

        prova_corrigida = corrigir_prova(g, r)
        nota = nota_aluno(prova_corrigida)

        print(f'Nome: {nome} | Acertos: {prova_corrigida} | Nota: {nota}')
        
main()