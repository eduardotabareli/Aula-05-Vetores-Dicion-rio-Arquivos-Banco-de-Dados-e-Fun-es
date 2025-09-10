# Exercício Intermediário 1 - Contador de linhas
with open("lista_de_compras.txt", "r", encoding="utf-8") as f:
    linhas = f.readlines()
print("Número de linhas:", len(linhas))