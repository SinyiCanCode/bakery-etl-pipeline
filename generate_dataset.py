import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Seed pra reproduzibilidade
np.random.seed(42)
random.seed(42)

# Dados reais que você pode ter
flavors = ['Chocolate', 'Baunilha', 'Morango', 'Cenoura', 'Pavê', 'Red Velvet', 'Floresta Negra', 'Brigadeiro']
sizes = ['Pequeno (6 fatias)', 'Médio (8 fatias)', 'Grande (12 fatias)', 'Festa (20+ fatias)']
customers = ['Cliente Regular 1', 'Cliente Regular 2', 'Festa Aniversário', 'Encomenda Cliente', 'Venda Loja', 
             'Cliente Regular 3', 'Evento Corporativo', 'Casamento', 'Formatura', 'Batizado']

prices = {
    'Pequeno (6 fatias)': {'Chocolate': 35, 'Baunilha': 32, 'Morango': 38, 'Cenoura': 30, 'Pavê': 40, 'Red Velvet': 45, 'Floresta Negra': 50, 'Brigadeiro': 42},
    'Médio (8 fatias)': {'Chocolate': 55, 'Baunilha': 50, 'Morango': 60, 'Cenoura': 48, 'Pavê': 65, 'Red Velvet': 70, 'Floresta Negra': 75, 'Brigadeiro': 68},
    'Grande (12 fatias)': {'Chocolate': 85, 'Baunilha': 80, 'Morango': 95, 'Cenoura': 75, 'Pavê': 105, 'Red Velvet': 110, 'Floresta Negra': 120, 'Brigadeiro': 105},
    'Festa (20+ fatias)': {'Chocolate': 150, 'Baunilha': 140, 'Morango': 160, 'Cenoura': 130, 'Pavê': 180, 'Red Velvet': 190, 'Floresta Negra': 200, 'Brigadeiro': 180}
}

# Gerar 500 vendas últimos 6 meses
start_date = datetime.now() - timedelta(days=180)
dates = [start_date + timedelta(days=random.randint(0, 180)) for _ in range(500)]
dates.sort()

data = []
for i, date in enumerate(dates):
    flavor = random.choice(flavors)
    size = random.choice(sizes)
    customer = random.choice(customers)
    price = prices[size][flavor]
    
    # Adicionar variação aleatória (desconto ocasional, aumento de custo)
    price_variation = price * random.uniform(0.9, 1.1)
    
    # Adicionar custo (estimado)
    cost = price * random.uniform(0.35, 0.45)
    
    data.append({
        'id': i + 1,
        'date': date.strftime('%Y-%m-%d'),
        'customer': customer,
        'flavor': flavor,
        'size': size,
        'price': round(price_variation, 2),
        'cost': round(cost, 2),
        'quantity': 1,
        'payment_method': random.choice(['Dinheiro', 'Pix', 'Cartão']),
        'status': random.choice(['Entregue', 'Entregue', 'Entregue', 'Entregue', 'Cancelado']),  # 80% entregue
    })

df = pd.DataFrame(data)

# Salvar
df.to_csv('data/raw/sales_bakery.csv', index=False)
print("✅ Dataset gerado: data/raw/sales_bakery.csv")
print(f"Total de registros: {len(df)}")
print(f"\nPrimeiras linhas:")
print(df.head(10))
print(f"\nResumo:")
print(df.describe())
print(f"\nReceita total: R$ {df['price'].sum():.2f}")
print(f"Custo total: R$ {df['cost'].sum():.2f}")
print(f"Lucro: R$ {(df['price'].sum() - df['cost'].sum()):.2f}")