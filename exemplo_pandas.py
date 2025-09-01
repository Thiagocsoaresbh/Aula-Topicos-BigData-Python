import pandas as pd

# Criando DataFrame de exemplo
df = pd.DataFrame({
    "id": [1, 2, 3, 4],
    "cliente": ["João", "Maria", "Ana", "Carlos"],
    "valor": [100, 200, 150, 300]
})

print("DataFrame original:")
print(df)

# Operações simples
print("\nTotal de vendas:", df["valor"].sum())
print("\nVendas por cliente:")
print(df.groupby("cliente")["valor"].sum())
