from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent

# Ler dados
df = pd.read_csv(BASE / "vendas.csv")

# Criar coluna total
df['total'] = df['valor'] * df['quantidade']

# Total geral
total_vendas = df['total'].sum()

# Produto mais vendido
produto_mais_vendido = df.groupby('produto')['quantidade'].sum().idxmax()

# Mostrar resultados
print("Total de vendas:", total_vendas)
print("Produto mais vendido:", produto_mais_vendido)

# Salvar relatório
df.to_csv(BASE / "relatorio_vendas.csv", index=False)

print("Relatório gerado com sucesso!")