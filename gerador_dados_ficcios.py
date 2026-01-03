import pandas as pd
from faker import Faker
import random

# Inicializa o gerador no padrão brasileiro
fake = Faker('pt_BR')
lista_treino = []

print("Gerando dados... aguarde.")

for _ in range(50):
    lista_treino.append({
        'Cliente': fake.name(),
        'Cidade': fake.city(),
        'Produto': random.choice(['Frete Local', 'Frete Interestadual', 'Logística Reversa']),
        'Data_Pedido': fake.date_this_year().strftime('%d/%m/%Y'),
        'Valor (R$)': round(random.uniform(500, 5000), 2)
    })

# Cria a tabela
df = pd.DataFrame(lista_treino)

# Salva no formato Excel
df.to_excel('planilha_treino_marcos.xlsx', index=False)

print("SUCESSO! Sua planilha foi gerada dentro do Google Colab.")
