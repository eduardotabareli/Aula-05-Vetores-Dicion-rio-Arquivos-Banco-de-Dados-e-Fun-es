# Exercício Intermediário 2 - Gerador de log 1 a 10
with open("log.txt", "w", encoding="utf-8") as f:
    for i in range(1, 11):
        f.write(str(i) + "\n")