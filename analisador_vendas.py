import pandas as pd

# 1. O Python lê a planilha Excel
# Certifique-se de que o nome do arquivo seja o mesmo que você gerou
nome_arquivo = 'planilha_treino_marcos.xlsx'
df = pd.read_excel(nome_arquivo)

# 2. Cálculos Automáticos (A mágica do Pandas)
faturamento_total = df['Valor (R$)'].sum()
media_por_frete = df['Valor (R$)'].mean()
quantidade_de_pedidos = len(df)

# Encontra a cidade que mais aparece na coluna 'Cidade'
cidade_que_mais_comprou = df['Cidade'].value_counts().idxmax()

# 3. Exibindo o Relatório na tela
print("----- RELATÓRIO DE DESEMPENHO -----")
print(f"Total de Pedidos: {quantidade_de_pedidos}")
print(f"Faturamento Total: R$ {faturamento_total:,.2f}")
print(f"Valor Médio por Frete: R$ {media_por_frete:,.2f}")
print(f"Cidade Líder em Pedidos: {cidade_que_mais_comprou}")
print("-----------------------------------")

# 4. BÔNUS: Filtrando fretes de alto valor (ex: acima de 4000)
print("\n--- FRETES PRIORITÁRIOS (ACIMA DE R$ 4.000) ---")
fretes_vip = df[df['Valor (R$)'] > 4000]
print(fretes_vip[['Cliente', 'Cidade', 'Valor (R$)']])
