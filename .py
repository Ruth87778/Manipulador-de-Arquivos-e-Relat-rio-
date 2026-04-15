def processar_vendas (arquivo):
    totais = {}
    with open(arquivo, "r") as arq:
        linhas = arq.readlines()
        for linha in linhas:
            produto,quantidade,preco = linha.strip().split(',')
            quantidade = int(quantidade)
            preco = float(preco)

            if produto not in totais:
                totais[produto] = {'quantidade': 0, 'total': 0.0}
            totais[produto]['quantidade'] += quantidade
            totais[produto]['total'] += quantidade * preco
    return totais

def gerar_relatorio (total, arquivo_saida):
    with open(arquivo_saida, "w") as arq:
        arq.write("Relatorio de vendas\n")
        arq.write("="* 20 + "\n\n")

        for produto , dados in total.items():
            arq.write(f'produto: {produto}\n')
            arq.write(f'Quantidade vendida: {dados["quantidade"]}\n')
            arq.write(f' total Arrecadado: R$ {dados['total']:.2f}\n\n\n')
    print (f'Relatorio gerado em {arquivo_saida}')

totais = processar_vendas('vendas.txt')
gerar_relatorio (totais, "relatorio.txt")


