# Exercício Básico 1 - Saudação em arquivo
with open("saudacao.txt", "w", encoding="utf-8") as f:
    f.write("Olá, Mundo!\n")