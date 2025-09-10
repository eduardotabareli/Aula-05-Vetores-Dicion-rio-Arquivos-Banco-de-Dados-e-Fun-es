# Exercício Básico 4 - Adicionar itens à lista de compras
mais_itens = ["óleo", "sal"]
with open("lista_de_compras.txt", "a", encoding="utf-8") as f:
    for item in mais_itens:
        f.write(item + "\n")