texto = "Big Data é incrível! Python é ótimo para análise de dados."

palavras = texto.lower().split()
contagem = {p: palavras.count(p) for p in set(palavras)}

print("Contagem de palavras:")
print(contagem)
