# Exercício Básico 2 - Lista de Compras
itens = ["arroz", "feijão", "macarrão"]
with open("lista_de_compras.txt", "w", encoding="utf-8") as f:
    for item in itens:
        f.write(item + "\n")